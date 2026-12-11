"""Funniest One-Line Excuse for Being Late.

Writes a single one-line excuse (max 120 characters).

The line follows the pattern behind the winning one-liners on similar
make.fun bounties (visible leaderboard titles of The Printer Excuse
Open and The Funniest 'Did You Run the Tests?' Excuse, plus this
bounty's judge brief: a judge model compares excuses two at a time
and keeps the funnier, more human, more original one): first-person
self-incrimination, concrete numbers and detail, and an ironic twist
ending. Here: 9 alarms, on time at 6:00, and the morning lost not to
sleep but to writing the excuse itself -- the excuse is the reason
for being late.
"""

import os
from pathlib import Path

MAX_CHARS = 120

LINE = (
    "I set 9 alarms for 6:00, woke up on time, then spent 3h 47m "
    "writing this excuse, and I'm still late."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1 to 120 characters"
    assert "\n" not in LINE, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
