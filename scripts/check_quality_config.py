#!/usr/bin/env python3
"""Assert that the full-tree quality gates cannot silently degrade.

This check is intentionally independent of the workflow engine. It catches
edits that remove an analyzer, scope type checking back to generated/changed
files, enable a baseline, or weaken the strict configurations.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def require_text(path: Path, needles: list[str], errors: list[str]) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        fail(f"{path.relative_to(ROOT)} is missing", errors)
        return ""
    for needle in needles:
        if needle not in text:
            fail(f"{path.relative_to(ROOT)} must contain `{needle}`", errors)
    return text


def check_pyproject(errors: list[str], *, staged: bool) -> None:
    try:
        if staged:
            text = subprocess.check_output(
                ["git", "show", ":pyproject.toml"], cwd=ROOT, text=True,
            )
        else:
            text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        data = tomllib.loads(text)
    except (OSError, UnicodeError, subprocess.CalledProcessError, tomllib.TOMLDecodeError) as exc:
        fail(f"pyproject.toml: cannot read configuration: {exc}", errors)
        return

    mypy = data.get("tool", {}).get("mypy", {})
    required_true = {
        "strict",
        "disallow_any_expr",
        "disallow_any_decorated",
        "disallow_any_unimported",
        "disallow_any_generics",
        "disallow_subclassing_any",
    }
    for key in sorted(required_true):
        if mypy.get(key) is not True:
            fail(f"pyproject.toml [tool.mypy].{key} must be true", errors)
    if mypy.get("incremental") is not False:
        fail("pyproject.toml [tool.mypy].incremental must be false", errors)
    if mypy.get("follow_imports") != "normal":
        fail("pyproject.toml [tool.mypy].follow_imports must be normal", errors)

    selectors = set(data.get("tool", {}).get("ruff", {}).get("lint", {}).get("select", []))
    required_selectors = {"E4", "E7", "E9", "F", "I", "ANN", "UP", "PYI", "RUF"}
    missing = required_selectors - selectors
    if missing:
        fail(f"pyproject.toml Ruff selectors missing {sorted(missing)}", errors)


def check_basedpyright(errors: list[str]) -> None:
    path = ROOT / "pyrightconfig.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail("pyrightconfig.json is missing", errors)
        return

    expected = {
        "typeCheckingMode": "strict",
        "reportAny": "error",
        "reportExplicitAny": "error",
        "reportMissingImports": "error",
        "reportUnknownParameterType": "error",
        "reportUnknownArgumentType": "error",
        "reportUnknownVariableType": "error",
        "reportUnknownMemberType": "error",
        "reportMissingParameterType": "error",
        "reportMissingTypeArgument": "error",
        "reportUntypedBaseClass": "error",
        "reportUnannotatedClassAttribute": "error",
        "reportUnusedImport": "error",
        "reportInvalidCast": "error",
    }
    for key, value in expected.items():
        if data.get(key) != value:
            fail(f"pyrightconfig.json {key} must be {value!r}", errors)
    if data.get("enableTypeIgnoreComments") is not False:
        fail("pyrightconfig.json enableTypeIgnoreComments must be false", errors)
    if any("baseline" in key.lower() for key in data):
        fail("pyrightconfig.json must not enable a diagnostic baseline", errors)


def check_workflows(errors: list[str]) -> None:
    quality = require_text(
        ROOT / ".github" / "workflows" / "stub-quality.yml",
        [
            "schedule:",
            "just test-ci ruff ",
            "just test-ci ruff-format ",
            "just test-ci check-stubs ",
            "just test-ci guardrails ",
            "just test-ci quality-config",
            "just test-ci mypy ",
            "just test-ci basedpyright ",
            "just test-ci semgrep ",
            "just test-ci semantic-audit",
            "just test-ci coverage ",
            "just test-ci orphans ",
            "actions/upload-artifact@v7",
        ],
        errors,
    )
    populate = require_text(
        ROOT / ".github" / "workflows" / "populate-stubs.yml",
        [
            "Ruff formatting, complete stub surface",
            "Mypy strict, complete tree",
            "--no-incremental",
            "--follow-imports=normal",
            "sage-stubs/",
            "Basedpyright strict, complete tree",
            "basedpyright --project pyrightconfig.json --outputjson",
            "Semgrep generated and erased-type audit",
            "scripts/audit_stub_quality.py",
            "--fail-on warning",
            "Require every validator",
            "scripts/check_quality_config.py",
        ],
        errors,
    )

    for path, text in (
        (".github/workflows/stub-quality.yml", quality),
        (".github/workflows/populate-stubs.yml", populate),
    ):
        if re.search(r"mypy[^\n]*changed-stubs|changed-stubs[^\n]*mypy", text):
            fail(f"{path} scopes mypy to changed/generated files", errors)
        if re.search(r"basedpyright[^\n]*(?:changed|generated)-stubs", text):
            fail(f"{path} scopes basedpyright to changed/generated files", errors)


def check_hook(errors: list[str]) -> None:
    require_text(ROOT / ".githooks" / "pre-commit", ["just test-commit"], errors)
    require_text(ROOT / ".githooks" / "pre-push", ["just test-push"], errors)
    require_text(ROOT / "justfile", [
        "[private]\ntest-commit:",
        "[private]\ntest-push:",
        '[private]\ntest-ci gate="all":',
        "ai-review-ci local-check --scope staged",
        "ai-review-ci local-check --scope push",
        'python3 "$tmp/scripts/check_quality_config.py"',
        "mypy --strict --no-incremental --follow-imports=normal --show-error-codes --show-column-numbers --no-pretty \"$imports/sage\" \"$imports/cypari2\"",
        'basedpyright --project "$imports/pyrightconfig.json" --outputjson "$imports/sage" "$imports/cypari2"',
        '"extends": str(Path("pyrightconfig.json").resolve())',
        "ruff check --output-format=json sage-stubs/ cypari2-stubs/",
        "ruff format --check sage-stubs/ cypari2-stubs/",
        "scripts/check_stubs.py",
        "scripts/check_guardrails.py --all",
        "scripts/audit_stub_quality.py --root sage-stubs",
        "--fail-on warning",
        "semgrep scan --metrics=off --error",
        "scripts/stub_coverage.py --json --threshold 1.0",
        "scripts/stub_coverage.py --orphan",
    ], errors)
    require_text(ROOT / ".github/workflows/typing-contracts.yml",
                 ["just test-ci contracts-mypy", "just test-ci contracts-pyright"], errors)


def check_semgrep(errors: list[str]) -> None:
    required_rules = [
        "sage-stubs.generated-scaffold",
        "sage-stubs.fabricated-sage-object",
        "sage-stubs.explicit-any",
        "sage-stubs.builtins-object-erasure",
        "sage-stubs.opaque-object-signature",
        "sage-stubs.object-return-type",
        "sage-stubs.erased-generic-argument",
        "sage-stubs.domain-parameter-as-scalar",
        "sage-stubs.generated-class-without-bases",
        "sage-stubs.blanket-arithmetic-self",
        "sage-stubs.local-diagnostic-suppression",
        "sage-stubs.generator-object-fallback",
        "sage-stubs.generator-placeholder-fallback",
        "sage-stubs.generator-name-based-integer-guess",
    ]
    require_text(
        ROOT / ".semgrep" / "stub-quality.yml",
        [f"id: {rule}" for rule in required_rules],
        errors,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true", help="read pyproject.toml from the Git index")
    args = parser.parse_args()
    errors: list[str] = []
    check_pyproject(errors, staged=args.staged)
    check_basedpyright(errors)
    check_workflows(errors)
    check_hook(errors)
    check_semgrep(errors)

    if errors:
        for error in errors:
            print(f"FAIL {error}", file=sys.stderr)
        print(f"\n{len(errors)} quality-configuration violation(s).", file=sys.stderr)
        return 1

    print("quality configuration: full-tree gates present and strict.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
