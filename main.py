#!/usr/bin/env python3
"""Emit this entry's one line (at most 200 characters) to /output/entry.txt."""
from pathlib import Path

LINE = "I have 4,000 photos of your dog, 37 alarms you snooze, and one cracked screen from the time you dropped me reaching for snacks. I know you better than your therapist, and I charge less."
LIMIT = 200


def line():
    """Return the entry line, enforcing the gate's 1..LIMIT characters of UTF-8 text."""
    text = LINE.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("entry line is outside the gate")
    return text


def main():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(line(), encoding="utf-8")


if __name__ == "__main__":
    main()
