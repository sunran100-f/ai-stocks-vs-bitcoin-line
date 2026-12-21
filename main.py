#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out — make.fun entry.

Writes the entry text to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and prints it.
"""

import os
from pathlib import Path

ENTRY = 'AI stocks win the next year: Bitcoin needs believers, AI just needs invoices — and every company is already paying them.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Fixed "\n" newline so both grader runs write identical bytes anywhere.
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
