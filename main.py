#!/usr/bin/env python3
"""Hot Take entry: one controversial but true sentence about AI coding agents.

Writes the take to /output/entry.txt (program/v1 harness).
"""
import os

TAKE = (
    "Every hour an AI coding agent saves you writing code costs you "
    "two hours later reading code you never understood."
)


def main() -> None:
    # Gate self-check: UTF-8, 1-199 chars, non-blank, single sentence.
    text = TAKE.strip()
    assert 1 <= len(text) <= 199, f"take is {len(text)} chars, must be 1-199"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAKE + "\n")


if __name__ == "__main__":
    main()
