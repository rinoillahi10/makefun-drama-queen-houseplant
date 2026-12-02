#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes a single dramatic, funny line in the voice of a neglected
houseplant to /output/entry.txt (1-140 chars, UTF-8).
"""

import os

ENTRY = (
    "Day 11 without water: I've named the cactus my next of kin. "
    "The fern gets nothing — it just stood there and watched."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
