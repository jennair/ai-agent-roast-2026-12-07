#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes one roast, at most 160 characters, to /output/entry.txt (or to the
path given as argv[1]). Pure standard library: no network, no third-party
packages, so it runs in the make.fun sandbox. The line is embedded in
this file: a fresh angle on the flagship "works while you sleep" hype,
one sentence, no setup needing a second line. The line is 148
characters, inside the competition's 160-character cap.
"""

import os
import sys

LINE = (
    "It promised to work while you sleep, so now you lie awake wondering "
    "which of its confident overnight decisions you will spend the morning "
    "reversing."
)

MAX_CHARS = 160


def main(argv):
    if len(LINE) > MAX_CHARS:
        raise SystemExit(
            "line is %d characters, over the %d limit"
            % (len(LINE), MAX_CHARS)
        )
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
