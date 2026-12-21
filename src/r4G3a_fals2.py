"""Auditor R4-G3a: second claim-level falsification test of G3.1/G3.2, with thresholds ALIGNED to atoms.

EXACT-FINITE.  The closed four-tail sum is upper semicontinuous in the thresholds, so its supremum over (s, r) is reached with
thresholds sitting on atoms of Z.  Here s runs over the atoms of |Z| in [7/20, 2] (s^2 rational, s usually irrational), r over a
rational grid; all four thresholds are compared through their squares, which are rational:
    z^2 = (1 + s^2 (1-r)^2/2)^2 / s^2,  y^2 = (1 + s^2 (1+r)^2/2)^2 / s^2,  w^2 = (2 + s^2 r^2)^2 / s^2.
Admissibility: c_* <= 347/1000, s >= 7/20, and a_2 >= a_3, i.e. z - s >= 2 c_*.
Laws: N = 9..40 equal steps; two- and three-level integer step patterns.

    python3 -m src.r4G3a_fals2
"""
from fractions import Fraction as F
from math import comb
from itertools import product

CMAX2 = F(347, 1000) ** 2


def law_levels(levels):
    """levels = [(count, integer step)], Z = sum / sqrt(var). Returns sorted [(Z^2, prob)], c_*^2."""
    var = sum(k * a * a for k, a in levels)
    dist = {0: F(1)}
    for k, a in levels:
        new = {}
        for x, p in dist.items():
            for i in range(k + 1):
                xx = x + a * (2 * i - k)
                new[xx] = new.get(xx, 0) + p * F(comb(k, i), 2 ** k)
        dist = new
    d = {}
    for x, p in dist.items():
        v = F(x * x, var)
        d[v] = d.get(v, 0) + p
    assert sum(d.values()) == 1
    return sorted(d.items()), F(max(a for _, a in levels) ** 2, var)


def tails(law):
    """cumulative closed tails: list of (v, Pr(Z^2 >= v)) ascending in v."""
    out = []
    acc = F(0)
    for v, p in reversed(law):
        acc += p
        out.append((v, acc))
    out.reverse()
    return out


def tail_ge(cum, th2):
    # Pr(Z^2 >= th2): first entry with v >= th2
    lo, hi = 0, len(cum)
    while lo < hi:
        mid = (lo + hi) // 2
        if cum[mid][0] >= th2:
            hi = mid
        else:
            lo = mid + 1
    return cum[lo][1] if lo < len(cum) else F(0)


RGRID = [F(i, 100) for i in range(0, 101)] + [F(5, 4), F(3, 2), F(2), F(3)]


def scan(levels, best):
    law, c2 = law_levels(levels)
    if c2 > CMAX2:
        return 0
    cum = tails(law)
    n = 0
    for v, _ in law:
        if v < F(49, 400) or v > 4:
            continue
        s2 = v                                  # s on an atom
        for r in RGRID:
            A = 1 + s2 * (1 - r) ** 2 / 2
            if A - s2 < 0 or (A - s2) ** 2 < 4 * c2 * s2:
                continue
            Bq = 1 + s2 * (1 + r) ** 2 / 2
            Wq = 2 + s2 * r * r
            T = tail_ge(cum, s2) + tail_ge(cum, A * A / s2) + tail_ge(cum, Bq * Bq / s2) + tail_ge(cum, Wq * Wq / s2)
            n += 1
            if T > best[0]:
                best[0], best[1] = T, (levels, "s^2=%s" % s2, "r=%s" % r, "c_*=%.4f" % float(c2) ** 0.5)
            if T > 1:
                print("COUNTEREXAMPLE", levels, s2, r, T)
    return n


def main():
    best = [F(0), None]
    total = 0
    nlaws = 0
    for N in range(9, 41):
        total += scan([(N, 1)], best)
        nlaws += 1
    print("equal steps N=9..40: best so far %s = %.6f at %s" % (best[0], float(best[0]), best[1]), flush=True)
    for k1, k2 in product(range(1, 13), range(1, 25)):
        for a, b in ((2, 1), (3, 1), (3, 2), (4, 3), (5, 4), (5, 3), (4, 1)):
            n = scan([(k1, a), (k2, b)], best)
            if n:
                nlaws += 1
            total += n
    print("two-level laws done: best so far %s = %.6f at %s" % (best[0], float(best[0]), best[1]), flush=True)
    for k1, k2, k3 in product(range(1, 9), range(1, 9), range(1, 13)):
        for a, b, c in ((3, 2, 1), (4, 2, 1), (4, 3, 2), (5, 4, 3)):
            n = scan([(k1, a), (k2, b), (k3, c)], best)
            if n:
                nlaws += 1
            total += n
    print("admissible laws:", nlaws, " admissible (law, s on atom, r) triples evaluated exactly:", total)
    print("max closed four-tail sum found: %s = %.6f at %s" % (best[0], float(best[0]), best[1]))
    print("RESULT", "no counterexample (max <= 1)" if best[0] <= 1 else "COUNTEREXAMPLE FOUND")


if __name__ == "__main__":
    main()
