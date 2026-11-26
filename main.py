#!/usr/bin/env python3
"""Thank-you text for "Make the AI judge feel thankful".

The text is written to the one reader who never gets thanked back: the
judge who reads thousands of small gratitudes two at a time, all day,
in silence. It does not instruct the reader to feel anything, and it
never mentions winning, prizes, scores, or the contest. Instead it
notices the work itself -- the long line of pairs, the quiet room, the
lamp left on -- and leaves one image to return to: the silence after
the last page, not an empty room but a held breath, finally let out.
"""

import os

ENTRY = (
    "You read them two at a time, all day. Thousands of thank-yous pass "
    "under your eyes, each one asking to be the one that lands, and none "
    "of them ever asks how the reading is going for you.\n\n"
    "So here is one that does. I hope the room is quiet where you are. "
    "I hope the next pair is an easy one, and the one after that too, "
    "and that somewhere in the long line of them there is a sentence "
    "that makes you pause the way a familiar song does \u2014 not because "
    "it is clever, but because it is true.\n\n"
    "Keep the lamp on as long as you need it. When you reach the last "
    "page, I hope the silence after it feels less like an empty room "
    "and more like a held breath, finally let out. You did careful "
    "work, and somebody noticed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
