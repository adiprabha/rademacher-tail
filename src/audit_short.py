"""Auditor E exact cross-check for P1 (C-0005), the n<=5 corollary, and P3 (C-0008).

Run from repo root:  python3 -m src.audit_short
Exact integer arithmetic only. Integer weights w (nonincreasing, positive), N2 = sum w^2.
Unit-scale hypothesis  sum|a| <= sqrt2 + 2 a1  <=>  L - 2 w1 <= sqrt(2 N2).
"""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb

from src import poly


def hyp(ws):
    d = sum(ws) - 2 * ws[0]
    return d <= 0 or d * d <= 2 * sum(w * w for w in ws)


def tails(ws):
    """Exact (G1, G2) of the one-step reduction, integer scale."""
    w1, rest = ws[0], list(ws[1:])
    n2 = sum(w * w for w in ws)
    c = poly.subset_counts(rest)
    tot = sum(c)
    big = len(c) - 1
    g1 = g2 = 0
    for j, cnt in enumerate(c):
        r = abs(big - 2 * j)
        if (r + w1) ** 2 > 2 * n2:            # |R| > sqrt2 N - w1
            g1 += cnt
        if r - w1 > 0 and (r - w1) ** 2 > 2 * n2:  # |R| > sqrt2 N + w1
            g2 += cnt
    return Fraction(g1, tot), Fraction(g2, tot)


def lists(maxw, maxlen):
    for n in range(1, maxlen + 1):
        for c in combinations_with_replacement(range(maxw, 0, -1), n):
            yield list(c)


def p1():
    tested = bad = 0
    worst = (Fraction(0), None)
    for ws in lists(7, 7):
        if not hyp(ws):
            continue
        tested += 1
        f, _ = poly.fractions(ws)
        g1, g2 = tails(ws)
        assert f == (g1 + g2) / 4, ws          # one-step reduction, exact
        if f > Fraction(1, 8) or g2 != 0 or g1 > Fraction(1, 2):
            bad += 1
            print("P1 VIOLATION", ws, f, g1, g2)
        if f > worst[0]:
            worst = (f, ws)
    print(f"P1: lists entries<=7 len<=7 satisfying hyp: {tested}; violations: {bad}; "
          f"max strict fraction {worst[0]} at {worst[1]}")


def corollary():
    tested = nothyp = bad = eq = 0
    for ws in lists(12, 5):
        tested += 1
        if not hyp(ws):
            nothyp += 1
            print("COROLLARY: hypothesis fails", ws)
        f, _ = poly.fractions(ws)
        if f > Fraction(1, 8):
            bad += 1
            print("COROLLARY VIOLATION", ws, f)
        eq += f == Fraction(1, 8)
    print(f"n<=5: lists entries<=12 len<=5: {tested}; hyp fails: {nothyp}; "
          f"fraction>1/8: {bad}; fraction==1/8: {eq}")
    # sharpness: flat n=6 violates hyp
    print("n=6 flat [1]*6 hyp:", hyp([1] * 6), "fraction:", poly.fractions([1] * 6)[0])


def p3_binom(a, m):
    """Strict hit count for (a,a,1^m) by the case split on the two big signs."""
    b = 2 * (2 * a * a + m)
    hits = 0
    for k in range(m + 1):          # T = m - 2k, C(m,k) ways
        t = m - 2 * k
        for y in (2 * a + t, t, t, -2 * a + t):
            if y > 0 and y * y > b:
                hits += comb(m, k)
    return hits


def p3():
    mism = 0
    eq_set = []
    claim_bad = []
    for a in range(1, 51):
        for m in range(0, 2 * a + 4):
            h = p3_binom(a, m)
            s, _, tot = poly.hit_counts([a, a] + [1] * m)
            assert tot == 2 ** (m + 2)
            if h != s:
                mism += 1
                print("P3 MISMATCH", a, m, h, s)
            is_eq = 8 * s == tot
            predicted = (m % 2 == 1 and m <= 2 * a)
            if is_eq != predicted:
                claim_bad.append((a, m, Fraction(s, tot)))
            if is_eq and m > 2 * a:
                eq_set.append((a, m))
            if 8 * s > tot:
                print("P3 ABOVE 1/8", a, m, Fraction(s, tot))
    print(f"P3: a<=50, 0<=m<=2a+3: binom/poly mismatches {mism}; "
          f"cases where (fraction==1/8) != (m odd and m<=2a): {len(claim_bad)} {claim_bad[:5]}")
    # extended range, binomial only
    ext_eq = []
    ext_max = (Fraction(0), None)
    for a in range(1, 21):
        for m in range(2 * a + 1, 401):
            f = Fraction(p3_binom(a, m), 2 ** (m + 2))
            if f >= Fraction(1, 8):
                ext_eq.append((a, m, f))
            if f > ext_max[0]:
                ext_max = (f, (a, m))
    print(f"P3 extended a<=20, 2a+1<=m<=400: fraction>=1/8 cases: {ext_eq}; "
          f"max fraction {float(ext_max[0]):.6f} at {ext_max[1]}")


if __name__ == "__main__":
    p1()
    corollary()
    p3()
