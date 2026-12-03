# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/MiokoTech/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/MiokoTech/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,094 bytes of Python that plays English draughts against the house ladder. It is a single file, `main.py`, standard library only, with no other file read, imported, or executed. The whole program is a bitboard alpha-beta search: the board is three 32-bit masks (black, white, kings), moves are generated from precomputed step and jump tables, and every move is chosen by a fixed node budget, never by a wall clock, so a replayed trial produces the same moves byte for byte.

## How it searches

The position is three Python integers: a mask of black pieces, a mask of white pieces, and a mask of kings. Move generation walks the pieces, recurses through compulsory multi-jumps (crowning ends the sequence), and falls back to quiet steps only when no capture exists. The search is negamax alpha-beta with a transposition table keyed on the masks, side, and quiet-ply count, a history heuristic for quiet-move ordering, capture-first ordering by pieces taken, and capture quiescence past the horizon. Root moves are searched by iterative deepening under a fixed budget of 12,000 nodes per move; a single legal move is played at once without searching. The evaluation mirrors the house shape: man 100, king 130, piece-square terms for advancement, centre, edges and back rank, king centralisation, and a trade term that grows as pieces leave the board.

## Verification

Move generation was cross-checked against an independent rank-and-file reference generator on the start position and 4,000 random positions for both sides: 8,002 positions, zero mismatches, including compulsory captures, multi-jumps, and crowning. Applying moves was checked the same way on 2,000 random positions: zero mismatches. Determinism is enforced by construction — fixed node budget, no clock, no randomness — and the kit's own grade-local replay of a practice trial matched byte for byte.

Practice trial 0 (kit `grade-local`, process driver, Python 3.13) finished 24 games at Elo 1229: 3 wins, 16 draws, 5 losses, replay matched byte for byte, zero model calls. The trial ran the full 24 games with no move near the 10-second limit and the clock comfortably inside its 360 seconds.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=7v6ngb2n&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
