export PATH := justfile_directory() / ".venv/bin" + ":" + env_var("PATH")

[doc("Show available recipes")]
[private]
default:
    @just --list

[doc("Check one Python or stub file for syntax and undefined names (60 seconds maximum)")]
check-file file:
    #!/usr/bin/env bash
    set -euo pipefail
    file={{quote(file)}}
    [[ -f "$file" && "$file" != -* && ( "$file" == *.py || "$file" == *.pyi ) ]] || { echo "Expected one existing .py or .pyi file" >&2; exit 2; }
    command -v ruff >/dev/null || { echo "Ruff is not prepared; ask the maintainer to run just test-prepare" >&2; exit 2; }
    timeout 60s ruff check --select E9,F63,F7,F82 -- "$file"

[doc("Check one static typing-contract file or run one Sage runtime witness (60 seconds maximum)")]
test-file file:
    #!/usr/bin/env bash
    set -euo pipefail
    file={{quote(file)}}
    [[ -f "$file" && "$file" != -* ]] || { echo "Expected one existing test file" >&2; exit 2; }
    case "$(realpath --relative-to=. "$file")" in
        typing_tests/*.py|typing-tests/*.py)
            command -v mypy >/dev/null || { echo "Mypy is not prepared; ask the maintainer to run just test-prepare" >&2; exit 2; }
            imports=$(mktemp -d)
            trap 'rm -rf -- "$imports"' EXIT
            ln -s "$PWD/sage-stubs" "$imports/sage"
            ln -s "$PWD/cypari2-stubs" "$imports/cypari2"
            sed '/^\[tool.mypy\]$/a follow_imports_for_stubs = true' pyproject.toml > "$imports/pyproject.toml"
            status=0
            echo mypy
            MYPYPATH="$imports" timeout 60s mypy --config-file "$imports/pyproject.toml" --strict --no-incremental --follow-imports=silent "$file" || status=1
            python3 -c 'import json, sys; from pathlib import Path; Path(sys.argv[1]).write_text(json.dumps({"extends": str(Path("pyrightconfig.json").resolve()), "stubPath": sys.argv[2], "extraPaths": [sys.argv[2]]}))' "$imports/pyrightconfig.json" "$imports"
            echo basedpyright
            timeout 60s basedpyright --project "$imports/pyrightconfig.json" --pythonversion 3.12 --level error "$file" || status=1
            exit "$status"
            ;;
        typing-tests/*.sage)
            : "${SAGE_BIN:?Set SAGE_BIN to an already prepared Sage executable; no Sage installation is performed here}"
            timeout 60s "$SAGE_BIN" "$file"
            ;;
        *) echo "Expected one file in typing_tests/ or typing-tests/" >&2; exit 2 ;;
    esac

[private]
test-prepare:
    uv venv --python 3.12 .venv
    uv pip install --python .venv/bin/python 'mypy==2.0.0' ruff basedpyright semgrep build

[private]
test-commit:
    ai-review-ci local-check --scope staged
    python3 scripts/check_guardrails.py
    @just _staged-stubs
    @just _contracts
    @just _group-acceptance-if-staged

[private]
_contracts:
    #!/usr/bin/env bash
    set -euo pipefail
    list=.agents/specs/001-categorical-kernel/design/contracts-passing-8e19151.txt
    mapfile -t files < "$list"
    if [[ -d typing_tests/category_kernel ]]; then
        while read -r file; do files+=("$file"); done < <(git diff --name-only --diff-filter=A 8e19151 --cached -- 'typing_tests/category_kernel/*.py')
    fi
    imports=$(mktemp -d)
    trap 'rm -rf -- "$imports"' EXIT
    git ls-files -z -- sage-stubs cypari2-stubs | git checkout-index --prefix="$imports/" -z --stdin
    git checkout-index --prefix="$imports/" -- "${files[@]}" pyproject.toml pyrightconfig.json
    cd "$imports"
    ln -s "$imports/sage-stubs" "$imports/sage"
    ln -s "$imports/cypari2-stubs" "$imports/cypari2"
    sed -i '/^\[tool.mypy\]$/a follow_imports_for_stubs = true' pyproject.toml
    python3 -c 'import json, sys; from pathlib import Path; Path(sys.argv[1]).write_text(json.dumps({"extends": str(Path("pyrightconfig.json").resolve()), "stubPath": sys.argv[2], "extraPaths": [sys.argv[2]]}))' "$imports/contracts.json" "$imports"
    MYPYPATH="$imports" mypy --config-file "$imports/pyproject.toml" --strict --no-incremental --follow-imports=silent "${files[@]}"
    basedpyright --project "$imports/contracts.json" --pythonversion 3.12 --level error "${files[@]}"

[private]
_group-acceptance-if-staged:
    #!/usr/bin/env bash
    set -euo pipefail
    changes=$(git diff --cached -U0 -- .agents/specs/001-categorical-kernel/tasks.md)
    if grep -qE '^\+- \[[xX]\] T0(07|19|35|56|77|78) ' <<< "$changes"; then
        just _group-acceptance
    elif grep -qE '^\+- \[[xX]\] T000c ' <<< "$changes"; then
        log=$(mktemp)
        trap 'rm -f -- "$log"' EXIT
        just test-file typing_tests/category_kernel/homset.py > "$log" 2>&1 || cat "$log"
        grep -qx mypy "$log"
        grep -qx basedpyright "$log"
        just _group-acceptance 8e19151
        if just _group-acceptance > "$log" 2>&1; then exit 1; fi
        cat "$log"
        test "$(grep -c '^mypy above 8e19151:' "$log")" -eq 58
        grep -Eq '^[0-9]+ errors?, [0-9]+ warnings?, [0-9]+ notes?' "$log"
    fi

[private]
_group-acceptance revision="":
    #!/usr/bin/env bash
    set -euo pipefail
    design=.agents/specs/001-categorical-kernel/design
    imports=$(mktemp -d)
    trap 'rm -rf -- "$imports"' EXIT
    if [[ -n {{quote(revision)}} ]]; then
        git archive {{quote(revision)}} sage-stubs cypari2-stubs | tar -xf - -C "$imports"
    else
        git ls-files -z -- sage-stubs cypari2-stubs | git checkout-index --prefix="$imports/" -z --stdin
    fi
    ln -s "$imports/sage-stubs" "$imports/sage"
    ln -s "$imports/cypari2-stubs" "$imports/cypari2"
    python3 -c 'import json, sys; from pathlib import Path; Path(sys.argv[1]).write_text(json.dumps({"extends": str(Path("pyrightconfig.json").resolve()), "stubPath": sys.argv[2], "extraPaths": [sys.argv[2]]}))' "$imports/pyrightconfig.json" "$imports"
    status=0
    MYPYPATH="$imports" mypy --strict --no-incremental --follow-imports=normal --show-error-codes --show-column-numbers --no-pretty "$imports/sage" "$imports/cypari2" > "$imports/mypy.txt" || [[ $? == 1 ]]
    python3 - "$imports" "$design/mypy-baseline-8e19151.json" "$imports/mypy.txt" <<'PY2' || status=1
    import collections, json, re, sys
    imports, baseline = sys.argv[1], json.load(open(sys.argv[2]))
    counts = collections.Counter()
    for line in open(sys.argv[3]):
        m = re.match(r"(.+?\.pyi?):(?:\d+:)*\s*error:", line)
        if m:
            path = m.group(1).split(imports + "/", 1)[-1]
            counts[path.replace("sage/", "sage-stubs/", 1) if path.startswith("sage/") else path.replace("cypari2/", "cypari2-stubs/", 1)] += 1
    above = sorted(f for f, n in counts.items() if n > baseline.get(f, 0))
    for f in above:
        print(f"mypy above 8e19151: {f} {baseline.get(f, 0)} -> {counts[f]}")
    sys.exit(1 if above else 0)
    PY2
    cp "$design/basedpyright-baseline-8e19151.json" "$imports/baseline.json"
    basedpyright --project "$imports/pyrightconfig.json" --baselinefile "$imports/baseline.json" "$imports/sage" "$imports/cypari2" || status=1
    exit "$status"

[private]
_staged-stubs:
    #!/usr/bin/env bash
    set -euo pipefail
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    git checkout-index --prefix="$tmp/" -- scripts/check_quality_config.py pyproject.toml pyrightconfig.json justfile .githooks/pre-commit .githooks/pre-push .github/workflows/stub-quality.yml .github/workflows/populate-stubs.yml .github/workflows/typing-contracts.yml .semgrep/stub-quality.yml
    python3 "$tmp/scripts/check_quality_config.py"
    git diff --cached --name-only --diff-filter=ACMR -z -- '*.pyi' > "$tmp/paths"
    if [[ -s "$tmp/paths" ]]; then
        git checkout-index --prefix="$tmp/" -z --stdin < "$tmp/paths"
        mapfile -d '' -t paths < "$tmp/paths"
        for i in "${!paths[@]}"; do paths[$i]="$tmp/${paths[$i]}"; done
        python3 scripts/check_stubs.py "${paths[@]}"
    fi

[private]
test-push:
    #!/usr/bin/env bash
    set -euo pipefail
    refs=$(mktemp)
    trap 'rm -f -- "$refs"' EXIT
    if [[ -n "${AI_REVIEW_CI_PRE_PUSH_REMOTE:-}" ]]; then cat > "$refs"; fi
    ai-review-ci local-check --scope push < "$refs"
    just _outgoing-contracts < "$refs"

[private]
_outgoing-contracts:
    #!/usr/bin/env python3
    import collections
    import os
    from pathlib import Path
    import subprocess
    import sys
    import tempfile

    sys.path.insert(0, str(Path.home() / "ai-review-ci/src"))
    from ai_review_ci.local_check import push_changes

    def check_tree(commit, paths, *, outgoing):
        with tempfile.TemporaryDirectory(prefix="sage-stubs-push-") as directory:
            with subprocess.Popen(["git", "archive", commit], stdout=subprocess.PIPE) as archive:
                subprocess.run(["tar", "-xf", "-", "-C", directory], stdin=archive.stdout, check=True)
                if archive.wait():
                    sys.exit(f"Could not materialize {commit}")
            root = Path(directory)
            present = sorted(p for p in paths if outgoing or (root / p).is_file())
            if not present:
                return collections.Counter()
            stubs = [p for p in present if p.endswith(".pyi")]
            if outgoing and stubs:
                for command in (["ruff", "check", "--"], ["ruff", "format", "--check", "--"], ["python3", "scripts/check_stubs.py"]):
                    subprocess.run([*command, *stubs], cwd=root, check=True, timeout=120)
            imports = root / ".typing-imports"
            imports.mkdir()
            for package in ("sage", "cypari2"):
                (imports / package).symlink_to(root / f"{package}-stubs", target_is_directory=True)
            config = imports / "pyproject.toml"
            config.write_text((root / "pyproject.toml").read_text().replace("[tool.mypy]\n", "[tool.mypy]\nfollow_imports_for_stubs = true\n"))
            typed = [str(imports / p.replace("-stubs/", "/", 1)) if p in stubs else p for p in present]
            result = subprocess.run(
                ["mypy", "--config-file", str(config), "--strict", "--no-incremental", "--follow-imports=silent", "--show-column-numbers", *typed],
                cwd=root, env={**os.environ, "MYPYPATH": str(imports)}, text=True, stdout=subprocess.PIPE, timeout=120,
            )
            counts = collections.Counter()
            for line in result.stdout.splitlines():
                if ": error:" not in line:
                    continue
                path = line.split(":", 1)[0].removeprefix(directory + "/").removeprefix(".typing-imports/")
                if path.startswith(("sage/", "cypari2/")):
                    path = path.replace("/", "-stubs/", 1)
                counts[path] += 1
            if outgoing or result.returncode not in (0, 1) or (result.returncode and not counts):
                print(result.stdout, end="", flush=True)
            if result.returncode != int(bool(counts)):
                sys.exit(f"mypy failed to check {commit}")
            return counts

    changes = collections.defaultdict(set)
    for path, commit in push_changes():
        if path.endswith(".pyi") or (path.endswith(".py") and path.startswith(("typing_tests/", "typing-tests/"))):
            changes[commit].add(path)
    for commit, paths in changes.items():
        outgoing = check_tree(commit, paths, outgoing=True)
        if not outgoing:
            continue
        stubs = [p for p in paths if p.endswith(".pyi")]
        baseline = check_tree("8e19151", stubs, outgoing=False)
        for path in sorted(outgoing - baseline):
            print(f"{path}: {outgoing[path]} strict mypy errors, {baseline[path]} permitted", flush=True)
        if outgoing - baseline:
            sys.exit("Outgoing strict mypy errors exceed the per-file limit")

[private]
test-ci gate="all":
    #!/usr/bin/env bash
    set -euo pipefail
    imports=$(mktemp -d)
    trap 'rm -rf -- "$imports"' EXIT
    ln -s "$PWD/sage-stubs" "$imports/sage"
    ln -s "$PWD/cypari2-stubs" "$imports/cypari2"
    export MYPYPATH="$imports"
    python3 -c 'import json, sys; from pathlib import Path; Path(sys.argv[1]).write_text(json.dumps({"extends": str(Path("pyrightconfig.json").resolve()), "stubPath": sys.argv[2], "extraPaths": [sys.argv[2]]}))' "$imports/pyrightconfig.json" "$imports"
    case {{quote(gate)}} in
        all)
            status=0
            for gate in ruff ruff-format check-stubs guardrails compile quality-config mypy basedpyright semgrep-validate semgrep semantic-audit coverage orphans contracts-mypy contracts-pyright build; do
                echo "=== $gate ==="
                just test-ci "$gate" || status=1
            done
            exit "$status"
            ;;
        ruff) ruff check --output-format=json sage-stubs/ cypari2-stubs/ ;;
        ruff-format) ruff format --check sage-stubs/ cypari2-stubs/ ;;
        check-stubs) find sage-stubs cypari2-stubs -name "*.pyi" -type f -print0 | xargs -0 -r python3 scripts/check_stubs.py ;;
        guardrails) python3 scripts/check_guardrails.py --all ;;
        compile) python3 -m compileall -q scripts ;;
        quality-config) python3 scripts/check_quality_config.py ;;
        mypy) mypy --strict --no-incremental --follow-imports=normal --show-error-codes --show-column-numbers --no-pretty "$imports/sage" "$imports/cypari2" ;;
        basedpyright) basedpyright --project "$imports/pyrightconfig.json" --outputjson "$imports/sage" "$imports/cypari2" ;;
        semgrep-validate) semgrep --validate --config .semgrep/stub-quality.yml ;;
        semgrep) semgrep scan --metrics=off --error --config .semgrep/stub-quality.yml --exclude sage-src --json . ;;
        semgrep-sarif) semgrep scan --metrics=off --config .semgrep/stub-quality.yml --exclude sage-src --sarif . ;;
        semantic-audit) mkdir -p reports; python3 scripts/audit_stub_quality.py --root sage-stubs --json reports/stub-quality.json --sarif reports/stub-quality.sarif --fail-on warning --max-console 200 ;;
        coverage) python3 scripts/stub_coverage.py --json --threshold 1.0 ;;
        orphans)
            orphans=$(python3 scripts/stub_coverage.py --orphan)
            printf '%s' "$orphans"
            [[ -z "$orphans" ]]
            ;;
        contracts-mypy) mypy --strict --no-incremental --follow-imports=normal --show-error-codes typing_tests/ typing-tests/ ;;
        contracts-pyright) basedpyright --project "$imports/pyrightconfig.json" --pythonversion 3.12 --level error typing_tests/ typing-tests/ ;;
        build) just build ;;
        *) echo "Unknown CI gate" >&2; exit 2 ;;
    esac

[private]
check: test-ci

[private]
lint:
    ruff check sage-stubs/ cypari2-stubs/
    ruff format --check sage-stubs/ cypari2-stubs/
    just test-ci check-stubs
    python3 scripts/check_guardrails.py --all

[private]
audit *args:
    python3 scripts/audit_stub_quality.py --root sage-stubs {{args}}

[private]
typecheck:
    just test-ci mypy
    just test-ci basedpyright

[private]
semgrep:
    just test-ci semgrep-validate
    just test-ci semgrep

[private]
lint-staged: _staged-stubs

[private]
fix:
    ruff check --fix sage-stubs/ cypari2-stubs/

[private]
coverage *args:
    python3 scripts/stub_coverage.py {{args}}

[private]
queue *args:
    python3 scripts/stub_queue.py {{args}}

[private]
scaffold module:
    .venv/bin/stubgen --no-import --parse-only {{quote("sage-src/src/" + replace(module, ".", "/") + ".py")}} --include-private -o /tmp/stubgen

[private]
setup: test-prepare install-hooks
    git submodule update --init --depth 1

[private]
install-hooks:
    git config core.hooksPath .githooks

[private]
guardrails *args:
    python3 scripts/check_guardrails.py {{args}}

[private]
runtime:
    #!/usr/bin/env bash
    set -euo pipefail
    : "${SAGE_BIN:?Set SAGE_BIN to the prepared compatible Sage executable}"
    for file in typing-tests/*.sage; do
        timeout 60s "$SAGE_BIN" "$file"
    done

[private]
build:
    python3 -m build --wheel
