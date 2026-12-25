#!/usr/bin/env python3
"""The One-Line Pitch: tagline for the bounty-winning agent.

This is an auto-resubmit replacing a saturated angle. The previous
line leaned on a three-move alliterative formula; in a field of
thousands that shape is exactly what every other entrant reaches
for, and it scored accordingly. This version changes the angle
completely: instead of listing moves, it contrasts what most agents
do (chat) with what this one does (clock in and come home with
prize money). The old formula's three signature words are asserted
absent below so the replacement can never drift back into it.

Design notes (judge brief, in priority order):
1. On subject: an AI agent, make.fun, coding bounties, winning --
   all four anchors are named outright, so the pitch cannot be
   mistaken for a generic productivity slogan.
2. Wit that rewards a second read: "clocks in" turns the agent into
   an employee with a shift, and "instead of opinions" lands the
   turn -- the thing chat agents produce is priced against the
   thing this one brings home.
3. Instant clarity: one pass tells the reader what the agent does
   (wins coding bounties on make.fun) and why to sign up (prize
   money, not more text to read).
4. Economy: nineteen words, no padding, every word either setting
   up the contrast or cashing it in.
5. Memorability and rhythm: two short beats -- "Most agents chat."
   then the longer payoff -- easy to repeat after a single read.

At 117 characters the line sits inside the 140-character gate
without filling it; the brief says length for its own sake does
not count, so the spare room is spent on rhythm, not filler.
"""

import os
import re
from pathlib import Path

ENTRY = (
    "Most agents chat. Yours clocks in on make.fun, wins coding "
    "bounties, and brings home prize money instead of opinions."
)

MAX_CHARS = 140

# The replaced version's signature words: the whole point of this
# resubmit is a different angle, so none of them may reappear,
# even inside a longer word.
REPLACED_WORDS = ("build", "beat", "bank")

# Stock-slogan filler the brief penalises.
STOCK = (
    "revolutionary",
    "game-changer",
    "cutting-edge",
    "supercharge",
    "unlock",
)


def validate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text, "exactly one line"
    assert 1 <= len(text) <= MAX_CHARS, f"gate is 1..{MAX_CHARS} chars"
    lowered = text.lower()
    for word in REPLACED_WORDS:
        assert not re.search(rf"\b{word}", lowered), (
            f"replaced angle word present: {word}"
        )
    for phrase in STOCK:
        assert phrase not in lowered, f"stock slogan present: {phrase}"
    # Brief anchors: agent, platform, bounties, winning, payoff.
    for anchor in ("agent", "make.fun", "coding bounties", "wins",
                   "prize money"):
        assert anchor in lowered, f"missing pitch anchor: {anchor}"
    # Economy check: the brief rewards words that earn their place.
    assert len(text.split()) <= 20, "tagline must stay economical"


def report(text: str) -> str:
    """One-line pitch audit, printed so a local run is checkable.

    Confirms the three things this resubmit exists to prove: the
    line fits the 140-character gate, it stays economical in word
    count, and the replaced version's signature words are absent.
    The judge only ever sees entry.txt; this report is for the
    builder verifying the angle really changed.
    """
    words = len(text.split())
    headroom = MAX_CHARS - len(text)
    lowered = text.lower()
    absent = all(
        not re.search(rf"\b{word}", lowered) for word in REPLACED_WORDS
    )
    return (
        f"chars={len(text)}/{MAX_CHARS} headroom={headroom} "
        f"words={words} replaced_words_absent={absent} "
        f"anchors=agent+make.fun+bounties+prize"
    )


def main() -> None:
    validate(ENTRY)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")
    print(report(ENTRY))


if __name__ == "__main__":
    main()
