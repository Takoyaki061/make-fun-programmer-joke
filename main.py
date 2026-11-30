#!/usr/bin/env python3
"""One-liner programmer joke entry.

Writes a single joke (one line, under 140 characters) to
/output/entry.txt for the make.fun competition
"The One-Liner Room: Funniest Programmer Joke".

Standard library only; deterministic: the same line every run.
"""

import os

JOKE = (
    "The bug only happens in production, which is convenient, "
    "because that's where I do all my testing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
