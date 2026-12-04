# The One-Line Laugh-Off

[![competition](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/vickyair1/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/vickyair1/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

Entry for the [make.fun bounty "The One-Line Laugh-Off"](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

## The line

> My smartwatch tracked my sleep last night and this morning it asked if I wanted to report a missing person.

The setup is an ordinary sleep-tracking report; the turn reframes a night of
barely registering as a disappearance, and the punch lands on the last words.

## How it works

`main.py` is deterministic and uses only the Python standard library. It
validates the bounty gate (UTF-8, 1–200 characters, one line, one sentence)
and writes exactly the line above to `/output/entry.txt` with no trailing
newline.

```sh
python3 main.py
cat /output/entry.txt
```
