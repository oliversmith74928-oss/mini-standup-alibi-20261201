#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os

ENTRY = (
    "My smart speaker heard me say 'standup' and booked a plumber instead, "
    "so I've spent the morning explaining to a man with a wrench why the "
    "meeting is about sprints, not pipes."
)

# The entry is one sentence, 174 characters, no trailing newline:
# the gate counts characters, and a newline would add one more.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
