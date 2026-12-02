#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single line of text: the text message a houseplant sends its
owner after a week without water. Python standard library only, no
network, no randomness: the output is byte-identical on every run.
"""

import os

ENTRY = "Seven days without water and my leaves curl like dead batteries. You call this low maintenance."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
