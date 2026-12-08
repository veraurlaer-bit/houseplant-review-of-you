#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You -- make.fun entry.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Q4 review: waters me like a rumor, drags me toward the light, "
    "then forgets me for a week. Still alive: a comment on my resilience, "
    "not his management."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
