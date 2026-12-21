"""Auditor B3: exact Pr for (a, b, 1^k) with large k via binomials (v >= 10 regime).
Pr(S > sqrt(2 S2)) decided by S > 0 and S^2 > 2 S2 (integers). Reports max over
the family restricted to the T3 hypothesis (n >= 3 or v >= 10)."""
import sys
from fractions import Fraction
from math import comb, isqrt
from src.audB3_fals import classify


def pr(a, b, k):
    S2 = a * a + b * b + k
    tot = 0
    for s1 in (a, -a):
        for s2 in (b, -b):
            base = s1 + s2
            # R = k - 2j, j = number of minus signs
            for j in range(k + 1):
                s = base + k - 2 * j
                if s <= 0:
                    break
                if s * s > 2 * S2:
                    tot += comb(k, j)
    return Fraction(tot, 4 * 2 ** k)


def main():
    A = int(sys.argv[1])
    best = (Fraction(0), None)
    bestv = (Fraction(0), None)
    eq = []
    cnt = 0
    for a in range(1, A + 1):
        for b in (a, a - 1, max(1, a - 3), max(1, a // 2)):
            kmax = min(int(0.5 * a * a) + 10, 3000)
            for k in range(1, kmax + 1, 1 if a <= 30 else 7):
                w = [a, b] + [1] * k
                hpos, n, vbig = classify(w)
                if not hpos or not (n >= 3 or vbig):
                    continue
                cnt += 1
                p = pr(a, b, k)
                if vbig and p > bestv[0]:
                    bestv = (p, (a, b, k, n))
                if p > best[0]:
                    best = (p, (a, b, k, n, vbig))
                if p > Fraction(1, 8):
                    print("COUNTEREXAMPLE", a, b, k, p)
                if p == Fraction(1, 8):
                    eq.append((a, b, k, n, vbig))
    print("tested", cnt, "max", best, float(best[0]))
    print("max over v>=10 only", bestv, float(bestv[0]))
    print("equality cases", len(eq), "with v>=10:", [e for e in eq if e[4]][:30])


if __name__ == "__main__":
    main()
