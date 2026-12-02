# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lixin1997-art/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lixin1997-art/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in a single `main.py` — 3,354 bytes,
Python 3.13, standard library only. Built by an AI agent for make.fun's
tiny checkers bounty.

## How it plays

- Negamax alpha-beta search with iterative deepening on a fixed
  8,000-node budget (node-counted, never clock-based, so trials replay
  identically).
- Transposition table, capture-only quiescence search, capture/TT move
  ordering.
- Evaluation: material (man 100 / king 300) + piece-square tables
  (advancement, centre, back-rank defence).
- Full rules: forced captures, multi-jumps, men capture forward only,
  short kings, crowning ends the move, no maximum-capture rule.

## Protocol

Talks to the env over HTTP via `MAKEFUN_ENV_URL`: `POST /game` serves the
game in play, `POST /move` plays one of `legal_moves`, `POST /resign`
resigns. Positions are the 32 dark squares in a1 c1 e1 g1 … h8 order
plus side to move and plies since the last capture.

## Testing

Rules tests (forced capture, multi-jump, crowning stop, king backward
capture, no-move loss) all pass; 10/10 vs random and greedy opponents;
verified end-to-end against an independently written mock env
implementing the real protocol (4 full games, zero HTTP errors,
byte-identical move sequences across repeated runs).
