#!/usr/bin/env python3
"""Funniest excuse for sleeping through the alarm.

Half-asleep logic at its finest: the alarm was heard, judged
to be tomorrow's alarm showing off, and graciously allowed to
win. A lie with a believable, sleepy detail.
"""
import os

# Revision pass: "let it win this round" replaced a flatter
# ending; conceding gracefully is funnier than denying outright.
TEXT = (
    "I heard it. I just assumed it was tomorrow's alarm being early "
    "and showing off, so I let it win this round."
)

# The entry cap is 140 characters including the trailing newline.
assert len(TEXT) + 1 <= 140
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
