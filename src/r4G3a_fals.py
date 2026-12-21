"""Auditor R4-G3a: claim-level falsification test of G3.1/G3.2 (independent of the proof).

EXACT-FINITE.  Residual Z = N^(-1/2) * sum of N signs (c_* = N^(-1/2) <= 347/1000 for N >= 9), and two-level residuals.
For rational (s, r) with s >= 7/20 and the ordering constraint z - s >= 2 c_* (a_2 >= a_3), compute exactly

    T(s,r) = Pr(|Z| >= s) + Pr(|Z| >= z) + Pr(|Z| >= y) + Pr(|Z| >= w)       (CLOSED tails: stronger than (9))

with z = 1/s + s(1-r)^2/2, y = 1/s + s(1+r)^2/2, w = 2/s + s r^2, and report the maximum.  Section 6 claims T <= 1.
All comparisons are integer comparisons of squares.

    python3 -m src.r4G3a_fals
"""
from fractions import Fraction as F
from math import comb


def law_equal(N):
    """Z^2 * N takes integer values (2j-N)^2 with prob comb(N,j)/2^N; return sorted list of (value of Z^2 as Fraction, prob)."""
    d = {}
    for j in range(N + 1):
        v = F((2 * j - N) ** 2, N)
        d[v] = d.get(v, 0) + F(comb(N, j), 2 ** N)
    return sorted(d.items())


def law_two(k1, a, k2, b):
    """Z = (a*S1 + b*S2)/sqrt(k1 a^2 + k2 b^2), a,b positive integers; returns law of Z^2 and c_*^2."""
    var = k1 * a * a + k2 * b * b
    d = {}
    for i in range(k1 + 1):
        for j in range(k2 + 1):
            x = a * (2 * i - k1) + b * (2 * j - k2)
            v = F(x * x, var)
            d[v] = d.get(v, 0) + F(comb(k1, i) * comb(k2, j), 2 ** (k1 + k2))
    return sorted(d.items()), F(max(a, b) ** 2, var)


def tail_closed(law, theta):
    th2 = theta * theta
    return sum(p for v, p in law if v >= th2)


def scan(law, cstar2, name, best):
    # s >= 7/20; ordering: (z - s)/2 >= c_*  <=>  (z-s)^2 >= 4 c_*^2 and z >= s
    n = 0
    for si in range(35, 201):
        s = F(si, 100)
        for ri in list(range(0, 101, 2)) + [125, 150, 200, 300]:
            r = F(ri, 100)
            z = 1 / s + s * (1 - r) ** 2 / 2
            if z < s or (z - s) ** 2 < 4 * cstar2:
                continue
            y = 1 / s + s * (1 + r) ** 2 / 2
            w = 2 / s + s * r * r
            T = sum(tail_closed(law, th) for th in (s, z, y, w))
            n += 1
            if T > best[0]:
                best[0], best[1] = T, (name, str(s), str(r), float(cstar2) ** 0.5)
            if T > 1:
                print("COUNTEREXAMPLE", name, s, r, T)
    return n


def main():
    best = [F(0), None]
    total = 0
    for N in range(9, 25):
        total += scan(law_equal(N), F(1, N), "N=%d equal steps" % N, best)
    for (k1, a, k2, b) in [(8, 3, 9, 1), (9, 3, 4, 1), (6, 4, 10, 2), (5, 5, 12, 3), (10, 2, 8, 1), (7, 4, 6, 3), (4, 6, 14, 3), (9, 10, 1, 9)]:
        law, c2 = law_two(k1, a, k2, b)
        if c2 > F(347, 1000) ** 2:
            print("skip (c_* too large)", k1, a, k2, b, float(c2) ** 0.5)
            continue
        total += scan(law, c2, "two-level %dx%d + %dx%d" % (k1, a, k2, b), best)
    print("admissible (law, s, r) triples evaluated exactly:", total)
    print("max closed four-tail sum found: %s = %.6f at %s" % (best[0], float(best[0]), best[1]))
    print("RESULT", "no counterexample (max <= 1)" if best[0] <= 1 else "COUNTEREXAMPLE FOUND")


if __name__ == "__main__":
    main()
