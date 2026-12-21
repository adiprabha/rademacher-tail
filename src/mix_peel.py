"""Peel-off induction tests (exact).  python3 -m src.mix_peel

(i)  residual (3,1,1): R = 3e + U, U = B_2.  For (K1,K2,3,1,1), K2>=3, K1<=60: exact four-tail sum of R,
     its 8 translate levels, number of negative levels, and the 'translate inequality'
     sum_{pos levels} P(U > l) <= 2^{r-1} - n_neg + sum_neg P(U >= y)  (equivalent to the target).
(ii) IFR (log-concave survival on the lattice, y >= 0) of c e + B_k at k = k1(c) = c^2-3 .. +20, c = 3..12;
     and of the unimodal mixture 1/2 U_2 + 1/2 U_20 (span 2): IFR fails -> domination step unavailable.
(iii) is R + 3V unimodal for R = (3,1,1)?  (smoothing vs translates)
"""
from fractions import Fraction as F
from math import isqrt
from src import mix_core, poly


def surv(d, y):
    return sum(c for s, c in d.items() if s >= y)


def ifr(d, span=2):
    """log-concave survival on lattice points y >= 0 of support parity: S(y+span)^2 >= S(y) S(y+2span)."""
    top = max(d)
    y0 = min(s for s in d if s >= 0)
    y = y0
    while y + 2 * span <= top:
        if surv(d, y + span) ** 2 < surv(d, y) * surv(d, y + 2 * span):
            return False, y
        y += span
    return True, None


def part_i():
    U = mix_core.law([1, 1])
    totU = 4
    n = viol = 0
    worst = None
    negcases = 0
    for K2 in range(3, 61):
        for K1 in range(K2, 61):
            v = [K1, K2, 3, 1, 1]
            N2 = sum(w * w for w in v)
            s, i, tot = poly.hit_counts(v)
            pr = F(s, tot)
            # translate levels: t - s_ab - (+-3), with t = sqrt(2 N2); count negatives exactly
            nneg = 0
            for sab in (K1 + K2, K1 - K2, K2 - K1, -K1 - K2):
                for c in (3, -3):
                    # level = sqrt(2N2) - sab - c < 0  <=> sab + c > 0 and (sab+c)^2 > 2 N2
                    x = sab + c
                    if x > 0 and x * x > 2 * N2:
                        nneg += 1
            n += 1
            negcases += (nneg > 0)
            if pr > F(1, 8):
                viol += 1
            sl = F(1, 8) - pr
            if worst is None or sl < worst[0]:
                worst = (sl, v, nneg)
    print("(i) (K1,K2,3,1,1), 3<=K2<=K1<=60: %d vectors, %d with a negative translate level, %d violations;"
          " min slack 1/8-Pr = %s at %s (negative levels %d)" % (n, negcases, viol, worst[0], worst[1], worst[2]))


def part_ii():
    bad = []
    for c in range(3, 13):
        for k in range(c * c - 3, c * c + 18):
            ok, y = ifr(mix_core.law([c] + [1] * k))
            if not ok:
                bad.append((c, k, y))
    print("(ii) IFR of c e + B_k, c=3..12, k=c^2-3..c^2+17: %d failures; first %s" % (len(bad), bad[:6]))
    for k in (0, 1, 2, 5, 10, 40):
        ok, y = ifr(mix_core.law([1] * k)) if k else (True, None)
    # unimodal mixture 1/2 U_2 + 1/2 U_20 on even lattice: masses
    d = {}
    for m, w in ((2, F(1, 2)), (20, F(1, 2))):
        for s in range(-m, m + 1, 2):
            d[s] = d.get(s, F(0)) + w / (m + 1)
    ok, y = ifr(d)
    print("(ii) 1/2 U_2 + 1/2 U_20 (unimodal): IFR = %s (first failure at y = %s)" % (ok, y))


def part_iii():
    for w in ([3, 1, 1], [4, 3, 3, 3]):
        print("(iii) R + mV unimodal for R =", w, ":", mix_core.smoothed_unimodal(w, 1, 1) is None)


if __name__ == "__main__":
    part_i()
    part_ii()
    part_iii()
