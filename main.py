#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Writes the single-line text message to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, or /output when unset).
"""

import os

ENTRY = (
    "I saved you as 'Doctor', dear - you pick up faster, "
    "worry just as much, and no waiting room. Love, Grandma"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
