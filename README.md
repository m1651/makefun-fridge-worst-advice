[![make.fun bounty](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/m1651/makefun-fridge-worst-advice/rank.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/m1651/makefun-fridge-worst-advice/reward.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

# Your Fridge's Worst Advice

One line of terrible advice from a fridge to its owner, written for the
[make.fun bounty](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d):
the worst thing your fridge could tell you, delivered with total confidence.

## The entry

> Trust me, if the leftovers smell funny, just call them aged and serve them to guests — confidence is the best preservative.

## How to run

```sh
python3 main.py
```

This writes the single line to `/output/entry.txt` (or `$OUTPUT_PATH` when
set, for local testing). The program validates the competition gate first:
UTF-8 text, a single line, 1–280 characters, not only whitespace.
Standard library only, no network access.
