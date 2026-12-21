"""Block lists (a1^i1, ..., ar^ir, 1^m): big part convolved exactly, tail of m ones
counted via binomial prefix sums. Exact Python ints.
Usage: python3 -m src.cons_blocks VMAX MULTMAX R MMAX
  big values: R distinct integers in 2..VMAX (R=1,2,3), each multiplicity 1..MULTMAX,
  tail m = 0..MMAX ones.
Prints disproofs, equality count (primitive, n>=4 listed up to 60) and top near misses."""
import hashlib
import heapq
from fractions import Fraction
import sys
from itertools import combinations, product
from math import comb, isqrt


def big_dist(blocks):
    d = {0: 1}
    for a, mlt in blocks:
        nd = {}
        for y, c in d.items():
            for k in range(mlt + 1):
                z = y + a * (mlt - 2 * k)
                nd[z] = nd.get(z, 0) + c * comb(mlt, k)
        d = nd
    return d


def main():
    VMAX, MULTMAX, R, MMAX = map(int, sys.argv[1:5])
    # binomial prefix rows P[m][t] = sum_{k<=t} C(m,k), t=0..m
    P = []
    for m in range(MMAX + 1):
        row, s = [], 0
        for k in range(m + 1):
            s += comb(m, k)
            row.append(s)
        P.append(row)
    hits, eqs, top = [], [], []
    configs = 0
    for vals in combinations(range(VMAX, 1, -1), R):
        for mults in product(range(1, MULTMAX + 1), repeat=R):
            blocks = list(zip(vals, mults))
            d = sorted(big_dist(blocks).items())
            nb = sum(mults)
            Q = sum(a * a * u for a, u in blocks)
            for m in range(MMAX + 1):
                configs += 1
                n = nb + m
                T = isqrt(2 * (Q + m)) + 1
                cnt = 0
                row = P[m]
                for y, c in d:
                    t = (y + m - T) // 2  # need k <= t
                    if t < 0:
                        continue
                    cnt += c * (row[t] if t < m else row[m])
                ex = 8 * cnt - (1 << n)
                key = (tuple(blocks), m)
                if ex > 0:
                    hits.append((key, cnt))
                elif ex == 0:
                    eqs.append((key, cnt))
                else:
                    # ratio 8cnt/2^n ; keep top 20 by exact compare
                    r = Fraction(8 * cnt, 1 << n)
                    if len(top) < 20:
                        heapq.heappush(top, (r, n, key, cnt))
                    elif r > top[0][0]:
                        heapq.heapreplace(top, (r, n, key, cnt))
    h = hashlib.sha256()
    print("VMAX=%d MULTMAX=%d R=%d MMAX=%d configs=%d" % (VMAX, MULTMAX, R, MMAX, configs))
    print("DISPROOFS:", len(hits))
    for k, c in hits:
        print("  HIT", k, c)
        h.update(("H%s:%d\n" % (k, c)).encode())
    from math import gcd
    prim = []
    for (blocks, m), c in eqs:
        g = 1 if m else 0
        for a, _ in blocks:
            g = gcd(g, a)
        if g == 1:
            prim.append(((blocks, m), c))
    print("EQUALITY primitive:", len(prim), "(all incl. nonprimitive: %d)" % len(eqs))
    big_n = [e for e in prim if sum(u for _, u in e[0][0]) + e[0][1] >= 12]
    print("  with n>=12:", len(big_n))
    for k, c in big_n[:60]:
        print("  EQ", k, "n=%d" % (sum(u for _, u in k[0]) + k[1]), c)
    for k, c in prim:
        h.update(("E%s:%d\n" % (k, c)).encode())
    top = sorted(top, reverse=True)
    print("TOP near misses:")
    for _, n, k, cnt in top:
        print("  %s n=%d %s c=%d" % (float(Fraction(8 * cnt, 1 << n)), n, k, cnt))
        h.update(("T%s:%d\n" % (k, cnt)).encode())
    print("digest", h.hexdigest())


if __name__ == "__main__":
    main()
