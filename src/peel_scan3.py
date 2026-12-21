"""Exact falsification scan of the target on (K1, K2, c1, c2, c3, 1^k) (r = 3 peel), Task 4c.

    python3 -m src.peel_scan3 CMAX K2MAX DK KMAX

Box: 1 <= c3 <= c2 <= c1 <= CMAX, c1 <= K2 <= K2MAX, K2 <= K1 <= K2 + DK, 0 <= k <= KMAX.
Exact integer counts; Pr = C / 2^(k+5). Reports any Pr > 1/8, max Pr, #equalities.
"""
import sys
from math import comb, isqrt
from itertools import product
from fractions import Fraction as F


def main():
    CMAX, K2MAX, DK, KMAX = (int(x) for x in sys.argv[1:5])
    nvec, bad, eq, best = 0, [], 0, (F(0), None)
    for k in range(KMAX + 1):
        cum = [0] * (k + 2)
        for j in range(k + 1):
            cum[j + 1] = cum[j] + comb(k, j)
        tot = cum[k + 1]

        def ge(z):
            if z <= -k:
                return tot
            if z > k:
                return 0
            return cum[(k - z) // 2 + 1]
        for c1 in range(1, CMAX + 1):
            for c2 in range(1, c1 + 1):
                for c3 in range(1, c2 + 1):
                    ys = [a * c1 + b * c2 + c * c3 for a, b, c in product((1, -1), repeat=3)]
                    for K2 in range(c1, K2MAX + 1):
                        for K1 in range(K2, K2 + DK + 1):
                            N = K1 * K1 + K2 * K2 + c1 * c1 + c2 * c2 + c3 * c3 + k
                            m1 = isqrt(2 * N) + 1
                            ss = (K1 + K2, K1 - K2, K2 - K1, -K1 - K2)
                            C = sum(ge(m1 - s - y) for s in ss for y in ys)
                            nvec += 1
                            pr = F(C, 32 * tot)
                            if C > 4 * tot:
                                bad.append((K1, K2, c1, c2, c3, k, pr))
                            elif C == 4 * tot:
                                eq += 1
                            if pr > best[0]:
                                best = (pr, (K1, K2, c1, c2, c3, k))
        if k % 10 == 0:
            print(f"k={k} vectors {nvec} max {best}", flush=True)
    print("box", dict(CMAX=CMAX, K2MAX=K2MAX, DK=DK, KMAX=KMAX))
    print("vectors", nvec)
    print("COUNTEREXAMPLES (Pr > 1/8):", len(bad), bad[:10])
    print("max Pr", best[0], float(best[0]), "at", best[1])
    print("equality Pr = 1/8:", eq)


if __name__ == "__main__":
    main()
