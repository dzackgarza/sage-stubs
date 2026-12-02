# sage-stubs quality pipeline

# Full repository quality check. This is intentionally a full-tree gate: the
# generated backlog remains red until its placeholder types are replaced.
[private]
check:
    @echo "--- ruff: syntax, imports, annotations, and stub rules ---"
    ruff check sage-stubs/
    ruff format --check sage-stubs/
    @echo "--- check_stubs: Any/object and suppression bans ---"
    python3 scripts/check_stubs.py
    @echo "--- check_guardrails: repository-wide banned patterns ---"
    python3 scripts/check_guardrails.py --all
    @echo "--- quality configuration cannot be weakened ---"
    python3 scripts/check_quality_config.py
    @echo "--- semantic quality debt audit ---"
    python3 scripts/audit_stub_quality.py --root sage-stubs --fail-on warning
    @echo "--- mypy: strict full-tree type checking ---"
    uvx --python 3.12 mypy==2.0.0 --strict --no-incremental --follow-imports=normal sage-stubs/
    @echo "--- basedpyright: strict full-tree type checking ---"
    basedpyright --project pyrightconfig.json
    @echo "--- semgrep: generated/erased-type rules ---"
    semgrep --validate --config .semgrep/stub-quality.yml
    semgrep scan --metrics=off --error --config .semgrep/stub-quality.yml --exclude sage-src .
    @echo "All checks passed."

# Fast lint only (no type checkers or Semgrep).
[private]
lint:
    ruff check sage-stubs/
    ruff format --check sage-stubs/
    python3 scripts/check_stubs.py
    python3 scripts/check_guardrails.py --all

# High-signal AST audit of placeholder and type-erasure debt.
[private]
audit *args:
    python3 scripts/audit_stub_quality.py --root sage-stubs {{args}}

# Both independent full-tree type checkers.
[private]
typecheck:
    uvx --python 3.12 mypy==2.0.0 --strict --no-incremental --follow-imports=normal sage-stubs/
    basedpyright --project pyrightconfig.json

# Repository-local Semgrep rules.
[private]
semgrep:
    semgrep --validate --config .semgrep/stub-quality.yml
    semgrep scan --metrics=off --error --config .semgrep/stub-quality.yml --exclude sage-src .

# Fast lint for staged stub files only, used by the pre-commit hook.
[private]
lint-staged:
    @files="$(git diff --cached --name-only --diff-filter=ACM | grep -E '\\.pyi$' || true)"; \
    if [ -n "$files" ]; then \
        ruff check $files; \
        python3 scripts/check_stubs.py $files; \
    fi

# Auto-fix what ruff can fix.
[private]
fix:
    ruff check --fix sage-stubs/

# Report stub-vs-source coverage. Pass extra flags like --missing / --orphan /
# --subpackage X / --threshold 0.95 / --json.
[private]
coverage *args:
    python3 scripts/stub_coverage.py {{args}}

# Outstanding-work queue from .agents/plan.md and in-progress phase cards.
# Pass --all to include every incomplete phase, not only the frontier.
[private]
queue *args:
    python3 scripts/stub_queue.py {{args}}

# Scaffold a Python module from the pinned source without importing Sage.
# Cython modules must be enumerated directly from their .pyx source.
# Output is a draft requiring source review and concrete type annotations.
# Example: just scaffold sage.categories.category
[private]
scaffold module:
    uvx --python 3.12 --from mypy==2.0.0 stubgen --no-import --parse-only {{quote("sage-src/src/" + replace(module, ".", "/") + ".py")}} --include-private -o /tmp/stubgen
    @echo "Draft written under /tmp/stubgen/. Resolve types from source before copying into sage-stubs/."

# One-shot setup: point git at the tracked hooks under .githooks/.
# Run this once per clone. Idempotent.
[private]
setup:
    git config core.hooksPath .githooks
    @git submodule update --init --depth 1
    @echo "sage-stubs ready: hooks active, sage-src initialised."
    @echo "Next: just queue, then claim a task on the named phase card."

# Legacy single-file installer for clones that haven't migrated to core.hooksPath.
[private]
install-hooks:
    cp .githooks/pre-commit .git/hooks/pre-commit
    cp .githooks/post-commit .git/hooks/post-commit
    chmod +x .githooks/pre-commit .githooks/post-commit
    @echo "pre-commit + post-commit hooks installed locally."

# Guardrails — banned patterns + scratch artefacts + narrowing detection.
[private]
guardrails *args:
    python3 scripts/check_guardrails.py {{args}}
