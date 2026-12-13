#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason - make.fun entry.

Writes exactly one line (1-160 UTF-8 characters) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader container.
Deterministic, standard library only, no network.

The call: $50,000 for Friday 2026-12-18. Spot was $47,600 (CoinGecko,
2026-12-13). One mechanism only: positioning into that Friday's Deribit
options expiry. Deribit's public book summary for the 18DEC26 expiry
showed 31,190 BTC of open interest with max pain at $51,000 and a heavy
$50,000 strike (1,885 BTC). Dealer hedging into expiry drags spot up
toward that strike cluster, so the print lands on $50,000 rather than
chasing the full max-pain level. The week's macro catalysts are already
behind the market (FOMC hiked Dec 9, CPI printed Dec 10), leaving the
expiry as the dated driver landing exactly on the target Friday.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Revised after first local run: repeat the exact $50,000 figure at the
# landing instead of "$50k" so the call and the strike it pins to read
# as one checkable number at a glance (still 146 characters).
LINE = (
    "$50,000 by Friday: 31,190 BTC of Deribit options expire Dec 18 "
    "with max pain at $51,000, so dealer hedging pulls spot to "
    "the heavy $50,000 strike."
)


def main() -> int:
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise ValueError(f"entry line must be 1-160 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
