#!/usr/bin/env python3
"""Write the Nightshift tagline to /output/entry.txt.

The tagline is a single line, under fifteen words and under one
hundred characters, naming what Nightshift measures and how openly
it corrects its own numbers. The program is deterministic and uses
only the standard library.
"""

import os
import stat

TAGLINE = (
    "Nightshift counts the real x402 agent-payments economy on-chain "
    "\u2014 mistakes corrected in public."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    payload = TAGLINE.encode("utf-8")
    with open(OUTPUT_FILE, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
