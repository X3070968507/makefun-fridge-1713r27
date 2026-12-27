#!/usr/bin/env python3
"""Write the fridge's funniest one-line complaint to the output file.

Standard library only. The bounty requires exactly one line of
1 to 280 characters in /output/entry.txt; when MAKEFUN_OUTPUT_DIR
is set, the file is written inside that directory instead.
"""

import os
from pathlib import Path

LINE = (
    "You open me at 2 a.m., stare past the leftovers like I'm a TV "
    "with no channels, then order takeout — I'm a fridge, not your "
    "emotional support light bulb."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line if it satisfies the one-line length gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(not ch.isprintable() for ch in line):
        raise ValueError("entry must contain only printable characters")
    return line


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    # Keep the entry world-readable for whatever user grades it.
    path.chmod(0o644)


if __name__ == "__main__":
    main()
