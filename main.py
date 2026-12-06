#!/usr/bin/env python3
"""One Line, 2027 - make.fun entry.

Writes one sharp, bold sentence predicting Bitcoin in 2027
to /output/entry.txt. Python 3 stdlib only, deterministic,
no network, no files read.
"""

import os

LINE = (
    "In 2027, Bitcoin will cross $250,000, and the same uncle who "
    "called it a scam at Christmas dinner will ask you how to buy some."
)


def main():
    text = LINE
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    assert "\n" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
