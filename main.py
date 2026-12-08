"""BTC Tomorrow: Sharpest Price Call Wins entry.

Writes one two-sentence BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt: direction, key catalyst, exact invalidation level.
The call is 181 characters, inside the 1-400 gate.

The call was chosen from 8 candidates built and judged locally against
the published judge brief (see CANDIDATES.md). Grounded in real market
context verified 2026-12-08 ~00:10 UTC: BTC ~$47,500-47,800, rebounding
from Saturday's $40,875 washout low, 24h range $45,867-$48,767, with
$50,000 as the round-number level lost on Friday's crash and $45,850
(Dec 7 low) as the line that breaks the rebound.
"""

import os
import sys

MAX_CHARS = 400

ENTRY = (
    "On Dec 9, BTC breaks $50,000 as short-covering from Saturday's "
    "$40,875 washout keeps squeezing the bears who shorted the crash. "
    "The call is dead if BTC closes the day below $45,850."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    if ENTRY.count(".") != 2:
        return 1
    if ENTRY != ENTRY.strip():
        return 1
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
