import os
from bisect import bisect_right
from heapq import nlargest


def dp_cap(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        lim = W + 1 - w
        sh = [x + v for x in dp[:lim]]
        dp[w:] = [a if a >= b else b for a, b in zip(dp[w:], sh)]
    return dp[W]


def dp_val(items, W, tot_v):
    INF = 1 << 62
    dp = [INF] * (tot_v + 1)
    dp[0] = 0
    for w, v in items:
        lim = tot_v + 1 - v
        sh = [x + w for x in dp[:lim]]
        dp[v:] = [a if a <= b else b for a, b in zip(dp[v:], sh)]
    for x in range(tot_v, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def _subsets(items, W):
    # Pareto-pruned subset sums: (weight, value) pairs no other pair beats.
    # Pruning is exact: a dominated partial subset can never lead to an
    # optimal completion. Timsort merges two sorted runs in linear time.
    fr = [(0, 0)]
    for w, v in items:
        new = [(ww + w, vv + v) for ww, vv in fr if ww + w <= W]
        merged = sorted(fr + new)
        out = []
        top = -1
        for ww, vv in merged:
            if vv > top:
                out.append((ww, vv))
                top = vv
        fr = out
    return fr


def mitm(items, W):
    n = len(items)
    h = n // 2
    left = _subsets(items[:h], W)
    right = _subsets(items[h:], W)  # already sorted by weight, values increasing
    ws = [w for w, _ in right]
    best = [v for _, v in right]
    ans = 0
    for w, v in left:
        i = bisect_right(ws, W - w) - 1
        if i >= 0:
            t = v + best[i]
            if t > ans:
                ans = t
    return ans


def pareto(items, W):
    return _subsets(items, W)[-1][1]


def prune_by_weight(items, W):
    # In any optimal solution at most W//w items of weight w fit, so keep
    # only the W//w most valuable of each weight. Exact, and shrinks the
    # DP hugely when many items share small weights.
    buckets = {}
    for w, v in items:
        b = buckets.get(w)
        if b is None:
            buckets[w] = [v]
        else:
            b.append(v)
    out = []
    for w, vals in buckets.items():
        k = W // w
        if len(vals) <= k:
            out.extend((w, v) for v in vals)
        else:
            out.extend((w, v) for v in nlargest(k, vals))
    return out


def solve_case(items, W):
    # items: list of (weight, value) already filtered (w <= W, v > 0)
    n = len(items)
    if n == 0 or W == 0:
        return 0
    tot_w = 0
    tot_v = 0
    for w, v in items:
        tot_w += w
        tot_v += v
    if tot_w <= W:
        return tot_v
    cap_cost = n * (W + 1) if W <= 2000000 else 1 << 62
    val_cost = n * (tot_v + 1) if tot_v <= 2000000 else 1 << 62
    mitm_cost = (1 << (n // 2 + 1)) if n <= 32 else 1 << 62
    if mitm_cost <= cap_cost and mitm_cost <= val_cost:
        return mitm(items, W)
    if cap_cost <= val_cost:
        if W <= 10000 and n > 3 * W:
            items = prune_by_weight(items, W)
        return dp_cap(items, W)
    if val_cost < (1 << 62):
        return dp_val(items, W, tot_v)
    return pareto(items, W)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    it = iter(map(int, data.split()))
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        W = next(it)
        items = []
        for _ in range(n):
            w = next(it)
            v = next(it)
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


main()
