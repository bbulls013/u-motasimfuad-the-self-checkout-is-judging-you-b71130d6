#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — one smug line from the till."""

import os

LINE = (
    "One banana, a family-size lasagne, and a birthday card to yourself — "
    "I'm not judging, I'm just printing the evidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
