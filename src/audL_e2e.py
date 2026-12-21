"""Auditor L, Step E: exact end-to-end test of the unit-vector corollary
   |a3| <= (5/32) h,  h = sqrt2 - |a1| - |a2|   ==>   Pr(sum a_i eps_i > sqrt2) <= 1/8.
Integer w, a = w/|w|.  Hypothesis exactly: (32 m + 5 A + 5 B)^2 <= 50 |w|^2 (A >= B >= m = |w3|).
Counting via src.poly (exact).  For each shape, m is pushed to the largest integer satisfying it.
"""
import random
import sys
from fractions import Fraction as F
from src import poly


def hyp(w):
    s = sorted((abs(x) for x in w), reverse=True)
    A, B, m = s[0], s[1], (s[2] if len(s) > 2 else 0)
    return (32 * m + 5 * A + 5 * B) ** 2 <= 50 * sum(x * x for x in w)


def pr(w):
    st, inc, tot = poly.hit_counts([abs(x) for x in w])
    return F(st, tot)


def shapes(seed):
    rnd = random.Random(seed)
    out = []
    # (A, B, [m]*k + rest) with m maximal; rest = smaller fixed fractions of m
    for A in range(1, 60, 3):
        for B in range(1, A + 1, 4):
            for k in (1, 2, 3, 4, 6, 9, 13, 20, 30):
                for rest in ((), (1,), (1, 1), (2, 1)):
                    out.append((A, B, k, rest))
    for _ in range(1500):
        A = rnd.randint(1, 200); B = rnd.randint(1, A); k = rnd.randint(1, 25)
        rest = tuple(rnd.randint(1, 5) for _ in range(rnd.randint(0, 6)))
        out.append((A, B, k, rest))
    return out


def build(A, B, k, rest, scale):
    """largest m (<= B*scale) with hyp; residual = k copies of m plus rest entries r*m//6."""
    A, B = A * scale, B * scale
    best = None
    lo, hi = 1, B
    while lo <= hi:                      # hyp monotone decreasing in m for these shapes? check directly
        mid = (lo + hi) // 2
        w = [A, B] + [mid] * k + [max(1, r * mid // 6) for r in rest]
        if hyp(w):
            best = w; lo = mid + 1
        else:
            hi = mid - 1
    return best


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    worst = (F(-1), None)
    n_tested = viol = 0
    ratio_close = []
    for (A, B, k, rest) in shapes(seed):
        for scale in (1, 3, 10):
            w = build(A, B, k, rest, scale)
            if w is None or sum(w) > 6000 or len(w) > 34:
                continue
            assert hyp(w)
            # also the next m up must violate hyp (closeness to boundary), recorded not required
            p = pr(w)
            n_tested += 1
            if p > F(1, 8):
                viol += 1
                print("VIOLATION", w, p, flush=True)
            if p > worst[0]:
                worst = (p, w)
    print("tested", n_tested, "violations", viol, "max Pr", worst[0], float(worst[0]), "at", worst[1])


if __name__ == "__main__":
    main()
