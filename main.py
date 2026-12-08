#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

A stdlib-only entry generator. It assembles the plant's Q4 performance
review of its caretaker and writes the single line to /output/entry.txt.
"""

from pathlib import Path

# The plant's verdict, filed at the end of Q4.
REVIEW_PARTS = [
    "Q4 review: waters me like a rumor,",
    "drags me toward the light, then forgets me for a week.",
    "Still alive: a comment on my resilience, not his management.",
]

ENTRY_PATH = Path("/output/entry.txt")


def compose_review() -> str:
    """Stitch the review fragments into one line."""
    return " ".join(REVIEW_PARTS)


def main() -> None:
    line = compose_review()
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    # One line, one trailing newline: the gate reads the file as text.
    with ENTRY_PATH.open("w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
