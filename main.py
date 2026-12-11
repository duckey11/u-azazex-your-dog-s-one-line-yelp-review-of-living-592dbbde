import os

LINE = "2 stars: Gary the robot vacuum gets charged every night; my 'in a minute' lasts 47. But when thunder hits, he squeezes under my blanket. Turns out we're both rescues."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
