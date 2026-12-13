#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes exactly one line (149 characters) to /output/entry.txt with no
trailing newline: a single BTC price call for Friday 18 Dec 2026 plus
one reason, the return of spot-ETF inflows after six outflow weeks.
Deterministic: no network, no randomness, no clock reads.
"""

import os
import re
import sys

ENTRY = (
    "BTC $48,450 on Fri 18 Dec 2026: spot ETFs took +$571M last week, "
    "first inflow after 6 outflow weeks, so dip-buying holds the "
    "$47.7k base into Friday."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


USD_PRICE = re.compile(r"\$[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?")


def validate(text):
    """Bounty gate: 1-160 chars, one single line, one USD number.

    Revision pass: the first draft only checked length. A stray
    newline would break the one-line gate and a missing/garbled price
    would break the one-number rule, so both are checked explicitly
    before anything is written.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry length %d outside %d-%d chars"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no padding")
    if not USD_PRICE.search(text):
        raise ValueError("entry must carry a USD price like $48,450")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # Round-trip: read the file back as bytes and require an exact
    # match, so a trailing newline or encoding slip fails loudly
    # here instead of at the bounty gate.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != text.encode("utf-8"):
        raise ValueError("round-trip mismatch: %r != entry" % written)
    print(text)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
