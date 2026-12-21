"""Exhaustive DFS over nonincreasing positive integer lists, entries <= M, length <= L.
Usage: python3 -m src.cons_exh M L [first_lo first_hi]  (first entry restricted to range)
Prints disproofs, all primitive equality cases (gcd 1), top-15 near misses (by 8c/2^n),
and a sha256 over the (list, count) table of hits/equalities/top."""
import hashlib
import heapq
import sys
from fractions import Fraction
from math import gcd, isqrt

import numpy as np


def main():
    M, L = int(sys.argv[1]), int(sys.argv[2])
    lo, hi = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, M)
    nodes = 0
    hits, eqs, top = [], [], []

    def visit(w, c, W, Q):
        nonlocal nodes
        nodes += 1
        n = len(w)
        T = isqrt(2 * Q) + 1
        cnt = int(c[: (W - T) // 2 + 1].sum()) if W >= T else 0
        ex = 8 * cnt - (1 << n)
        g = 0
        for a in w:
            g = gcd(g, a)
        if g == 1:
            if ex > 0:
                hits.append((tuple(w), cnt))
            elif ex == 0:
                eqs.append((tuple(w), cnt))
            else:
                r = Fraction(8 * cnt, 1 << n)
                item = (r, tuple(w), cnt)
                if len(top) < 15:
                    heapq.heappush(top, item)
                elif r > top[0][0]:
                    heapq.heapreplace(top, item)
        if n == L:
            return
        for a in range(w[-1], 0, -1):
            nc = np.zeros(len(c) + a, dtype=np.int64)
            nc[: len(c)] += c
            nc[a:] += c
            w.append(a)
            visit(w, nc, W + a, Q + a * a)
            w.pop()

    for a in range(hi, lo - 1, -1):
        c = np.zeros(a + 1, dtype=np.int64)
        c[0] = 1
        c[a] = 1
        visit([a], c, a, a * a)
    h = hashlib.sha256()
    print("M=%d L=%d first in [%d,%d] nodes=%d" % (M, L, lo, hi, nodes))
    print("DISPROOFS:", len(hits))
    for w, c in hits:
        print("  HIT", list(w), c)
        h.update(("H%s:%d\n" % (w, c)).encode())
    print("EQUALITY (primitive) count:", len(eqs))
    byn = {}
    for w, c in eqs:
        byn[len(w)] = byn.get(len(w), 0) + 1
    print("  by n:", sorted(byn.items()))
    he = hashlib.sha256()
    fn = "logs/cons_eq_M%d_L%d_%d_%d.txt" % (M, L, lo, hi)
    with open(fn, "w") as f:
        for w, c in eqs:
            line = "%s %d\n" % (",".join(map(str, w)), c)
            f.write(line)
            he.update(line.encode())
    h.update(he.hexdigest().encode())
    print("  full list in", fn, "sha256", he.hexdigest())
    for w, c in [e for e in eqs if len(e[0]) >= 7][:25]:
        print("  EQ(n>=7 sample)", list(w), c)
    print("TOP near misses (8c/2^n):")
    for r, w, c in sorted(top, reverse=True):
        print("  %s %s c=%d" % (r, list(w), c))
        h.update(("T%s:%d\n" % (w, c)).encode())
    print("digest", h.hexdigest())


if __name__ == "__main__":
    main()
