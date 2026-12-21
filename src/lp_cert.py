"""Exact rational dual certificates for sufficient condition S on (x, mu) cells.

Scale h = 1.  R = Rademacher residual with variance Q = x (= Q/h^2) and largest
step m = mu (= m/h).  Peel the largest step:  R = m*eps + R',  R' a Rademacher
sum independent of eps with variance q = x - mu^2 and steps <= m.  Let s = |R'|.
Then for every function phi,  E phi(|R|) = E G_phi(s),  G_phi(s) = (phi(s+m) + phi(|s-m|))/2.

S at (R, h=1):  E g(|R|) <= 0,   g(r) = 1{r>A} + 1{r>B} + 1{r>C} - 1{r<=1},
   A = max(1+2mu, x), B = max(1+2mu, x+1/2), C = max(1+4mu, 2x).

Valid constraints used (on the law of s):
  (V)  E s^2 = x - mu^2                               [identity]
  (F)  E s^4 <= 3 (x - mu^2)^2                        [E R'^4 = 3q^2 - 2 sum w^4]
  (T1) Pr(|R| <= sqrt x) >= 1/2                       [Tomaszewski, Keller-Klein]
  (T2) Pr(s <= sqrt(x - mu^2)) >= 1/2                 [Tomaszewski for R']
Dual certificate on a cell K = [x0,x1] x [mu0,mu1] (all entries rational):
  alpha, beta free; y4, t1, t2 >= 0 with, for ALL s >= 0,
    Phi(s) = alpha + beta s^2 + y4 s^4 - t1 psi_K(s) - t2 chi_K(s) - Gbar_K(s) >= 0      (*)
  where Gbar_K >= G_g for every (x,mu) in K, psi_K >= G_{1{r<=sqrt x}}, chi_K >= 1{s<=sqrt q}
  (indicator sets enlarged outward over the cell), and
    alpha + max(beta*v_lo, beta*v_hi) + 3 y4 v_hi^2 - (t1 + t2)/2 <= 0,   v = x - mu^2 range.
  Then for every admissible law, E g(|R|) <= alpha + beta E s^2 + y4 E s^4 - t1 E psi - t2 E chi <= 0.
(*) is verified exactly: Phi is a polynomial in u = s^2 plus a step function; on each
piece between rational breakpoints the quadratic in u is minimised exactly.

Run:  python3 -m src.lp_cert [--xmax 6 --xstep 1/4 --mumax 2 --mustep 1/8 --cons VFT]
"""
import argparse
import hashlib
import math
import sys
from fractions import Fraction as Fr
from math import isqrt

import numpy as np
from scipy.optimize import linprog


def sqrt_up(q, den=1 << 20):
    """Rational >= sqrt(q) for rational q >= 0."""
    q = Fr(q)
    v = isqrt(q.numerator * den * den // q.denominator) + 1
    r = Fr(v, den)
    assert r * r >= q
    return r


# step-function atoms: (coef, kind, z) -> coef * 1{s kind z}
def ind(kind, z, s):
    if kind == "gt":
        return s > z
    if kind == "ge":
        return s >= z
    if kind == "lt":
        return s < z
    if kind == "le":
        return s <= z
    raise ValueError(kind)


def interval(lo, hi, s):  # 1{lo <= s <= hi}
    return lo <= s <= hi


class Cell:
    def __init__(self, x0, x1, m0, m1, cons):
        self.x0, self.x1, self.m0, self.m1, self.cons = x0, x1, m0, m1, cons
        half = Fr(1, 2)
        A = max(1 + 2 * m0, x0)
        B = max(1 + 2 * m0, x0 + half)
        C = max(1 + 4 * m0, 2 * x0)
        self.cuts = (A, B, C)
        self.vlo = max(Fr(0), x0 - m1 * m1)
        self.vhi = x1 - m0 * m0
        self.rho1 = sqrt_up(x1)
        self.rho2 = sqrt_up(self.vhi)
        bps = {Fr(0)}
        for c in self.cuts:
            bps |= {c - m1, c + m0, m1 - c}
        bps |= {1 - m1, m1 - 1, m0 + 1, self.rho1 - m0, m0 - self.rho1, m1 + self.rho1, self.rho2}
        self.bps = sorted(b for b in bps if b >= 0)

    # upper bound of G_g over the cell, as an exact function of s >= 0
    def gbar(self, s):
        m0, m1 = self.m0, self.m1
        tot = Fr(0)
        for c in self.cuts:
            tot += Fr(1, 2) * ((1 if s > c - m1 else 0) + (1 if (s > c + m0 or s < m1 - c) else 0))
        tot -= Fr(1, 2) * ((1 if s <= 1 - m1 else 0) + (1 if interval(m1 - 1, m0 + 1, s) else 0))
        return tot

    def psi(self, s):  # >= (1{s+m<=sqrt x} + 1{|s-m|<=sqrt x})/2 on the cell
        if "T" not in self.cons:
            return Fr(0)
        return Fr(1, 2) * ((1 if s <= self.rho1 - self.m0 else 0)
                           + (1 if interval(self.m0 - self.rho1, self.m1 + self.rho1, s) else 0))

    def chi(self, s):
        if "T" not in self.cons:
            return Fr(0)
        return Fr(1) if s <= self.rho2 else Fr(0)

    def steps(self, s):
        return self.gbar(s), self.psi(s), self.chi(s)

    # ---------------- float dual LP (proposal only) ----------------
    def propose(self):
        bp = [float(b) for b in self.bps]
        smax = max(bp + [1.0]) * 2 + 4
        pts = set(np.round(np.arange(0, smax, 0.01), 9))
        for b in bp:
            for e in (0.0, 1e-9, -1e-9):
                if b + e >= 0:
                    pts.add(b + e)
        pts |= {smax * k for k in (2, 4, 8, 16)}
        pts = sorted(pts)
        rows, rhs = [], []
        for s in pts:
            fs = Fr(s)
            gb, ps, ch = self.steps(fs)
            # alpha + beta s^2 + y4 s^4 - t1 psi - t2 chi >= gbar
            rows.append([-1.0, -s * s, -s ** 4, float(ps), float(ch), 0.0])
            rhs.append(-float(gb))
        vlo, vhi = float(self.vlo), float(self.vhi)
        rows.append([0, vlo, 0, 0, 0, -1.0]); rhs.append(0.0)
        rows.append([0, vhi, 0, 0, 0, -1.0]); rhs.append(0.0)
        F = "F" in self.cons
        cobj = [1.0, 0.0, 3 * vhi * vhi if F else 0.0, -0.5, -0.5, 1.0]
        bounds = [(None, None), (None, None), (0, None if F else 0), (0, None), (0, None), (None, None)]
        r = linprog(cobj, A_ub=np.array(rows), b_ub=np.array(rhs), bounds=bounds, method="highs")
        if r.status != 0:
            return None, None
        return r.fun, r.x

    # ---------------- exact verification ----------------
    def min_phi(self, al, be, y4, t1, t2):
        """Exact infimum of Phi over s >= 0 (returns a lower bound that is attained or a closure value)."""
        def poly_min(ulo, uhi):  # min of al + be u + y4 u^2 on [ulo, uhi] (uhi None = inf)
            cands = [ulo]
            if uhi is not None:
                cands.append(uhi)
            if y4 > 0:
                us = -be / (2 * y4)
                if us > ulo and (uhi is None or us < uhi):
                    cands.append(us)
            elif uhi is None and be < 0:
                return None  # -infinity
            return min(al + be * u + y4 * u * u for u in cands)

        best = None
        bps = self.bps
        for i, z in enumerate(bps):
            gb, ps, ch = self.steps(z)
            v = al + be * z * z + y4 * z ** 4 - t1 * ps - t2 * ch - gb
            best = v if best is None else min(best, v)
            hi = bps[i + 1] if i + 1 < len(bps) else None
            mid = (z + hi) / 2 if hi is not None else z + 1
            gb, ps, ch = self.steps(mid)
            pm = poly_min(z * z, hi * hi if hi is not None else None)
            if pm is None:
                return None
            v = pm - t1 * ps - t2 * ch - gb
            best = min(best, v)
        return best

    def certify(self):
        val, y = self.propose()
        if val is None or val > -1e-7:
            return None
        al, be, y4, t1, t2 = (Fr(v).limit_denominator(1 << 24) for v in y[:5])
        y4 = max(y4, Fr(0)); t1 = max(t1, Fr(0)); t2 = max(t2, Fr(0))
        if "F" not in self.cons:
            y4 = Fr(0)
        mp = self.min_phi(al, be, y4, t1, t2)
        if mp is None:
            return None
        if mp < 0:
            al -= mp                       # shift so that (*) holds exactly
        assert self.min_phi(al, be, y4, t1, t2) >= 0
        obj = al + max(be * self.vlo, be * self.vhi) + 3 * y4 * self.vhi ** 2 - (t1 + t2) / 2
        if obj <= 0:
            return (al, be, y4, t1, t2, obj)
        return None


def run(xmax, xstep, mumax, mustep, cons, refine):
    cells_ok, cells_fail, cells_empty = [], [], 0
    nx = int(xmax / xstep)
    nm = int(mumax / mustep)
    queue = []
    for i in range(nx):
        for j in range(nm):
            queue.append((i * xstep, (i + 1) * xstep, j * mustep, (j + 1) * mustep, 0))
    while queue:
        x0, x1, m0, m1, lev = queue.pop(0)
        if m0 * m0 > x1:              # m^2 <= Q: no residual in this cell
            cells_empty += 1
            continue
        c = Cell(x0, x1, m0, m1, cons)
        cert = c.certify()
        if cert is not None:
            cells_ok.append((x0, x1, m0, m1, cert))
        elif lev < refine:
            xm, mm = (x0 + x1) / 2, (m0 + m1) / 2
            queue += [(a, b, cc, d, lev + 1) for a, b in ((x0, xm), (xm, x1)) for cc, d in ((m0, mm), (mm, m1))]
        else:
            cells_fail.append((x0, x1, m0, m1))
    return cells_ok, cells_fail, cells_empty


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--xmax", default="6")
    ap.add_argument("--xstep", default="1/4")
    ap.add_argument("--mumax", default="2")
    ap.add_argument("--mustep", default="1/8")
    ap.add_argument("--cons", default="VFT")
    ap.add_argument("--refine", type=int, default=1)
    a = ap.parse_args()
    ok, fail, empty = run(Fr(a.xmax), Fr(a.xstep), Fr(a.mumax), Fr(a.mustep), a.cons, a.refine)
    h = hashlib.sha256()
    print(f"cons={a.cons} x in [0,{a.xmax}] step {a.xstep}, mu in [0,{a.mumax}] step {a.mustep}, refine {a.refine}")
    print(f"certified cells {len(ok)}, failed cells {len(fail)}, empty (mu^2 > x) {empty}")
    for x0, x1, m0, m1, cert in sorted(ok):
        line = f"OK x[{x0},{x1}] mu[{m0},{m1}] alpha={cert[0]} beta={cert[1]} y4={cert[2]} t1={cert[3]} t2={cert[4]} obj={cert[5]}"
        h.update(line.encode())
        print(line)
    for x0, x1, m0, m1 in sorted(fail):
        line = f"FAIL x[{x0},{x1}] mu[{m0},{m1}]"
        h.update(line.encode())
        print(line)
    print("certificate digest", h.hexdigest())


if __name__ == "__main__":
    main()
