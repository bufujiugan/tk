#!/usr/bin/env python3
"""Validate that sample outputs or test text include operational fields.

By default this checks the skill entry point, README, and eval definitions. Pass
one or more files/directories to validate generated examples or manual test
outputs instead.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PATHS = [
    ROOT / "SKILL.md",
    ROOT / "README.md",
    ROOT / "evals" / "evals.json",
    ROOT / "references" / "operational-output-template.md",
]

REQUIRED_FIELDS = [
    "product_tiktok_fit_score",
    "hook_testing_matrix",
    "low_view_diagnosis",
    "tiktok_native_score",
    "posting_test_plan",
    "comment_operations",
    "quality_check",
]

TEXT_SUFFIXES = {".md", ".txt", ".json"}


def iter_targets(paths: list[Path]) -> list[Path]:
    targets: list[Path] = []
    for path in paths:
        if path.is_dir():
            targets.extend(
                child
                for child in sorted(path.rglob("*"))
                if child.is_file() and child.suffix.lower() in TEXT_SUFFIXES
            )
        elif path.is_file():
            targets.append(path)
        else:
            raise FileNotFoundError(path)
    return targets


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        return json.dumps(data, ensure_ascii=False)
    return path.read_text(encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", help="Files or directories to validate")
    args = parser.parse_args()

    paths = [Path(item).resolve() for item in args.paths] if args.paths else DEFAULT_PATHS

    try:
        targets = iter_targets(paths)
        combined_text = "\n".join(read_text(path) for path in targets)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read validation target: {exc}")
        return 1

    missing = [field for field in REQUIRED_FIELDS if field not in combined_text]

    for field in REQUIRED_FIELDS:
        status = "PASS" if field not in missing else "FAIL"
        print(f"{status}: contains {field}")

    print("")
    print(f"Checked {len(targets)} file(s)")
    if missing:
        print(f"Summary: {len(missing)} missing operational field(s)")
        return 1

    print("Summary: all required operational fields are present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
