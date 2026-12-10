#!/usr/bin/env python3
"""The Robots Moved In — one-line joke entry.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (UTF-8, 1-240 chars, one line).

The joke: a rice cooker — one specific everyday gadget — goes on strike
at a named time, and the household fallout ends with the cooker winning
the divorce. Named person + exact time + social consequence + ending
action, per the winning one-liner formula.
"""

import os

JOKE = (
    "At 6:47 Dimas caught his rice cooker on strike, so his wife "
    "filed for divorce and it kept the house."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
