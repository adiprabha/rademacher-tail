"""Exact falsification scan of the target on (K1, K2, c1, c2, 1^k), r = 2 peel (Task 4c).

    python3 -m src.peel_scan CMAX K2MAX DK KMAX

Box: 1 <= c2 <= c1 <= CMAX, c1 <= K2 <= K2MAX, K2 <= K1 <= K2 + DK, 0 <= k <= KMAX.
For each vector computes exactly C = #{signs: X > sqrt(2N)} (integers), Pr = C / 2^(k+4).
Reports max Pr, number of exact equalities Pr = 1/8, any Pr > 1/8 (COUNTEREXAMPLE),
and the 'pair split' diagnostic: with A(y) = sum_i Pr(U > t_i - y) (U = B_k),
is A(c1+c2) + A(-c1-c2) <= 1 and A(c1-c2) + A(c2-c1) <= 1 separately?
"""
import sys
from math import comb, isqrt
from fractions import Fraction as F


def main():
    CMAX, K2MAX, DK, KMAX = (int(x) for x in sys.argv[1:5])
    nvec = 0
    best = (F(0), None)
    eq = []
    bad = []
    split_fail = {'plus': 0, 'minus': 0}
    split_ex = {}
    for k in range(KMAX + 1):
        # suf[j] = # sign vectors of B_k with value >= z, as function of z via helper
        cum = [0] * (k + 2)          # cum[i] = sum_{j < i} C(k,j)  (j = # of minus signs)
        for j in range(k + 1):
            cum[j + 1] = cum[j] + comb(k, j)
        tot = cum[k + 1]

        def ge(z):                   # #{B_k >= z}: k-2j >= z <=> j <= (k-z)/2
            if z <= -k:
                return tot
            if z > k:
                return 0
            return cum[(k - z) // 2 + 1]
        for c1 in range(1, CMAX + 1):
            for c2 in range(1, c1 + 1):
                ys = (c1 + c2, c1 - c2, c2 - c1, -c1 - c2)
                for K2 in range(c1, K2MAX + 1):
                    for K1 in range(K2, K2 + DK + 1):
                        N = K1 * K1 + K2 * K2 + c1 * c1 + c2 * c2 + k
                        m1 = isqrt(2 * N) + 1
                        ss = (K1 + K2, K1 - K2, K2 - K1, -K1 - K2)
                        A = [sum(ge(m1 - s - y) for s in ss) for y in ys]
                        C = sum(A)
                        nvec += 1
                        # Pr = C / (4 tot) / 4 ; compare 2C vs ... Pr > 1/8 <=> C > 2 tot
                        if C > 2 * tot:
                            bad.append((K1, K2, c1, c2, k, F(C, 16 * tot)))
                        elif C == 2 * tot:
                            eq.append((K1, K2, c1, c2, k))
                        pr = F(C, 16 * tot)
                        if pr > best[0]:
                            best = (pr, (K1, K2, c1, c2, k))
                        if A[0] + A[3] > tot:
                            split_fail['plus'] += 1
                            split_ex.setdefault('plus', (K1, K2, c1, c2, k, F(A[0] + A[3], tot)))
                        if A[1] + A[2] > tot:
                            split_fail['minus'] += 1
                            split_ex.setdefault('minus', (K1, K2, c1, c2, k, F(A[1] + A[2], tot)))
        if k % 10 == 0:
            print(f"k={k} done, vectors so far {nvec}, max Pr {best[0]} at {best[1]}", flush=True)
    print("box", dict(CMAX=CMAX, K2MAX=K2MAX, DK=DK, KMAX=KMAX))
    print("vectors", nvec)
    print("COUNTEREXAMPLES (Pr > 1/8):", len(bad), bad[:10])
    print("max Pr", best[0], float(best[0]), "at", best[1])
    print("equality Pr = 1/8:", len(eq))
    eqc2 = [e for e in eq if e[3] >= 2]
    print("equality with c2 >= 2:", len(eqc2), eqc2[:40])
    print("pair-split failures (diagnostic only)", split_fail, split_ex)


if __name__ == "__main__":
    main()
