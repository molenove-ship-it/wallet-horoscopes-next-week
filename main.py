#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun one-line entry.

Deterministic: no input, no network, no randomness. Writes the fixed
one-line wallet horoscope to /output/entry.txt and self-checks it against
the competition gate (single line, at most 20 words, non-blank, UTF-8).
"""

import os

ENTRY = (
    "Next week you buy the top, sell the bottom, and your dust token "
    "moons the day after you panic-sell it."
)

MAX_WORDS = 20


def check_gate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, over the 20-word gate")
    text.encode("utf-8")


def main() -> None:
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY.split())} words, {len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
