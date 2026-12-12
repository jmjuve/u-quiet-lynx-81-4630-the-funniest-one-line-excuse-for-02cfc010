#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one line (max 120 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
and self-checks the gate: 1-120 chars, single line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Sorry, a goose took my parking spot, stared me down, and I wasn't "
    "emotionally equipped to win that fight before 9 a.m."
)

MAX_CHARS = 120


def check_gate(text: str) -> list[str]:
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry is more than one line")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} max")
    return problems


def main() -> int:
    problems = check_gate(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate FAIL: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)

    print(ENTRY)
    print(f"{len(ENTRY)} chars, one line — gate PASS")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
