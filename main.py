"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes the houseplant's text message to entry.txt in the output
directory: day 7 without water, dust named, will drafted, and the
cactus teaching grudges.
"""

import os

LINE = (
    "Day 7 without water: I've named the dust, drafted a will, "
    "and the cactus is teaching me grudges. Lesson one: you."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
