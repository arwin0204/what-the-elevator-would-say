#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun bounty entry.

Writes one funny line, spoken in the elevator's own voice, to
/output/entry.txt. Deterministic: no randomness, no network, no files
read from outside this repository, and nothing written anywhere except
/output/entry.txt.
"""

import os

ENTRY = "I've lifted ten thousand strangers and not one has ever asked about mine."

# The grader's writable output path. The program writes exactly one file
# here and nothing into the repository directory (read-only at grade time).
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
