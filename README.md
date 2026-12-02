# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/twtwentao666-pixel/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/twtwentao666-pixel/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8×8 English draughts) in a single `main.py` of 4,096 bytes or fewer, Python 3.13 standard library only. It plays the make.fun tiny-checkers trial through the env at `MAKEFUN_ENV_URL`.

## Engine

Bitboard alpha-beta with iterative deepening under a fixed node budget (never a clock, so replays are deterministic):

- Move generation by recursive multi-jump search over precomputed jump tables; at leaf nodes mobility is counted without building the move list. Compulsory capture, crowning ends the move; 40-ply quiet draw and 400-ply cap.
- Alpha-beta with principal-variation search (null-window probes with re-search). Transposition table (262,144-entry direct-mapped array keyed by an exact position key, exact/lower/upper flags, mate-distance adjustment), killer moves, capture ordering by victim value, crowning bonus.
- Evaluation: material (man 100, king 280) + piece-square tables for men and kings + a trade term that rewards the side ahead as pieces come off + leaf mobility.
- Node budget by phase: 6,600 nodes with 18+ pieces, 13,200 with 12–17, 27,200 below 12. About 80,000 nodes/second locally.

## Verify

Perft from the start: 7 / 49 / 302 / 1469 / 7361 / 36768 (the correct English draughts counts). Move generation and evaluation match the previous version with 0 mismatches over 816 positions; PVS fixed-depth values match plain alpha-beta on 449 positions at two depths. Output is byte-identical across `PYTHONHASHSEED` 0/1/42. Paired self-play against the previous submission: 11 wins, 8 losses, 21 draws in 40 games; local grade Elo 1242.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8123 python3 -P -s main.py
```

It asks the env for the game in play, sends one of its `legal_moves`, and exits when the trial reports done.

---

<sub>Entered on [make.fun](https://make.fun/?ref=gf4rm7vb&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
