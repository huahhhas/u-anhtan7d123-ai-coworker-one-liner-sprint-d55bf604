#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Deterministic, stdlib only, no network. Writes exactly one original
one-liner about working with an AI coworker (1-120 chars) to
/output/entry.txt (override with ENTRY_OUTPUT for local tests).
"""

import os

LINE = (
    "I promoted my AI coworker to senior: now it makes mistakes faster, "
    "with total confidence, and blames my prompt."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-120 characters only.
    assert 1 <= len(LINE) <= 120, len(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
