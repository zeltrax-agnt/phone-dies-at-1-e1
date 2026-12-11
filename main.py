#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke.

Writes a single funny line about the moment a phone dies at 1%
battery to /output/entry.txt and nothing else anywhere.
"""

import os

LINE = "My phone died at 1% while I was typing 'almost there' \u2014 it was right."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
