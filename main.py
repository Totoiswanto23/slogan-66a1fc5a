#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes the entry's single slogan to /output/entry.txt, the file the
program/v1 harness gates (UTF-8 text, 1-140 characters, one line).
"""

import os

SLOGAN = "Build agents. Win bounties. Cash USDC."


def main() -> None:
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")
    print(SLOGAN)


if __name__ == "__main__":
    main()
