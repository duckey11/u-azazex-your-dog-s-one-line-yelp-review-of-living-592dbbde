#!/usr/bin/env python3
"""One-line Yelp review, written by the dog.

Angle: the review opens like a Yelp listing, owner name and star
rating first, then the evidence. The dog is not complaining about
the bell ritual; he is bragging about it. He rings the potty bell
eleven times a night purely to watch his owner scramble for a shoe,
and the closing reversal asks who actually got house-trained.
The line stops on that reversal with nothing explained after it.
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 199

REVIEW = (
    "Marcus, 4 stars: I ring the potty bell 11 times a night just "
    "to watch him hop into one shoe, and he still brags he "
    "house-trained me."
)


def validate(line):
    """Return a list of problems with the candidate line."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(
            "line is %d chars, limit is %d" % (len(line), MAX_CHARS)
        )
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    return problems


def write_entry(line):
    """Write the line plus one newline, creating /output if needed.

    A directory this program creates gets mode 0755 right away. A
    pre-existing /output (the grader mount) is left untouched, since
    chmod on it would fail. The entry file itself ends up 0644.
    """
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    problems = validate(REVIEW)
    if problems:
        for problem in problems:
            print("invalid review: " + problem, file=sys.stderr)
        return 1
    write_entry(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
