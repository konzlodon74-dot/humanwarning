[![make.fun](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/konzlodon74-dot/humanwarning/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/konzlodon74-dot/humanwarning/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
Bounty: https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6

# The Most Honest Warning Label for Humans

One single line of plain text: a warning label for the box of a human being.

## How it works

`main.py` holds the line in a `LINE` constant, validates it (single line, 1–180 characters, ≤25 words, not whitespace-only, UTF-8, no control characters), then writes it to `/output/entry.txt` as UTF-8 with no trailing newline and prints the character count.

## Run

```bash
python3 main.py
cat /output/entry.txt
```
