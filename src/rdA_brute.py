"""Auditor X: independent brute force of statement (A) (no reformulation).

For k <= KMAX, 1 <= K3 <= K2 <= K1 <= KBOUND: count sign vectors of (e1,e2,e3,S) with
X = K1e1+K2e2+K3e3+S > sqrt(2) N  (integer test X > 0 and X^2 > 2N^2), compare 8*count with 2^(k+3)... i.e.
check count*8 <= 2^(k+3), and equality <=> s < dist(K3, {-k,...,k step 2}) tested as 2N^2 < (K1+K2+dist)^2.
usage: python3 -m src.rdA_brute KMAX KBOUND
"""
import sys
from math import comb


def main(kmax, kb):
    bad = 0
    n = 0
    neq = 0
    for k in range(kmax + 1):
        pm = [(comb(k, i), 2 * i - k) for i in range(k + 1)]
        for K1 in range(1, kb + 1):
            for K2 in range(1, K1 + 1):
                for K3 in range(1, K2 + 1):
                    N2 = K1 * K1 + K2 * K2 + K3 * K3 + k
                    cnt = 0
                    for e1 in (1, -1):
                        for e2 in (1, -1):
                            for e3 in (1, -1):
                                b = e1 * K1 + e2 * K2 + e3 * K3
                                for w, x in pm:
                                    X = b + x
                                    if X > 0 and X * X > 2 * N2:
                                        cnt += w
                    tot = 1 << (k + 3)
                    lhs_eq = (8 * cnt == tot)
                    if 8 * cnt > tot:
                        bad += 1
                        print("VIOLATION", k, K1, K2, K3, cnt, flush=True)
                    if K3 > k:
                        dist = K3 - k
                    else:
                        dist = 0 if (K3 - k) % 2 == 0 else 1
                    crit = 2 * N2 < (K1 + K2 + dist) ** 2
                    if crit != lhs_eq:
                        bad += 1
                        print("EQ-MISMATCH", k, K1, K2, K3, cnt, crit, flush=True)
                    n += 1
                    neq += lhs_eq
    print("DONE kmax", kmax, "kbound", kb, "instances", n, "equality", neq, "bad", bad)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
