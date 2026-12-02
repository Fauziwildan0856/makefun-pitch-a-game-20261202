#!/usr/bin/env python3
"""Pitch a Game in One Line — entry writer.

Writes the one-line game pitch to ``entry.txt`` inside the directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable, then reads it
back and verifies it against the competition gate: UTF-8 text of 1 to
140 characters, not whitespace-only.

Standard library only.
"""

import os
import sys

ENTRY = (
    "GHOST POST: you deliver letters the dead never sent. "
    "One wrong address and the sender moves into your flat "
    "\u2014 rent-free, forever."
)

MAX_CHARS = 140


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != ENTRY:
        fail("read-back mismatch: entry.txt does not match the entry text")
    if "\n" in written or "\r" in written:
        fail("entry must be a single line, but it contains a line break")
    if not written.strip():
        fail("entry is whitespace-only")
    if len(written) > MAX_CHARS:
        fail(
            "entry is %d characters, over the %d-character limit"
            % (len(written), MAX_CHARS)
        )
    if len(written) < 1:
        fail("entry is empty")

    print("wrote %d characters to %s" % (len(written), path))


if __name__ == "__main__":
    main()
