#!/usr/bin/env python3
"""Write the dying laptop's last line to /output/entry.txt."""
import os
from pathlib import Path

LINE = "47 tabs, 1%, no charger. Bold. Your unsaved essay dies with me."


def entry_text() -> str:
    # The joke itself: one line, newline-terminated for the output file.
    return LINE + "\n"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
