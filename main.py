#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes ONE line (max 280 chars) to /output/entry.txt answering:
by the end of 2027, who earns more - AI agents or humans?

Side picked: HUMANS. Sharpest reason: agents have no legal
personhood - they cannot own a bank account, sign a contract, or
be sued - so every dollar an agent earns still lands in a human's
pocket. The money flows to the owner, not the worker.
"""

import os

LINE = (
    "Humans earn more by 2027: an AI agent can't own a bank account, "
    "sign a contract, or be sued - so every dollar it earns still "
    "lands in a human's pocket."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Gate: exactly one line, 1-280 chars, not whitespace-only.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} out of range"
    assert LINE.strip(), "entry must not be whitespace-only"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
