"""Second peel: R = m eps + m2 eps' + R'', variables = law lambda of t = |R''| on a mesh.

3-D cell K = [x0,x1] x [mu0,mu1] x [nu0,nu1] for (x, mu, mu2) = (Q, m, m2)/h, with
m2 = largest step of R' = R - m eps (so m2 <= m), R'' has steps <= m2 and variance
q'' = x - m^2 - m2^2.  Every row is valid for the true atom masses of lambda for every residual
with parameters in K (proofs: memos/route_lp2.md, items E2, W, V, F, H, T).
"""
from fractions import Fraction as Fr

import numpy as np

from src.lp2_core import HALF, LP2, Mesh, Row, _minmax, exp_neg_up, sup_on_atom
from src.lp_cert import sqrt_up

Q4 = Fr(1, 4)


class Env2:
    """upper envelope over K of (1/4) sum_{d} g(|t + d|), d in {+-m +- m2}  (memo E2)."""

    def __init__(self, x0, x1, m0, m1, n0, n1):
        half = Fr(1, 2)
        th = [_minmax(1, 1, x0, m0, m1), _minmax(1, 1, x0 + half, m0, m1), _minmax(1, 3, 2 * x0, m0, m1)]
        A = max(1 + 2 * m0, x0); B = max(1 + 2 * m0, x0 + half); C = max(1 + 4 * m0, 2 * x0)
        ph = [A + m0, B + m0, C + m0]
        self.pos = []
        for t in th:
            self.pos += [t - n1, t + n0]
        for t in ph:
            self.pos += [t - n1, t + n0]
        emin, emax = max(Fr(0), m0 - n1), m1 - n0
        fmin, fmax = m0 + n0, m1 + n1
        self.neg = [(None, 1 - m1 - n1), (None, 1 - m1 + n0), (emax - 1, emin + 1), (fmax - 1, fmin + 1)]
        bps = set(self.pos)
        for lo, hi in self.neg:
            bps |= {b for b in (lo, hi) if b is not None}
        self.bps = sorted(b for b in bps if b >= 0)

    def __call__(self, t):
        v = Fr(0)
        for c in self.pos:
            v += Q4 * (t > c)
        for lo, hi in self.neg:
            v -= Q4 * ((lo is None or t >= lo) and t <= hi)
        return v


class Psi2:
    """upper envelope of (1/4) sum_d 1{|t+d| <= rho}  (for T1 on R)."""

    def __init__(self, rho, m0, m1, n0, n1):
        emin, emax = max(Fr(0), m0 - n1), m1 - n0
        fmin, fmax = m0 + n0, m1 + n1
        self.iv = [(-rho - fmax, rho - fmin), (-rho - emax, rho - emin),
                   (-rho + emin, rho + emax), (-rho + fmin, rho + fmax)]
        self.bps = sorted({b for iv in self.iv for b in iv if b >= 0})

    def __call__(self, t):
        return Q4 * sum(1 for lo, hi in self.iv if lo <= t <= hi)


class LP3(LP2):
    def __init__(self, x0, x1, m0, m1, n0, n1, delta, smax, cons="VFHW"):
        x0, x1, m0, m1, n0, n1, delta, smax = map(Fr, (x0, x1, m0, m1, n0, n1, delta, smax))
        assert n0 <= m1
        n1 = min(n1, m1)
        self.x0, self.x1, self.m0, self.m1, self.n0, self.n1, self.cons = x0, x1, m0, m1, n0, n1, cons
        self.wm = n1
        self.delta = delta
        self.vlo = max(Fr(0), x0 - m1 * m1 - n1 * n1)
        self.vhi = x1 - m0 * m0 - n0 * n0
        self.empty = self.vhi < 0
        if self.empty:
            return
        vlo, vhi = self.vlo, self.vhi
        self.env = Env2(x0, x1, m0, m1, n0, n1)
        rho1 = sqrt_up(x1)
        rho2 = sqrt_up(vhi)
        self.psi = Psi2(rho1, m0, m1, n0, n1)
        allbps = sorted(set(self.env.bps) | set(self.psi.bps) | {rho2})
        grid = [k * delta for k in range(int(smax / delta) + 1)]
        self.grid = grid
        self.mesh = M = Mesh(set(grid) | {b for b in allbps if b <= grid[-1]})
        nat = M.nat
        self.obj = [sup_on_atom(self.env, M, j, allbps) for j in range(nat)]
        self.objf = np.array([float(v) for v in self.obj] + [0.0, 0.0])
        tN = M.t[M.N]
        lo2, hi2, lo4, hi4 = {}, {}, {}, {}
        for j in range(nat - 1):
            lo, hi = M.bounds(j)
            lo2[j], hi2[j], lo4[j], hi4[j] = lo * lo, -hi * hi, lo ** 4, -hi ** 4
        rows = []
        rows.append(Row("V-", vhi, dense=lo2, b2=1))
        rows.append(Row("V+", -vlo, dense=hi2, b2=-1))
        rows.append(Row("ST2", 0, dense={nat - 1: tN * tN}, b2=-1))
        rows.append(Row("F+", 3 * vhi * vhi, dense=lo4, b4=1))
        rows.append(Row("ST4", 0, b2=tN * tN, b4=-1))
        qs = n1 * n1 / 3
        qq = min(max(qs, vlo), vhi)
        L4 = 3 * qq * qq - 2 * n1 * n1 * qq
        if L4 > 0:
            rows.append(Row("F-", -L4, dense=hi4, b4=-1))
        if "H" in cons and vhi > 0:
            for v in grid[1:]:
                b = 2 * exp_neg_up(v * v / (2 * vhi))
                if b < 1:
                    r = M.rng(v, True, None, False, "inside")
                    rows.append(Row(f"HO v={v}", b, ranges=[(r[0], r[1], Fr(1))]))
            e = 2 * exp_neg_up(tN * tN / (2 * vhi))
            rows.append(Row("HT2", e * (tN * tN + 2 * vhi), b2=1))
            rows.append(Row("HT4", e * (tN ** 4 + 4 * vhi * tN * tN + 8 * vhi * vhi), b4=1))
        if vhi == 0:
            rows.append(Row("ZERO", 0, ranges=[(1, nat - 1, Fr(1))]))
        if "T" in cons:
            ps = {j: -sup_on_atom(self.psi, M, j, allbps) for j in range(nat)}
            chi = lambda t: Fr(1) if t <= rho2 else Fr(0)
            ch = {j: -sup_on_atom(chi, M, j, allbps) for j in range(nat)}
            rows.append(Row("T1", -HALF, dense={j: v for j, v in ps.items() if v}))
            rows.append(Row("T2''", -HALF, dense={j: v for j, v in ch.items() if v}))
        self.rows = rows
        self.winkeys = set()
