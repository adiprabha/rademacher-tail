"""Auditor H: independent exact re-verification of route-(ii) cell certificates.

Does NOT import src.lp_cert / src.lp_validate.  Reads only the printed rationals
(OK lines) of logs/lp_cert_VFT.out as data.  Scale h = 1, x = Q/h^2, mu = m/h,
R = mu*eps + R', s = |R'|, q = x - mu^2.

Checks per cell K = [x0,x1] x [u0,u1] with certificate (al, be, y4, t1, t2):
 (1) SYMBOLIC: Phi_K(s) = al + be s^2 + y4 s^4 - t1 psi_K - t2 chi_K - Gbar_K >= 0 for all s >= 0,
     with the auditor's own cell envelope (derived in memos/audit_lp.md), exact piecewise:
     on every open piece between breakpoints the quadratic in u = s^2 is minimised exactly;
     every breakpoint is evaluated as a point.  sqrt bounds rounded up with denominator 10^12.
 (2) OBJECTIVE: max over q in [qlo, qhi] of al + be q + 3 y4 q^2 - (t1+t2)/2 <= 0 (convex in q).
 (3) GRID: Phi_K >= 0 on s in (1/512) Z cap [0, smax] and at breakpoints +- 10^-9.
 (4) TRUE-POINT: at 25 rational (x, mu) in K incl. corners, the inequality with the TRUE step
     functions (exact squared comparisons for sqrt) holds on the grid, and the objective at true q.
 (5) ADVERSARIAL: integer residuals w (m = w[0], R' = w[1:]) and rational h with (Q/h^2, m/h) in K,
     incl. h at the cell edges mu = u0, mu = u1 and x = x0, x1 when rational: exact law, check
     V, F, T1, T2, E g <= certificate bound <= 0, and S.
Run: python3 -m src.audit_lp
"""
import hashlib
import re
import sys
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import isqrt

HALF = Fr(1, 2)
LOG = "logs/lp_cert_VFT.out"


def sqrt_hi(v, den=10 ** 12):
    v = Fr(v)
    if v <= 0:
        return Fr(0)
    n = isqrt(v.numerator * den * den // v.denominator) + 1
    r = Fr(n, den)
    assert r * r >= v
    return r


def le_sqrt(a, v):  # a <= sqrt(v), exact, v >= 0
    return a <= 0 or a * a <= v


def parse():
    pat = re.compile(r"OK x\[([^,]+),([^\]]+)\] mu\[([^,]+),([^\]]+)\] alpha=(\S+) beta=(\S+) y4=(\S+) t1=(\S+) t2=(\S+)")
    out = []
    for line in open(LOG):
        mt = pat.match(line)
        if mt:
            out.append(tuple(Fr(g) for g in mt.groups()))
    return out


def cuts(x, u):
    return (max(1 + 2 * u, x), max(1 + 2 * u, x + HALF), max(1 + 4 * u, 2 * x))


class Env:
    """Auditor's envelope over K."""

    def __init__(self, x0, x1, u0, u1):
        self.x0, self.x1, self.u0, self.u1 = x0, x1, u0, u1
        self.c = cuts(x0, u0)                 # cuts are nondecreasing in x and mu
        self.qlo = max(Fr(0), x0 - u1 * u1)
        self.qhi = x1 - u0 * u0
        self.r1 = sqrt_hi(x1)
        self.r2 = sqrt_hi(self.qhi)
        b = {Fr(0)}
        for c in self.c:
            b |= {c - u1, c + u0, u1 - c}
        b |= {1 - u1, u1 - 1, u0 + 1, self.r1 - u0, u0 - self.r1, u1 + self.r1, self.r2}
        self.bps = sorted(z for z in b if z >= 0)

    def G(self, s):
        # tails: exists (x,mu) in K with s+mu > c  <=> s > c_K - u1 ;  |s-mu| > c <=> s > c_K + u0 or s < u1 - c_K
        g = Fr(0)
        for c in self.c:
            g += HALF * (int(s > c - self.u1) + int(s > c + self.u0 or s < self.u1 - c))
        # p: forall (x,mu) in K: s+mu <= 1 <=> s <= 1 - u1 ; |s-mu| <= 1 <=> u1-1 <= s <= u0+1
        g -= HALF * (int(s <= 1 - self.u1) + int(self.u1 - 1 <= s <= self.u0 + 1))
        return g

    def psi(self, s):   # >= (1{s+mu <= sqrt x} + 1{|s-mu| <= sqrt x})/2 on K
        return HALF * (int(s <= self.r1 - self.u0) + int(self.u0 - self.r1 <= s <= self.u1 + self.r1))

    def chi(self, s):   # >= 1{s <= sqrt q}
        return Fr(int(s <= self.r2))


def phi_at(e, cert, s):
    al, be, y4, t1, t2 = cert
    return al + be * s * s + y4 * s ** 4 - t1 * e.psi(s) - t2 * e.chi(s) - e.G(s)


def qmin(al, be, y4, lo, hi):
    """exact min of al + be u + y4 u^2 over [lo, hi] (hi None = +inf); None if -inf."""
    f = lambda u: al + be * u + y4 * u * u
    c = [lo]
    if hi is not None:
        c.append(hi)
    if y4 > 0:
        v = -be / (2 * y4)
        if v > lo and (hi is None or v < hi):
            c.append(v)
    elif y4 == 0 and hi is None and be < 0:
        return None
    elif y4 < 0:
        return None
    return min(f(u) for u in c)


def symbolic(e, cert):
    al, be, y4, t1, t2 = cert
    worst = None
    bp = e.bps
    for i, z in enumerate(bp):
        v = phi_at(e, cert, z)
        worst = v if worst is None else min(worst, v)
        nxt = bp[i + 1] if i + 1 < len(bp) else None
        mid = (z + nxt) / 2 if nxt is not None else z + 7
        steps = -t1 * e.psi(mid) - t2 * e.chi(mid) - e.G(mid)
        pm = qmin(al, be, y4, z * z, nxt * nxt if nxt is not None else None)
        if pm is None:
            return None
        worst = min(worst, pm + steps)
    return worst


def objective(e, cert):
    al, be, y4, t1, t2 = cert
    return max(al + be * q + 3 * y4 * q * q - (t1 + t2) / 2 for q in (e.qlo, e.qhi))


def grid(e, cert, smax, step=Fr(1, 512)):
    worst = None
    n = int(smax / step) + 1
    pts = [k * step for k in range(n)]
    eps = Fr(1, 10 ** 9)
    for z in e.bps:
        pts += [z, z + eps] + ([z - eps] if z >= eps else [])
    for s in pts:
        v = phi_at(e, cert, s)
        worst = v if worst is None else min(worst, v)
    return worst


def true_phi(cert, x, u, s):
    al, be, y4, t1, t2 = cert
    q = x - u * u
    A, B, C = cuts(x, u)
    g = Fr(0)
    for c in (A, B, C):
        g += HALF * (int(s + u > c) + int(abs(s - u) > c))
    g -= HALF * (int(s + u <= 1) + int(abs(s - u) <= 1))
    T1 = HALF * (int(le_sqrt(s + u, x)) + int(le_sqrt(abs(s - u), x)))
    T2 = Fr(int(le_sqrt(s, q)))
    return al + be * s * s + y4 * s ** 4 - t1 * T1 - t2 * T2 - g


def true_points(e, cert, smax):
    worst = None
    xs = [e.x0 + (e.x1 - e.x0) * k / 4 for k in range(5)]
    us = [e.u0 + (e.u1 - e.u0) * k / 4 for k in range(5)]
    step = Fr(1, 256)
    for x in xs:
        for u in us:
            if u * u > x:
                continue
            q = x - u * u
            al, be, y4, t1, t2 = cert
            ob = al + be * q + 3 * y4 * q * q - (t1 + t2) / 2
            assert ob <= 0, ("true objective", x, u, ob)
            pts = [k * step for k in range(int(smax / step) + 1)]
            for c in cuts(x, u):
                pts += [c - u, c + u, c - u + Fr(1, 10 ** 9), c + u + Fr(1, 10 ** 9)]
            pts += [1 - u, 1 + u, u - 1, 1 - u + Fr(1, 10 ** 9), 1 + u + Fr(1, 10 ** 9)]
            for s in pts:
                if s < 0:
                    continue
                v = true_phi(cert, x, u, s)
                worst = v if worst is None else min(worst, v)
    return worst


# ---------------- exact laws of integer Rademacher sums (own convolution) ----------------
def law_abs(w):
    d = {0: 1}
    for a in w:
        nd = {}
        for k, c in d.items():
            nd[k + a] = nd.get(k + a, 0) + c
            nd[k - a] = nd.get(k - a, 0) + c
        d = nd
    tot = 2 ** len(w)
    out = {}
    for k, c in d.items():
        out[abs(k)] = out.get(abs(k), 0) + Fr(c, tot)
    return out


def adversarial(cells, sel, maxstep, maxlen):
    lists = []
    for L in range(1, maxlen + 1):
        for comb in combinations_with_replacement(range(maxstep, 0, -1), L):
            lists.append(tuple(sorted(comb, reverse=True)))
    hits = 0
    minslack = None
    worst = None
    cache = {}
    for w in lists:
        m, Q = w[0], sum(a * a for a in w)
        hs = set()
        for idx in sel:
            x0, x1, u0, u1 = cells[idx][:4]
            if u0 > 0:
                hs.add(m / u0)
            if u1 > 0:
                hs.add(m / u1)
            for xx in (x0, x1):
                if xx > 0:
                    r = Fr(Q) / xx
                    sn, sd = isqrt(r.numerator), isqrt(r.denominator)
                    if sn * sn == r.numerator and sd * sd == r.denominator:
                        hs.add(Fr(sn, sd))
        for k in range(1, 8 * sum(w) + 1):
            hs.add(Fr(k, 8))
        hs = [h for h in hs if h > 0]
        if w not in cache:
            cache[w] = (law_abs(w), law_abs(w[1:]))
        lawR, lawS = cache[w]
        for h in hs:
            x, u = Fr(Q) / (h * h), Fr(m) / h
            for idx in sel:
                x0, x1, u0, u1, al, be, y4, t1, t2 = cells[idx]
                if not (x0 <= x <= x1 and u0 <= u <= u1):
                    continue
                hits += 1
                A, B, C = cuts(x, u)
                Eg = sum(p * (int(r / h > A) + int(r / h > B) + int(r / h > C) - int(r / h <= 1)) for r, p in lawR.items())
                ss = [(Fr(s) / h, p) for s, p in lawS.items()]
                q = x - u * u
                E2 = sum(p * s * s for s, p in ss)
                E4 = sum(p * s ** 4 for s, p in ss)
                T1 = sum(p * HALF * (int(le_sqrt(s + u, x)) + int(le_sqrt(abs(s - u), x))) for s, p in ss)
                T2 = sum(p * int(le_sqrt(s, q)) for s, p in ss)
                # same quantity computed from law of R directly (peel identity)
                T1R = sum(p for r, p in lawR.items() if le_sqrt(r / h, x))
                assert T1 == T1R, (w, h)
                assert E2 == q and E4 <= 3 * q * q and T1 >= HALF and T2 >= HALF, (w, h)
                bound = al + be * E2 + y4 * E4 - t1 * T1 - t2 * T2
                assert Eg <= bound <= 0, (w, h, idx, Eg, bound)
                sl = -Eg
                if minslack is None or sl < minslack:
                    minslack, worst = sl, (w, h, idx)
    return hits, minslack, worst


def fake():
    x, u = Fr(3, 2), HALF
    lawS = {Fr(11, 20): Fr(461, 840), Fr(31, 20): Fr(379, 840)}
    q = x - u * u
    lawR = {}
    for s, p in lawS.items():
        for r in (s + u, abs(s - u)):
            lawR[r] = lawR.get(r, 0) + p / 2
    A, B, C = cuts(x, u)
    E2 = sum(p * s * s for s, p in lawS.items())
    E4 = sum(p * s ** 4 for s, p in lawS.items())
    T2 = sum(p for s, p in lawS.items() if le_sqrt(s, q))
    T1 = sum(p for r, p in lawR.items() if le_sqrt(r, x))
    val = sum(p * (int(r > A) + int(r > B) + int(r > C) - int(r <= 1)) for r, p in lawR.items())
    print("FAKE law|R|", sorted((str(k), str(v)) for k, v in lawR.items()), "cuts", A, B, C)
    print("FAKE E2", E2, "q", q, "E4", E4, "3q^2", 3 * q * q, "T1", T1, "T2", T2, "value", val,
          "3q^2-2mu^2q", 3 * q * q - 2 * u * u * q, "sum probs", sum(lawS.values()))


def main():
    cells = parse()
    print("parsed OK cells", len(cells))
    h = hashlib.sha256()
    nsym = 0
    for i, c in enumerate(cells):
        e = Env(*c[:4])
        cert = c[4:]
        assert cert[2] >= 0 and cert[3] >= 0 and cert[4] >= 0, i
        w = symbolic(e, cert)
        ob = objective(e, cert)
        ok = w is not None and w >= 0 and ob <= 0
        h.update(f"{i} {w} {ob}".encode())
        if not ok:
            print("SYMBOLIC FAIL", i, [str(v) for v in c[:4]], w, ob)
        else:
            nsym += 1
    print("symbolic+objective verified on", nsym, "of", len(cells), "cells; digest", h.hexdigest()[:16])
    # selection
    T = [i for i, c in enumerate(cells) if c[7] > 0 or c[8] > 0]
    VF = [i for i, c in enumerate(cells) if not (c[7] > 0 or c[8] > 0)]
    print("T-cells", len(T), "VF-only cells", len(VF))
    bymu = sorted(range(len(cells)), key=lambda i: (cells[i][2], cells[i][0]))
    sel = set(bymu[:4]) | set(bymu[-4:])
    # boundary: per mu-strip lower edge u0, the cells with largest x1 and smallest x0
    strips = {}
    for i, c in enumerate(cells):
        strips.setdefault((c[2], c[3]), []).append(i)
    for j, (k, ids) in enumerate(sorted(strips.items())):
        if j % 4 == 0:
            sel.add(max(ids, key=lambda i: cells[i][1]))
            sel.add(min(ids, key=lambda i: cells[i][0]))
    sel |= set(T[::12]) | set(VF[::25])
    sel = sorted(sel)
    print("selected", len(sel), "cells:", ";".join(f"{i}:x[{cells[i][0]},{cells[i][1]}]mu[{cells[i][2]},{cells[i][3]}]{'T' if i in T else 'VF'}" for i in sel))
    for i in sel:
        c = cells[i]
        e = Env(*c[:4])
        smax = max(e.bps) + 4
        g = grid(e, c[4:], smax)
        tp = true_points(e, c[4:], smax)
        if g < 0 or tp < 0:
            print("GRID/TRUE FAIL", i, g, tp)
    print("grid + true-point checks done on", len(sel), "cells")
    hits, ms, worst = adversarial(cells, sel, int(sys.argv[1]) if len(sys.argv) > 1 else 6,
                                  int(sys.argv[2]) if len(sys.argv) > 2 else 6)
    print("adversarial (residual,h,cell) hits", hits, "all chains passed; min S slack", ms, "at", worst)
    fake()


if __name__ == "__main__":
    main()
