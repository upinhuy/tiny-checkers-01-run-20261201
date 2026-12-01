# Tiny Checkers — The Strongest Checkers Engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/upinhuy/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/upinhuy/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (English draughts, 8x8) in a single `main.py` of at most
4,096 bytes, Python 3.13 standard library only. It plays the house ladder
through the make.fun env at `MAKEFUN_ENV_URL`: up to 24 games a trial, each
against the level its results so far point to.

How it plays: bitboard move generation (compulsory captures, multi-jumps,
crowning ends the move), negamax alpha-beta with a transposition table
(depth-0 leaf values cached in the table), and a piece-square evaluation
(material, advancement, centralised kings, plus a term that steers a winning
side away from the 40-ply no-capture draw and a losing side toward it). The
search runs to a fixed node budget, never to a clock, with no unseeded
randomness, so a trial replays move for move. At the search horizon it
extends through forced captures (captures are compulsory in this game,
so there is no stand-pat to take): a leaf with a capture on is searched
one ply further, and so on while captures last. The root search re-searches any move whose
null-window value ties or beats the best so far with a full window:
a null-window value is only a bound, and ranking moves by bounds
once picked a move worth -129 over one worth +4.

Run it against an env:

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3.13 main.py
```

Entry for the [make.fun bounty "The strongest checkers engine in 4 KB of
Python, 1 December 2026"](https://make.fun/bounty/tiny-checkers-01-run-20261201)
— $250 over 10 places. Try make.fun yourself:
https://make.fun/r/hv9zk8y5
