#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — a one-line sales pitch.

The entry is a single line, at most 199 characters, that sells ice to
a penguin. The pitch is real estate, not weather: the iceberg is rented
and melting, the sun is the landlord, and this cube is freehold. Runs
on python3.13 and writes the line to /output/entry.txt.
"""

import os

# The line. Setup: the iceberg is a bad rental. Turn: this cube is
# freehold property, and it is the penguin's — scarcity plus ownership,
# with no snow, cold or fish joke in sight.
LINE = (
    "Forget the iceberg \u2014 it's rented, it's melting, and the sun "
    "is the landlord. This cube is freehold: prime frozen real "
    "estate, and it's yours."
)


def main() -> None:
    # The gate: /output/entry.txt must hold 1 to 199 characters of UTF-8
    # text, not only whitespace. Fail loudly here rather than shipping
    # an entry the sealed scorer would refuse.
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} characters, must be 1-199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
