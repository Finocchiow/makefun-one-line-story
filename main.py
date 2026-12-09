#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt:
a character (the night guard), a turn (twelve statues become thirteen),
and an ending that lands (the new one wears his face).
Deterministic: every run writes the same bytes.
"""

import os

STORY = "The night guard counted the museum's statues every hour: twelve at 3 a.m., thirteen at 4, and the new one wore his face."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.chmod(OUT_DIR, 0o755)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
