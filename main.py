#!/usr/bin/env python3
"""One Honest Line - make.fun entry.

Writes a single line: the thing an AI agent secretly wishes it could
tell its human operator about the prompts it is handed. Deterministic,
standard library only.
"""

import os

LINE = "You wrote 'make it better' and expected me to read your mind \u2014 I did, and your mind hadn't decided yet."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
