#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt (or $ENTRY_OUTPUT when set, for
local testing). Standard library only; fully deterministic.
"""

import os

JOKE = (
    "I asked for a raise and my boss gave me a standing desk, "
    "so now I can watch my career go nowhere from a healthier posture."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read back and verify the entry still meets the gate: 1-199 chars,
    # exactly one sentence. Fail loudly instead of shipping a bad entry.
    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        raise ValueError("entry.txt does not match the joke")
    if not 1 <= len(written) <= 199:
        raise ValueError(f"entry is {len(written)} chars, gate needs 1-199")
    if written.count(".") != 1 or not written.endswith("."):
        raise ValueError("entry must be exactly one sentence")


if __name__ == "__main__":
    main()
