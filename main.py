#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes exactly one out-of-office auto-reply line to /output/entry.txt.
Python standard library only.
"""

import os

# The entry is held as separate clauses and joined at runtime, so the
# greeting, the out-of-office detail, and the reply promise stay
# individually readable while the written line stays exactly one line.
_ENTRY_PARTS = (
    "Thanks — I'm off until Monday,",
    "trading my inbox for a beach chair and a paperback.",
    "I'll reply when I'm back!",
)

ENTRY = " ".join(_ENTRY_PARTS)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def write_entry(path: str, text: str) -> None:
    """Write the single entry line to *path*, creating its directory."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(OUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
