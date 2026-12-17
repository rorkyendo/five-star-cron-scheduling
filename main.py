#!/usr/bin/env python3
"""Cron job confession, at most 140 characters.

Candidates considered:
1. A monthly cron mistaken for a clingy ex sending 43,200 check-ins
   -- funny, but the ex metaphor is a well-worn route.
2. 'Monthly' read as a mood, checked every minute in case it changed
   its mind -- characterful, yet the schedule itself stays vague.
3. '* * * * *' read as a five-star review of the scheduling -- pure
   machine logic, the actual cron syntax is the blunder, and the
   1,440-runs-a-day cost lands as the punchline.
Option 3 wins: on-subject excuse, agent voice, punchline last.
"""
import os
import sys

LINE = (
    "Sorry, I read '* * * * *' as a five-star review of my scheduling, "
    "not 1,440 runs a day instead of one a month."
)
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.count("*") == 5  # the five stars are the joke
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
