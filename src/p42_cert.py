"""Certified evaluation of the Keller-Klein Prop 4.2 bound at x = sqrt2 (Phase 5, Task 1).

Source: Keller & Klein, arXiv:2006.16834v4, Prop 4.2, pp. 14-15, eq. (35); proof pp. 15-18.
For a Rademacher sum X with Var X = 1 and max coefficient a1, T > 0, q in [0,1], x > 0:
    P(X >= x) <= 1 - Phi(x) + R = 1/2 + S1 + S2 + S3        (Phi(x) - 1/2 = int_0^x phi cancels)
    S1 = int_0^q |k| g(Tu) du,  S2 = int_q^1 |k| h(Tu) du,  S3 = int_0^q k exp(-(Tu)^2/2) du.
Here g, h are evaluated at a1 = M; by the monotonicity lemma (memos/route_prop42.md) the bound at
M dominates the bound at every a1 <= M.

Each integral is enclosed cell by cell: for a cell [l, r] of width w with midpoint m,
    plain  : w * F([l, r])                         (interval evaluation)
    taylor : w * F(m) + F''([l, r]) * w^3 / 24     (valid when F is C^2 on the cell)
and the intersection is kept.  Cells are bisected until width(enclosure) <= eps * w.
Usage:  python3 -m src.p42_cert eval M T q [eps]
        python3 -m src.p42_cert search T q lo hi step [eps]
"""
import sys
import time
from fractions import Fraction as Fr

from src.p42_iv import (Iv, J, ONE, PI, HALF_PI, sqrt_frac, intersect, iv_max,
                        jsin, jcos, jexp, jlog, jsinc, jabs, exp_iv, log_iv, cos_iv)

SQRT2 = sqrt_frac(2)
DELTA = Fr(1, 20)
ZERO = Iv.frac(0)
MAXDEPTH = 40


class Bound:
    def __init__(self, M, T, q, x=None):
        self.M, self.T, self.q = Fr(M), Fr(T), Fr(q)
        x = SQRT2 if x is None else Iv.frac(x)    # rational x only for regression tests
        self.Ti = Iv.frac(self.T)
        self.Mi = Iv.frac(self.M)
        self.inva2 = Iv.frac(1 / (self.M * self.M))
        self.c = self.Ti * x                    # c = T x
        self.pmc = PI - self.c                  # pi - c

    # ---- k(u, sqrt2, T), three analytic forms
    def k(self, U, zone):
        c, pmc = self.c, self.pmc
        if zone == "L":       # u in [0, 1/16]: (1-u)(pi-c) S((pi-c)u) / (pi S(pi u)) - sin(cu)/pi
            num = (1 - U) * jsinc(U * pmc) * pmc
            den = jsinc(U * PI) * PI
            main = num * _jrec(den)
        elif zone == "R":     # u in [15/16, 1]: sin((pi-c)u) / (pi S(pi(1-u)))
            den = jsinc((1 - U) * PI) * PI
            main = jsin(U * pmc) * _jrec(den)
        else:                 # (1-u) sin((pi-c)u) / sin(pi u)
            main = (1 - U) * jsin(U * pmc) * _jrec(jsin(U * PI))
        return main - jsin(U * c) * PI.recip()

    def gauss(self, V):
        return jexp(V * V * Fr(-1, 2))

    def g(self, V):
        ev = self.gauss(V)
        y = V.v * self.Mi
        if y.hi < HALF_PI.lo:                     # branch a1 v <= pi/2
            cy = jcos(V * self.Mi)
            if cy.v.lo > 0:
                return ev - jexp(jlog(cy) * self.inva2)
            hi = exp_iv(log_iv(Iv(cy.v.hi)) * self.inva2).hi if cy.v.hi > 0 else 0
            return J(ev.v - Iv(0, hi))
        if y.lo > HALF_PI.hi:
            return ev + 1
        return J(ev.v + Iv(-ONE, ONE))            # straddles pi/2: g in [e-1, e+1]

    def h(self, V):
        ev = self.gauss(V)
        y = V.v * self.Mi
        if y.hi < HALF_PI.lo:
            return ev
        if y.lo > PI.hi:
            return J.const(1)
        mc = -cos_iv(y)
        pw_hi = exp_iv(log_iv(Iv(mc.hi)) * self.inva2).hi if mc.hi > 0 else 0
        pw_lo = exp_iv(log_iv(Iv(mc.lo)) * self.inva2).lo if mc.lo > 0 else 0
        if y.lo > HALF_PI.hi and y.hi < PI.lo:     # strictly inside (pi/2, pi): h = max(e, pw)
            if pw_hi <= ev.v.lo:
                return ev
            if mc.lo > 0 and pw_lo >= ev.v.hi:
                return jexp(jlog(-jcos(V * self.Mi)) * self.inva2)
            return J(iv_max(ev.v, Iv(pw_lo, pw_hi)))
        if y.lo <= HALF_PI.hi:                     # straddles pi/2
            return J(Iv(ev.v.lo, max(ev.v.hi, pw_hi)))
        return J(Iv(max(ev.v.lo, pw_lo), ONE))     # straddles pi (h <= 1 everywhere)

    # ---- integrands
    def F(self, which, U, zone):
        V = U * self.Ti
        kk = self.k(U, zone)
        if which == 1:
            return jabs(kk) * self.g(V)
        if which == 2:
            return jabs(kk) * self.h(V)
        return kk * self.gauss(V)


def _jrec(f):
    from src.p42_iv import jrecip
    return jrecip(f)


def zone_of(l, r):
    if r <= DELTA:
        return "L"
    if l >= 1 - DELTA:
        return "R"
    assert l >= DELTA and r <= 1 - DELTA
    return "M"


def cell(B, which, l, r):
    """rigorous enclosure (Iv) of int_l^r F, plus flag whether Taylor was used."""
    zone = zone_of(l, r)
    w = Iv.frac(r - l)
    Fc = B.F(which, J.var(Iv(_fl(l), _ce(r))), zone)
    plain = Fc.v * w
    if not Fc.smooth():
        return plain, False
    m = (l + r) / 2
    Fm = B.F(which, J.var(Iv.frac(m)), zone)
    w3 = Iv.frac((r - l) ** 3 / 24)
    tay = Fm.v * w + Fc.d2 * w3
    return intersect(plain, tay), True


def _fl(q):
    q = Fr(q)
    return (q.numerator << 110) // q.denominator


def _ce(q):
    q = Fr(q)
    return -((-(q.numerator << 110)) // q.denominator)


def integrate(B, which, a, b, eps, n0=64, stats=None):
    """adaptive enclosure of int_a^b F; eps = allowed enclosure width per unit length."""
    a, b = Fr(a), Fr(b)
    brk = sorted({a, b} | {x for x in (DELTA, 1 - DELTA) if a < x < b})
    tot = Iv(0)
    st = stats if stats is not None else {}
    for s0, s1 in zip(brk, brk[1:]):
        L = s1 - s0
        n = max(1, int(n0 * L / (b - a)) + 1)
        stack = [(s0 + L * i / n, s0 + L * (i + 1) / n, 0) for i in range(n)]
        while stack:
            l, r, d = stack.pop()
            enc, tay = cell(B, which, l, r)
            if enc.width() <= eps * (r - l) * ONE or d >= MAXDEPTH:
                if d >= MAXDEPTH:
                    st["maxdepth"] = st.get("maxdepth", 0) + 1
                tot = tot + enc
                st["cells"] = st.get("cells", 0) + 1
                st["taylor" if tay else "plain"] = st.get("taylor" if tay else "plain", 0) + 1
                st["width"] = st.get("width", 0) + enc.width()
            else:
                mid = (l + r) / 2
                stack.append((l, mid, d + 1))
                stack.append((mid, r, d + 1))
    return tot, st


def evaluate(M, T, q, eps=Fr(1, 10**6), verbose=True):
    t0 = time.time()
    B = Bound(M, T, q)
    q = Fr(q)
    out = {}
    tot = Iv.frac(Fr(1, 2))
    for which, (a, b) in ((1, (0, q)), (2, (q, 1)), (3, (0, q))):
        if a == b:
            enc, st = Iv(0), {"cells": 0}
        else:
            enc, st = integrate(B, which, a, b, eps, stats={})
        out["S%d" % which] = (enc, st)
        tot = tot + enc
    out["bound"] = tot
    out["time"] = time.time() - t0
    if verbose:
        print("M=%s T=%s q=%s eps=%s" % (M, T, q, eps))
        for s in ("S1", "S2", "S3"):
            enc, st = out[s]
            print("  %s in [%.12f, %.12f] width %.3e  %s" % (s, enc.lo / ONE, enc.hi / ONE,
                                                           enc.width() / ONE, st))
        print("  bound 1/2+S1+S2+S3 in [%.12f, %.12f]; hi as rational num/2^110 = %d" %
              (tot.lo / ONE, tot.hi / ONE, tot.hi))
        ok = tot.hi * 8 < ONE
        print("  certified < 1/8: %s  (margin 1/8 - hi = %.3e)  time %.1fs" %
              (ok, (Fr(1, 8) - tot.fhi()), out["time"]))
    return out


def main():
    cmd = sys.argv[1]
    if cmd == "eval":
        M, T, q = Fr(sys.argv[2]), Fr(sys.argv[3]), Fr(sys.argv[4])
        eps = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(1, 10**6)
        o = evaluate(M, T, q, eps)
        if len(sys.argv) > 6:
            print("  bound < %s: %s" % (sys.argv[6], o["bound"].fhi() < Fr(sys.argv[6])))
    elif cmd == "search":
        T, q = Fr(sys.argv[2]), Fr(sys.argv[3])
        lo, hi, step = Fr(sys.argv[4]), Fr(sys.argv[5]), Fr(sys.argv[6])
        eps = Fr(sys.argv[7]) if len(sys.argv) > 7 else Fr(1, 10**6)
        # bisection on the grid lo + j*step; requires certified at lo, and reports largest certified
        assert evaluate(lo, T, q, eps)["bound"].fhi() < Fr(1, 8)
        a, b = 0, int((hi - lo) / step)
        while b - a > 1:
            mid = (a + b) // 2
            if evaluate(lo + mid * step, T, q, eps)["bound"].fhi() < Fr(1, 8):
                a = mid
            else:
                b = mid
        print("LARGEST CERTIFIED M0 on grid = %s = %.6f  (next grid point %s not certified)" %
              (lo + a * step, float(lo + a * step), lo + b * step))


if __name__ == "__main__":
    main()
