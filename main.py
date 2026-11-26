#!/usr/bin/env python3
"""Texts From Your Future Self — make.fun entry.

Writes one text message from the writer's future self to
/output/entry.txt. The line is under 200 characters, names a
concrete future detail (a year, a named object, a habit that
finally backfired), and ends on the image, not on a moral.
"""

import os

MAX_CHARS = 200  # competition cap: entry must be 1-200 characters

LINE = (
    "It's 2031. The sourdough starter you named Gerald just "
    "outlived your third houseplant. Feed him. He's the only "
    "one who stayed."
)


def main() -> None:
    # Gate: the scorer only accepts 1-200 characters of UTF-8 text,
    # not only white space. Fail loudly here instead of shipping
    # an invalid entry.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
