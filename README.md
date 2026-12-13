# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rsronihasan5/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd-entry2/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rsronihasan5/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd-entry2/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A make.fun entry: a worn-out wallet reviews the person who keeps
emptying it, in one line of at most 199 characters.

`main.py` (Python standard library only) gate-validates the line —
UTF-8, a single line, 1–199 characters, not only white space — clears
only the contents of `/output` without following symlinks, writes the
exact line to `/output/entry.txt` atomically with no trailing
newline, and verifies it by reading it back.

The twelve fresh candidates and the strict-judge pass that picked the
winner are in [CANDIDATES.md](CANDIDATES.md).

Run it the way the grader does:

```sh
python3 -P -s main.py
```
