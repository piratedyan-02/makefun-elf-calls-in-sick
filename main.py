#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Elf Calls in Sick: One Line"
($2, https://make.fun/bounty/u-gemsen-the-elf-calls-in-sick-one-line-3cbc4200),
by @piratedyan-02.

Fixed and deterministic: same bytes every run. 136 characters (cap 140),
one line an elf sends Santa on December 24 calling in sick.
"""
import os
from pathlib import Path

LINE = "Sorry Santa, I can't come in — glitter lung, ears won't point, and I just wrapped my own thumb. Also, I start at the beach bar tomorrow."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
