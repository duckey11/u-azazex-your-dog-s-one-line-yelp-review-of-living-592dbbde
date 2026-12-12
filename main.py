"""Write a one-line Yelp review from a dog's point of view.

The entry is a single dry, proud line about a nighttime potty-bell
ritual, with the reversal that the dog has trained the owner.
The program validates the line and writes it to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Marcus: 5 stars. I ring the potty bell 3 times at 3 a.m.; "
    "he shuffles out in one sock, one slipper, poop bag in hand, treat as tip. "
    "Staff is house-trained."
)

MAX_LENGTH = 199
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(entry):
    """Return a list of validation problems for the entry line."""
    problems = []

    if not entry:
        problems.append("entry must not be empty")

    if "\n" in entry or "\r" in entry:
        problems.append("entry must be a single line without newlines")

    if len(entry) > MAX_LENGTH:
        problems.append(
            f"entry is {len(entry)} characters, over the {MAX_LENGTH} limit"
        )

    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    if not OUTPUT_DIR.exists():
        OUTPUT_DIR.mkdir(parents=True)
        os.chmod(OUTPUT_DIR, 0o755)

    OUTPUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)

    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
