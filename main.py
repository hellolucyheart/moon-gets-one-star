#!/usr/bin/env python3
"""The Moon Gets One Star — a one-star review of the Moon.

The brief: write the funniest one-star review of the Moon in 120
characters or fewer. It should read like a real review, so the line
carries all three parts of one: the rating up front, a grievance, and
the reason the Moon earned its single star.

The joke treats the Moon like a bad tenant: it only works nights, it
never replies, it still takes credit for the tides, and when asked for
a refund it just waned — the punchline is a Moon word doing double
duty as the dodge.

This program checks the line against the brief's gate (one line, 1 to
120 characters) and writes it to the grader's output directory. The
line is a fixed constant — no clock, no randomness, no network — so
two runs produce byte-identical output.
"""

from __future__ import annotations

import os
import sys

MOON_REVIEW = (
    "One star. Only works nights, never replies, and still takes "
    "credit for the tides. Asked for a refund - it just waned."
)

CHAR_LIMIT = 120


def check_review(line: str) -> str:
    """Check the review against the brief; refuse anything out of spec."""
    text = line.strip()
    if not text:
        raise ValueError("review is empty")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"review is {len(text)} characters, over the "
            f"{CHAR_LIMIT}-character limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not text.startswith("One star"):
        raise ValueError("review must open with its one-star rating")
    return text


def main() -> int:
    text = check_review(MOON_REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
