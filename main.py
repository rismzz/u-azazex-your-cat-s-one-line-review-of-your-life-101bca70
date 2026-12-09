#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes a single line, at most 199 characters, of the review a cat
would write about its human's life choices, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Fully deterministic: no network access, no randomness, standard library only.
"""

from pathlib import Path
import os

LINE = (
    "One star: he quit a job with weekends for a 'dream role' that "
    "emails at 2 a.m., lives on instant noodles, and calls the view "
    "from his desk a perk. I sit on his keyboard so someone manages him."
)

OUTPUT_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Where the finished entry file belongs, from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / OUTPUT_FILENAME
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
