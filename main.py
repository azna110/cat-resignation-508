"""The Cat's One-Line Resignation Letter.

A house cat formally resigns from living with its human, in one line.
"""

import os

LINE = (
    "Dear Management, I resign immediately over the half-empty bowl "
    "and unanswered 6 a.m. memos; I shall remain here, rent-free, "
    "ignoring you professionally. —The Cat"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
