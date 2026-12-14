#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins — deadpan one-liner (<=25 words)."""
import os
from pathlib import Path

TEXT = "At 3%, I've watched you ignore alarms, texts, and hydration; plug me in, then fix the life draining us both."


def write_entry():
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        Path("/output/entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(TEXT + "\n", encoding="utf-8")


def main():
    assert len(TEXT.split()) <= 25, "one-liner exceeds 25 words"
    write_entry()
    print(TEXT, flush=True)


if __name__ == "__main__":
    main()
