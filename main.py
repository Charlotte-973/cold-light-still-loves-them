#!/usr/bin/env python3
"""Entry for the What Your Smart Fridge Judges You For at 2 AM bounty.

The program emits one sentence: the message a smart fridge would send
to the family group chat after the fourth 2 AM door opening. The
output file is entry.txt inside the directory named by
MAKEFUN_OUTPUT_DIR, falling back to /output when that variable is
unset. Only the standard library is used.

Why this line: the count (fourth opening) and the zero snacks taken
rule out hunger, so the fridge's verdict lands on the one motive left
-- checking whether its cold light still loves them.
"""

import os

LINE = (
    "2 AM, fourth opening, zero snacks taken: they're not hungry, "
    "they're just checking if my cold light still loves them."
)


def output_path() -> str:
    """Resolve where entry.txt belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
