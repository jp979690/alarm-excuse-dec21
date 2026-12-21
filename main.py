#!/usr/bin/env python3
"""One line: the excuse for sleeping through the alarm, muttered half asleep."""
import os

TEXT = "I heard it. I just assumed it was tomorrow's alarm being early and showing off, so I let it win this round."

assert len(TEXT) + 1 <= 140
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
