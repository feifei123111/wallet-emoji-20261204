#!/usr/bin/env python3
"""Wallet Emoji - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1) — exactly one emoji, judged on
funniest / most painfully accurate / instantly understood by traders:
  - U+1F4B8 MONEY WITH WINGS — the obvious pick; every second entry
    will be this, so it cannot win a pairwise on freshness.
  - U+1F4C9 CHART DECREASING — accurate, but a chart, not a feeling.
  - U+1FAA6 COFFIN — dramatic, but reads as "dead" not "broke".
  - U+1F573 U+FE0F HOLE — clever ("my wallet is a void"), but needs a
    second of thought; the brief wants the hit to land instantly.
  - U+1FAE0 MELTING FACE — picked: the wallet is dissolving in front
    of you. Meme-current, instantly read as broke-and-defeated, and
    far fresher in a 2,000-entry field than the money-wings default.
"""

import os

ENTRY = "\U0001fae0"


def main():
    # The gate accepts 1 to 280 characters, and the task demands
    # exactly one emoji: no words, no letters, no numbers.
    if len(ENTRY) != 1:
        raise SystemExit(f"entry must be exactly one emoji, got {len(ENTRY)} characters")
    if ENTRY.strip() == "":
        raise SystemExit("entry must not be whitespace")
    if ENTRY.isalnum():
        raise SystemExit("entry must be a symbol, not a letter or number")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
