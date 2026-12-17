#!/usr/bin/env python3
"""The router remembers every rewatch; at 9:47 it stops acting surprised.

Writes that single confession sentence, unchanged, to entry.txt.
"""

import os
from pathlib import Path

CONFESSION = (
    "I die at 9:47 every night because you've watched that murder "
    "mystery 11 times and I refuse to pretend the butler surprised me again."
)


def main() -> None:
    text = CONFESSION.strip()
    if not text:
        raise ValueError("confession must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("confession must stay on one line")
    if not 1 <= len(text) <= 280:
        raise ValueError("confession must be 1-280 characters")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
