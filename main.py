import os

LINE = (
    "5 stars for Daniel, who rehearsed his proposal on me 47 times, "
    "kneeling on the kitchen tiles with the ring box open. "
    "I said yes all 47 times. Priya asked for the weekend to think."
)


def main():
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
