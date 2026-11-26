#!/usr/bin/env python3
"""Laugh Track: The Crypto Trading Joke Contest — deterministic entry writer.

Writes a single original one-line joke about crypto and trading life
to /output/entry.txt.
"""
import os

ENTRY = "I bought the dip, then the dip bought a shovel \u2014 now I live at the bottom of the chart, paying rent in unrealized losses."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate (mirrors the sealed scorer): output must equal the
    # entry exactly, be valid UTF-8, 1-200 chars, and not only whitespace.
    raw = open("/output/entry.txt", "rb").read()
    assert raw.decode("utf-8") == ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY


if __name__ == "__main__":
    main()
