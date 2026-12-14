#!/usr/bin/env python3
"""Write one deadpan line from a phone battery at 3% to /output/entry.txt.

Standard library only, no network, deterministic output.
"""
import os

ENTRY = "At 3%, I can confirm you spent four hours researching a $12 lamp and bought nothing."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
