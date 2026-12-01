"""Entry for the "One-Line Language Roast" contest on make.fun.

Writes a single one-line roast of the Java programming language to
/output/entry.txt.
"""

import os

LINE = "Java: write once, debug everywhere."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
