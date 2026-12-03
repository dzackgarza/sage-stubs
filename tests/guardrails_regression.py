"""Exercise package-registration policy through the real pre-commit hook."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DISCOVERY = '[tool.setuptools.packages.find]\nwhere = ["."]\ninclude = ["sage-stubs*", "cypari2-stubs*"]'
EXPLICIT = '[tool.setuptools]\npackages = ["sage-stubs", "cypari2-stubs"]'
BASE = f"""[build-system]
requires = ["setuptools>=80"]
build-backend = "setuptools.build_meta"

{DISCOVERY}

[tool.setuptools.package-data]
"*" = ["*.pyi"]

[tool.ruff]
target-version = "py312"

[tool.ruff.lint]
select = ["E4", "E7", "E9", "F", "I", "ANN", "UP", "PYI", "RUF"]
ignore = ["PYI029"]

[tool.mypy]
strict = true
incremental = false
follow_imports = "normal"
disallow_any_expr = true
disallow_any_decorated = true
disallow_any_unimported = true
disallow_any_generics = true
disallow_subclassing_any = true
"""
FIXTURE_FILES = (
    "scripts/check_guardrails.py",
    "scripts/check_quality_config.py",
    ".githooks/pre-commit",
    "pyrightconfig.json",
    ".github/workflows/stub-quality.yml",
    ".github/workflows/populate-stubs.yml",
    ".semgrep/stub-quality.yml",
)


class GuardrailRegistration(unittest.TestCase):
    def make_repo(self, baseline: str = BASE) -> Path:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        repo = Path(directory.name)
        hooks = repo / "empty-hooks"
        hooks.mkdir()
        self.git(repo, "init", "--quiet", "--template=")
        self.git(repo, "config", "core.hooksPath", str(hooks))
        self.git(repo, "config", "user.name", "Guardrail fixture")
        self.git(repo, "config", "user.email", "fixture@example.invalid")
        (repo / "pyproject.toml").write_text(baseline, encoding="utf-8")
        self.git(repo, "add", "pyproject.toml")
        self.git(repo, "commit", "--quiet", "-m", "Baseline configuration")
        for name in FIXTURE_FILES:
            target = repo / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, target)
        return repo

    @staticmethod
    def git(repo: Path, *args: str) -> None:
        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)

    def stage(self, repo: Path, text: str) -> None:
        (repo / "pyproject.toml").write_text(text, encoding="utf-8")
        self.git(repo, "add", "pyproject.toml")

    def assert_hook(self, repo: Path, accepted: bool) -> None:
        result = subprocess.run(
            ["bash", ".githooks/pre-commit"], cwd=repo, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0 if accepted else 1, result.stdout + result.stderr)
        if not accepted:
            self.assertIn("pyproject.toml", result.stderr)

    def test_appends_in_both_existing_package_layouts(self) -> None:
        for baseline, old, new in (
            (BASE, '"cypari2-stubs*"', '"cypari2-stubs*", "example-stubs*"'),
            (BASE.replace(DISCOVERY, EXPLICIT), '"cypari2-stubs"', '"cypari2-stubs", "example-stubs"'),
        ):
            with self.subTest(layout=old):
                repo = self.make_repo(baseline)
                (repo / "example-stubs").mkdir()
                (repo / "example-stubs/__init__.pyi").touch()
                self.stage(repo, baseline.replace(old, new))
                self.assert_hook(repo, True)

    def test_rejects_non_append_and_other_protected_changes(self) -> None:
        for old, new in (
            ('"sage-stubs*", "cypari2-stubs*"', '"sage-stubs*"'),
            ('"sage-stubs*", "cypari2-stubs*"', '"cypari2-stubs*", "sage-stubs*"'),
            ('"cypari2-stubs*"', '"example-stubs*"'),
            ('"cypari2-stubs*"', '"cypari2-stubs*", 7'),
            ('where = ["."]', 'where = ["other"]'),
            ('"*" = ["*.pyi"]', '"*" = []'),
            ('ignore = ["PYI029"]', 'ignore = ["PYI029", "F821"]'),
            ('strict = true', 'strict = 1'),
            ('build-backend = "setuptools.build_meta"', 'build-backend = "other"'),
            (DISCOVERY, EXPLICIT),
        ):
            with self.subTest(change=(old, new)):
                repo = self.make_repo()
                self.stage(repo, BASE.replace(old, new))
                self.assert_hook(repo, False)

    def test_explicit_layout_rejects_replacement(self) -> None:
        baseline = BASE.replace(DISCOVERY, EXPLICIT)
        repo = self.make_repo(baseline)
        self.stage(repo, baseline.replace('"cypari2-stubs"', '"example-stubs"'))
        self.assert_hook(repo, False)

    def test_append_does_not_authorize_another_setuptools_change(self) -> None:
        repo = self.make_repo()
        self.stage(repo, BASE.replace('"cypari2-stubs*"', '"cypari2-stubs*", "example-stubs*"').replace('"*" = ["*.pyi"]', '"*" = []'))
        self.assert_hook(repo, False)

    def test_staged_rejection_cannot_be_hidden_by_worktree(self) -> None:
        repo = self.make_repo()
        self.stage(repo, BASE.replace('"*" = ["*.pyi"]', '"*" = []'))
        (repo / "pyproject.toml").write_text(BASE, encoding="utf-8")
        self.assert_hook(repo, False)

    def test_valid_index_with_invalid_unstaged_config(self) -> None:
        repo = self.make_repo()
        self.stage(repo, BASE.replace('"cypari2-stubs*"', '"cypari2-stubs*", "example-stubs*"'))
        (repo / "pyproject.toml").write_text(BASE.replace('strict = true', 'strict = false'), encoding="utf-8")
        self.assert_hook(repo, True)
        for args in (["--files", "pyproject.toml"], ["--all"]):
            result = subprocess.run(
                [sys.executable, "scripts/check_guardrails.py", *args],
                cwd=repo, text=True, capture_output=True,
            )
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("pyproject.toml", result.stderr)

    def test_missing_or_invalid_index_configuration_fails(self) -> None:
        for invalid in (None, "[invalid"):
            with self.subTest(invalid=invalid):
                repo = self.make_repo()
                if invalid is None:
                    self.git(repo, "rm", "pyproject.toml")
                else:
                    self.stage(repo, invalid)
                (repo / "pyproject.toml").write_text(BASE, encoding="utf-8")
                self.assert_hook(repo, False)


if __name__ == "__main__":
    unittest.main()
