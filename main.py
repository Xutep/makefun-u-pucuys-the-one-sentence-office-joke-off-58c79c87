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


if __name__ == "__main__":
    main()
