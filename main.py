#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun entry.

Writes a single-line joke giving an excuse for a missed deadline to
/output/entry.txt. Pure stdlib only.
"""

import os

LINE = (
    "I missed the deadline because I kept waiting for the perfect moment, "
    "and the perfect moment kept rescheduling on me."
)


def main() -> None:
    text = " ".join(LINE.split())  # single line, no stray whitespace
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline: the gate counts every character
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
