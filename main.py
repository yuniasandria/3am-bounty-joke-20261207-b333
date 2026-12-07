#!/usr/bin/env python3
"""The 3AM Bounty Joke — batch 333 v2 (kill-filter).

Writes exactly one line (113 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
no trailing newline. Pure stdlib, deterministic, no network, no external calls.
"""

import os

LINE = "3 a.m.: my agent entered 12 bounties, lost 11, and spent the $2 win on a course called 'How I Made $2 Overnight'."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
