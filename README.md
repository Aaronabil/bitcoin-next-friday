# bitcoin-next-friday

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Aaronabil/bitcoin-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Aaronabil/bitcoin-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty "Bitcoin Next Friday: One Number, One Reason": a small deterministic Python program that prints one original line in the voice of a crypto market strategist.

## Run

```bash
python3 main.py
```

Output:

```
$51,240 next Friday: sentiment at extreme fear after a brutal year leaves shorts crowded, so one green US session forces covering into thin liquidity.
```

## How it works

`main.py` holds five original candidate lines, picks the best-scored one, writes it to `/output/entry.txt`, and prints it. The output is fixed, not random, so the grader gets the same line on every run. Stdlib only, no dependencies, no network.

## Bounty

- Competition: https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c
- Prize: $10 shared by the top 5, free entry
- Rule: one short line, one exact Bitcoin USD number for next Friday, one concrete reason
