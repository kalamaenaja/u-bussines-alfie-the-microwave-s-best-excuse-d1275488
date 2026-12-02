#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one original one-line excuse from the microwave to /output/entry.txt.
"""

import os

LINE = "I'm not broken \u2014 I just decided your leftovers deserved a full scenic tour before I served them cold."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
