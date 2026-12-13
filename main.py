#!/usr/bin/env python3
"""Write one bathroom-mirror note for a kid facing a big test.

The note is built from the three things a parent actually wants to
say before school: a small practical nudge, a breath, and belief —
with the mirror itself delivering the joke, since it has witnessed
every bad-hair morning so far and has not given up yet.
"""

import os

# Opening: name the day, then the two things to do before leaving.
OPENING = "Big test today. Brush, breathe"
# The mirror has seen the worst of the hair and stayed loyal anyway.
PUNCHLINE = "this mirror has seen worse hair and still believes in you"


def build_note() -> str:
    note = f"{OPENING} — {PUNCHLINE}."
    if not 1 <= len(note) <= 140:
        raise ValueError(f"note must be 1-140 characters, got {len(note)}")
    if "\n" in note or note != note.strip():
        raise ValueError("note must be one trimmed line, readable at a glance")
    return note


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(build_note() + "\n")


if __name__ == "__main__":
    main()
