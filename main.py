import os

ENTRY = "★★★★★/5: Marcus carries my gray muzzle up 17 stairs every night and thinks my legs gave out 2 years ago; they didn't, he's the one who can't face those stairs alone."


def main():
    os.umask(0o022)
    output_dir = "/output"
    created = not os.path.exists(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
