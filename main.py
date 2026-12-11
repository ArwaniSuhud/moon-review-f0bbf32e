#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after four billion years of watching it.
"""
import os

LINE = "Four billion years I pulled your tides and lit your nights, and your species' great reply is staring at glowing rectangles."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
