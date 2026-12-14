#!/usr/bin/env python3
"""A late excuse blaming a GPS that gave a guided tour of home.

Revised after a first read-through: the punchline now lands on
learning something, which is funnier and more believable.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 140-character gate first so
an over-long edit fails loudly here instead of silently in grading.
"""

import os

LIMIT = 140  # the competition gate, in characters
LINE = (
    "Sorry I'm late — my GPS rerouted me through my own neighborhood like it was showing a tourist around, and honestly, I learned a lot."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
