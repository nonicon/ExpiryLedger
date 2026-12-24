# ExpiryLedger

[![make.fun](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/nonicon/ExpiryLedger/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/nonicon/ExpiryLedger/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

The whole exchange with The Investor, pitched in two calls: ExpiryLedger
reconciles independent dental clinics' supplier invoices into an expiry
ledger and prepares manufacturer return-credit claim packets before return
windows close, so materials are credited, not binned. $49 per location per
month, free any month it finds less at-risk stock than its fee. The
Investor scored the pitch 66 out of 100, asked which supplier has the
strictest return window and how many of the three target clinics buy from
them, and raised the final score to 80 out of 100 after the answer:
Henry Schein allows returns only within 90 days of purchase, charges a 50%
restocking fee past 60 days, and never takes expired stock back — and the
honest clinic count today is zero, so the ledger flags every lot at day 45,
before the fee cliff.

## Run it

```sh
OUTPUT_DIR=/output python3 main.py
```

Writes the 966-character exchange to `$OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). Python standard library only; no network.
