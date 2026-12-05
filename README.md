# Tiny Checkers — 4 KB English Draughts Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lamunome0-hub/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lamunome0-hub/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English draughts (checkers) engine in a single `main.py` under
4,096 bytes — Python 3.13 standard library only, deterministic, no clock.

## How it plays

- **Bitboards**: 64-bit boards over the 32 dark squares, one bit per square.
- **Rules**: OpenSpiel English draughts — compulsory captures, multi-jumps,
  crowning ends the jump, kings step one square on all four diagonals,
  40 plies without a capture draws.
- **Search**: alpha-beta with a transposition table, killer moves, quiescence
  search on captures, and iterative deepening to a fixed node budget
  (6,000 nodes per depth, doubled in the endgame) — never a clock, so every
  replay plays the same moves.
- **Evaluation**: material (man 100, king 300), rank-advance bonus, centre
  bonus, and an endgame term that rewards converting a material lead.

The engine talks to the trial environment at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and plays every game of the gauntlet through
it. When the search has no move (single legal move), it falls back to the
starter's greedy rule: most captures, then crowning, then man before king.

## Files

- `main.py` — the whole engine (≤ 4,096 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — the wallet the prize is claimed to
