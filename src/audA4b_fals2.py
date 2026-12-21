"""Auditor A4b, Stage 1: targeted EXACT-FINITE falsification of T4-inclusive.

The open-slab probability dips only when there are atoms exactly at +-sqrt2, i.e. when 2Q is a
perfect square r^2 and S = r is attained.  Enumerate two- and three-valued integer vectors with
16*max^2 <= Q and 2Q a perfect square, and compute Pr(S^2 < 2Q) exactly.

    python3 -m src.audA4b_fals2 two  AMAX NMAX
    python3 -m src.audA4b_fals2 three AMAX NMAX
"""
import sys
from fractions import Fraction as F
from math import isqrt, gcd
from src.audA4b_fals import counts, B
import os

SQUARE_ONLY = os.environ.get('A4B_NOSQ', '0') != '1'   # A4B_NOSQ=1: drop the '2Q is a square' filter


def ev(blocks):
    p = 1
    n = W = Q = 0
    for w, m in blocks:
        for _ in range(m):
            p += p << (B * w)
        n += m
        W += m * w
        Q += m * w * w
    c, o = counts(p, W, Q, n)
    return F(c, 2 ** n), F(o, 2 ** n)


def run(kind, AMAX, NMAX):
    T = F(75263587, 10 ** 8)
    best = (F(2), None)
    bestc = (F(2), None)
    rows = []
    cand = 0
    ev_n = 0
    if kind == "two":
        gen = ((a, b, 0) for a in range(1, AMAX + 1) for b in range(a + 1, AMAX + 1)
               if gcd(a, b) == 1)
    else:
        gen = ((a, b, c) for a in range(1, AMAX + 1) for b in range(a + 1, AMAX + 1)
               for c in range(b + 1, AMAX + 1) if gcd(gcd(a, b), c) == 1)
    for (a, b, c) in gen:
        mx = max(a, b, c)
        for k in range(1, NMAX):
            for m in range(1, NMAX - k + 1):
                rng = range(1, NMAX - k - m + 1) if c else (0,)
                for r in rng:
                    Q = k * a * a + m * b * b + r * c * c
                    cand += 1
                    if 16 * mx * mx > Q:
                        continue
                    s = isqrt(2 * Q)
                    if SQUARE_ONLY and s * s != 2 * Q:
                        continue
                    blocks = [(a, k), (b, m)] + ([(c, r)] if c else [])
                    pc, po = ev(blocks)
                    ev_n += 1
                    assert po >= T, ("COUNTEREXAMPLE", blocks, po)
                    assert pc >= T
                    if po < F(8, 10) or pc < F(8, 10):
                        rows.append((po, pc, blocks))
                    if pc < bestc[0]:
                        bestc = (pc, blocks)
                    if po < best[0]:
                        best = (po, blocks)
    rows.sort(key=lambda t: t[0])
    print(f"EXACT-FINITE: {kind}-valued vectors, values <= {AMAX}, length <= {NMAX}, coprime, "
          f"16*max^2 <= Q" + (", 2Q a perfect square" if SQUARE_ONLY else ""))
    print(f"candidates scanned {cand}, evaluated {ev_n}")
    print("lowest open-slab probabilities Pr(|Y| < sqrt2):")
    for po, pc, blocks in rows[:8]:
        print(f"   open {po.numerator}/{po.denominator} = {float(po):.8f}  closed {float(pc):.8f}  "
              f"(value,mult) = {blocks}")
    print(f"min closed-slab probability: {bestc[0].numerator}/{bestc[0].denominator} = "
          f"{float(bestc[0]):.8f} at (value,mult) = {bestc[1]}")
    print(f"none below 75263587/10^8 = {float(T):.8f} in either sense (asserted)")


if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
