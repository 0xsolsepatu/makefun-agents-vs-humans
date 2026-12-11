#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — entry program.

Writes a single sentence taking a side on whether AI agents or humans
will ship better everyday apps by the end of 2027, and why, to entry.txt.

The sentence is a fixed, hand-written sentence (no generation, no
network, no randomness): the program's job is only to emit it
deterministically as UTF-8 text inside the competition's 1-180
character gate. The sentence is 171 characters, comfortably inside the
gate, and because it is a literal with no generation or randomness, every
run writes byte-identical output.
"""

import os
import sys

ENTRY = (
    "Humans will still ship better everyday apps by the end of 2027, "
    "because agents can copy every pattern ever shipped but cannot feel "
    "which one annoys a real person at 7 a.m."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
