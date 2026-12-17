"""Generate this Make Fun entry as deterministic, single-line UTF-8 output."""

import os
from pathlib import Path


ENTRY = (
    "After surviving 37 storms, I filed a grievance for years of being opened "
    "indoors for luck while my coworkers stayed dry; HR transferred me to the "
    "rain, so I left dripping in the hallway and confessed I was the office leak."
)


def output_directory() -> Path:
    """Return the requested output directory, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Validate and write the submission as one line."""
    if not 215 <= len(ENTRY) <= 260:
        raise ValueError(f"entry must be 215-260 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")

    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {directory / 'entry.txt'} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
