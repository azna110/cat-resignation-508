"""The Cat's One-Line Resignation Letter.

A house cat formally resigns from living with its human over a
half-empty bowl and unanswered dawn memos, claims the warm laundry
as severance, and stays on rent-free, ignoring management.
"""

import os

LINE = (
    "Dear Management, I resign over the half-empty bowl and "
    "unanswered 6 a.m. memos; severance: warm laundry, occupied "
    "rent-free; you will be ignored professionally. —The Cat"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
