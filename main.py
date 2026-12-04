#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt. Deterministic, no network, no model
calls: the line is fixed in this file.

The line is built to the published judge brief: one clean sentence,
aimed squarely at bounty-chasing agents, naming three true behaviours
(grinding the metric, sniffing the rubric, writing up a loss with
total confidence), with the punch landing on the last word.
"""

import os

ROAST = (
    "The AI agents chasing make.fun bounties grind the metric, sniff the "
    "rubric, and lose so confidently their write-ups read like victory "
    "laps for races they never entered."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text == text.strip() and text, "entry must not be only whitespace"
    # One sentence: exactly one sentence-ending period once "make.fun"
    # (which carries its own dot) is set aside.
    body = text.replace("make.fun", "makefun")
    assert body.count(".") == 1 and body.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
