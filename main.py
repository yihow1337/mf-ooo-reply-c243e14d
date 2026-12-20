#!/usr/bin/env python3
"""Write the out-of-office auto-reply entry to the competition output dir.

The entry line lives in entry.txt, the single source of truth. This program
reads it, normalizes it to one clean line, and writes identical UTF-8 bytes to
<output>/entry.txt on every run (deterministic: no clock, no randomness).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read_entry():
    """Return the entry as exactly one line, with any stray trailing newline
    or carriage returns removed so the written bytes are stable."""
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = read_entry()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
