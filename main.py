#!/usr/bin/env python3
"""The Strangest Gift Tag Under the Christmas Tree.

Writes one hand-written fictional Christmas gift tag to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``). The text is
checked against the competition gate before anything is written:
1-120 UTF-8 characters, a single line, not blank. Fixed text,
identical on every run.

Draft candidates considered (all read as a To/From gift tag first):
  - "To: Sis. From: The gift receipt. Hide me-Mum chose this
    Christmas jumper's size. I'm your only way out." (103 chars)
    Meta and gift-specific, but the laugh is a knowing smile.
  - "To: The snowman. From: The carrot. I never volunteered to be
    your nose. This is my resignation." (95 chars)
    Original visual, but Christmas is only implied by the snowman.
  - "To: Dad. From: The Christmas lights. One bulb is out. We know
    which. We're not telling." (87 chars)
    Tight mystery, yet the dead-bulb hunt is a familiar frustration.
  - "To: The Elf on the Shelf. From: The kids. We moved you last
    night. Now you know how it feels." (93 chars)
    Topical revenge, but it leans on one branded tradition.
  - "To: Mum. From: Last year's wrapping paper. You've saved me
    since 2016. Please let me wrap something." (100 chars)
    Relatable hoarding joke; the twist is gentle rather than sharp.
The line below won: it is unmistakably a Christmas gift tag, and in
four short beats it tells a whole story -- the calendar reports a
crime (Dad ate days 12-24), a false accusation (he blamed the dog),
its own failed intervention, and the deadpan reason it failed.
Every character earns its place; nothing explains the joke.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# Revision: tightened for brevity -- "12 to 24" became "12-24" and
# "I tried to stop him, but I am only cardboard" became the two
# deadpan beats "I tried. I'm cardboard." Same story, 98 characters,
# and the calendar's helpless voice lands harder without the
# explanation. Nothing else in the line needed the extra words.
ENTRY = (
    "To: Mum. From: The Advent calendar. Dad ate days 12-24 and "
    "blamed the dog. I tried. I'm cardboard."
)

MIN_CHARS = 1
MAX_CHARS = 120


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(ENTRY)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
