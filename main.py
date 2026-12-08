"""Your Houseplant's One-Line Review of You.

A houseplant's one-line performance review of its caretaker, in the
plant's own voice: one star, because the love is drowning it.
"""

import os

LINE = "One star. Your love is drowning me\u2014the most aggressive affection I've received from anything with knees."


def main():
    # Gate: the entry must be exactly one line of 1-199 characters.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
