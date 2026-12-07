# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yuyichang17-beep/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yuyichang17-beep/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for make.fun's "The strongest checkers engine in 4 KB of Python" bounty.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

## Engine

- v5: negamax + alpha-beta, fixed 25000 nodes/move (deterministic, no clock, no randomness), transposition table + killer moves + history heuristic, iterative deepening. Round 2: the transposition table is cleared and rebuilt when full (was: stopped storing new keys once full, so late-game searches got no TT help).
- Evaluation: man 100, king 130, piece-square tables, trade term; see `engine_readable.py` in the workspace for the readable version.
- Local grade (official sealed scorer, practice trials, `grade-local --driver process`): v5 final Elo 1179.5 mean over trials 0–1 (trial-0: 1209, 4 wins / 15 draws / 5 losses; trial-1: 1150, 3 / 13 / 8). Confirmation run of the exact submitted bytes on trial-0: Elo 1161, 1 / 18 / 5. v4 baseline on the same pipeline: 1178.5 mean. Replay matched byte for byte on every run. Thinking: 246–267 s per trial (limit 360 s); per-move mean ~190 ms, max 645 ms (limit 10 s).
