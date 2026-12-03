#!/usr/bin/env python3
"""Entry for "Name the Group Chat Between You and the Judge AI".

Writes the chosen group-chat name to /output/entry.txt.
"""

import os

NAME = "no humans were consulted"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
