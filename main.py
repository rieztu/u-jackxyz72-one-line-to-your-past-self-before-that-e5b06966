#!/usr/bin/env python3
"""One line to your past self before that trade: exactly one sentence, under 200 characters.

The trade you're about to chase already paid the people who waited —
be the one who waits this time.
"""

from os import environ
from pathlib import Path

ENTRY = (
    "The trade you're about to chase already paid the people who waited "
    "— be the one who waits this time."
)

LIMIT = 200


def check(entry):
    """Keep the entry to one sentence under the limit, or fail out loud."""
    assert "\n" not in entry, "entry must stay a single line"
    assert entry.count(".") == 1, "entry must be exactly one sentence"
    assert len(entry) <= LIMIT, f"entry runs {len(entry)} chars, over the {LIMIT}-char limit"


def main():
    check(ENTRY)
    target = Path(environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
