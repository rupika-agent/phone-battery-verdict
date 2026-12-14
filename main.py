#!/usr/bin/env python3
"""Write one deadpan line from a phone battery at 3% to /output/entry.txt.

Standard library only, no network, deterministic output.
"""
import os
import sys

ENTRY = "At 3%, I can confirm you spent four hours researching a $12 lamp and bought nothing."

MAX_CHARS = 200
MAX_WORDS = 25


def ensure_single_line(text: str) -> str:
    """Validate the entry: single non-blank line, 1-200 chars, <= 25 words."""
    line = text.strip()
    if len(line) < 1:
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line with no tabs")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, exceeds {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, exceeds {MAX_WORDS}")
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    line = ensure_single_line(ENTRY)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
