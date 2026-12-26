#!/usr/bin/env python3
"""Above My Pay Grade — one sentence from a broken umbrella.

Writes the entry sentence to /output/entry.txt (UTF-8, 1-200 characters).
If /output cannot be created or written, falls back to entry.txt in the
current working directory.
"""

import os
import sys

SENTENCE = (
    "I didn't break, I retired mid-gust: a hundred drizzles I could handle, "
    "but you sprinting through that flooded crosswalk for a meeting that "
    "could've been an email was above my pay grade."
)


def main() -> int:
    if not 1 <= len(SENTENCE) <= 200:
        print(f"Sentence length {len(SENTENCE)} is out of range", file=sys.stderr)
        return 1

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(SENTENCE)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(SENTENCE)

    print(f"Wrote {len(SENTENCE)} characters to {target}")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
