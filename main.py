#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours (entry 2).

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, followed by a few words on why.

The call is fixed and deterministic: no network access at grade time, no
randomness, no clock reads. The price call was set from the market read at
build time (2026-12-09 ~05:55 WIB, CoinGecko: SOL $59.96, 24h low $58.63,
24h high $61.09, +0.97%): sellers push through the $58.63 24h low after the
$61.09 rejection, then dip-buyers defend the $57 shelf.
"""

import os
import re

ENTRY = "SOL lowest $57.40 \u2014 sellers push through the $58.63 24h low after the $61.09 rejection, then dip-buyers defend $57."

OUTPUT_PATH = "/output/entry.txt"

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Fail loudly here rather than
# shipping an entry the gate would refuse.
MIN_CHARS = 1
MAX_CHARS = 180
PRICE_RE = re.compile(r"\$(\d+)\.(\d{2})\b")


def validate(line: str) -> None:
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}: {line!r}"
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError(f"entry must be a single line: {line!r}")
    m = PRICE_RE.search(line)
    if not m:
        raise ValueError(
            f"entry must contain a $ price with exactly 2 decimals: {line!r}"
        )
    if float(m.group(0)[1:]) <= 0:
        raise ValueError(f"entry price must be positive: {line!r}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
