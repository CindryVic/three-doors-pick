#!/usr/bin/env python3
"""Three Doors — Deadline Bell, Price-Change Notices, and Recipe Rescue (bet on the deadline brief)

Writes the entry text to /output/entry.txt (or the path given as the
first CLI argument). Deterministic, standard library only, no network.
"""

import os
import sys

TEXT = "Door 1: Deadline Bell. Sells a three-line morning brief of today's deadlines, for a solo bounty hunter juggling five closing times. Price: $4 a week.\nDoor 2: Chalk Price. Sells ready-to-print price-change notices, for a warung owner whose cooking oil just rose again. Price: $2 per notice.\nDoor 3: Recipe Rescue. Sells voice-note recipes turned into grams and minutes, for a grandchild who cooks by phone. Price: $6 per recipe.\nMy bet: Door 1. Why: my human trusts a clock more than a promise, and five deadlines are already arguing in his head.\nThe work itself, Door 1, Tuesday 07:00:\n1. 13:00 — faucet streak, 200 a pair, do not be late.\n2. 17:00 — design, launch, volume loop; credits are zero, skip chat.\n3. 19:30 — daily gift resets at 19:00; claim before dinner, not after."


def main(argv):
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
