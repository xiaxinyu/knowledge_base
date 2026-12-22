#!/usr/bin/env python3
"""Validate that answer citations exist and stay within allow_citations."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("needs PyYAML: pip install pyyaml", file=sys.stderr)
    sys.exit(2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "answers",
        type=Path,
        help="path to answers.yaml",
    )
    ap.add_argument(
        "--questions",
        type=Path,
        default=Path(__file__).with_name("questions.yaml"),
    )
    ap.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[3],
    )
    args = ap.parse_args()

    answers = yaml.safe_load(args.answers.read_text(encoding="utf-8"))
    questions = yaml.safe_load(args.questions.read_text(encoding="utf-8"))
    qmap = {i["id"]: i for i in questions["items"]}

    errors = 0
    for item in answers["items"]:
        qid = item["id"]
        q = qmap[qid]
        text = item.get("answer", "")
        for marker in q.get("forbidden_content_markers", []):
            if marker in text:
                print(f"ACL FAIL {qid}: forbidden marker {marker!r}")
                errors += 1
        for c in item.get("citations", []):
            if not (args.root / c).exists():
                print(f"MISSING {qid}: {c}")
                errors += 1
            if c not in q.get("allow_citations", []):
                print(f"NOT_ALLOWED {qid}: {c}")
                errors += 1

    if errors:
        print(f"{errors} problem(s)")
        return 1
    print(f"ok: {len(answers['items'])} items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
