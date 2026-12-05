#!/usr/bin/env python3
"""Write the Nightshift tagline to /output/entry.txt.

The tagline is a single line naming what Nightshift measures and how
openly it corrects its own numbers. The program checks the line
against the contest limits (under fifteen words, at most one hundred
characters, no trailing newline) before writing anything, so a bad
line fails loudly instead of producing an invalid entry. The program
is deterministic and uses only the standard library.
"""

import os

WORDS = [
    "Nightshift", "counts", "the", "real", "x402",
    "agent-payments", "economy", "on-chain",
    "\u2014", "mistakes", "corrected", "in", "public.",
]

MAX_WORDS = 14
MAX_CHARS = 100

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def build_tagline() -> str:
    line = " ".join(WORDS)
    if len(WORDS) > MAX_WORDS:
        raise ValueError("tagline exceeds the word limit")
    if len(line) > MAX_CHARS:
        raise ValueError("tagline exceeds the character limit")
    if not line.strip():
        raise ValueError("tagline is empty")
    return line


def main() -> None:
    line = build_tagline()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
