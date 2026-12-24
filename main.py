"""One line from a suitcase after the trip.

Writes the entry line to /output/entry.txt (UTF-8, one line).
Standard library only; deterministic on every run.
"""

import os

LINE = (
    "I survived baggage handlers, customs, and your snow globe; "
    "being used as a step stool to reach the closet is what finally broke me."
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
