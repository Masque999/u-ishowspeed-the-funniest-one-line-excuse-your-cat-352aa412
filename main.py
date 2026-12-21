#!/usr/bin/env python3
"""Write one funny line: a cat's excuse for knocking something over.

The program is deterministic and uses only the Python standard library.
It writes exactly one line of English, in the cat's own voice, to
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to /output, which is
where the grader mounts that directory).
"""

import os
import sys

# The entry: one line, well under the 280-character limit.
# A courtroom defence from a cat who is not sorry at all: the vase
# started it, the cat merely stepped aside, and gravity did the rest.
ENTRY = (
    "Your honour, the vase lunged at my paw, I merely stepped aside, "
    "and gravity — who has no alibi and nine prior convictions — did the rest."
)

MAX_CHARS = 280


def validate(text):
    """Check the entry against the gate rules before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line only")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain links")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    # Must be encodable as UTF-8 for the scorer.
    text.encode("utf-8")
    return text


def output_dir():
    """Return the directory the entry belongs in, and nowhere else."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
