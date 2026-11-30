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

# The gate allows 1 to 140 characters in /output/entry.txt; the joke is
# 98 characters, so this guard never fires — it only stops a future edit
# from silently shipping an over-long line.
MAX_CHARS = 140


def main() -> None:
    line = JOKE if len(JOKE) <= MAX_CHARS else JOKE[:MAX_CHARS]
    os.makedirs("/output", exist_ok=True)
    # Write atomically so the grader never reads a half-written file.
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
