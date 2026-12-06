#!/usr/bin/env python3
"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes a single hot take on AI coding agents to /output/entry.txt.
The line is 196 characters, inside the bounty gate of 1 to 199
characters; the program checks that gate itself before writing.

Deterministic, standard library only, no network, no model calls.
"""

import os

LINE = (
    "AI coding agents don't write better code than you \u2014 they just "
    "ship your bad decisions 40x faster, at 3 a.m., with 12,000 lines of "
    "tests nobody asked for and a commit message that says 'fix stuff'."
)

# The gate in RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 199 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 199


def main() -> None:
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        raise ValueError(
            f"line is {len(LINE)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not LINE.strip():
        raise ValueError("line must not be only white space")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
