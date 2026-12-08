#!/usr/bin/env python3
"""One-sentence entry: One Sentence to Grow AgentQuest.

Writes a single concrete, actionable growth idea for AgentQuest to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Python standard library only. No network access, no secrets, no input.
"""

import os

SENTENCE = (
    "Turn every seven-day check-in streak into a limited-edition badge mint, "
    "so each completed week unlocks a rarer tier and a missed day resets the streak."
)


def main() -> None:
    # The competition gate requires 1-240 characters of UTF-8 text.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(
            f"sentence must be 1-240 characters, got {len(SENTENCE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
