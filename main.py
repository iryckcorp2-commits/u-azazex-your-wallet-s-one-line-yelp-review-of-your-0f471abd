#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one Yelp-style line, in the tired wallet's own voice, to entry.txt
in the output directory named by MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os

# The review keeps the Yelp framing ("Would not get emptied by again"),
# the two-star rating, the forgotten $11.99/mo meditation subscription,
# and the 2:13 a.m. $64 air fryer christened with delivery fries. It is
# written with no trailing newline so the file holds exactly the line,
# inside the 1-199 character gate.
LINE = (
    "★★☆☆☆ Would not get emptied by again: he pays $11.99/mo to not "
    "meditate, bought a $64 air fryer at 2:13 a.m. 'for health,' then "
    "ordered fries to break it in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
