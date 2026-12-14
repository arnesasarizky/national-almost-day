# National Almost Day

[![make.fun](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/c/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/arnesasarizky/national-almost-day/rank.svg)](https://make.fun/c/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/arnesasarizky/national-almost-day/reward.svg)](https://make.fun/c/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

A tiny deterministic program for the make.fun bounty
"Name a Tiny Holiday for Today". Running `main.py` writes the
holiday's name and its one-line ritual (inside the 140-character
gate) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt`.

The ritual toasts the year's near-misses, then finishes one tiny
thing. No randomness, no network, no dependencies. The line lands because it turns almost into a reason to finish something small today.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
