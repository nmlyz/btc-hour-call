#!/usr/bin/env python3
"""Write a Bitcoin price forecast to /output/entry.txt.

The forecast is a single BTC/USD price for 21:00 WIB (14:00 UTC) on
5 December 2026, with the reasoning behind that number, in at most
280 characters. The program writes the text and nothing else.
"""

import os

ENTRY = (
    "BTC/USD $50,150 at 21:00 WIB (14:00 UTC) 5 Dec 2026. "
    "The $48,810 low held twice; price bounced $820 to $49,630 after a "
    "$5,658 flush from $54,468. Shorts cover into the weekend; the squeeze "
    "carries price just through $50,000, where stops sit, to $50,150. "
    "Losing $48,810 voids it."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit("entry must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
