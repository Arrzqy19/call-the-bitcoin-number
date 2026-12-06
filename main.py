#!/usr/bin/env python3
"""Call the Bitcoin number — a one-number price call for 7 December 2026.

The call: Bitcoin closes 7 December 2026 at $44,210.

Why $44,210, in three steps:
1. Saturday 5 December printed a $40,833 low, the lowest since January
   2024, and flushed $1.92B of leveraged longs in a single day. That kind
   of flush clears the weak hands, so the next move up has less supply
   sitting above it.
2. By Sunday the Asian session had already lifted price back above
   $44,000, and daily liquidations had shrunk to about $677M. A market
   that stops falling on shrinking liquidations is a market finding a
   floor, not a market gathering for another leg down.
3. The ceiling is the $45,500 weekly-close level: the base case for the
   week ahead was a $42,500-$45,500 range, and a Sunday close inside that
   range, slightly above the middle, is the most defensible single
   number. $44,210 sits just above the round $44,000 level the Asian
   session reclaimed, and just below the range ceiling.

So the number is a bounce that holds, not a moonshot: $44,210.
If price instead loses $44,000 into the New York open, the call is
wrong — the floor thesis breaks with it.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# The call for 7 December 2026, with the reasoning in one breath:
# the $40,833 flush cleared leverage, liquidations shrank to $677M,
# Asia reclaimed $44,000, and $45,500 caps the week — so $44,210.
LINE = "$44,210\nBecause the $40,833 Saturday low flushed $1.92B of leverage, liquidations have shrunk to $677M, and the Asian session already lifted price back above $44,000 — so the bounce holds here, capped by the $45,500 weekly-close ceiling."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
