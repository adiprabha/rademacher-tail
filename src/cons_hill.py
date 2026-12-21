"""Hill climbing on integer weight vectors (independent counter: full numpy enumeration
of all 2^n signed sums, int64; weights <= 10^6, n <= 16 so |y| < 2^40).
Objective (lexicographic, exact): (8*count - 2^n compared via count/2^n, then y_k^2/(2Q))
where count = #{y>0, y^2>2Q} and y_k = k-th largest sum, k = 2^n/8 + 1.
Usage: python3 -m src.cons_hill SEED RESTARTS STEPS NMIN NMAX SCALE"""
import random
import sys
from fractions import Fraction

import numpy as np


def sums(w):
    s = np.zeros(1, dtype=np.int64)
    for a in w:
        s = np.concatenate([s + a, s - a])
    return s


def score(w):
    n = len(w)
    s = sums(w)
    Q2 = 2 * sum(a * a for a in w)
    pos = s[s > 0]
    assert sum(w) < 3 * 10 ** 9  # y^2 < 9e18 < 2^63: int64 exact
    cnt = int(np.count_nonzero(pos * pos > Q2)) if pos.size else 0
    k = (1 << n) // 8 + 1
    yk = int(-np.partition(-s, k - 1)[k - 1])
    return Fraction(8 * cnt, 1 << n), Fraction((1 if yk >= 0 else -1) * yk * yk, Q2), cnt


def main():
    seed, restarts, steps, nmin, nmax, scale = map(int, sys.argv[1:7])
    rng = random.Random(seed)
    best_all = []
    for r in range(restarts):
        n = rng.randint(nmin, nmax)
        mode = rng.random()
        if mode < 0.4:
            w = [rng.randint(1, scale) for _ in range(n)]
        elif mode < 0.7:  # a few big + many small (multiscale)
            nb = rng.randint(1, min(4, n))
            w = [rng.randint(scale // 3, scale) for _ in range(nb)] + \
                [rng.randint(1, scale // 5) for _ in range(n - nb)]
        else:  # near-equal big block + tail
            nb = rng.randint(2, min(5, n))
            base = rng.randint(scale // 2, scale)
            w = [base + rng.randint(-scale // 50, scale // 50) for _ in range(nb)] + \
                [rng.randint(1, scale // 4) for _ in range(n - nb)]
        cur = score(w)
        for t in range(steps):
            v = list(w)
            i = rng.randrange(n)
            d = max(1, int(scale * 10 ** rng.uniform(-3.5, -0.5)))
            v[i] = max(1, v[i] + rng.choice((-d, d)))
            if rng.random() < 0.2:
                j = rng.randrange(n)
                v[j] = max(1, v[j] + rng.choice((-d, d)))
            sc = score(v)
            if sc[:2] >= cur[:2]:
                w, cur = v, sc
        best_all.append((cur[0], cur[1], sorted(w, reverse=True), cur[2]))
        if cur[0] > 1:
            print("HIT", sorted(w, reverse=True), cur)
    best_all.sort(reverse=True)
    print("seed=%d restarts=%d steps=%d n=%d..%d scale=%d" % (seed, restarts, steps, nmin, nmax, scale))
    print("disproofs:", sum(1 for b in best_all if b[0] > 1))
    print("equality endpoints:", sum(1 for b in best_all if b[0] == 1))
    for f, m, w, c in best_all[:15]:
        print("  8c/2^n=%s yk^2/2Q=%s (%.5f) n=%d c=%d w=%s" % (f, m, float(m), len(w), c, w))


if __name__ == "__main__":
    main()
