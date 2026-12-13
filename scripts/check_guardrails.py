#!/usr/bin/env python3
"""
Repo-wide guardrails. Enforces the AGENTS.md "Banned output patterns"
section against staged files (or, with --all, against the whole repo).

Checks:
  1. No scratch artifacts at repo root or anywhere outside /tmp:
       plan.md (only `.agents/plan.md` is allowed)
       test_*.py / generate_*.py / fix_*.py / extract_*.py
       *_inventory.* / *_methods.* / scratch_*.* in the repo
  2. No `TYPE_CHECKING` blocks in any `.pyi`.
  3. No `# type: ignore`, `# noqa`, or `cast(` in any `.pyi`.
  4. No `sage-stubs/sage/...` paths (nested layout is banned).
  5. No `typing.Any` / `typing.List` / `typing.Dict` / `typing.Optional`
     /`typing.Union` / `builtins.object` / `builtins.type` imports in
     `.pyi` (use modern PEP 604/585 form).
  6. Stub units cannot edit lint, mypy, ruff, hook, or validation configuration
     (only appending package registrations is permitted in protected
     `pyproject.toml` sections).
  7. No destructive narrowing: a staged `.pyi` may not REMOVE existing
     top-level `class` / `def` definitions that were present in the
     previous version (warning unless `--allow-narrow` is set, since
     legitimate corrections do exist).

Modes:
  default       — checks files staged for commit (git diff --cached)
  --all         — checks every file in the working tree
  --files A B…  — checks the given paths

Exit:
  0 = clean
  1 = at least one hard violation
  2 = staged-diff inspection requested but git is unavailable
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


SCRATCH_PATTERNS = [
    re.compile(r"^plan\.md$"),
    re.compile(r"^test_.*\.py$"),
    re.compile(r"^generate_.*\.py$"),
    re.compile(r"^fix_.*\.py$"),
    re.compile(r"^extract_.*\.py$"),
    re.compile(r".*_inventory\.(md|txt|json)$"),
    re.compile(r".*_methods\.(md|txt|json)$"),
    re.compile(r"^scratch_.*"),
]

SCRATCH_BLOCK_DIRS = (".", "scripts", "sage-stubs")


PYI_FORBIDDEN_LINE_PATTERNS = {
    "TYPE_CHECKING": re.compile(r"\bTYPE_CHECKING\b"),
    "# type: ignore": re.compile(r"#\s*type:\s*ignore"),
    "# noqa": re.compile(r"#\s*noqa"),
    "cast(": re.compile(r"\bcast\s*\("),
    "from typing import Any": re.compile(
        r"^from\s+typing\s+import\s+.*\bAny\b", re.MULTILINE
    ),
    "typing.List/Dict/Optional/Union": re.compile(
        r"\btyping\.(List|Dict|Optional|Union|Tuple|Set|FrozenSet)\b"
    ),
    "builtins.object/type": re.compile(r"\bbuiltins\.(object|type)\b"),
}


NESTED_LAYOUT = re.compile(r"sage-stubs/sage/")


PROTECTED_CONFIG = {
    ".ruff.toml",
    "ruff.toml",
    "mypy.ini",
    ".mypy.ini",
    ".pre-commit-config.yaml",
    "scripts/check_stubs.py",
    "scripts/check_guardrails.py",
    "scripts/stub_coverage.py",
    ".githooks/pre-commit",
    ".githooks/post-commit",
    "justfile",
}

PYPROJECT_PROTECTED_KEYS = (
    ("tool", "ruff"),
    ("tool", "mypy"),
    ("build-system",),
    ("tool", "setuptools"),
)




def staged_files() -> list[Path] | None:
    try:
        out = subprocess.check_output(
            ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
            cwd=REPO_ROOT,
            text=True,
        )
    except (FileNotFoundError, subprocess.CalledProcessError):
        return None
    return [REPO_ROOT / p for p in out.splitlines() if p]


def all_files() -> list[Path]:
    return [
        p for p in REPO_ROOT.rglob("*")
        if p.is_file()
        and ".git" not in p.parts
        and "sage-src" not in p.parts
        and ".agents" not in p.parts
    ]


def check_scratch(path: Path, errors: list[str]) -> None:
    rel = path.relative_to(REPO_ROOT) if path.is_absolute() else path
    parts = rel.parts
    if not parts:
        return
    if parts[0] in {"sage-src", ".agents", ".git"}:
        return
    name = rel.name
    if str(rel) == ".agents/plan.md":
        return
    for pat in SCRATCH_PATTERNS:
        if pat.match(name):
            errors.append(
                f"{rel}: scratch artefact filename. "
                f"Plans, inventories, and helper scripts belong under /tmp, "
                f"not in the repo."
            )
            return


def check_pyi(path: Path, errors: list[str]) -> None:
    if path.suffix != ".pyi":
        return
    try:
        text = path.read_text(encoding="utf-8")
    except (FileNotFoundError, UnicodeDecodeError):
        return
    rel = path.relative_to(REPO_ROOT) if path.is_absolute() else path
    for label, pat in PYI_FORBIDDEN_LINE_PATTERNS.items():
        if pat.search(text):
            errors.append(
                f"{rel}: contains forbidden pattern `{label}` — see AGENTS.md "
                f"Banned output patterns."
            )


def check_layout(path: Path, errors: list[str]) -> None:
    rel = str(path.relative_to(REPO_ROOT) if path.is_absolute() else path)
    if NESTED_LAYOUT.search(rel):
        errors.append(
            f"{rel}: nested `sage-stubs/sage/...` layout — stubs map "
            f"`sage-src/src/sage/X/Y.py` → `sage-stubs/X/Y.pyi`."
        )


def toml_value(data: object, keys: tuple[str, ...]) -> object:
    for key in keys:
        if not isinstance(data, dict) or key not in data:
            return None
        data = data[key]
    return data


def same_toml(previous: object, current: object) -> bool:
    if type(previous) is not type(current):
        return False
    if isinstance(previous, dict) and isinstance(current, dict):
        return previous.keys() == current.keys() and all(
            same_toml(value, current[key]) for key, value in previous.items()
        )
    if isinstance(previous, list) and isinstance(current, list):
        return len(previous) == len(current) and all(
            same_toml(a, b) for a, b in zip(previous, current, strict=True)
        )
    return previous == current


def registration_location(section: object) -> tuple[dict[str, object], str] | None:
    if not isinstance(section, dict):
        return None
    if isinstance(section.get("packages"), list):
        return section, "packages"
    find = toml_value(section, ("packages", "find"))
    if isinstance(find, dict) and isinstance(find.get("include"), list):
        return find, "include"
    return None


def setuptools_append_only(previous: object, current: object) -> bool:
    old_location = registration_location(previous)
    new_location = registration_location(current)
    if old_location is None or new_location is None:
        return False
    old_table, old_key = old_location
    new_table, new_key = new_location
    if old_key != new_key:
        return False
    old = old_table[old_key]
    new = new_table[new_key]
    if not isinstance(old, list) or not isinstance(new, list):
        return False
    if len(new) <= len(old) or not same_toml(old, new[:len(old)]):
        return False
    if not all(isinstance(entry, str) and entry for entry in new[len(old):]):
        return False
    new_table[new_key] = old
    return same_toml(previous, current)


def check_pyproject(
    files: set[Path], errors: list[str], *, index: bool, full_tree: bool,
) -> None:
    pp = REPO_ROOT / "pyproject.toml"
    try:
        if index:
            changed = subprocess.check_output(
                ["git", "diff", "--cached", "--name-only", "--no-renames", "--", "pyproject.toml"],
                cwd=REPO_ROOT,
                text=True,
            )
            if not changed:
                return
            current_text = subprocess.check_output(
                ["git", "show", ":pyproject.toml"], cwd=REPO_ROOT, text=True,
            )
        elif full_tree or pp in files:
            current_text = pp.read_text(encoding="utf-8")
        else:
            return
        head_text = subprocess.check_output(
            ["git", "show", "HEAD:pyproject.toml"], cwd=REPO_ROOT, text=True,
        )
        head = tomllib.loads(head_text)
        current = tomllib.loads(current_text)
    except (OSError, UnicodeError, subprocess.CalledProcessError, tomllib.TOMLDecodeError) as exc:
        errors.append(f"pyproject.toml: cannot compare protected configuration: {exc}")
        return

    for keys in PYPROJECT_PROTECTED_KEYS:
        old = toml_value(head, keys)
        new = toml_value(current, keys)
        if same_toml(old, new):
            continue
        if keys == ("tool", "setuptools") and setuptools_append_only(old, new):
            continue
        errors.append(
            f"pyproject.toml: protected table [{'.'.join(keys)}] was modified. "
            "Only appending package names or discovery includes is permitted."
        )


def planned_tooling(files: set[Path]) -> set[str]:
    run = os.environ.get("SPECKIT_GIT_RUN")
    if not run or os.environ.get("SPECKIT_GIT_STEP") != "git-commit-execute":
        return set()
    binding = REPO_ROOT / ".specify/workflows/runs" / run / "binding.json"
    if not binding.is_file():
        return set()
    unit = json.loads(binding.read_text())
    tasks = Path(unit["feature"]) / "tasks.md"
    plan = subprocess.check_output(["git", "show", f"HEAD:{tasks}"], cwd=REPO_ROOT, text=True)
    heading = f"### Unit {unit['unit']}: {', '.join(unit['tasks'])}"
    match = re.search(rf"^{re.escape(heading)}\nPaths: (.+)$", plan, re.MULTILINE)
    if not match:
        return set()
    declared = set(match[1].split(", "))
    if not declared <= PROTECTED_CONFIG:
        return set()
    staged = {str(path.relative_to(REPO_ROOT)) for path in files}
    return declared if staged == declared | {str(tasks)} else set()


def check_protected(
    files: set[Path], errors: list[str], *, index: bool, full_tree: bool,
) -> None:
    paths = sorted(
        rel for rel in PROTECTED_CONFIG
        if index or full_tree or REPO_ROOT / rel in files
    )
    if not paths:
        return
    try:
        comparison = "--cached" if index else "HEAD"
        changed = set(subprocess.check_output(
            ["git", "diff", comparison, "--name-only", "--no-renames", "-z", "--", *paths],
            cwd=REPO_ROOT, text=True,
        ).split("\0"))
        if not index:
            changed.update(subprocess.check_output(
                ["git", "ls-files", "--others", "-z", "--", *paths],
                cwd=REPO_ROOT, text=True,
            ).split("\0"))
    except (OSError, UnicodeError, subprocess.CalledProcessError) as exc:
        errors.append(f"Cannot compare protected configuration: {exc}")
        return
    planned = planned_tooling(files) if index and any(changed) else set()
    for rel in paths:
        if rel not in changed or rel in planned:
            continue
        if rel == "justfile" and only_private_recipe_attributes_changed(index=index):
            continue
        errors.append(
            f"{rel}: protected configuration / tooling file. Stub work "
            f"must not edit lint, mypy, hook, or validation settings."
        )


def only_private_recipe_attributes_changed(*, index: bool) -> bool:
    try:
        previous = subprocess.check_output(
            ["git", "show", "HEAD:justfile"], cwd=REPO_ROOT, text=True,
        ).splitlines(keepends=True)
        if index:
            current = subprocess.check_output(
                ["git", "show", ":justfile"], cwd=REPO_ROOT, text=True,
            )
        else:
            current = (REPO_ROOT / "justfile").read_text(encoding="utf-8")
    except (OSError, UnicodeError, subprocess.CalledProcessError):
        return False
    staged = current.splitlines(keepends=True)
    index = 0
    added = 0
    for position, line in enumerate(staged):
        if line == "[private]\n" and position + 1 < len(staged) and re.match(
            r"^[A-Za-z_][A-Za-z_0-9-]*(?:[ \t][^:]*)?:(?![=])", staged[position + 1],
        ) and (index >= len(previous) or previous[index] != line):
            added += 1
            continue
        if index >= len(previous) or previous[index] != line:
            return False
        index += 1
    return added > 0 and index == len(previous)


def staged_pyi_diffs() -> dict[Path, str]:
    """Map staged .pyi path → previous (HEAD) content."""
    files = staged_files() or []
    out: dict[Path, str] = {}
    for path in files:
        if path.suffix != ".pyi" or not path.exists():
            continue
        try:
            head = subprocess.check_output(
                ["git", "show", f"HEAD:{path.relative_to(REPO_ROOT)}"],
                cwd=REPO_ROOT,
                text=True,
                stderr=subprocess.DEVNULL,
            )
        except subprocess.CalledProcessError:
            continue
        out[path] = head
    return out


def top_level_names(text: str) -> set[str]:
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return set()
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
    return names


def check_narrowing(allow: bool, errors: list[str], warnings: list[str]) -> None:
    if allow:
        return
    for path, head_text in staged_pyi_diffs().items():
        head_names = top_level_names(head_text)
        cur_names = top_level_names(path.read_text(encoding="utf-8"))
        removed = head_names - cur_names
        if removed:
            rel = path.relative_to(REPO_ROOT)
            warnings.append(
                f"{rel}: removes existing top-level definitions "
                f"{sorted(removed)}. Existing stubs must not be narrowed "
                f"unless source review proves the existing stub was wrong. "
                f"If this is intentional, re-run with --allow-narrow."
            )




def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--all", action="store_true",
                    help="check every file in the working tree, not just staged")
    ap.add_argument("--files", nargs="*",
                    help="explicit file list to check")
    ap.add_argument("--allow-narrow", action="store_true",
                    help="allow destructive narrowing of existing .pyi files")
    args = ap.parse_args()

    if args.files:
        files = [Path(p).resolve() for p in args.files]
    elif args.all:
        files = all_files()
    else:
        s = staged_files()
        if s is None:
            print("git unavailable; pass --all or --files", file=sys.stderr)
            return 2
        files = s

    errors: list[str] = []
    warnings: list[str] = []
    staged_set = set(files)

    for path in files:
        check_scratch(path, errors)
        check_pyi(path, errors)
        check_layout(path, errors)

    check_pyproject(staged_set, errors, index=not args.all and not args.files, full_tree=args.all)
    check_protected(staged_set, errors, index=not args.all and not args.files, full_tree=args.all)
    if not args.all and not args.files:
        check_narrowing(args.allow_narrow, errors, warnings)

    for w in warnings:
        print(f"WARN  {w}", file=sys.stderr)
    for e in errors:
        print(f"FAIL  {e}", file=sys.stderr)

    if errors:
        print(f"\n{len(errors)} guardrail violation(s).", file=sys.stderr)
        return 1
    if warnings:
        print(f"\n{len(warnings)} warning(s).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
