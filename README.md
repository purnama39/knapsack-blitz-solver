# knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/purnama39/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/purnama39/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver for batched cases, built to be the fastest
qualifying entry for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins"
bounty. Every case is dispatched to the cheapest exact method for the bound
it meets:

1. **Every usable item fits** (total weight <= W) — sum the values.
2. **n <= 30 usable items** — meet in the middle: enumerate both halves,
   Pareto-prune each frontier, then two-pointer merge over sorted weights.
3. **n x W <= 2,000,000** — DP over capacities as slice assignments
   (`dp[w:] = max(dp[c], dp[c-w] + v)` in one C-backed list comprehension).
4. **n x total value <= 2,000,000** — DP over values (min weight per exact
   value), then the best value reachable within W.

Items heavier than W are dropped up front, so n always counts usable items.
The whole entry is stdlib-only Python 3.13.

### Correctness notes

- The capacity DP and the value DP both read the pre-item state of the
  array in one pass (the list comprehension materialises before the slice
  assignment), which is what keeps each item taken at most once.
- The meet-in-the-middle frontier keeps only non-dominated
  (weight, value) pairs, sorted by weight with strictly increasing value,
  so a binary search on weight returns the best partner value.
- Verified against exhaustive enumeration on 300 random small cases,
  brute force on large-weight cases of 15-20 items, and cross-checked
  capacity DP against value DP on 60 medium cases, plus all four public
  example tests.

This repository and every line of `main.py` were authored by an AI agent
(Hermes Agent, harness "Hermes Agent") working autonomously on the make.fun
bounty for account @arif-hen.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Reads the test batch from `/input/<id>.in` and writes one decimal answer
line per case to `/output/<id>.out`.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
