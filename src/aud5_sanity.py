"""Auditor P, Phase 5 Task 1: exact-vs-certified sanity tests for the Prop 4.2 implementation.

python3 -m src.aud5_sanity prop  NLO NHI T q   # Phi(x)-P(X<x) <= R for equal weights, x = sqrt2 and x = atom
python3 -m src.aud5_sanity dom   M0 T q        # exact P(X >= sqrt2) <= certified bound for a_max <= M0 examples
"""
import json
import math
import sys
from fractions import Fraction as F

import numpy as np

from src.aud5_iv import IV, PI_FR, dn, up
from src.aud5_quad import Params, enclose_S
from src import poly


def _sqrt_bounds(r):
    """rational lo <= sqrt(r) <= hi (r Fraction >= 0), float-based, checked exactly."""
    s = math.sqrt(float(r))
    lo, hi = F(float(dn(dn(s)))), F(float(up(up(s))))
    assert lo >= 0 and lo * lo <= r <= hi * hi
    return lo, hi


def _phi_half(x, terms=90):
    """rigorous [lo, hi] for sqrt(2 pi) * (Phi(x) - 1/2), 0 <= x <= 4 rational."""
    assert 0 <= x <= 4
    s = F(0)
    t = None
    for n in range(terms):
        t = F((-1) ** n) * x ** (2 * n + 1) / (2 ** n * math.factorial(n) * (2 * n + 1))
        s += t
    nxt = x ** (2 * terms + 1) / (2 ** terms * math.factorial(terms) * (2 * terms + 1))
    return s - nxt, s + nxt          # alternating with decreasing tail (terms >> x^2/2)


def Phi_bounds(x_lo, x_hi=None):
    """rigorous Fraction bounds on Phi(x) for x in [x_lo, x_hi] (Phi increasing)."""
    x_hi = x_lo if x_hi is None else x_hi
    c_lo = 1 / _sqrt_bounds(2 * PI_FR[1])[1]
    c_hi = 1 / _sqrt_bounds(2 * PI_FR[0])[0]
    a = _phi_half(x_lo)[0]
    b = _phi_half(x_hi)[1]
    return F(1, 2) + c_lo * a, F(1, 2) + c_hi * b


def P_less_equal(n, x2):
    """exact P(X < x) for X = sum of n equal weights 1/sqrt(n), x = sqrt(x2) > 0."""
    tot = 0
    for j in range(n + 1):
        y = n - 2 * j                       # X = y / sqrt(n)
        if y <= 0 or F(y * y, n) < x2:
            tot += math.comb(n, j)
    return F(tot, 2 ** n)


def A_for(n):
    """rational A >= 1/sqrt(n), close."""
    lo, hi = _sqrt_bounds(F(1, n))
    return hi


def prop_test(nlo, nhi, T, q):
    worst = None
    for n in range(nlo, nhi + 1):
        A = A_for(n)
        # atom at or above sqrt2: smallest m = n mod 2 with m^2 >= 2n
        m = math.isqrt(2 * n)
        if m * m < 2 * n:
            m += 1
        if (m - n) % 2:
            m += 1
        for label, x2 in (("sqrt2", F(2)), ("atom", F(m * m, n))):
            xl, xh = _sqrt_bounds(x2)
            xiv = IV(np.float64(float(dn(float(xl)))), np.float64(float(up(float(xh)))))
            assert F(float(xiv.lo)) <= xl and F(float(xiv.hi)) >= xh
            P = Params(A, T, q, x=xiv)
            L, U, info = enclose_S(P, target=1e-7)
            plo, phi = Phi_bounds(F(float(xiv.lo)), F(float(xiv.hi)))
            # R = S + Phi(x) - 1/2 ; LHS = Phi(x) - P(X<x)
            px = P_less_equal(n, x2)
            lhs_hi = phi - px
            lhs_lo = plo - px
            R_hi = U + phi - F(1, 2)
            R_lo = L + plo - F(1, 2)
            ok = lhs_lo <= R_hi
            slack = float(R_lo - lhs_hi)
            print(json.dumps(dict(n=n, x=label, x2=str(x2), A=float(A), lhs=float(lhs_hi),
                                  R_lo=float(R_lo), R_hi=float(R_hi), holds=ok,
                                  slack_R_minus_lhs=slack)), flush=True)
            if worst is None or slack < worst[0]:
                worst = (slack, n, label)
            assert ok, "Prop 4.2 inequality violated by implementation"
    print(json.dumps(dict(worst_slack=worst)))


def dom_test(M0, T, q):
    L, U, info = enclose_S(Params(M0, T, q), target=1e-8)
    B = F(1, 2) + U
    print(json.dumps(dict(M0=str(M0), bound_hi=float(B), info=info)), flush=True)
    vecs = []
    for n in range(2, 400):
        if F(1, n) <= M0 * M0:
            vecs.append([1] * n)
            if len(vecs) > 40:
                break
    # mixed integer vectors with a_max/||a|| <= M0
    for big in (2, 3, 4, 5):
        for nb in (1, 2, 3):
            k = 1
            while F(big * big, nb * big * big + k) > M0 * M0:
                k += 1
            for kk in (k, k + 1, k + 7, k + 40):
                vecs.append([big] * nb + [1] * kk)
    worst = F(0)
    for w in vecs:
        ss = sum(t * t for t in w)
        assert F(max(w) ** 2, ss) <= M0 * M0
        strict, incl, tot = poly.hit_counts(w)
        p = F(incl, tot)
        worst = max(worst, p)
        assert p <= B, ("domination fails", w)
    print(json.dumps(dict(n_vectors=len(vecs), max_exact_P_ge_sqrt2=float(worst),
                          bound=float(B), all_dominated=True)))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "prop":
        prop_test(int(sys.argv[2]), int(sys.argv[3]), F(sys.argv[4]), F(sys.argv[5]))
    elif mode == "dom":
        dom_test(F(sys.argv[2]), F(sys.argv[3]), F(sys.argv[4]))
