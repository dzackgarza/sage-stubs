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
    #!/usr/bin/env bash
    set -uo pipefail
    status=0
    just _staged-stubs || status=1
    ai-review-ci local-check --scope staged || status=1
    python3 scripts/check_guardrails.py || status=1
    just _static || status=1
    exit "$status"

[private]
_static:
    #!/usr/bin/env python3
    import collections
    from concurrent.futures import ThreadPoolExecutor
    from importlib.metadata import distributions
    import json
    import os
    from pathlib import Path
    import re
    import subprocess
    import sys
    import tempfile
    from time import monotonic

    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()

    targets = ["sage-stubs", "cypari2-stubs", "typing_tests", "typing-tests"]
    inputs = [*targets, "pyproject.toml", "pyrightconfig.json"]
    tree = git("write-tree")
    cache = Path(git("rev-parse", "--git-path", "static-diagnostics.json"))
    saved = json.loads(cache.read_text()).get("reports", {}) if cache.exists() else {}
    reports = {}
    versions = [subprocess.check_output([tool, "--version"], text=True) for tool in ("ruff", "mypy", "basedpyright")]
    packages = sorted((d.name, d.version) for d in distributions())
    environment = [sys.version, sys.executable, sys.path[1:], packages, versions, git("hash-object", "justfile")]

    def diagnostics(revision):
        key = json.dumps([git("ls-tree", revision, "--", *inputs, "uv.lock"), environment])
        if key not in reports:
            if key in saved:
                print("Reusing full-tree diagnostics for identical inputs")
                reports[key] = saved[key]
            else:
                reports[key] = analyze(revision)
        return reports[key]

    def analyze(revision):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["tar", "-xf", "-", "-C", directory], check=True,
                           input=subprocess.check_output(["git", "archive", revision, *inputs]))
            config = json.loads((root / "pyrightconfig.json").read_text())
            config.update(stubPath=directory, extraPaths=[directory])
            (root / "pyrightconfig.json").write_text(json.dumps(config))
            def run(*command):
                start = monotonic()
                result = subprocess.run(command, cwd=root, env={**os.environ, "MYPYPATH": directory},
                                        stdout=subprocess.PIPE, text=True)
                print(f"{command[0]}: {monotonic()-start:.1f}s", flush=True)
                if result.returncode not in (0, 1) or (result.returncode and not result.stdout.strip()):
                    sys.exit(result.stdout or f"{command[0]} failed")
                return result.stdout.replace(directory + "/", "")

            modules = ["sage", "cypari2", *targets[2:]]
            errors = []
            for command in (["check"], ["format", "--check"]):
                for finding in json.loads(run("ruff", *command, "--output-format", "json", *targets[:2])):
                    loc = finding["location"]
                    errors.append(f"{finding['filename']}:{loc['row']}:{loc['column']}: {finding['code']} {finding['message']}")
            for package in ("sage", "cypari2"):
                (root / package).symlink_to(root / f"{package}-stubs")
            with ThreadPoolExecutor(max_workers=1) as pool:
                pyright = pool.submit(run, "basedpyright", "--outputjson", *modules)
                mypy = run("mypy", "--strict", "--no-incremental", "--cache-dir", os.devnull, "--no-pretty", *modules)
            if "Success:" not in mypy and "Found " not in mypy:
                sys.exit(mypy)
            errors += [line for line in mypy.splitlines() if ": error:" in line]
            report = json.loads(pyright.result())
            for error in report["generalDiagnostics"]:
                if error["severity"] == "error":
                    loc = error["range"]["start"]
                    errors.append(f"{error['file']}:{loc['line']+1}:{loc['character']+1}: {error['message']}")
            return [re.sub(r"^(sage|cypari2)/", r"\1-stubs/", line) for line in errors]

    plan = git("show", ":.agents/specs/001-categorical-kernel/tasks.md")
    repairing = "- [ ] T900 " in plan
    current = diagnostics(tree)
    previous = diagnostics("HEAD") if repairing else []
    if reports != saved:
        with tempfile.NamedTemporaryFile(mode="w", dir=cache.parent, delete=False) as out:
            json.dump({"reports": reports}, out)
        os.replace(out.name, cache)
    touched = set(git("diff", "--cached", "--name-only", "--", *targets).splitlines())
    run = os.environ.get("SPECKIT_GIT_RUN")
    if repairing and run and os.environ.get("SPECKIT_GIT_STEP") == "git-commit-execute":
        binding = json.loads((Path(".specify/workflows/runs") / run / "binding.json").read_text())
        touched.update(git("ls-files", "--", *(f":(glob){path}" for path in binding["paths"])).splitlines())
    def identity(line):
        return re.sub(r":\d+:\d+:", ":", line, count=1)

    remaining = collections.Counter(map(identity, previous))
    failed = False
    for line in current:
        issue = identity(line)
        if line.split(":", 1)[0] in touched or remaining[issue] <= 0:
            print(line)
            failed = True
        remaining[issue] -= 1
    if failed:
        sys.exit(1)
    if not repairing:
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run(["git", "checkout-index", "--all", f"--prefix={directory}/"], check=True)
            env = {**os.environ, "GIT_DIR": git("rev-parse", "--absolute-git-dir"), "GIT_WORK_TREE": directory}
            for gate in ("check-stubs", "guardrails"):
                subprocess.run(["just", "test-ci", gate], cwd=directory, env=env, check=True)

[private]
_staged-stubs:
    #!/usr/bin/env bash
    set -euo pipefail
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    git checkout-index --prefix="$tmp/" -- scripts/check_quality_config.py pyproject.toml pyrightconfig.json justfile .githooks/pre-commit .githooks/pre-push .github/workflows/stub-quality.yml .github/workflows/populate-stubs.yml .github/workflows/typing-contracts.yml .semgrep/stub-quality.yml
    python3 "$tmp/scripts/check_quality_config.py"
    git diff --cached --name-only --diff-filter=ACMR -z -- '*.py' '*.pyi' > "$tmp/paths"
    if [[ -s "$tmp/paths" ]]; then
        git checkout-index --force --prefix="$tmp/" -z --stdin < "$tmp/paths"
        mapfile -d '' -t paths < "$tmp/paths"
        for file in "${paths[@]}"; do
            [[ -f "$tmp/$file" && ! -L "$tmp/$file" ]] || exit 1
        done
        (cd "$tmp" && ruff check --fix-only --no-unsafe-fixes -- "${paths[@]}" && ruff format -- "${paths[@]}")
        git --work-tree="$tmp" diff --no-ext-diff --binary -- "${paths[@]}" > "$tmp/fixes.patch"
        if [[ -s "$tmp/fixes.patch" ]]; then
            git apply --index "$tmp/fixes.patch"
        fi
        for i in "${!paths[@]}"; do paths[$i]="$tmp/${paths[$i]}"; done
        stubs=()
        for file in "${paths[@]}"; do
            if [[ "$file" == *.pyi ]]; then stubs+=("$file"); fi
        done
        if (( ${#stubs[@]} )); then
            python3 scripts/check_stubs.py "${stubs[@]}"
            ruff check --output-format concise -- "${stubs[@]}"
        fi
        ruff check --select I001 --output-format concise -- "${paths[@]}"
        ruff format --check --output-format concise -- "${paths[@]}"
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
                ["mypy", "--config-file", str(config), "--strict", "--no-incremental", "--cache-dir", os.devnull, "--follow-imports=silent", "--show-column-numbers", *typed],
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
