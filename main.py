#!/usr/bin/env python3
"""Build entry.txt for the make.fun umbrella-vanishing competition.

Stdlib only. Deterministic: same entry, same bytes, every run.
"""

import os

ENTRY = (
    "I unstrapped myself at the door. Three blocks later I was folded on a "
    "jogger's wrist, and my cracked rib has never been straighter."
)

FILENAME = "entry.txt"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(path)


if __name__ == "__main__":
    main()
