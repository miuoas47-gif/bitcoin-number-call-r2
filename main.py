#!/usr/bin/env python3
"""Call the Bitcoin number: price at 00:00 UTC on 8 December 2026.

Writes one line naming the predicted Bitcoin price and the reason to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Call basis (live, 2026-12-06 ~08:00 UTC): BTC ~$44,000, down from ~$59,000
on 3 Dec and $45,500 on 4 Dec, intraday low $42,939; the slide is still
unwinding, so the call sits just below the $43,000 level it keeps testing.
"""
import os
import sys

LINE = (
    "Bitcoin: $42,850 at 00:00 UTC on 8 December 2026, because the crash "
    "from $59,000 is still unwinding and sellers keep pressing the "
    "$43,000 level."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
