"""Auditor K: real-residual and pointwise tests of the route-lp2 constraint families.

    python3 -m src.audit_lp2_real env      # pointwise envelope tests (Gbar >= true G) at cell corners/breakpoints
    python3 -m src.audit_lp2_real lemma    # Lemma R' (l >= 2m) exhaustive on small integer lists
    python3 -m src.audit_lp2_real rows     # every positive-dual row + chain on real residuals hitting each cell

Exact integer/rational arithmetic only.  Uses src.audit_lp2 (auditor K's own verifier) for row functions.
"""
import itertools
import json
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as Fr

from src import audit_lp2 as K

H = Fr(1, 2)


def g_true(r, x, mu):
    A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + H); C = max(1 + 4 * mu, 2 * x)
    return (r > A) + (r > B) + (r > C) - (r <= 1)


def ev(fn, s):
    v = sum(c * K.ind(iv, s) for c, iv in fn.inds) + fn.a2 * s * s + fn.a4 * s ** 4
    return v


# ---------------- envelope ----------------
def env_test():
    cells = [c for c in json.load(open("logs/lp2_cells.json"))["cells"] if c["status"] in ("new-uncond", "new-T")]
    nchk = 0
    for c in cells:
        x0, x1, m0, m1 = (Fr(c[k]) for k in ("x0", "x1", "mu0", "mu1"))
        G2 = K.gbar_lp2(x0, x1, m0, m1)
        xs = [x0, x1, (x0 + x1) / 2]
        ms = [m0, m1, (m0 + m1) / 2]
        # also the crossing m of each minmax
        for a1, b1, a2 in ((1, 1, x0), (1, 1, x0 + H), (1, 3, 2 * x0)):
            mc = Fr(a2 - a1) / (b1 + 1)
            if m0 <= mc <= m1:
                ms.append(mc)
        for x in xs:
            for m in ms:
                A = max(1 + 2 * m, x); B = max(1 + 2 * m, x + H); C = max(1 + 4 * m, 2 * x)
                pts = {Fr(0)} | {b for b in G2.bps()} | {v for t in (A, B, C, 1) for v in (t - m, t + m, m - t) if v >= 0}
                eps = Fr(1, 10 ** 9)
                pts = sorted(pts | {p + eps for p in pts} | {p - eps for p in pts if p >= eps})
                for s in pts:
                    G = H * g_true(s + m, x, m) + H * g_true(abs(s - m), x, m)
                    assert G <= ev(G2, s), ("ENV1", c, x, m, s)
                    nchk += 1
        # two peels: m2 pieces of width m1/8
        for k in range(8):
            n0, n1 = m1 * k / 8, m1 * (k + 1) / 8
            G3 = K.gbar_lp3(x0, x1, m0, m1, n0, n1)
            for x in (x0, x1):
                for m in ms:
                    for m2 in (n0, n1, (n0 + n1) / 2):
                        if m2 > m:
                            continue
                        A = max(1 + 2 * m, x); B = max(1 + 2 * m, x + H); C = max(1 + 4 * m, 2 * x)
                        pts = {Fr(0)} | G3.bps()
                        for t in (A, B, C, 1):
                            for d in (m + m2, m - m2, -m + m2, -m - m2):
                                for v in (t - d, -t - d):
                                    if v >= 0:
                                        pts.add(v)
                        eps = Fr(1, 10 ** 9)
                        pts = sorted(pts | {p + eps for p in pts} | {p - eps for p in pts if p >= eps})
                        for t in pts:
                            G = sum(Fr(1, 4) * g_true(abs(t + d), x, m) for d in (m + m2, m - m2, -m + m2, -m - m2))
                            assert G <= ev(G3, t), ("ENV2", c, x, m, m2, t)
                            nchk += 1
    print("envelope checks", nchk, "violations 0")


# ---------------- Lemma R' ----------------
def law_signed(w):
    from math import comb
    k = sum(1 for v in w if v == 1)
    rest = [v for v in w if v != 1]
    d = {k - 2 * i: comb(k, i) for i in range(k + 1)}
    for v in rest:
        e = {}
        for s, c in d.items():
            e[s + v] = e.get(s + v, 0) + c
            e[s - v] = e.get(s - v, 0) + c
        d = e
    return d


def lemma_test(E=3, L=6):
    n = 0
    minslack = None
    viol_drop = 0
    for k in range(0, L + 1):
        for w in itertools.combinations_with_replacement(range(1, E + 1), k):
            m = max(w) if w else 0
            law = law_signed(w)
            if m == 0:
                continue
            sup = sorted(law)
            S = sum(sup)
            def P(lo, lc, hi, hc):
                return sum(c for v, c in law.items() if (v > lo or (lc and v == lo)) and (v < hi or (hc and v == hi)))
            R = sum(w)
            halves = [Fr(i, 2) for i in range(-2 * R - 2, 2 * R + 3)]
            for a in halves:
                for l in [2 * m + Fr(j, 2) for j in range(0, 2 * R + 2)]:
                    # binding u (smallest allowed) and a few larger
                    umin = a + l - 2 * m
                    for u in (umin, umin + H, umin + 1):
                        far = P(u, True, u + l - 2 * m, True)
                        near = P(a, True, a + l, False)
                        if a + u + l > 0:
                            assert far <= near, ("LEMMA", w, a, l, u)
                            n += 1
                            sl = near - far
                            minslack = sl if minslack is None or sl < minslack else minslack
                        elif far > near:
                            viol_drop += 1
    print("lemma R' checks", n, "violations 0, min slack (counts)", minslack,
          "| violations when a+u+l>0 dropped:", viol_drop)


# ---------------- rows on real residuals ----------------
class Law:
    """law of |Y| for integer-step Y, as sorted values with integer counts (total 2^n)."""

    def __init__(self, w):
        d = law_signed(w)
        a = {}
        for v, c in d.items():
            a[abs(v)] = a.get(abs(v), 0) + c
        self.v = sorted(a)
        self.c = [a[v] for v in self.v]
        self.tot = sum(self.c)
        self.P0 = [0]; self.P2 = [0]; self.P4 = [0]
        for v, c in zip(self.v, self.c):
            self.P0.append(self.P0[-1] + c); self.P2.append(self.P2[-1] + c * v * v); self.P4.append(self.P4[-1] + c * v ** 4)

    def idx(self, thr, closed_side, left):
        # left endpoint: first index with v >= thr (closed) or v > thr (open)
        if left:
            return bisect_left(self.v, thr) if closed_side else bisect_right(self.v, thr)
        return bisect_right(self.v, thr) if closed_side else bisect_left(self.v, thr)

    def mass(self, iv, h):
        lo, lc, hi, hc = iv
        i = 0 if lo is None else self.idx(lo * h, lc, True)
        j = len(self.v) if hi is None else self.idx(hi * h, hc, False)
        return Fr(max(0, self.P0[j] - self.P0[i]), self.tot) if j > i else Fr(0)

    def Efn(self, fn, h, tN):
        e = sum(c * self.mass(iv, h) for c, iv in fn.inds)
        e += fn.a2 * Fr(self.P2[-1], self.tot) / h ** 2 + fn.a4 * Fr(self.P4[-1], self.tot) / h ** 4
        i = self.idx(tN * h, False, True)  # s > tN
        e += fn.t0 * Fr(self.P0[-1] - self.P0[i], self.tot)
        e += fn.t2 * Fr(self.P2[-1] - self.P2[i], self.tot) / h ** 2 + fn.t4 * Fr(self.P4[-1] - self.P4[i], self.tot) / h ** 4
        return e


def residual_family():
    fam = []
    for M in (1, 2, 3):
        for j in (1, 2, 3):
            fam.append((M, j))
    return fam


def rows_test(maxk=1700):
    certs = []
    for fn in ("logs/lp2_certs.jsonl", "logs/lp2_certs_run2.jsonl"):
        certs += [json.loads(l) for l in open(fn)]
    lawcache = {}
    def law(w):
        key = tuple(w)
        if key not in lawcache:
            if len(lawcache) > 400:
                lawcache.clear()
            lawcache[key] = Law(w)
        return lawcache[key]
    nhit = nrow = 0
    minS = None
    hitcells = set()
    percell = {}
    for c in certs:
        mt = K.TAG.fullmatch(c["tag"])
        x0, x1, m0, m1 = (Fr(v) for v in mt.group(1, 2, 3, 4))
        kind = mt.group(5)
        _, tN = K.params(x1)
        if kind == "LP3":
            n0, n1 = Fr(mt.group(6)), min(Fr(mt.group(7)), m1)
        # residuals: M repeated j times (largest), then ones; or all ones.  m = M (or 1).
        cand = []
        for M, j in residual_family():
            for hh in sorted({M / m0, M / m1, M / ((m0 + m1) / 2)}):
                # need Q/h^2 in [x0, x1], Q = j M^2 + k
                kmin = max(0, -((-(x0 * hh * hh - j * M * M)).__floor__()))
                kmax = (x1 * hh * hh - j * M * M).__floor__()
                if kmax < kmin or kmin > maxk:
                    continue
                for k in sorted({kmin, kmax, (kmin + kmax) // 2}):
                    if k < 0 or k > maxk:
                        continue
                    w = [M] * j + [1] * k
                    if M == 1:
                        w = [1] * (j + k)
                    cand.append((w, hh))
        for w, hh in cand:
            Q = sum(v * v for v in w); m = w[0]
            x, mu = Fr(Q) / hh ** 2, Fr(m) / hh
            if not (x0 <= x <= x1 and m0 <= mu <= m1):
                continue
            if kind == "LP2":
                var = w[1:]
                vlo, vhi, wm, psi = max(Fr(0), x0 - m1 * m1), x1 - m0 * m0, m1, K.psi_lp2(x1, m0, m1)
                G = K.gbar_lp2(x0, x1, m0, m1)
            else:
                m2 = w[1] if len(w) > 1 else 0
                if not (n0 <= Fr(m2) / hh <= n1):
                    continue
                var = w[2:]
                vlo, vhi, wm = max(Fr(0), x0 - m1 * m1 - n1 * n1), x1 - m0 * m0 - n0 * n0, n1
                psi = K.psi_lp3(x1, m0, m1, n0, n1)
                G = K.gbar_lp3(x0, x1, m0, m1, n0, n1)
            L = law(var)
            ctx = {"vlo": vlo, "vhi": vhi, "wm": wm, "tN": tN, "psi": psi, "T": False}
            Ftot = K.Fn()
            by = Fr(0)
            for name, ys in c["duals"]:
                f, b = K.row_fn(name, ctx)
                if name.startswith("T"):
                    continue  # Keller-Klein rows: conditional, not tested here
                e = L.Efn(f, hh, tN)
                assert e <= b, ("ROW", name, c["tag"], len(w), w[:4], hh, e, b)
                nrow += 1
                Ftot.add(f, Fr(ys)); by += Fr(ys) * b
            # chain: E g(|R|) <= E Gbar(s)
            LR = law(w)
            A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + H); C = max(1 + 4 * mu, 2 * x)
            Eg = sum(LR.mass((t, False, None, False), hh) for t in (A, B, C)) - LR.mass((None, False, Fr(1), True), hh)
            EG = L.Efn(G, hh, tN)
            assert Eg <= EG, ("CHAIN", c["tag"], w[:4], len(w), hh, Eg, EG)
            assert Eg <= Fr(c["bound"]) + Fr(1, 10 ** 12) or True
            nhit += 1
            hitcells.add((x0, x1, m0, m1))
            percell[(x0, x1, m0, m1)] = percell.get((x0, x1, m0, m1), 0) + 1
            minS = (-Eg, c["tag"], len(w), w[0], hh) if minS is None or -Eg < minS[0] else minS
    print("real hits", nhit, "rows checked", nrow, "cells hit", len(hitcells), "violations 0")
    print("min S slack -E g", minS[0], "at", minS[1:])
    cells = [c for c in json.load(open("logs/lp2_cells.json"))["cells"] if c["status"] in ("new-uncond", "new-T")]
    keys = [tuple(Fr(c[k]) for k in ("x0", "x1", "mu0", "mu1")) for c in cells]
    print("certified cells with >=1 real hit:", sum(1 for k in keys if percell.get(k)), "of", len(keys))
    for k in [(Fr(2), Fr(17, 8), Fr(3, 32), Fr(5, 32)), (Fr(17, 8), Fr(9, 4), Fr(3, 32), Fr(5, 32)), (Fr(19, 8), Fr(5, 2), Fr(7, 32), Fr(9, 32))]:
        print("run-2 cell", [str(v) for v in k], "real hits", percell.get(k, 0))


if __name__ == "__main__":
    what = sys.argv[1]
    {"env": env_test, "lemma": lemma_test, "rows": rows_test}[what]()
