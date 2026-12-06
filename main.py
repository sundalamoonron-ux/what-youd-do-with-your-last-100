#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry (v1).

Writes one line to /output/entry.txt: exactly what the entrant would
spend their last $100 on, and why. Gate: UTF-8, 1-280 characters.
"""
import os

ENTRY = "I'd spend my last $100 on a train ticket home, because home is the only place where being broke doesn't feel like failing."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    encoded = text.encode("utf-8")
    assert 1 <= len(encoded) <= 280, f"entry must be 1-280 bytes, got {len(encoded)}"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
