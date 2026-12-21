"""Falsification test for the Prop 4.2 cutoff: exact inclusive tails P(X >= sqrt2) for integer
vectors with a_1 <= M0 (exact check max w^2 <= M0^2 * sum w^2), compared with the certified bound.
Usage: python3 -m src.p42_falsify M0 BOUND_HI seed
"""
import random
import sys
from fractions import Fraction as Fr

from src import poly


def ok(ws, M0):
    return max(ws) ** 2 <= M0 * M0 * sum(w * w for w in ws)


def main():
    M0, BH, seed = Fr(sys.argv[1]), Fr(sys.argv[2]), int(sys.argv[3])
    best = []
    count = 0

    def test(ws, tag):
        nonlocal count
        if not ok(ws, M0):
            return
        s, i, tot = poly.hit_counts(ws)
        count += 1
        pi = Fr(i, tot)
        assert pi < BH, ("BOUND VIOLATED", ws, pi)
        best.append((pi, Fr(s, tot), tag))

    for n in range(17, 401):
        test([1] * n, "1^%d" % n)
    for K in range(2, 9):
        for m in range(1, 30):
            for k in range(0, 260, 1):
                test([K] * m + [1] * k, "(%d^%d,1^%d)" % (K, m, k))
    for K1 in range(2, 7):
        for K2 in range(1, K1 + 1):
            for k in range(0, 700):
                test([K1, K2] + [1] * k, "(%d,%d,1^%d)" % (K1, K2, k))
    rng = random.Random(seed)
    for _ in range(3000):
        n = rng.randint(17, 60)
        top = rng.randint(2, 12)
        ws = [rng.randint(1, top) for _ in range(n)]
        test(ws, "random " + str(sorted(ws, reverse=True)))
    best.sort(reverse=True)
    print("vectors tested with a_1 <= M0:", count)
    print("certified bound (upper end):", float(BH))
    for pi, ps, tag in best[:12]:
        print("  P(X>=sqrt2)=%.6f  P(X>sqrt2)=%.6f  gap=%.6f  %s" %
              (float(pi), float(ps), float(BH - pi), tag))


if __name__ == "__main__":
    main()
