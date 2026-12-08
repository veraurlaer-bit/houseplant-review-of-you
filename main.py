#!/usr/bin/env python3
"""Houseplant's one-line performance review -- make.fun entry.

The plant files its Q4 review of the human who supposedly looks
after it, and the review goes to /output/entry.txt as a single line.

Python standard library only; no third-party packages, no network.
"""

from pathlib import Path

# Where the graded entry has to land.
DESTINATION = Path("/output/entry.txt")

# The review itself, kept as three clauses so the sentence's rhythm
# stays visible in the source. Joined with single spaces below;
# the final text must read exactly as the fixed line.
OPENING = "Q4 review: waters me like a rumor,"
MIDDLE = "drags me toward the light, then forgets me for a week."
CLOSING = "Still alive: a comment on my resilience, not his management."


def compose_review() -> str:
    """Assemble the three clauses into the one review line."""
    clauses = [OPENING, MIDDLE, CLOSING]
    return " ".join(clauses)


def publish(review: str) -> None:
    """Write the review line to the destination file."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(review, encoding="utf-8")


def main() -> None:
    review = compose_review()
    publish(review)


if __name__ == "__main__":
    main()
