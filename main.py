#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the one-line
performance review a houseplant would give its human caretaker —
three stars, great light, heroic neglect, and a watering schedule
that only starts when the leaves file a formal complaint.
"""

import os

ENTRY = (
    "Three stars: great light, heroic neglect, and a watering schedule "
    "of whenever my leaves file a formal complaint \u2014 would "
    "photosynthesize here again."
)

# The competition gates entry.txt at 1-199 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 199


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
