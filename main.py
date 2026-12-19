#!/usr/bin/env python3
"""Write the pillow's midnight text to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "12:00 a.m. You flipped me at 11:51 for the cold side. It's warm. "
    "Flipping me back will not unlock a third side."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.endswith(".") and "\n" not in ENTRY
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
