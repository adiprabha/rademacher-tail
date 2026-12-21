"""Guided local search (Phase 5 constructions).

Vector = head blocks [(v, m)] with <= 3 distinct values, m in 1..3, plus tail
blocks 1^a 2^b 3^c.  Search objective: 8*Pr computed in float64 by direct
(np.convolve) convolution of block laws (heuristic only).  Constraint: at most
2 forced coordinates (exact integer test, src.cons5_exact.forced) -- with >= 3
forced coordinates 8*Pr <= 1 trivially, so no counterexample lives there.
Every visited vector with float 8Pr >= 1 - 1e-6 is recounted EXACTLY with
cons_lib.count_blocks (Python ints) and classified.

    python3 -m src.cons5_hill SEED SECONDS
"""
import random
import sys
import time
from math import comb, isqrt

import numpy as np

from src import cons_lib
from src import cons5_exact as X


def block_pmf(v, m):
    a = np.zeros(2 * v * m + 1)
    for i in range(m + 1):
        a[2 * v * (m - i)] = comb(m, i) / 2.0 ** m
    return a


_pc = {}


def pmf(v, m):
    key = (v, m)
    if key not in _pc:
        if len(_pc) > 4000:
            _pc.clear()
        _pc[key] = block_pmf(v, m)
    return _pc[key]


def f8(blocks):
    """float 8*Pr(y > sqrt(2Q)); threshold exact integer."""
    d = np.ones(1)
    for v, m in blocks:
        if m:
            d = np.convolve(d, pmf(v, m))
    S = sum(v * m for v, m in blocks)
    Q = sum(v * v * m for v, m in blocks)
    t = isqrt(2 * Q) + 1
    # index i <-> y = i - S
    lo = t + S
    return 8.0 * float(d[lo:].sum()) if lo < len(d) else 0.0


def expand(blocks):
    return [v for v, m in blocks for _ in range(m)]


def norm(head, tail):
    blocks = [(v, m) for v, m in head if m > 0 and v > 0] + [(s, c) for s, c in zip((1, 2, 3), tail) if c > 0]
    agg = {}
    for v, m in blocks:
        agg[v] = agg.get(v, 0) + m
    return sorted(agg.items(), reverse=True)


def mutate(head, tail, rng):
    head = [list(h) for h in head]
    tail = list(tail)
    r = rng.random()
    if r < 0.45:
        i = rng.randrange(len(head))
        head[i][0] = max(4, head[i][0] + rng.choice([-1, 1]) * rng.choice([1, 1, 1, 2, 3, 5, 8]))
    elif r < 0.55:
        i = rng.randrange(len(head))
        head[i][1] = min(3, max(1, head[i][1] + rng.choice([-1, 1])))
    elif r < 0.6 and len(head) < 3:
        head.append([max(4, head[0][0] // rng.choice([2, 3, 4]) + rng.randint(-3, 3)), 1])
    elif r < 0.63 and len(head) > 1:
        head.pop(rng.randrange(len(head)))
    else:
        i = rng.randrange(3)
        tail[i] = max(0, tail[i] + rng.choice([-1, 1]) * rng.choice([1, 1, 2, 4, 8, 16]))
    if sum(tail) == 0:
        tail[0] = 1
    return [tuple(h) for h in head], tuple(tail)


def nvec(head, tail):
    return sum(m for _, m in head) + sum(tail)


def score(head, tail):
    blocks = norm(head, tail)
    w = expand(blocks)
    if len(w) < 12 or len(w) > 700:
        return -1.0, blocks
    if X.forced(w) >= 3:
        return -0.5, blocks
    return f8(blocks), blocks


STARTS = [
    ([(118, 1), (116, 1)], (376, 0, 0)),
    ([(60, 3)], (114, 0, 0)),
    ([(40, 2), (15, 1)], (18, 0, 0)),
    ([(30, 1), (29, 1)], (2, 29, 0)),
    ([(24, 3)], (8, 2, 1)),
    ([(50, 2), (21, 1)], (40, 10, 3)),
    ([(100, 1), (99, 1)], (150, 20, 0)),
    ([(80, 1), (35, 1)], (60, 0, 5)),
]


def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    best_all = []
    checked = {}
    nev = 0
    run = 0
    while time.time() - t0 < secs:
        if run < len(STARTS):
            head, tail = STARTS[run]
        else:
            K = rng.randint(10, 150)
            nh = rng.randint(1, 3)
            head = [(K, rng.randint(1, 3))] + [(max(4, int(K * rng.uniform(0.3, 1.0))), rng.randint(1, 2)) for _ in range(nh - 1)]
            tail = (rng.randint(0, 4 * K), rng.randint(0, K), rng.randint(0, K // 2))
        run += 1
        cur, blocks = score(head, tail)
        T = 0.002
        best = (cur, blocks)
        for it in range(1500):
            h2, t2 = mutate(head, tail, rng)
            s2, b2 = score(h2, t2)
            nev += 1
            if s2 >= 1 - 1e-6:
                key = tuple(b2)
                if key not in checked:
                    cnt, n = cons_lib.count_blocks(b2)
                    checked[key] = 8 * cnt - (1 << n)
                    if checked[key] > 0:
                        print("COUNTEREXAMPLE", b2, cnt, n, flush=True)
            if s2 > cur or rng.random() < np.exp((s2 - cur) / T):
                head, tail, cur = h2, t2, s2
                if cur > best[0]:
                    best = (cur, b2)
            T *= 0.997
        best_all.append(best)
    best_all.sort(reverse=True)
    print(f"seed={seed} restarts={run} evaluations={nev} exact_rechecks={len(checked)}")
    print("exact rechecks with excess>0:", [k for k, v in checked.items() if v > 0] or "NONE")
    print("exact rechecks with excess==0 (equality):", sum(1 for v in checked.values() if v == 0))
    print("top 15 restart bests (float 8Pr, forced<=2, 12<=n<=700); exact recount:")
    seen = set()
    for s, b in best_all:
        if tuple(b) in seen:
            continue
        seen.add(tuple(b))
        cnt, n = cons_lib.count_blocks(b)
        ex = 8 * cnt - (1 << n)
        print(f"  float={s:.12f} exact8Pr={8*cnt/(1<<n):.12f} excess_sign={(ex>0)-(ex<0)} n={n} blocks={b} forced={X.forced(expand(b))}")
        if len(seen) >= 15:
            break


if __name__ == "__main__":
    main()
