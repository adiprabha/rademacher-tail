"""Auditor A4b, Stage 1: an independent second certificate with a DIFFERENT period.

mu = lambda/2 = pi/(4 sqrt2).  cos(mu y) > 1/sqrt2  <=>  |y| in [0,sqrt2) u (7sqrt2,9sqrt2) u ...
Minorant Q(cos(mu y)) with Q < 0 on [-1, q], Q < 1 on [q, 1], q = 7071068/10^7 > 1/sqrt2, so
   Pr(|Y| < sqrt2) >= sum_j c_j phi(j mu) - Pr(|Y| > 7 sqrt2) >= sum_j c_j phi(j mu) - 2 e^-49.

    python3 -m src.audA4b_freq2 design            NUMERICAL (float LP), prints coefficients
    python3 -m src.audA4b_freq2 cert c0 ... c22   EXACT certificate (scale 10^7)
"""
import sys
from fractions import Fraction as F

QN, QD = 7071068, 10 ** 7
DEG = 22
SCALE = 10 ** 7


def design():
    import numpy as np
    from scipy.optimize import linprog
    mu = np.pi / (4 * np.sqrt(2.0))
    q = QN / QD
    d = DEG
    lo = np.zeros(d + 1)
    hi = np.zeros(d + 1)
    for j in range(1, d + 1):
        t = j * mu
        if t < 2 * np.pi:
            hi[j] = np.exp(-t * t / 2)
            lo[j] = np.cos(t / 4) ** 16 if (t / 4) ** 2 <= 2 else 0.0
        else:
            hi[j] = np.exp(-(4 * np.pi - t) ** 2 / 2)
            lo[j] = -hi[j]
    ngrid = 8001
    u = -np.cos(np.linspace(0, np.pi, ngrid)) * 0.5 + 0.5
    zneg = -1 + (q + 1) * u
    zpos = q + (1 - q) * u
    def rows(z):
        T = np.cos(np.outer(np.arccos(np.clip(z, -1, 1)), np.arange(d + 1)))
        return np.hstack([T[:, :1], T[:, 1:], -T[:, 1:]])
    A = np.vstack([rows(zneg), rows(zpos)])
    delta = 2e-5
    b = np.concatenate([np.full(ngrid, -delta), np.full(ngrid, 1 - delta)])
    cost = -np.concatenate([[1.0], lo[1:], -hi[1:]])
    res = linprog(cost, A_ub=A, b_ub=b, bounds=[(None, None)] + [(0, None)] * (2 * d),
                  method="highs")
    c = np.concatenate([[res.x[0]], res.x[1:d + 1] - res.x[d + 1:]])
    print(f"NUMERICAL: degree {d}, mu = lambda/2, LP worst case {-res.fun:.8f}")
    print(" ".join(str(int(np.floor(x * SCALE + 0.5))) for x in c))


def cert(C):
    from src.audA4b_lib import (cheb_to_mono, peval, sturm_chain, sturm_count, padd,
                                pi_enclosure, lambda_enclosure, cos_lower, exp_neg_upper, dec)
    q = F(QN, QD)
    assert 2 * q * q > 1 and q < 1                      # q > 1/sqrt2
    P = [c / SCALE for c in cheb_to_mono(C)]
    Q1 = padd(P, [F(-1)])
    assert peval(P, F(-1)) < 0 and peval(P, q) < 0
    assert sturm_count(sturm_chain(P), F(-1), q) == 0
    assert peval(Q1, q) < 0 and peval(Q1, F(1)) < 0
    assert sturm_count(sturm_chain(Q1), q, F(1)) == 0
    print("Q < 0 on [-1, q] and Q < 1 on [q, 1], q = %s > 1/sqrt2  (Sturm, exact)" % q)
    pl, ph = pi_enclosure()
    ll, lh = lambda_enclosure()
    ml, mh = ll / 2, lh / 2
    total = F(0)
    for j in range(len(C)):
        if j == 0:
            lo = hi = F(1)
        elif j * mh < 2 * pl:
            hi = exp_neg_upper((j * ml) ** 2 / 2)
            x = j * mh / 4
            lo = cos_lower(x) ** 16 if (x * x <= 2 and x < pl / 2 and cos_lower(x) > 0) else F(0)
        else:
            assert j * ml > 2 * ph and j * mh < 4 * pl
            s = 4 * pl - j * mh
            hi = exp_neg_upper(s * s / 2)
            lo = -hi
        total += F(C[j], SCALE) * (lo if C[j] > 0 else hi)
    tail = 2 * exp_neg_upper(F(49))
    final = total - tail
    print("sum c_j bound_j >= %s ; 2e^-49 <= %s ; Pr(|Y| < sqrt2) >= %s" % (
        dec(total, 12), dec(tail, 24), dec(final, 12)))
    assert final > F(3, 4)
    print("CERTIFIED (exact): second-period certificate, final bound > 3/4")


def sanity(C):
    """NUMERICAL (floats): on 1^n, n = 16..97, E Q(cos mu Y) must be <= exact Pr(|S| < sqrt(2n))
    (no wrap-around mass since n < 7 sqrt(2n) for n < 98)."""
    from math import cos, pi, sqrt, comb
    mu = pi / (4 * sqrt(2.0))
    worst = (9.0, None)
    bad = 0
    for n in range(16, 98):
        ep = sum(C[j] / SCALE * cos(j * mu / sqrt(n)) ** n for j in range(len(C)))
        cnt = sum(comb(n, k) for k in range(n + 1) if (2 * k - n) ** 2 < 2 * n)
        ex = cnt / 2 ** n
        bad += ep > ex + 1e-12
        if ex - ep < worst[0]:
            worst = (ex - ep, n, ep, ex)
    print(f"NUMERICAL sanity (second period): n = 16..97 equal weights, violations {bad}; "
          f"smallest slack {worst[0]:.6f} at n = {worst[1]} (E Q = {worst[2]:.8f}, exact open prob = {worst[3]:.8f})")
    assert bad == 0


if __name__ == "__main__":
    if sys.argv[1] == "design":
        design()
    elif sys.argv[1] == "sanity":
        sanity([int(x) for x in sys.argv[2:]])
    else:
        cert([int(x) for x in sys.argv[2:]])
