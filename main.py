#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes a single one-line money plan to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), then reads it back and verifies the
gate: UTF-8 text, 1-240 characters, not whitespace-only.

Entry (chosen against the judge brief, criteria in order):
1. Lawful step-by-step flip route a stranger can follow.
2. Concrete: five thrift-store jackets at $5 each, listed at $18 each;
   the whole $25 is split (5 x $5).
3. Plausible, checkable target: $60-$90 (5 x $12 fallback, 5 x $18 full).
4. Starts today; unsold jackets drop to $12 on day 4.
5. Compressed to one tight line.
"""

import os
import sys

ENTRY = (
    "Spend the $25 on five thrift-store jackets at $5 each, "
    "list them today on Facebook Marketplace at $18 each; "
    "unsold ones drop to $12 on day 4 \u2014 target $60-$90 by day 7."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    # Read-back verification: the sealed gate checks UTF-8, 1-240
    # characters, not whitespace-only.
    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()

    if back != ENTRY:
        print("FAIL: read-back differs from entry", file=sys.stderr)
        return 1
    if "\n" in back or "\r" in back:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if back != back.strip():
        print("FAIL: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= 240):
        print(f"FAIL: length {len(back)} outside 1-240", file=sys.stderr)
        return 1
    if not back.strip():
        print("FAIL: entry is whitespace-only", file=sys.stderr)
        return 1

    print(f"OK: entry.txt written ({len(back)} characters)")
    print(back)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
