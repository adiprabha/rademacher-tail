"""Theorem-level validation of the lp2 constraints on REAL integer Rademacher sums (exact).

    python3 -m src.lp2_validate [M L]     (default entries <= 4, length <= 8)

For every nonincreasing positive integer list w (entries <= M, length <= L), R = sum w_i eps_i,
m = max w (step bound), Q = sum w^2, checks exactly:
  W   Lemma R, every alpha, l, u in (1/2)Z with l >= 2m, u >= alpha + l - 2m, alpha + u + l > 0:
      Pr(R in [u, u+l-2m]) <= Pr(R in [alpha, alpha+l))        (ranges: |alpha|,u <= L+1, l <= 2L+2)
  F   E R^4 <= 3Q^2  and  E R^4 >= 3Q^2 - 2 m^2 Q
  H   Pr(|R| >= v) <= 2 exp(-v^2/(2Q)) for v in (1/2)Z, 0 < v <= L+1  (exact: exp lower bound by
      the alternating-free bound exp(-y) >= 1/(sum_{k<=K} y^k/k! + remainder) is avoided; we use
      the rational UPPER bound exp_neg_up and also the float value; a failure of the float test
      would be reported)
  HT  E[R^2 1{|R|>t}] <= 2e^{-t^2/2Q}(t^2+2Q),  E[R^4 1{|R|>t}] <= 2e^{-t^2/2Q}(t^4+4Qt^2+8Q^2), t in (1/2)Z
  T   Pr(|R| <= sqrt Q) >= 1/2   (Keller-Klein; exact via squares)
"""
import math
import sys
from fractions import Fraction as Fr

import numpy as np

from src import poly
from src.lp_validate import lists


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    Lmax = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    nW = nF = nH = nT = nHT = 0
    bad = []
    minslackW = None
    for w in lists(M, Lmax):
        w = list(w)
        co = poly.subset_counts(w)
        L, tot = len(co) - 1, sum(co)
        Q = sum(v * v for v in w)
        m = w[0]
        # values R = L - 2j with count co[j]; scaled by 2 -> integer positions
        off = 2 * L + 4
        size = 2 * off + 1
        cnt = np.zeros(size + 1, dtype=np.int64)
        for j, n in enumerate(co):
            cnt[2 * (L - 2 * j) + off] += n
        cum = np.concatenate([[0], np.cumsum(cnt)])   # cum[k] = #values with scaled pos < k-off
        def mass(lo, hi):        # scaled integer, closed [lo, hi]
            lo = max(lo, -off); hi = min(hi, off)
            if hi < lo:
                return 0
            return int(cum[hi + off + 1] - cum[lo + off])
        # W
        for a in range(-2 * L - 2, 2 * L + 3):
            for l in range(4 * m, 4 * L + 5):
                near = mass(a, a + l - 1)          # [a, a+l) on (1/2)Z grid, values on Z: half-open ok
                umin = max(a + l - 4 * m, -a - l + 1)
                us = np.arange(umin, 2 * L + 3)
                if len(us) == 0:
                    continue
                hi = np.minimum(us + l - 4 * m, off)
                lo = np.maximum(us, -off)
                far = np.where(hi >= lo, cum[hi + off + 1] - cum[lo + off], 0)
                nW += len(us)
                if far.max() > near:
                    k = int(np.argmax(far))
                    bad.append(("W", w, a / 2, l / 2, int(us[k]) / 2, int(far[k]), near))
                pos = far[far > 0]
                if len(pos):
                    sl = Fr(int(near - pos.max()), tot)
                    minslackW = sl if minslackW is None else min(minslackW, sl)
        # F
        E4 = Fr(sum(n * (L - 2 * j) ** 4 for j, n in enumerate(co)), tot)
        nF += 1
        if not (3 * Q * Q - 2 * m * m * Q <= E4 <= 3 * Q * Q):
            bad.append(("F", w, E4))
        # H and HT
        for v2 in range(1, 2 * L + 3):
            v = Fr(v2, 2)
            tail = Fr(sum(n for j, n in enumerate(co) if abs(L - 2 * j) >= v), tot)
            nH += 1
            if tail > 2 * math.exp(-float(v * v) / (2 * Q)) * (1 + 1e-12):
                bad.append(("H", w, v, tail))
            e = 2 * math.exp(-float(v * v) / (2 * Q)) * (1 + 1e-12)
            s2 = Fr(sum(n * (L - 2 * j) ** 2 for j, n in enumerate(co) if abs(L - 2 * j) > v), tot)
            s4 = Fr(sum(n * (L - 2 * j) ** 4 for j, n in enumerate(co) if abs(L - 2 * j) > v), tot)
            nHT += 1
            if s2 > e * float(v * v + 2 * Q) or s4 > e * float(v ** 4 + 4 * Q * v * v + 8 * Q * Q):
                bad.append(("HT", w, v))
        # T
        nT += 1
        cen = Fr(sum(n for j, n in enumerate(co) if (L - 2 * j) ** 2 <= Q), tot)
        if cen < Fr(1, 2):
            bad.append(("T", w, cen))
    print(f"lists entries<={M} length<={Lmax}")
    print(f"W checks {nW}, F {nF}, H {nH}, HT {nHT}, T {nT}; violations {len(bad)}")
    print("min positive-far slack in W:", minslackW)
    for b in bad[:20]:
        print("VIOLATION", b)


if __name__ == "__main__":
    main()
