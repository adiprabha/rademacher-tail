"""Auditor CVB: exact finite falsification scan for (M) on integer vectors (irrational h handled by exact squaring).

For every sorted positive integer vector a_1>=...>=a_N (N in the given range, entries <= M) with n = 0
(a_3 <= h, h = sqrt(2 S) - a_1 - a_2, S = sum a_i^2) and 1/4 <= v <= 10 (v = Q/h^2, Q = sum_{i>=3} a_i^2):
four-tail sum S4 = 8 * Pr(a.eps > sqrt(2 S)) (identity C-0013; exact count of sign patterns).
(M) with eps = 3/10^6 requires S4 <= 1 - eps; S4 is a multiple of 2^(3-N), so for N <= 21 this is S4 < 1.
Integer comparisons only.  Usage: python3 -m src.r6CVB_scan NMIN NMAX M
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import isqrt


def le_sqrt(x, y):
    """x <= sqrt(y) for integer/Fraction x, y >= 0"""
    return x <= 0 or x * x <= y


def main():
    nmin, nmax, M = (int(x) for x in sys.argv[1:4])
    eps = Fr(3, 10 ** 6)
    tot = 0; inM = 0; worst = Fr(0); wv = None; viol = 0; bnd = {'a3=h': 0, 'v=1/4': 0, 'v=10': 0}
    for N in range(nmin, nmax + 1):
        for c in combinations_with_replacement(range(M, 0, -1), N):
            tot += 1
            S = sum(x * x for x in c); p = c[0] + c[1]; Q = S - c[0] ** 2 - c[1] ** 2
            # n = 0  <=>  a_3 <= h  <=>  a1+a2+a3 <= sqrt(2S)
            if not le_sqrt(p + c[2], 2 * S): continue
            # h > 0 automatically (N >= 3).  v >= 1/4 <=> h <= 2 sqrt(Q) <=> sqrt(2S) <= p + 2 sqrt Q
            X = 2 * S - p * p - 4 * Q                      # 2S <= p^2 + 4Q + 4p sqrt(Q)  <=>  X <= 4p sqrt(Q)
            if not (X <= 0 or X * X <= 16 * p * p * Q): continue
            # v <= 10 <=> Q <= 10 h^2 <=> p + sqrt(Q/10) <= sqrt(2S) <=> 2p sqrt(Q/10) <= 2S - p^2 - Q/10 =: Y
            Y = Fr(2 * S - p * p) - Fr(Q, 10)
            if not (Y >= 0 and Fr(4 * p * p * Q, 10) <= Y * Y): continue
            inM += 1
            if (p + c[2]) ** 2 == 2 * S: bnd['a3=h'] += 1
            if X > 0 and X * X == 16 * p * p * Q: bnd['v=1/4'] += 1
            if Fr(4 * p * p * Q, 10) == Y * Y: bnd['v=10'] += 1
            # exact count of patterns with a.eps > sqrt(2S)
            tw = sum(c); cnt = [0] * (2 * tw + 1); cnt[tw] = 1
            for x in c:
                new = [0] * (2 * tw + 1)
                for s, k in enumerate(cnt):
                    if k: new[s + x] += k; new[s - x] += k
                cnt = new
            thr = isqrt(2 * S)                             # a.eps > sqrt(2S) <=> integer sum >= thr+1
            wins = sum(cnt[tw + thr + 1:])
            s4 = Fr(8 * wins, 2 ** N)
            if s4 > 1 - eps: viol += 1; print('VIOLATION', c, s4)
            if s4 > worst: worst, wv = s4, c
    print('N=%d..%d entries<=%d: vectors=%d in_(M)_domain=%d violations=%d boundary=%s worst S4=%s (%.6f) at %s' % (
        nmin, nmax, M, tot, inM, viol, bnd, worst, float(worst), wv))


if __name__ == '__main__':
    main()
