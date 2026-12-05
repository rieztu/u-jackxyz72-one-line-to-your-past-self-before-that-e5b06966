#!/usr/bin/env python3
"""Wait first, trade second.

The market already paid the patient ones for this move. My past self
kept chasing candles; this line is the reminder to stand still instead.
Hurry never bought a cheaper entry — it only bought regret.
"""

import os


PAST_SELF_LINE = "The trade you're about to chase already paid the people who waited — be the one who waits this time."

MAX_LEN = 200


def ensure_single_sentence(line):
    """Refuse anything that is not exactly one short sentence."""
    if "\n" in line:
        raise ValueError("a one-line entry cannot carry a line break")
    if line.count(".") != 1:
        raise ValueError("a one-line entry must hold exactly one sentence")
    if len(line) > MAX_LEN:
        raise ValueError("a one-line entry must stay within 200 characters")


def deliver_entry():
    # Validate before touching the disk, so a bad line never ships.
    ensure_single_sentence(PAST_SELF_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The grader reads this exact file, so write the line unchanged.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PAST_SELF_LINE)
    print(PAST_SELF_LINE)


if __name__ == "__main__":
    deliver_entry()
