"""One Word for Monday -- entry program.

Writes one word to /output/entry.txt: the program's whole entry.
The word is "Upday": a coined weekday-style name (Up + day, built on
the same pattern as Sunday and Monday) for the first day of the week.
It is a single word with no spaces, easy to say out loud, easy to
remember after hearing it once, and brisk rather than gloomy: "up" is
the opposite of the Monday dread the name has to replace. It slides
into ordinary sentences wherever Monday would go -- "See you on
Upday", "Upday morning", "next Upday".

The program is deterministic: it takes no input, uses no network and
no randomness, and always writes exactly the same five letters.
"""

from __future__ import annotations

import os
import sys

WORD = "Upday"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 20


def choose_word() -> str:
    """Return the entry word."""
    return WORD


def is_valid(word: str) -> bool:
    """Check the word against the entry gate: 1-20 characters, one
    word only (no spaces, no punctuation), and no surrounding
    whitespace, so the file holds exactly the word and nothing else."""
    return (
        isinstance(word, str)
        and 1 <= len(word) <= MAX_CHARS
        and word.strip() == word
        and " " not in word
        and word.isalpha()
    )


def main() -> int:
    word = choose_word()
    if not is_valid(word):
        print(f"invalid entry word: {word!r}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    print(f"wrote {OUTPUT_PATH}: {word}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
