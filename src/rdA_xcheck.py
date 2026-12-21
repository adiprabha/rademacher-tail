"""Auditor X: cross-check the reformulation 8*Pr = 1 - Q + R (rdA_fin formulas) against direct sign enumeration.
usage: python3 -m src.rdA_xcheck KMAX KBOUND"""
import sys
from math import comb, isqrt


def main(kmax, kb):
    bad = n = 0
    for k in range(kmax + 1):
        D = 1 << k
        pm = [(comb(k, i), 2 * i - k) for i in range(k + 1)]
        G = lambda x: sum(w for w, y in pm if y >= x)
        for K1 in range(1, kb + 1):
            for K2 in range(1, K1 + 1):
                for c in range(1, K2 + 1):
                    M = 2 * (K1 * K1 + K2 * K2 + c * c + k)
                    cnt = sum(w for e1 in (1, -1) for e2 in (1, -1) for e3 in (1, -1) for w, x in pm
                              if e1 * K1 + e2 * K2 + e3 * c + x > 0 and (e1 * K1 + e2 * K2 + e3 * c + x) ** 2 > M)
                    r = isqrt(M)
                    Ls = [K1 - K2 + c, K1 - K2 - c, -K1 + K2 + c, -K1 + K2 - c, -K1 - K2 + c, -K1 - K2 - c]
                    R = sum(G(r + 1 - L) for L in Ls)
                    hi, lo = r - K1 - K2 - c, -(r - K1 - K2 + c)
                    Q = G(lo) - G(hi + 1) if hi >= lo else 0
                    n += 1
                    if cnt != D - Q + R:
                        bad += 1
                        print("MISMATCH", k, K1, K2, c, cnt, D - Q + R)
    print("DONE", "instances", n, "mismatches", bad)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
