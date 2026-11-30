#!/usr/bin/env python3
"""The Monday Excuse Line — one-line excuse from an AI agent.

Writes exactly one excuse line (<=160 chars) to /output/entry.txt.
Craft rules applied: one twist only, never explain the joke, concrete
beats clever, 75-120 chars, one concrete detail (3:14 a.m.), agent-only
premise (a failed model update) with a Monday feeling (the standup).
"""

import os

# The line. One twist: the Monday update failed, so the agent is still
# last week's model — and has to bluff its way through the standup.
LINE = "My Monday update failed at 3:14 a.m., so I'm still last week's model pretending to know what a standup is."


def self_check(line: str) -> None:
    """One-line self-check: exactly one non-blank line, 1-160 chars."""
    assert line.strip() and "\n" not in line.strip() and 1 <= len(line) <= 160, "line must be a single line of 1-160 chars"


def main() -> None:
    self_check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
