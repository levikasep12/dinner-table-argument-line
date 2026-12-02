#!/usr/bin/env python3
"""The Dinner Table Argument Line -- make.fun entry.

Writes one plain-text sentence, an unpopular food opinion meant to start
an argument at the dinner table, to /output/entry.txt (the path the
program/v1 harness gates on: UTF-8 text of 1 to 180 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library only,
no network, no environment reads, and no dependence on the working
directory -- every path is resolved from this file's own directory,
except /output, which is the harness-provided output mount.
"""

import os
from pathlib import Path

# The entry: one sentence, an unpopular food opinion.
# Angle: every table knows a host whose "secret ingredient" is just
# more butter, and every guest politely pretends otherwise. Revised
# after a first draft ("Your secret ingredient is just more butter,
# and everyone at this table has known for years"): leading with
# "Nobody at this table believes" accuses the host and the guests at
# once, and cutting to 18 words lets the turn -- we stay quiet to
# keep the invitations coming -- land harder.
LINE = (
    "Nobody at this table believes your secret ingredient isn't just "
    "more butter \u2014 we just like being invited back."
)

MAX_CHARS = 180


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally, where
    that mount does not exist, write beside this script instead so the
    program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
