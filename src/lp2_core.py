"""Mesh LP with step-resolved constraints for condition S (Phase 4, route lp2).

Scale h = 1.  Cell K = [x0,x1] x [mu0,mu1] in (x = Q/h^2, mu = m/h).  Peel the largest
step: R = m eps + R', s = |R'|, nu = law of s on [0, oo).  For a mesh 0 = t_0 < ... < t_N
the ATOMS are, in order along the line,
    j = 2k   : {t_k}            (k = 0..N)
    j = 2k+1 : (t_k, t_{k+1})   (k = 0..N-1)
    j = 2N+1 : (t_N, oo)        (tail)
Variables: nu_j >= 0 (sum 1), sig2 = E[s^2 1_tail] >= 0, sig4 = E[s^4 1_tail] >= 0.
Every row below is an inequality  sum_j a_j nu_j + b2 sig2 + b4 sig4 <= rhs  satisfied by the
TRUE atom masses of every Rademacher residual R with (Q/h^2, m/h) in K (proofs in
memos/route_lp2.md).  Objective c_j = sup over atom j of Gbar_K (lp_cert.Cell.gbar, audited
upper envelope of (g(s+m)+g(|s-m|))/2 over K).  Hence E g(|R|) <= c.nu <= (dual bound).

Rows (names used in the memo):
  V-   sum lo_j^2 nu_j + sig2 <= vhi                    (E s^2 = q <= vhi)
  V+   -sum_{bdd} hi_j^2 nu_j - sig2 <= -vlo            (E s^2 = q >= vlo)
  ST2  t_N^2 nu_tail - sig2 <= 0
  F+   sum_{bdd} lo_j^4 nu_j + sig4 <= 3 vhi^2          (E R'^4 <= 3 q^2)
  ST4  t_N^2 sig2 - sig4 <= 0
  F-   -sum_{bdd} hi_j^4 nu_j - sig4 <= -L4             (E R'^4 >= 3q^2 - 2 mu1^2 q)
  HO   sum_{atoms in [v,oo)} nu_j <= 2 exp(-v^2/(2 vhi))  (Hoeffding for R')
  T1   -sum sup psi_j nu_j <= -1/2                      (Keller-Klein for R)   [cons 'T']
  T2   -sum sup chi_j nu_j <= -1/2                      (Keller-Klein for R')  [cons 'T']
  WIN  (1/2) nu(inside [u,u+w]) - (1/2) nu(meet I+) - (1/2) nu(meet I-) <= 0,
       near window [a,b), w = b-a-2 mu1 > 0, u >= 0, u >= b - 2 mu1, u + b > 0  (Lemma R for R')
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import linprog

from src.lp_cert import Cell

HALF = Fr(1, 2)


def exp_neg_up(y, terms=40, den=10 ** 12):
    """Rational >= exp(-y) for rational y >= 0 (1/partial sum of e^y, rounded up)."""
    y = Fr(y)
    s, t = Fr(1), Fr(1)
    for k in range(1, terms):
        t = t * y / k
        s += t
    v = 1 / s
    r = Fr(-((-v.numerator * den) // v.denominator), den)  # ceil
    assert r >= v
    return r


class Mesh:
    def __init__(self, pts):
        self.t = sorted(set(pts))
        assert self.t[0] == 0
        self.N = len(self.t) - 1
        self.nat = 2 * self.N + 2
        self.tf = np.array([float(v) for v in self.t])

    def pos(self, v):
        """atom index containing v >= 0; second value True if v is a mesh point."""
        k = bisect_left(self.t, v)
        if k <= self.N and self.t[k] == v:
            return 2 * k, True
        return 2 * k - 1, False  # open atom (t_{k-1}, t_k) or tail if k = N+1

    def rng(self, lo, lo_closed, hi, hi_closed, mode):
        """index range [i, j] (inclusive) of atoms inside / meeting the interval with endpoints
        lo <= hi (hi = None for +oo) in [0,oo).  Returns None if empty."""
        assert lo >= 0
        pl, ml = self.pos(lo)
        if hi is None:
            j = self.nat - 1
        else:
            ph, mh = self.pos(hi)
        if mode == "meet":
            i = pl + 1 if (ml and not lo_closed) else pl
            if hi is not None:
                j = ph - 1 if (mh and not hi_closed) else ph
        else:  # inside
            i = pl if (ml and lo_closed) else pl + 1
            if hi is not None:
                j = ph if (mh and hi_closed) else ph - 1
        if hi is not None and (hi < lo or (hi == lo and not (lo_closed and hi_closed))):
            return None
        return (i, j) if i <= j else None

    def bounds(self, j):
        if j == self.nat - 1:
            return self.t[self.N], None
        if j % 2 == 0:
            return self.t[j // 2], self.t[j // 2]
        return self.t[j // 2], self.t[j // 2 + 1]


def sup_on_atom(f, mesh, j, bps):
    lo, hi = mesh.bounds(j)
    if hi is not None and lo == hi:
        return f(lo)
    inner = [b for b in bps if b > lo and (hi is None or b < hi)]
    pts = sorted(inner)
    cands = list(pts)
    edges = [lo] + pts + ([hi] if hi is not None else [max(pts + [lo]) + 2])
    for a, b in zip(edges, edges[1:]):
        cands.append((a + b) / 2)
    return max(f(z) for z in cands)


class Row:
    """sparse ranges [(i, j, coef)], dense dict {j: coef}, b2, b4, rhs, name"""
    __slots__ = ("ranges", "dense", "b2", "b4", "rhs", "name")

    def __init__(self, name, rhs, ranges=(), dense=None, b2=Fr(0), b4=Fr(0)):
        self.name, self.rhs, self.ranges = name, Fr(rhs), list(ranges)
        self.dense, self.b2, self.b4 = dense or {}, Fr(b2), Fr(b4)

    def float_vec(self, nat):
        v = np.zeros(nat + 2)
        for i, j, c in self.ranges:
            v[i:j + 1] += float(c)
        for j, c in self.dense.items():
            v[j] += float(c)
        v[nat] += float(self.b2)
        v[nat + 1] += float(self.b4)
        return v


def _minmax(a1, b1, a2, m0, m1):
    """min over m in [m0,m1] of max(a1 + b1 m, a2 - m), b1 > 0."""
    inc = lambda m: a1 + b1 * m
    dec = lambda m: a2 - m
    if inc(m0) >= dec(m0):
        return inc(m0)
    if inc(m1) <= dec(m1):
        return dec(m1)
    return inc((a2 - a1) / (b1 + 1))


class Env:
    """Tight upper envelope over K of G(s;x,m) = (g(s+m)+g(|s-m|))/2 (proof in memo, E1)."""

    def __init__(self, x0, x1, m0, m1):
        half = Fr(1, 2)
        self.theta = [_minmax(1, 1, x0, m0, m1), _minmax(1, 1, x0 + half, m0, m1),
                      _minmax(1, 3, 2 * x0, m0, m1)]
        A = max(1 + 2 * m0, x0); B = max(1 + 2 * m0, x0 + half); C = max(1 + 4 * m0, 2 * x0)
        self.phi = [A + m0, B + m0, C + m0]
        self.m0, self.m1 = m0, m1
        self.bps = sorted(set(self.theta + self.phi + [b for b in (1 - m1, m1 - 1, m0 + 1) if b >= 0]))

    def __call__(self, s):
        v = Fr(0)
        for t in self.theta:
            v += HALF * (s > t)
        for t in self.phi:
            v += HALF * (s > t)
        v -= HALF * ((s <= 1 - self.m1) + (self.m1 - 1 <= s <= self.m0 + 1))
        return v


class LP2:
    def __init__(self, x0, x1, m0, m1, delta, smax, cons="VFHW", gridpts=None):
        x0, x1, m0, m1, delta, smax = map(Fr, (x0, x1, m0, m1, delta, smax))
        self.cell = Cell(x0, x1, m0, m1, "VFT" if "T" in cons else "VF")
        self.x0, self.x1, self.m0, self.m1, self.cons = x0, x1, m0, m1, cons
        self.wm = m1          # step bound of the variable whose law is nu (here R')
        self.delta = delta
        grid = [k * delta for k in range(int(smax / delta) + 1)]
        self.grid = grid
        self.env = Env(x0, x1, m0, m1)
        allbps = sorted(set(self.cell.bps) | set(self.env.bps))
        pts = set(grid) | {b for b in allbps if b <= grid[-1]}
        self.mesh = M = Mesh(pts)
        nat = M.nat
        c = self.cell
        self.obj = [sup_on_atom(self.env, M, j, allbps) for j in range(nat)]
        self.objf = np.array([float(v) for v in self.obj] + [0.0, 0.0])
        rows = []
        vlo, vhi = c.vlo, c.vhi
        tN = M.t[M.N]
        lo2 = {}
        hi2 = {}
        lo4 = {}
        hi4 = {}
        for j in range(nat - 1):
            lo, hi = M.bounds(j)
            lo2[j], hi2[j], lo4[j], hi4[j] = lo * lo, -hi * hi, lo ** 4, -hi ** 4
        if "V" in cons:
            rows.append(Row("V-", vhi, dense=lo2, b2=1))
            rows.append(Row("V+", -vlo, dense=hi2, b2=-1))
            rows.append(Row("ST2", 0, dense={nat - 1: tN * tN}, b2=-1))
        if "F" in cons:
            rows.append(Row("F+", 3 * vhi * vhi, dense=lo4, b4=1))
            rows.append(Row("ST4", 0, b2=tN * tN, b4=-1))
            # lower 4th moment: min over q in [vlo,vhi] of 3q^2 - 2 mu1^2 q
            qs = m1 * m1 / 3
            qq = min(max(qs, vlo), vhi)
            L4 = 3 * qq * qq - 2 * m1 * m1 * qq
            if L4 > 0:
                rows.append(Row("F-", -L4, dense=hi4, b4=-1))
        if "H" in cons:
            for v in grid[1:]:
                b = 2 * exp_neg_up(v * v / (2 * vhi))
                if b < 1:
                    r = M.rng(v, True, None, False, "inside")
                    rows.append(Row(f"HO v={v}", b, ranges=[(r[0], r[1], Fr(1))]))
        if "H" in cons:
            # E[s^2 1{s>tN}] <= 2e^{-y}(tN^2+2v), E[s^4 1{s>tN}] <= 2e^{-y}(tN^4+4v tN^2+8v^2), y = tN^2/(2v), v = vhi
            e = 2 * exp_neg_up(tN * tN / (2 * vhi))
            rows.append(Row("HT2", e * (tN * tN + 2 * vhi), b2=1))
            rows.append(Row("HT4", e * (tN ** 4 + 4 * vhi * tN * tN + 8 * vhi * vhi), b4=1))
        if "T" in cons:
            ps = {j: -sup_on_atom(c.psi, M, j, allbps) for j in range(nat)}
            ch = {j: -sup_on_atom(c.chi, M, j, allbps) for j in range(nat)}
            rows.append(Row("T1", -HALF, dense={j: v for j, v in ps.items() if v}))
            rows.append(Row("T2", -HALF, dense={j: v for j, v in ch.items() if v}))
        self.rows = rows
        self.winkeys = set()

    # ---------- Lemma R window rows ----------
    def win_row(self, a, b, u):
        """exact row for near window [a,b), far window [u, u+w], w = b-a-2 mu1."""
        M, m1 = self.mesh, self.wm
        w = b - a - 2 * m1
        assert w >= 0 and u >= 0 and u >= b - 2 * m1 and u + b > 0
        ranges = []
        r = M.rng(u, True, u + w, True, "inside") if u + w <= M.t[M.N] else M.rng(u, True, None, False, "inside")
        if u + w > M.t[M.N]:
            return None
        if r is None:
            return None
        ranges.append((r[0], r[1], HALF))
        if b > 0:  # I+ = [max(a,0), b)
            rp = M.rng(max(a, Fr(0)), True, b, False, "meet")
            if rp:
                ranges.append((rp[0], rp[1], -HALF))
        if a <= 0:  # I- = (-b, -a] cap [0,oo)
            if b > 0:
                rm = M.rng(Fr(0), True, -a, True, "meet")
            else:
                rm = M.rng(-b, False, -a, True, "meet")
            if rm:
                ranges.append((rm[0], rm[1], -HALF))
        return Row(f"WIN a={a} b={b} u={u}", 0, ranges=ranges)

    def search_windows(self, nu, top=40, tol=1e-9):
        """most violated window rows for float atom masses nu (len nat)."""
        M, d, m1 = self.mesh, self.delta, self.wm
        C = np.concatenate([[0.0], np.cumsum(nu)])
        g = self.grid
        G = len(g)
        gi = [M.pos(v)[0] for v in g]          # atom index (2k) of each grid point
        gi = np.array(gi)
        tf = M.tf
        out = []
        # signed grid a,b in {-g..g}; index s in [-(G-1), G-1]
        sg = np.arange(-(G - 1), G)
        val = sg * float(d)
        # near mass for window [a,b): I+ meet = atoms from pos(max(a,0)) to pos(b)-1 ; I- = atoms 0/pos(-b)+1 .. pos(-a)
        def atom_of(sidx):  # atom index of |grid point|
            return gi[np.abs(sidx)]
        kmin = -((-2 * m1) // d)  # ceil: l = k d >= 2 mu1
        for k in range(kmin, 2 * G - 1):
            L = k * d
            w = float(L - 2 * m1)
            ai = sg[: len(sg) - k]
            bi = ai + k
            near = np.zeros(len(ai))
            # I+
            pmask = bi > 0
            start = np.where(ai >= 0, atom_of(ai), 0)
            end = atom_of(bi) - 1
            near += np.where(pmask, 0.5 * (C[end + 1] - C[start]), 0.0)
            # I-
            nmask = ai <= 0
            start2 = np.where(bi > 0, 0, atom_of(bi) + 1)
            end2 = atom_of(ai)
            near += np.where(nmask, 0.5 * (C[end2 + 1] - C[start2]), 0.0)
            # far masses for u = grid point gk, [u, u+w]
            ends = np.searchsorted(tf, tf[gi // 2] + w + 1e-12, side="right") - 1
            valid = tf[gi // 2] + w <= tf[-1]
            far = np.where(valid, 0.5 * (C[2 * ends + 1] - C[gi]), -1.0)
            # suffix max with argmax
            sm = np.maximum.accumulate(far[::-1])[::-1]
            bval = bi * float(d)
            umin = np.maximum(np.maximum(0.0, bval - 2 * float(m1)), -bval + 1e-12)
            uidx = np.ceil(umin / float(d) - 1e-9).astype(int)
            ok = uidx < G
            uidx = np.minimum(uidx, G - 1)
            viol = np.where(ok, sm[uidx] - near, -1.0)
            for t in np.nonzero(viol > tol)[0]:
                u0 = int(uidx[t])
                out.append((viol[t], int(ai[t]), int(bi[t]), u0 + int(np.argmax(far[u0:]))))
        out.sort(reverse=True)
        res = []
        for v, ai_, bi_, ui in out:
            key = (ai_, bi_, ui)
            if key in self.winkeys:
                continue
            a, b, u = ai_ * d, bi_ * d, g[ui]
            if not (u >= b - 2 * m1 and u + b > 0 and u >= 0):
                continue
            row = self.win_row(a, b, u)
            if row is None:
                continue
            self.winkeys.add(key)
            res.append(row)
            if len(res) >= top:
                break
        return res

    # ---------- float LP ----------
    def solve(self, rows):
        nat = self.mesh.nat
        A = np.array([r.float_vec(nat) for r in rows])
        bvec = np.array([float(r.rhs) for r in rows])
        Aeq = np.zeros((1, nat + 2)); Aeq[0, :nat] = 1
        res = linprog(-self.objf, A_ub=A, b_ub=bvec, A_eq=Aeq, b_eq=[1.0],
                      bounds=[(0, None)] * (nat + 2), method="highs")
        if res.status != 0:
            return None
        return -res.fun, res.x, -res.ineqlin.marginals, res.eqlin.marginals

    def run(self, maxit=60, top=40, target=-1e-6):
        rows = list(self.rows)
        hist = []
        for it in range(maxit):
            sol = self.solve(rows)
            if sol is None:
                return None, rows, hist
            val, xv, y, _ = sol
            hist.append(val)
            if val <= target or "W" not in self.cons:
                break
            new = self.search_windows(xv[: self.mesh.nat], top=top)
            if not new:
                break
            rows += new
        self.cur_rows = rows
        return sol, rows, hist

    # ---------- exact verification ----------
    def verify(self, rows, y, den=1 << 30):
        """exact weak-duality bound from rationalised duals y >= 0."""
        nat = self.mesh.nat
        ys = []
        for r, yv in zip(rows, y):
            if yv > 1e-13:
                q = Fr(float(yv)).limit_denominator(den)
                if q > 0:
                    ys.append((r, q))
        diff = [Fr(0)] * (nat + 1)
        dense = [Fr(0)] * nat
        s2 = s4 = Fr(0)
        by = Fr(0)
        for r, q in ys:
            for i, j, c in r.ranges:
                diff[i] += q * c
                diff[j + 1] -= q * c
            for j, c in r.dense.items():
                dense[j] += q * c
            s2 += q * r.b2
            s4 += q * r.b4
            by += q * r.rhs
        if s2 < 0 or s4 < 0:
            return None, ys
        acc = Fr(0)
        z = None
        for j in range(nat):
            acc += diff[j]
            red = self.obj[j] - (acc + dense[j])
            z = red if z is None or red > z else z
        return by + z, ys
