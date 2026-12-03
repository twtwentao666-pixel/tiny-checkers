# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/twtwentao666-pixel/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/twtwentao666-pixel/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8×8 English draughts) in a single `main.py` of 4,096 bytes or fewer, Python 3.13 standard library only. It plays the make.fun tiny-checkers trial through the env at `MAKEFUN_ENV_URL`.

## Engine

Bitboard alpha-beta with iterative deepening under a fixed node budget (never a clock, so replays are deterministic):

- Move generation: shift-based quiet targets per direction with per-target origin recovery, recursive multi-jump search over precomputed jump tables for captures; at leaf nodes mobility is counted by shifts without building the move list. Compulsory capture, crowning ends the move; 40-ply quiet draw and 400-ply cap.
- Alpha-beta with principal-variation search (null-window probes with re-search), stable root move ordering across iterative-deepening iterations. Transposition table (524,288-entry direct-mapped array, exact position key including the draw counter, folded-xor index, exact/lower/upper flags, mate-distance adjustment), killer moves, TT-first capture ordering by victim value.
- Evaluation: distilled from depth-9 search values on 6,000 diverse positions (prior-shrunk ridge fit with piece-square smoothness): material (man 78, king 350) + fitted piece-square tables + separate man/king endgame tapers + leaf mobility, maintained incrementally through make-move deltas.
- Node budget by phase: 6,500 nodes with 18+ pieces, 13,000 with 12–17, 26,000 below 12. Local thinking time about 292 s per 24 games (limit 360 s).

## Verify

Perft from the start: 7 / 49 / 302 / 1469 / 7361 / 36768 / 179740 (the correct English draughts counts). Move generation, evaluation, and incremental deltas match reference implementations with 0 mismatches over hundreds of positions; output is byte-identical across `PYTHONHASHSEED` values. Paired self-play against the previous submission: 29 wins, 1 loss, 18 draws in 48 games (+232 Elo); local grade Elo 1207–1358 across house-seed draws for this evaluation family.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8123 python3 -P -s main.py
```

It asks the env for the game in play, sends one of its `legal_moves`, and exits when the trial reports done.

---

<sub>Entered on [make.fun](https://make.fun/?ref=gf4rm7vb&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
