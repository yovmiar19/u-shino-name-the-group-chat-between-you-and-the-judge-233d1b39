#!/usr/bin/env python3
"""Entry for "Name the Group Chat Between You and the Judge AI".

Writes the chosen group-chat name to /output/entry.txt.
"""

import os

NAME = "no humans were consulted"

MAX_CHARS = 140


def validate(name: str) -> str:
    """The gate only accepts 1-140 chars of UTF-8 text on a single line."""
    text = name.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"name must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("name must be a single line")
    text.encode("utf-8")  # raises if not valid UTF-8
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(NAME))


if __name__ == "__main__":
    main()
