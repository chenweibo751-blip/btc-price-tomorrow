#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call — one exact USD price for the Binance
BTC/USDT daily close at 00:00 UTC on 2026-12-07, plus one sentence of
reasoning — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Built for make.fun's "Bitcoin Price Tomorrow" bounty.
"""

import os
import sys

# One number, one reason. Grounded in the market as of 2026-12-05 17:00 UTC:
# BTC ~$43,000 after a four-day sell-off, a $3.79B liquidation flush that
# bottomed at $40,833, and the Dec 4 close at $45,500 now acting as resistance.
ENTRY = (
    "Bitcoin closes at $44,150 on 2026-12-07. "
    "Friday's $3.79B liquidation flush bottomed at $40,833, and weekend "
    "short-covering lifts price back toward $44,000 without reclaiming "
    "the $45,500 breakdown level."
)

MAX_CHARS = 280


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty or whitespace only", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"entry length {len(text)} exceeds gate of {MAX_CHARS} chars",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Only ever chmod the file we created, never the output directory.
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
