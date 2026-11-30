#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun bounty entry.

Writes one line of terrible advice from a fridge to its owner to
/output/entry.txt (or $OUTPUT_PATH when set, for local testing).

Gate (from competition.yaml): the output must be UTF-8 text of 1 to 280
characters, not only white space, and a single line.
"""

import os
import sys

MAX_CHARS = 280

# The entry: one fresh, original line, invented for this bounty.
# Revised after a first run: put the fridge itself on the line ("Trust me,")
# so the advice sounds like the appliance honestly trying to help, and keep
# the twist lean — one sentence, no explanation of the joke.
ENTRY = (
    "Trust me, if the leftovers smell funny, just call them aged and serve "
    "them to guests \u2014 confidence is the best preservative."
)


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
