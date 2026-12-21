"""Auditor B exact cross-check of (L1) Q >= r L and (L2) the p = 0 branch of S.

Run from repo root:  python3 -m src.audit_QrL [MAXW] [MAXK]
All weight lists: nonincreasing positive integers <= MAXW, length 1..MAXK.
Exact integer / Fraction arithmetic only.
"""
import sys
from fractions import Fraction
from itertools import combinations_with_replacement


def distribution(ws):
    """dict: value of sum s_i w_i -> number of sign vectors (out of 2^k)."""
    d = {0: 1}
    for w in ws:
        nd = {}
        for v, c in d.items():
            nd[v + w] = nd.get(v + w, 0) + c
            nd[v - w] = nd.get(v - w, 0) + c
        d = nd
    return d


def main():
    maxw = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    maxk = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    GRID = 64  # h = r*j/GRID, j = 1..GRID (j = GRID is the boundary h = r)
    n_lists = n_h = 0
    eq_cases = []
    fails = []
    for k in range(1, maxk + 1):
        for comb in combinations_with_replacement(range(maxw, 0, -1), k):
            ws = comb  # nonincreasing
            n_lists += 1
            d = distribution(ws)
            absd = {}
            for v, c in d.items():
                absd[abs(v)] = absd.get(abs(v), 0) + c
            r = min(absd)
            L = sum(ws)
            Q = sum(w * w for w in ws)
            m = max(ws)
            assert max(absd) == L
            # L1
            if Q < r * L:
                fails.append(("L1", ws, r, L, Q))
            if Q == r * L:
                eq_cases.append(ws)
                # predicted: all equal, odd count
                if not (len(set(ws)) == 1 and k % 2 == 1):
                    fails.append(("L1-eq-unpredicted", ws))
            elif len(set(ws)) == 1 and k % 2 == 1:
                fails.append(("L1-eq-predicted-missing", ws))
            if r == 0:
                continue
            tot = 2 ** k
            vals = sorted(absd.items())

            def H(x):  # count of |R| > x
                return sum(c for v, c in vals if v > x)

            for j in range(1, GRID + 1):
                h = Fraction(r * j, GRID)
                n_h += 1
                p = sum(c for v, c in vals if v <= h)
                if j < GRID and p != 0:
                    fails.append(("L2-p-nonzero-below-r", ws, h))
                if j == GRID and p == 0:
                    fails.append(("L2-p-zero-at-r", ws))
                A = max(h + 2 * m, Fraction(Q) / h)
                B = max(h + 2 * m, Fraction(Q) / h + h / 2)
                C = max(h + 4 * m, 2 * Fraction(Q) / h)
                if j < GRID and not (Fraction(Q) / h > L):
                    fails.append(("L2-Q/h<=L", ws, h))
                rhs = H(A) + H(B) + H(C)
                if rhs != 0:
                    fails.append(("L2-rhs-nonzero", ws, h, rhs))
                if not (p >= rhs):
                    fails.append(("L2-S-fails", ws, h))
    print(f"range: weights 1..{maxw}, length 1..{maxk}, nonincreasing; h-grid r*j/{GRID}, j=1..{GRID}")
    print(f"lists checked: {n_lists}; (list,h) pairs with r>0 checked: {n_h}")
    print(f"L1 equality cases: {len(eq_cases)}")
    for e in eq_cases:
        print("  eq", e)
    print(f"failures: {len(fails)}")
    for f in fails[:50]:
        print("  FAIL", f)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
