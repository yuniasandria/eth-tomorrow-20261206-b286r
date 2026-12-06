#!/usr/bin/env python3
"""ETH Tomorrow v2 — writes one short ETH forecast to /output/entry.txt.

Fresh thesis for Dec 6: the Dec 5 bounce stalled, and the selling is
institutional flow (ETF outflows), not a leverage flush, so the $1,312
pivot gives way ahead of the Fed decision. Pure stdlib, no network.
"""
import os

ENTRY = (
    "ETH closes tomorrow at $1,290: the bounce stalled at $1,340, and the "
    "selling is not leverage - US spot ETFs pulled $69.95M on Dec 5 while "
    "$600M of longs liquidated, so real money is leaving ahead of the Fed "
    "decision and thin Sunday books let sellers push ETH through the $1,312 "
    "pivot toward $1,290; wrong if ETH reclaims $1,414, the Dec 5 open, "
    "which would mean buyers own the tape."
)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
