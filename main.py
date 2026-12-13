#!/usr/bin/env python3
"""Write the one-line Bitcoin forecast entry to /output/entry.txt.

The forecast is a single exact USD number for Friday 18 December 2026
plus one concrete, checkable reason: US spot Bitcoin ETFs recorded a
+$571M net inflow in the week ending 11 December 2026 (The Block /
SoSoValue), the first inflow week after six outflow weeks, with spot
BTC near $47,680 on 13 December 2026 (Finnhub BTC/USDT). That renewed
dip-buying bid is the reason the $47.7k base is expected to hold and
edge up to $48,450 by Friday. Deterministic, no network.
"""
import os
import sys

LINE = (
    "BTC $48,450 on Fri 18 Dec 2026: spot ETFs took +$571M last week, "
    "first inflow after 6 outflow weeks, so dip-buying holds the "
    "$47.7k base into Friday."
)


def main() -> int:
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 160:
        raise ValueError(f"entry must be 1-160 UTF-8 bytes, got {len(data)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)  # exact line, no trailing newline
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
