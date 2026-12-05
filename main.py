#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes a single-sentence restaurant review of the Moon, as if from a
diner who has just eaten there, to /output/entry.txt.

Deterministic: no network, no clock, no randomness, no input. The
sentence is a literal string in this file.
"""

import os

SENTENCE = (
    "Two stars: the waiter apologised that my soup had floated off to the "
    "next table, then charged me for its flight, but in one-sixth gravity "
    "even the bill feels light, and the Earthrise through the window is "
    "worth the chase."
)


def main() -> None:
    text = SENTENCE
    # Gate self-check: exactly one sentence, 1-240 characters, not blank.
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.endswith(".") and text.count(".") == 1, (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
