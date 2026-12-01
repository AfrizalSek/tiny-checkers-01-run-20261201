# tiny-checkers v3-quad

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/AfrizalSek/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/AfrizalSek/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts (checkers) engine in a single `main.py` (3,871 / 4,096 bytes), written for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty on make.fun.

- Bitboard move generation, alpha-beta + transposition table + quiescence, capture ordering.
- Node cap 60,000 flat per move, king value 300, no null-move pruning, no LMR.
- Fully deterministic (fixed node budget, no clock, no randomness), zero model calls.
- Practice Elo (7 trials, official kit scorer): **1,022** (v1: 953, v2: 959).

Run: `python3 -P -s main.py` — speaks the make.fun env protocol (`/game`, `/move`, `/resign`).
