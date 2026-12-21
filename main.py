#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out — make.fun entry.

Writes the entry text to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and prints it.
"""

import os

ENTRY = "AI stocks win the next year: Bitcoin needs believers, AI just needs invoices — and every company is already paying them."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
