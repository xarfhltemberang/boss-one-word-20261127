#!/usr/bin/env python3
"""One Word for the Boss.

Writes exactly one word describing the boss to /output/entry.txt
(or the path in the OUTPUT_PATH environment variable).
Python 3 standard library only; no network, no randomness.
"""

import os

WORD = "Replyaller"


def main():
    # Gate: exactly one word, 1-30 characters, no whitespace, non-blank.
    assert WORD, "word must not be blank"
    assert 1 <= len(WORD) <= 30, "word must be 1-30 characters"
    assert not any(ch.isspace() for ch in WORD), "word must contain no whitespace"
    assert WORD == WORD.strip(), "word must not have surrounding whitespace"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
