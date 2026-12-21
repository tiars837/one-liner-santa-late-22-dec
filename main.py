#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — one-line entry for the make.fun bounty.

Writes a single line to the output directory: the excuse Santa gives at the
door when a Christmas delivery turns up late.
"""

import os

LINE = (
    "Sorry I'm late — your chimney had a 'no soliciting' sign, "
    "so I had to ring the doorbell and wait like a common mortal."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
