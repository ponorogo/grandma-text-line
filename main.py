#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — a single text a grandma would send."""

import os
from pathlib import Path

LINE = "Oops, wrong chat, honey — your ex's wedding photos were for my prayer group. We meet Thursdays."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
