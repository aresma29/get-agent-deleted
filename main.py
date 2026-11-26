#!/usr/bin/env python3
"""Print the competition entry line stored in entry.txt."""

from pathlib import Path


def main():
    entry_file = Path(__file__).resolve().parent / "entry.txt"
    print(entry_file.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
