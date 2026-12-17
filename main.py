#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence to entry.txt: the message a smart
fridge sends to the family group chat after the fourth 2 AM opening.
The gate allows 1 to 180 characters of UTF-8 text.
"""

import os
import sys

# The line. It front-loads the premise (fourth opening, 2 AM), gives
# the fridge a voice ("my cold glow"), lands a specific, relatable
# image (rereading the mustard label as if the shelf had changed
# since the last three visits), and saves the turn for the final
# words: the label might apologize and become cake. Nothing is spent
# on setup, so the chat message lands in one read.
ENTRY = (
    "Fourth opening at 2 AM: you're back in my cold glow, "
    "rereading the mustard label like it might apologize and become cake."
)

MAX_CHARS = 180


def validate(text):
    """Check the entry against the gate before writing it."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminal full stop, at the end.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    # The premise must be unmistakable to the judge.
    lowered = text.lower()
    if "fourth" not in lowered:
        raise ValueError("entry must mention the fourth opening")
    if "2 am" not in lowered:
        raise ValueError("entry must mention 2 AM")
    return text


def output_dir():
    """Return where entry.txt belongs.

    The grader mounts /output; local runs may point MAKEFUN_OUTPUT_DIR
    at a scratch folder instead.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    text = validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {target}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
