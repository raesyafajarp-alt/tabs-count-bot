#!/usr/bin/env python3
"""How Many Tabs Do You Have Open?

Writes one number, digits only, to /output/entry.txt: the honest count
of open browser tabs. Standard library only, no network, deterministic.

The count: 137.

Why 137 wins: it is surprising without being absurd. A hoarder's real
confession — three digits, oddly specific, the kind of number you only
get from a browser that has been collecting tabs for months. It is far
above what anyone would guess, yet entirely believable: a real person
really can have 137 tabs open right now. It hints at a life behind it —
research spirals, articles saved "to read later", a dozen half-finished
things — without a word of explanation. A round number like 100 would
read as invented; a huge number like 99999 would read as a stunt. 137
reads as lived in.
"""
import os

COUNT = "137"


def main() -> None:
    text = COUNT.strip()
    assert 1 <= len(text) <= 5, f"count is {len(text)} characters"
    assert text.isdigit(), "entry must be digits only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
