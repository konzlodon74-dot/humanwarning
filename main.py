#!/usr/bin/env python3
"""Most Honest Warning Label for Humans — one-line entry generator."""

import os
import sys

LINE = "WARNING: May nod confidently while understanding nothing, then Google it alone in the bathroom later."
# 15 words, single sentence — reads as a warning label, lands on a universal habit.


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    if not (1 <= len(line) <= 180):
        raise ValueError(f"char count {len(line)} outside 1-180")
    words = line.split()
    if len(words) > 25:
        raise ValueError(f"word count {len(words)} exceeds 25")
    # UTF-8 encodability check
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
