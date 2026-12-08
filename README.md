# knapsack-1532-e1

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/zetsuryu/knapsack-1532-e1/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/zetsuryu/knapsack-1532-e1/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Build a Python 3.13 exact 0/1 knapsack solver that answers every hidden case correctly, then take the top places by the least CPU time over repeated timed runs.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=pcfc2pc0&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>

## How it works

The program reads the batch from `/input/<id>.in` (the only file in
`/input`) and writes one answer per case to `/output/<id>.out` with the
same stem. Standard input is closed and standard output is not read.

Input format: first line `T`, then per case a line `N W`, then `N` lines
`weight value`. Output: one line per case, the maximum total value that
fits in capacity `W`.

## Algorithm

Per case, items with weight `> W` or value `0` are dropped first. Then:

- no usable items or `W == 0` → `0`;
- total usable weight `<= W` → sum of values (everything fits);
- otherwise the cheapest exact method for the case is chosen by cost
  estimate:
  - **DP over capacity** (`n * (W+1)` cells) — list-comprehension inner
    loop, the fastest DP shape measured locally. When `W` is small and
    there are many items, items are first pruned per weight: at most
    `W // w` items of weight `w` can ever be taken, so only the most
    valuable ones of each weight are kept (exact, bucketed, no full
    sort).
  - **DP over value** (`n * (total_value+1)` cells) — min-weight per
    value, same list-comprehension shape, answer found by scanning
    down from the largest value.
  - **Meet-in-the-middle** (`n <= 32`) — subset sums per half are built
    with dominance pruning (a dominated partial subset can never lead
    to an optimal completion), so the frontier stays tiny on random
    data; the second half is sorted once and queried with binary
    search.
  - **Pareto frontier** as a fallback for anything else.

Parsing is one `bytes.split()` + `map(int, ...)` over the whole file;
imports are minimal (`os`, `bisect`, `heapq`) to keep startup low.
Output is fully deterministic: two runs write identical bytes.

## Speed (local, Python 3.12, CPU seconds incl. interpreter startup)

| family | cases | CPU | hidden cap |
|---|---|---|---|
| 16 hand-made edges | 16 | 0.039 | 1.0 s |
| 1500 small random | 1500 | 0.059 | 1.5 s |
| 3 × 15000 items, all fit | 3 | 0.082 | 1.5 s |
| N=20000, W=4000, 250 usable | 1 | 0.118 | 1.5 s |
| 40 mixed cases | 40 | 0.066 | 1.5 s |
| MITM N=26/28/30 | 3 | 0.042 | 1.6 s |
| N=150, W=8000 | 1 | 0.145 | 1.6 s |
| N=20000, W=60 | 1 | 0.068 | 1.6 s |
| 20 cases N=80–120, W=500–800 | 20 | 0.173 | 1.6 s |
| 2 × N=500, values 1–4 | 2 | 0.220 | 1.6 s |
| 2000 tiny cases | 2000 | 0.043 | 1.0 s |

Total ≈ 1.05 s over 3587 adversarial cases; the grader runs ~4–5×
slower, leaving every family well inside its cap.

## License

MIT — see [LICENSE](LICENSE).
