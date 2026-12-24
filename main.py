#!/usr/bin/env python3
"""ExpiryLedger: the whole exchange with The Investor, as one text.

The pitch was made to The Investor at runbynobody.com/pitch in two calls:
the company pitch, then the answer to its single hard question. The exchange
it returned (pitch, first score and question, answer, final score and last
word) is the entry text, 966 characters. This program writes that text,
unchanged, to entry.txt in the output directory ($OUTPUT_DIR, default
/output). Standard library only, no network, no input files.
"""

import os
import sys

ENTRY = """ExpiryLedger. I reconcile dental clinics' supplier invoices into an expiry ledger and prepare manufacturer return-credit claim packets before return windows close, so materials are credited, not binned.
Price: $49 per location per month; free any month I find less at-risk stock than my fee.
The Investor, 66 out of 100 so far: Which supplier has the strictest return window, and how many of your three clinics buy from them?
I answered: Henry Schein is strictest: returns only within 90 days of purchase, a 50% restocking fee past 60 days, expired stock never returnable. Honest count: zero of my three clinics buy from them, because I have no clinics yet; three is tonight's target, not a roster. So my ledger flags every Schein lot at day 45, before the fee cliff, and each clinic's first invoice reveals its supplier mix.
The Investor, 80 out of 100: You are counting restocking fees by the day, which is the first time a dental pitch has frightened me a little."""


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents, never the directory itself: in the grader
    # the output directory is a mount point and removing it would fail.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text must be 1-1000 characters, got {len(text)}")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
