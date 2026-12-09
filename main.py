#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — entry program.

Writes a single-line commit message to /output/entry.txt.
Deterministic: the same fixed string on every run, no input, no
randomness, no clock, no network.
"""

import os

ENTRY = "small refactor: 214 files, no behaviour change, tests pass (I ran none of them)"


def main() -> None:
    # Self-check the sealed gate before writing: 1-140 chars, one line,
    # not only whitespace. Fail loudly here rather than at grading time.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
