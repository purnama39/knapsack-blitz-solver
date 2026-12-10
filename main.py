#!/usr/bin/env python3.13
"""0/1 Knapsack Blitz solver.

Reads the test batch from /input/<id>.in and writes one answer line per
case to /output/<id>.out. Every case meets one of four bounds, and the
cheapest exact method for the bound is picked per case:

  1. every usable item fits          -> sum of their values
  2. n <= 30 usable items            -> meet in the middle
  3. n * W <= 2,000,000              -> DP over capacities
  4. n * total value <= 2,000,000    -> DP over values (min weight per value)
"""

import bisect
import os

INF = float("inf")


def solve_case(n, capacity, items):
    usable = [(w, v) for (w, v) in items if w <= capacity]
    if not usable:
        return 0
    total_weight = sum(w for w, _ in usable)
    if total_weight <= capacity:
        return sum(v for _, v in usable)
    n_u = len(usable)
    total_value = sum(v for _, v in usable)
    if n_u <= 30:
        return meet_in_the_middle(usable, capacity)
    cost_cap = n_u * capacity
    cost_val = n_u * total_value
    if cost_cap <= 2_000_000 and cost_val <= 2_000_000:
        if capacity <= total_value:
            return dp_capacity(usable, capacity)
        return dp_value(usable, total_value, capacity)
    if cost_cap <= 2_000_000:
        return dp_capacity(usable, capacity)
    if cost_val <= 2_000_000:
        return dp_value(usable, total_value, capacity)
    return meet_in_the_middle(usable, capacity)


def dp_capacity(usable, capacity):
    dp = [0] * (capacity + 1)
    for w, v in usable:
        if v == 0 or w > capacity:
            continue
        dp[w:] = [a if a >= b + v else b + v
                  for a, b in zip(dp[w:], dp)]
    return dp[capacity]


def dp_value(usable, total_value, capacity):
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in usable:
        if v == 0 or w > capacity:
            continue
        dp[v:] = [b + w if b + w <= a else a for a, b in zip(dp[v:], dp)]
    best = 0
    for v in range(total_value, -1, -1):
        if dp[v] <= capacity:
            best = v
            break
    return best


def _pareto(subsets):
    subsets.sort()
    out = []
    best = -1
    for w, v in subsets:
        if v > best:
            out.append((w, v))
            best = v
    return out


def meet_in_the_middle(usable, capacity):
    half = len(usable) // 2
    left = _pareto([(0, 0)]) if not usable[:half] else _pareto(_enumerate(usable[:half], capacity))
    right = _pareto([(0, 0)]) if not usable[half:] else _pareto(_enumerate(usable[half:], capacity))
    rw = [w for w, _ in right]
    rv = [v for _, v in right]
    best = 0
    for w, v in left:
        if w > capacity:
            continue
        i = bisect.bisect_right(rw, capacity - w) - 1
        if i >= 0 and v + rv[i] > best:
            best = v + rv[i]
    return best


def _enumerate(sub, capacity):
    sums = [(0, 0)]
    for w, v in sub:
        sums += [(a + w, b + v) for a, b in sums if a + w <= capacity]
    return sums


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    if os.path.isfile(in_dir):
        paths = [in_dir]
    else:
        paths = [os.path.join(in_dir, f) for f in sorted(os.listdir(in_dir))]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for path in paths:
        if os.path.isdir(path):
            continue
        data = open(path, "r", encoding="utf-8").read().split()
        pos = 0
        t = int(data[pos]); pos += 1
        answers = []
        for _ in range(t):
            n = int(data[pos]); capacity = int(data[pos + 1]); pos += 2
            items = []
            for _ in range(n):
                items.append((int(data[pos]), int(data[pos + 1])))
                pos += 2
            answers.append(solve_case(n, capacity, items))
        stem = os.path.splitext(os.path.basename(path))[0]
        out_path = os.path.join(out_dir, stem + ".out")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(map(str, answers)) + "\n")


if __name__ == "__main__":
    main()
