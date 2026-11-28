#!/usr/bin/env python3
"""One Word for the Boss — write exactly one word to /output/entry.txt.

The word: the boss who praises your plan in January, then quietly moves
the target in March and asks why you missed the original one.
"""
import os

WORD = "goalpost-mover"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
