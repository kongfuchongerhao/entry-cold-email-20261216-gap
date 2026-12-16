#!/usr/bin/env python3
"""Cold email formula any sales team can send.

The approved entry is a fill-in-the-brackets template: four subject
lines to choose from, an opener anchored on a real trigger at the
prospect's company, a single proof line carrying one number, a
twelve-minute ask with an easy "later" exit, and a day-3 follow-up
that offers a binary reply so either answer moves things forward.

The discipline is in the closing rules line: one trigger, one pain,
one number, one ask -- and any line that would fit every company
gets rewritten until it only fits theirs.
"""

import os

# The formula itself, kept as a list of blocks so each section can be
# proofread on its own: subjects, the email, the follow-up, the rules.
SUBJECTS = """SUBJECTS \u2014 pick one:
1. [FirstName], quick idea for [Company]
2. Saw [trigger] \u2014 one fix for [pain]
3. How [peer] got [result] in [timeframe]
4. Worth 12 minutes, [FirstName]?"""

EMAIL = """EMAIL:
Hi [FirstName] \u2014 saw [specific trigger: launch / hire / post / expansion] at [Company]. Teams at that stage usually lose [hours or $] to [pain], so [Product] helps [role] [outcome] without [usual cost or hassle]. Proof: [similar customer] [result + number] in [timeframe].

Open to a 12-minute look [Tue or Wed] morning? I'll bring one idea for [Company], not a deck. Wrong person or bad timing? Reply "later" and I'll close the loop.
\u2014 [Your name], [Title]"""

FOLLOW_UP = """FOLLOW-UP \u2014 day 3, same thread:
[FirstName], floating this up. Want the 3-line version of how [peer] got [result]? Reply 1 and I'll send it, 2 and I'll park it \u2014 either answer helps."""

RULES = """RULES: one trigger, one pain, one number, one ask. Fill every bracket with something only true of them; if a line fits any company, rewrite it."""


def build_entry():
    """Join the blocks with blank lines and check the budget.

    The bounty caps the formula at 1000 characters; the approved
    text lands at 971 including the final newline, so assert both
    the exact length and the cap before anything is written.
    """
    # Blank lines separate the blocks so a sender can copy one
    # section at a time without dragging the rest along.
    entry = "\n\n".join([SUBJECTS, EMAIL, FOLLOW_UP, RULES]) + "\n"
    assert len(entry) == 971, f"expected 971 characters, got {len(entry)}"
    assert len(entry) <= 1000, "over the 1000-character cap"
    return entry


def emit(entry):
    """Write entry.txt into the output directory.

    The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR redirects
    that folder for a local check. UTF-8 with plain newlines keeps
    the em dashes intact wherever the file is opened.
    """
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    return path


if __name__ == "__main__":
    emit(build_entry())
