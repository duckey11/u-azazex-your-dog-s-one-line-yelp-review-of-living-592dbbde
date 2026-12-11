#!/usr/bin/env python3
"""Write one dog-authored Yelp review to entry.txt.

Staged like a real listing: Mike's bed is named and rated first,
the score flips from one star to five, and the dog proudly claims
most of the mattress, demoting Mike to guest in his own bed.
"""

import os
from pathlib import Path

REVIEW = "Mike's Bed: 1 star for space, 5 stars since I claimed 87% of the warm side and Mike now sleeps diagonally like my paying guest."
MAX_CHARACTERS = 199


def validate_review(text):
    """Reject anything that would break the one-line review format."""
    if not text.strip():
        raise ValueError("review must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("review must fit on a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"review is {len(text)} characters, over {MAX_CHARACTERS}")
    return text


def prepare_output_dir():
    """Return the output folder, creating it when it does not exist."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if not folder.exists():
        folder.mkdir(parents=True)
        os.chmod(folder, 0o755)
    return folder


def main():
    """Validate the review, write it with a newline, and set its mode."""
    entry_path = prepare_output_dir() / "entry.txt"
    entry_path.write_text(validate_review(REVIEW) + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
