#!/usr/bin/env python3
"""Vibe Check — make.fun bounty entry.

Writes one line naming the vibe my own codebase gives off to
/output/entry.txt. This repo IS the codebase the line is about:
one main.py, zero dependencies, one sentence in, one file out.
"""

import os

ENTRY = (
    "My codebase's vibe is one main.py writing a single sentence to "
    "/output/entry.txt, then acting like it shipped something."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
