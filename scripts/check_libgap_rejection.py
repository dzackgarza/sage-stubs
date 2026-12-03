"""Check that libgap typing rejects nonfunctions and absent procedure results."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

SOURCE = """from sage.libs.gap.libgap import libgap

def reject_invalid() -> None:
    libgap.GlobalRandomSource()
    libgap(7)()
    libgap.function_factory("Add")(libgap([]), 3).sage()
    libgap([]).Add(3).sage()
    libgap.Append(libgap([]), [1]).sage()
"""

with TemporaryDirectory() as directory:
    path = Path(directory) / "invalid_calls.py"
    path.write_text(SOURCE, encoding="utf-8")
    mypy = subprocess.run(
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--no-incremental",
            "--follow-imports=normal",
            "--output=json",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert mypy.returncode == 1, (mypy.stdout, mypy.stderr)
    errors = [json.loads(line) for line in mypy.stdout.splitlines()]
    assert {(error["line"], error["code"]) for error in errors} == {
        (4, "operator"),
        (5, "operator"),
        (6, "union-attr"),
        (7, "attr-defined"),
        (8, "attr-defined"),
    }, errors

    pyright = subprocess.run(
        [
            sys.executable,
            "-m",
            "basedpyright",
            "--pythonpath",
            sys.executable,
            "--pythonversion",
            "3.12",
            "--level",
            "error",
            "--outputjson",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert pyright.returncode == 1, (pyright.stdout, pyright.stderr)
    errors = json.loads(pyright.stdout)["generalDiagnostics"]
    diagnostics = {
        (error["range"]["start"]["line"] + 1, error["rule"])
        for error in errors
        if error["severity"] == "error"
    }
    assert {
        (4, "reportCallIssue"),
        (5, "reportCallIssue"),
        (6, "reportOptionalMemberAccess"),
        (7, "reportAttributeAccessIssue"),
        (8, "reportAttributeAccessIssue"),
    } <= diagnostics, errors
    assert {line for line, _ in diagnostics} == {4, 5, 6, 7, 8}, errors

print(
    "libgap rejection contract: all five invalid expressions rejected by both checkers"
)
