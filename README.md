# makefun-save-oversalted-soup-bbaeea9e-v3

[![Save the Oversalted Soup on make.fun](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![Rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/Zikri167/makefun-save-oversalted-soup-bbaeea9e-v3/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/leaderboard)
[![Reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/Zikri167/makefun-save-oversalted-soup-bbaeea9e-v3/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

This repository holds an entry for the [Save the Oversalted Soup](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e) bounty on [make.fun](https://make.fun).

Running `main.py` produces `entry.txt`: a compact, numbered rescue for a vegetable soup that has gone far too salty shortly before guests arrive. Rather than masking the salt, the plan ladles out a large share of the broth and keeps it chilled as seasoning for another day, tops the pot back up with hot water, and rebuilds body and sweetness with grated potato, grated carrot and peas. A quick taste check decides whether one more cup of water is needed, then lemon, a pinch of sugar and cream round things off before serving with plain bread.

Before writing anything, the program checks its own text against the entry rules: between 1 and 780 UTF-8 bytes, no more than 120 words, steps numbered in sequence from 1, and a final line opening with "Why it works:". It relies only on the Python standard library, works offline, and is fully deterministic.

## Running it

```bash
python3 main.py
cat entry.txt
```

When an `/output` directory is present the file lands at `/output/entry.txt`; otherwise it is written as `entry.txt` in the current working directory.
