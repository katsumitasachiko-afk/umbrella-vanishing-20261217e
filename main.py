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
    """Write the immutable umbrella entry to ``entry.txt``.

    The entry text is copied verbatim.  The length guard keeps an accidental
    edit from changing the submission while retaining the entry text itself.
    """
    assert len(ENTRY) == 131, "umbrella entry must remain exactly 131 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(path)


if __name__ == "__main__":
    main()
