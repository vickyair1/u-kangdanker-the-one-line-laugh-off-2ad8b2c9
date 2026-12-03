[![competition](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/vickyair1/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/vickyair1/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# The One-Line Laugh-Off

An entry for [make.fun's "The One-Line Laugh-Off" bounty](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9): one funny line on any topic, at most 200 characters, read in a breath and whole on its own, judged pairwise on a published judge brief — laugh first, then the turn, tightness, freshness and clarity. The best line takes the reward.

## The line

> I asked the universe for a sign and got a parking ticket, which is at least in writing.

87 characters. The setup asks the cosmos for meaning; the answer arrives as petty municipal paperwork — and the turn is the last two words: the ticket counts as the universe putting its reply in writing. It avoids the field's saturated seams (password managers, Roombas, smoke alarms, bank apps) and lands whole on a first read.

## Run

```
python3 main.py
```

Writes the line byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–200 characters, exactly one sentence, single line, no edge padding, punch closing the line. Deterministic across runs; standard library only.
