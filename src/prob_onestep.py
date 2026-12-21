"""Probability-role check of the one-step (largest weight) reduction.

For integer weights w (nonincreasing, w[0] = max), W2 = sum w^2, a = w[0]/W,
R = sum_{i>=1} w_i e_i / W.  Exact identity to test:
    Pr(S > sqrt2) = (G1 + G2)/4,  G1 = Pr(|R| > sqrt2 - a), G2 = Pr(|R| > sqrt2 + a).
Target <=> G1 + G2 <= 1/2.  All comparisons exact on integers.
Usage: python3 -m src.prob_onestep K L M   (all lists entries 1..K, length<=L;
       families (A,B,C,1^m), (A,B,1^m), (A,1^m) with A,B,C<=M, m<=3M)
"""
import sys
import hashlib
from fractions import Fraction
from itertools import combinations_with_replacement

from src import poly
from src import enum as sign_enum


def onestep(w):
    w = [int(x) for x in w]
    w1, res = w[0], w[1:]
    W2 = sum(x * x for x in w)
    c = poly.subset_counts(res)
    V = len(c) - 1
    tot = sum(c)
    g1 = g2 = 0
    for j, cj in enumerate(c):
        r = abs(V - 2 * j)
        if (r + w1) ** 2 > 2 * W2:
            g1 += cj
        if r - w1 > 0 and (r - w1) ** 2 > 2 * W2:
            g2 += cj
    return Fraction(g1, tot), Fraction(g2, tot), Fraction(sum(res), 1), W2


def lists(K, L, M):
    for n in range(1, L + 1):
        for combo in combinations_with_replacement(range(K, 0, -1), n):
            yield combo
    for A in range(1, M + 1):
        for m in range(0, 3 * M + 1):
            yield (A,) + (1,) * m
            for B in range(1, A + 1):
                yield (A, B) + (1,) * m
                for C in range(1, B + 1):
                    yield (A, B, C) + (1,) * m


def main():
    K, L, M = map(int, sys.argv[1:4])
    h = hashlib.sha256()
    n_lists = 0
    best = (Fraction(-1), None)
    best_g1 = (Fraction(-1), None)
    best_g1_when_g2 = (Fraction(-1), None)
    best_g2 = (Fraction(-1), None)
    eq = []
    covered = 0
    mism = 0
    hard = 0
    best_hard = (Fraction(-1), None)
    for w in lists(K, L, M):
        n_lists += 1
        g1, g2, l1res, W2 = onestep(w)
        tot = g1 + g2
        # cross-check identity with independent enumerator on small n
        if len(w) <= 9:
            s, _, N = sign_enum.hit_counts(w)
            if Fraction(s, N) != tot / 4:
                mism += 1
        h.update(("%s:%s:%s\n" % (",".join(map(str, w)), g1, g2)).encode())
        if tot > best[0]:
            best = (tot, w)
        if g1 > best_g1[0]:
            best_g1 = (g1, w)
        if g2 > 0 and g1 > best_g1_when_g2[0]:
            best_g1_when_g2 = (g1, w)
        if g2 > best_g2[0]:
            best_g2 = (g2, w)
        if g2 == 0:
            covered += 1
        if g2 > 0 and g1 > Fraction(1, 4):
            hard += 1
            if tot > best_hard[0]:
                best_hard = (tot, g1, g2, w)
        if tot == Fraction(1, 2) and g2 > 0:
            eq.append(w)
    print("lists:", n_lists, "identity mismatches (n<=9):", mism)
    print("max G1+G2 (target iff <=1/2):", best)
    print("max G1:", best_g1)
    print("max G1 among G2>0:", best_g1_when_g2)
    print("max G2:", best_g2)
    print("lists with G2 = 0 (covered by Thm B):", covered)
    print("equality G1+G2=1/2 with G2>0 (first 20):", len(eq), eq[:20])
    print("hard regime G1>1/4 and G2>0: count", hard, "max (G1+G2, G1, G2, w):", best_hard)
    print("sha256:", h.hexdigest())


if __name__ == "__main__":
    main()
