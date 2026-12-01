# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/makimoto/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/makimoto/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in a single 4 KB Python file: 32-square bitboards, negamax with alpha-beta, a transposition table and capture extensions, deterministic fixed node budgets scaled by piece count. Evaluation values a king at 185 against the house ladder's 130, with advancement/centre/back-rank piece-square terms and a trade bonus when ahead.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

Measured on the kit's practice trial 0 (24 games against the house ladder): Elo 1089, total thinking time 150 s of the 360 s trial budget, longest single move 0.79 s. The search never reads a clock, so replays reproduce the same moves.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
