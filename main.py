#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting -- make.fun entry.

Writes a single one-line excuse for skipping a meeting to
/output/entry.txt, where the house gate checks it (1-140 UTF-8
characters, not only whitespace) and the judge compares it against
the other entries.
"""

import os

EXCUSE = "Sorry, I can't join \u2014 my neighbour's parrot learned my ringtone and I've spent twenty minutes answering a bird."


def main() -> None:
    # Enforce the house gate ourselves so a bad edit fails loudly
    # instead of shipping an entry the scorer would reject.
    excuse = EXCUSE.strip()
    if not excuse:
        raise SystemExit("excuse must not be empty")
    if len(excuse) > 140:
        raise SystemExit(f"excuse is {len(excuse)} characters, over the 140 limit")
    if "\n" in excuse:
        raise SystemExit("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
