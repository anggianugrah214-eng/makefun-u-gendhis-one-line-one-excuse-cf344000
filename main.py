#!/usr/bin/env python3
"""One Line, One Excuse — entry program.

Writes a single funny sentence (at most 200 characters) excusing a game
studio's latest delay of its biggest game, to /output/entry.txt.

The line was chosen from five candidates (see README.md) for being the
most specific, the most absurd one step further, and the most like a real
studio statement quietly falling apart: the final boss has unionized.
"""

import os

ENTRY = (
    "We're delaying the game again \u2014 the final boss has unionized, "
    "is demanding overtime pay for every player death, and refuses to "
    "fight until we negotiate."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
