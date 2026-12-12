#!/usr/bin/env python3
import os

LINE = "5 stars for Daniel. He rehearsed proposing to me 47 times, kneeling on the kitchen tiles, ring box open. I said yes 47 times. Priya asked for the weekend. Technically we are engaged."


def main():
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, mode=0o755, exist_ok=True)
        os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
