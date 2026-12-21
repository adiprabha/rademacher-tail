"""Auditor A4b: NUMERICAL (float) end-to-end sanity tests of a Chebyshev minorant.

    python3 -m src.audA4b_sanity own|doc

For equal-weight vectors 1^n (n = 16..60) and some two-valued vectors: compare
   E P(cos(lambda Y)) = sum_j c_j phi(j lambda)       (float)
with the exact value of Pr(cos(lambda Y) > 0) (integer counting, S^2 vs 2Q, 18Q, 50Q, ...)
and with the certified worst-case lower bound.  A value E P > Pr(cos > 0) would refute the
minorant property; a value E P < worst-case bound would refute the box bounds.
"""
import sys
from math import cos, pi, sqrt, comb
from fractions import Fraction as F

OWN = ([392908, 665891, 130561, -186026, -121755, 103354, 74726, -40893, -65878, 47100], 10 ** 6)
DOC = ([3805, 6855, 1113, -1649, -1352, 1067, 669, -288, -677, 452], 10 ** 4)   # typed in Stage 2

LAM = pi / (2 * sqrt(2.0))


def dist(v):
    d = {0: 1}
    for w in v:
        e = {}
        for s, c in d.items():
            e[s + w] = e.get(s + w, 0) + c
            e[s - w] = e.get(s - w, 0) + c
        d = e
    return d


def check(v, C, scale, worst):
    Q = sum(w * w for w in v)
    n = len(v)
    d = dist(v)
    # cos(lambda*S/sqrt(Q)) > 0  <=>  S^2/(2Q) in [0,1) u (9,25) u (49,81) u ...
    cnt = 0
    for s, c in d.items():
        x = F(s * s, 2 * Q)
        k = 0
        pos = x < 1
        while not pos and (4 * k + 1) ** 2 <= x + 100:
            k += 1
            lo, hi = (4 * k - 1) ** 2, (4 * k + 1) ** 2
            if lo < x < hi:
                pos = True
            if x < lo:
                break
        cnt += c if pos else 0
    exact = cnt / 2 ** n
    ep = sum(C[j] * 1.0 for j in range(1)) / scale
    for j in range(1, len(C)):
        ph = 1.0
        for w in v:
            ph *= cos(j * LAM * w / sqrt(Q))
        ep += C[j] / scale * ph
    ok = (ep <= exact + 1e-12) and (ep >= worst - 1e-12)
    return ep, exact, ok


def main():
    which = sys.argv[1]
    C, scale = OWN if which == "own" else DOC
    worst = 0.75645769 if which == "own" else 0.75288587
    print(f"NUMERICAL sanity, polynomial '{which}', worst-case certified value {worst}")
    bad = 0
    tight = (9.0, None)
    tests = [[1] * n for n in range(16, 61)]
    tests += [[2] * k + [1] * m for k in range(1, 12) for m in range(0, 40, 3)
              if 64 <= 4 * k + m]
    tests += [[3] * k + [2] * m + [1] * r for k in range(1, 8) for m in range(0, 20, 4)
              for r in range(0, 30, 5) if 144 <= 9 * k + 4 * m + r]
    import random
    rnd = random.Random(2026)
    while len(tests) < 3000:
        n = rnd.randint(16, 26)
        base = rnd.randint(4, 30)
        v = [max(1, base - rnd.randint(0, max(1, base // rnd.choice((2, 4, 8))))) for _ in range(n)]
        if 16 * max(v) ** 2 <= sum(w * w for w in v):
            tests.append(v)
    for v in tests:
        ep, exact, ok = check(v, C, scale, worst)
        bad += (not ok)
        if exact - ep < tight[0]:
            tight = (exact - ep, (v[0], len(v), sum(v)), ep, exact)
        if v in ([1] * 16, [1] * 18, [1] * 17, [1] * 32):
            print(f"  1^{len(v)}: E P = {ep:.8f}   Pr(cos>0) = {exact:.8f}   ok={ok}")
    print(f"vectors tested: {len(tests)}, violations: {bad}")
    print(f"smallest slack Pr(cos>0) - E P = {tight[0]:.6f} at (max w, n, sum) = {tight[1]}"
          f"  (E P = {tight[2]:.8f}, exact = {tight[3]:.8f})")


if __name__ == "__main__":
    main()
