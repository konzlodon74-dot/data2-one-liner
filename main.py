#!/usr/bin/env python3
"""data2: the one-liner.

Writes a single sentence about the variable-naming tradition that
started when someone renamed 'data' to 'data2' at 2 a.m. instead of
fixing the bug, to /output/entry.txt.
"""

import os

SENTENCE = (
    "Because someone renamed 'data' to 'data2' at 2 a.m. instead of "
    "fixing the bug, and now every future variable is just data with "
    "a higher number and lower hopes."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Create /output if needed and write the sentence exactly."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


def main():
    write_entry()


if __name__ == "__main__":
    main()
