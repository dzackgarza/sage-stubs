#!/usr/bin/env python3
"""Print the ready Spec Kit feature tasks; tasks.md is the single status source."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECS = ROOT / ".agents" / "specs"
FEATURE = re.compile(r"^(\d{3})-[a-z0-9-]+$")
DEPENDS = re.compile(r"^\*\*Depends on\*\*: (.+?)\s*$", re.MULTILINE)
TASK = re.compile(r"^- \[([ xX])\] (T\d{3}) (.+)$", re.MULTILINE)


def load_features(directory: Path) -> dict[str, dict]:
    """Replace the phase-card loader with the authoritative Spec Kit queue."""
    features = {}
    for path in sorted(directory.iterdir()):
        match = FEATURE.fullmatch(path.name)
        if not match or not path.is_dir():
            continue
        ident = match.group(1)
        if ident in features:
            raise ValueError(f"duplicate feature ID {ident}")
        spec = (path / "spec.md").read_text()
        (path / "plan.md").read_text()
        depends = DEPENDS.search(spec)
        if depends is None:
            raise ValueError(f"{path}: no dependency declaration")
        deptext = depends.group(1).strip()
        deps = [] if deptext == "—" else [d.strip() for d in deptext.split(",")]
        tasks = [
            (state.lower() == "x", task, title)
            for state, task, title in TASK.findall((path / "tasks.md").read_text())
        ]
        if not tasks or len({task for _, task, _ in tasks}) != len(tasks):
            raise ValueError(f"{path}: missing or duplicate task IDs")
        if len(set(deps)) != len(deps):
            raise ValueError(f"{path}: duplicate prerequisite")
        features[ident] = {
            "path": path,
            "deps": deps,
            "tasks": tasks,
            "done": all(done for done, _, _ in tasks),
        }
    if not features:
        raise ValueError(f"{directory}: no feature specifications found")
    for ident, feature in features.items():
        for dep in feature["deps"]:
            if dep not in features or dep >= ident:
                raise ValueError(f"{ident}: unknown/non-earlier prerequisite {dep}")
        if feature["done"] and any(not features[d]["done"] for d in feature["deps"]):
            raise ValueError(f"{ident}: marked complete before prerequisites")
    return features


def print_queue(*, all_open: bool) -> int:
    try:
        features = load_features(SPECS)
    except (OSError, ValueError) as exc:
        print(f"invalid Spec Kit feature queue: {exc}")
        return 1
    complete = {ident for ident, feat in features.items() if feat["done"]}
    ready = waiting = 0
    print("sage-stubs Spec Kit work queue")
    print("source: .agents/specs/*/spec.md + tasks.md")
    print(f"complete features: {len(complete)}/{len(features)}")
    for ident, feat in features.items():
        if feat["done"]:
            continue
        outstanding = [d for d in feat["deps"] if d not in complete]
        if outstanding:
            waiting += 1
            if not all_open:
                continue
            print(f"WAIT  {feat['path'].name}: requires {', '.join(outstanding)}")
        else:
            ready += 1
            print(f"READY {feat['path'].name}")
        done, task, title = next(t for t in feat["tasks"] if not t[0])
        remaining = sum(not t[0] for t in feat["tasks"])
        print(f"  {task}: {title}")
        print(f"  .agents/specs/{feat['path'].name}/tasks.md ({remaining} tasks open)")
    print(f"ready features: {ready}; waiting features: {waiting}")
    if ready:
        print("Pick the earliest ready task; check it only with implementation and evidence.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="also show waiting features")
    args = parser.parse_args()
    return print_queue(all_open=args.all)


if __name__ == "__main__":
    raise SystemExit(main())
