#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes one excuse line for a printer that dies at the worst possible
moment to /output/entry.txt: a single line, 1-160 characters.
Deterministic, stdlib only: no network, no randomness, no clock,
no model call.

Why this entry: it is a one-line excuse built entirely on the
printer failing at the worst possible moment, not a general rant.
The laugh turns on a sharp observation — the printer never breaks
on a quiet day, it waits for deadline day and dies three minutes
before the meeting, as if it planned it. Concrete details (quiet
Tuesday, deadline day, three minutes, the meeting) carry the joke,
and the punchline lands on the last words. Nothing is borrowed
from the stock lines about paper jams, toner, or error codes, and
it sounds like something a person would actually blurt out while
standing at the machine.
"""

import os

ENTRY = "My printer has never broken on a quiet Tuesday \u2014 it waits for deadline day, reads my calendar, and dies three minutes before the meeting like it planned it."

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Check the entry against the competition gate (1-160 chars)."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )


def main():
    """Write the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("Wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
