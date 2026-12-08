#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes a single sentence to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

LINE = "Today, do one small kind thing for the person you\u2019re becoming \u2014 then do it again tomorrow."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
