"""Falsification tests for Lemma ZB2 and Theorem G+ (memos/route_gplus.md).

All laws are exact (integer weights, Fractions).  Work in R-units: u = t sqrt(Q).
  P*(u) := P(sqrt(Q) W* <= u) = sum_i (w_i^2/Q) E clip((u - Y_i + w_i)/(2 w_i), 0, 1)   (exact rational)
  ER(u) := E[R; R > u]  (exact),   M(t) = ER(u)/sqrt(Q).
T1 (L1, L2) at u = every atom of R in (0, L], atom +- 1/(4 g) (g = gcd-ish spacing), and a 1/8-grid:
      P*(u) - Phi(t) >= -m'^2 [eta(t)/3 + (t/2) M(t)]   and   P*(u) - Phi(t) <= m'^2 (2+t^2)/3.
   Phi(t), t = u/sqrt(Q) irrational: enclosed by a 256-bit fixed-point series at rational endpoints
   t_lo <= t <= t_hi (sqrt(Q) by isqrt), so a reported PASS/FAIL is rigorous; ties -> UNDECIDED.
T2 (density facts, purely rational): q(u) := sum_i (w_i/2) P(|Y_i - u| < w_i) <= ER(u)  [q <= M],
   and P*(u) - P*(u - d) >= d ER(u)/Q for 0 <= u-d  [L3 averaging step],
   and P*(b) - P*(a) = (1/Q) int_a^b ER(s) ds exactly (zero-bias density E[W;W>t]).
T3 S chain: exact S slack (src.s_test) at (R,h) near the certified kappa boundary is >= the
   certified box lower bound Gam_lo - err (box = z-cell x [mu,mu]); and S slack >= 0 there.
Run: python3 -m src.gplus_test [quick]
"""
import math
import random
import sys
from collections import Counter
from fractions import Fraction as F

from src import gauss_phi as G
from src import gplus_cert as C
from src import poly
from src import s_test

PB = 256
ONEP = 1 << PB


def _S_series_fixed(p, q):
    """(lo, hi) ints over 2^PB enclosing S(t) = sum (-1)^k t^{2k+1}/(2^k k!(2k+1)), t = p/q >= 0."""
    if p == 0:
        return 0, 0
    ulo = (p << PB) // q
    uhi = -((-(p << PB)) // q)
    slo = shi = 0
    k = 0
    t2n, t2d = p * p, q * q
    while True:
        tlo = ulo // (2 * k + 1)
        thi = -((-uhi) // (2 * k + 1))
        if k % 2 == 0:
            slo += tlo
            shi += thi
        else:
            slo -= thi
            shi -= tlo
        k += 1
        ulo = (ulo * t2n) // (t2d * 2 * k)
        uhi = -((-(uhi * t2n)) // (t2d * 2 * k))
        nthi = -((-uhi) // (2 * k + 1))
        if 2 * k * t2d > t2n + 2 * t2d and nthi <= 1:
            return slo - nthi, shi + nthi
        assert k < 5000


def Phi_iv(t):
    """[lo, hi] Fractions enclosing Phi(t), t Fraction in [0, 9]."""
    t = F(t)
    assert 0 <= t <= 9
    slo, shi = _S_series_fixed(t.numerator, t.denominator)
    cl, ch = G.INV_SQRT2PI_LO, G.INV_SQRT2PI_HI        # over 2^G.P
    lo = F(1, 2) + F(slo * cl, ONEP << G.P)
    hi = F(1, 2) + F(shi * ch, ONEP << G.P)
    return lo, hi


def sqrt_bounds(Q):
    """[l, u] Fractions with l <= sqrt(Q) <= u, 2^-120 accuracy."""
    s = math.isqrt(Q << 240)
    lo = F(s, 1 << 120)
    hi = F(s + 1, 1 << 120)
    return lo, hi


class Law:
    def __init__(self, w):
        self.w = sorted(int(x) for x in w)
        self.Q = sum(x * x for x in self.w)
        self.m = max(self.w)
        self.L = sum(self.w)
        self.atoms = self._law(self.w)              # dict value -> count (total 2^n)
        self.tot = 1 << len(self.w)
        self.Y = {}
        for v in set(self.w):
            rest = list(self.w)
            rest.remove(v)
            self.Y[v] = (self._law(rest), 1 << len(rest))
        self.mult = Counter(self.w)

    @staticmethod
    def _law(w):
        c = poly.subset_counts(w)
        Ls = sum(w)
        return {Ls - 2 * j: cnt for j, cnt in enumerate(c) if cnt}

    def Pstar(self, u):
        s = F(0)
        for v, c in self.mult.items():
            law, tot = self.Y[v]
            acc = F(0)
            for y, cnt in law.items():
                r = F(u - y + v, 2 * v)
                if r >= 1:
                    acc += cnt
                elif r > 0:
                    acc += cnt * r
            s += c * v * v * acc / tot
        return s / self.Q

    def ER(self, u):
        return F(sum(y * c for y, c in self.atoms.items() if y > u), self.tot)

    def q(self, u):
        s = F(0)
        for v, c in self.mult.items():
            law, tot = self.Y[v]
            s += c * F(v, 2) * F(sum(cnt for y, cnt in law.items() if abs(y - u) < v), tot)
        return s

    def int_ER(self, a, b):
        """int_a^b E[R; R > s] ds exactly (piecewise constant in s)."""
        pts = sorted(set([a, b] + [F(y) for y in self.atoms if a < y < b]))
        tot = F(0)
        for l, r in zip(pts, pts[1:]):
            tot += (r - l) * self.ER((l + r) / 2)
        return tot


def t1_point(law, u, sq):
    """returns (gapL1, gapL2) as rigorous lower bounds (Fractions), or None if t>9."""
    tlo, thi = u / sq[1], u / sq[0]
    if thi > 9:
        return None
    Ps = law.Pstar(u)
    plo, _ = Phi_iv(tlo)
    _, phi = Phi_iv(thi)
    mp2 = F(law.m * law.m, law.Q)
    # L1: Ps - Phi(t) + m'^2[eta/3 + t M/2] >= 0 ; lower bound of LHS:
    g1 = Ps - phi + mp2 * (eta_lo(tlo, thi) / 3 + tlo / 2 * (law.ER(u) / sq[1]))
    # L2: m'^2(2+t^2)/3 - (Ps - Phi(t)) >= 0 ; lower bound:
    g2 = mp2 * (2 + tlo * tlo) / 3 - (Ps - plo)
    return g1, g2


def eta_lo(tlo, thi):
    return 6 * Phi_iv(tlo)[0] / (thi ** 4 + 6 * thi * thi + 3)


def test_laws(quick):
    random.seed(20261221)
    laws = [[1] * n for n in (list(range(1, 41)) + ([60, 100, 160] if not quick else []))]
    laws += [[2] * a + [1] * b for a in (1, 2, 3, 5, 8) for b in (1, 3, 7, 15, 30)]
    laws += [[3] * a + [2] * b + [1] * c for a, b, c in [(1, 1, 1), (2, 3, 5), (3, 3, 10), (1, 5, 20), (4, 1, 12)]]
    laws += [[5, 2, 2, 1, 1, 1, 1, 1], [4, 4, 3], [3, 4], [8, 1], [7, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
    nr = 20 if quick else 60
    laws += [[random.randint(1, 9) for _ in range(random.randint(2, 14))] for _ in range(nr)]
    laws += [[random.randint(1, 40) for _ in range(random.randint(10, 18))] for _ in range(nr // 4)]
    return laws


def T1T2(quick):
    st = Counter()
    w1 = w2 = w3 = w4 = None
    for w in test_laws(quick):
        law = Law(w)
        sq = sqrt_bounds(law.Q)
        g = 0
        for x in law.w:
            g = math.gcd(g, x)
        us = set()
        for y in law.atoms:
            if y > 0:
                for d in (0, F(-g, 4), F(g, 4)):
                    us.add(F(y) + d)
        for k in range(1, 8 * 4 + 1):
            us.add(sq[0] * F(k, 8) // 1)
        us = sorted(us)
        if len(us) > 300:                      # large laws: deterministic subsample
            us = sorted(random.Random(len(us) * 7919 + law.Q).sample(us, 300))
        for u in us:
            if u <= 0:
                continue
            r = t1_point(law, u, sq)
            if r is None:
                continue
            for name, gap in (("L1", r[0]), ("L2", r[1])):
                st[name + "_checks"] += 1
                if gap < 0:
                    st[name + "_negative_lowerbound"] += 1
            if w1 is None or r[0] < w1[0]:
                w1 = (r[0], tuple(w) if len(w) < 12 else ("len", len(w), max(w)), u)
            if w2 is None or r[1] < w2[0]:
                w2 = (r[1], tuple(w) if len(w) < 12 else ("len", len(w), max(w)), u)
            # T2 rational facts
            gq = law.ER(u) - law.q(u)
            st["q<=M_checks"] += 1
            if gq < 0:
                st["q<=M_FAIL"] += 1
            if w3 is None or gq < w3[0]:
                w3 = (gq, tuple(w) if len(w) < 12 else ("len", len(w)), u)
            for dd in (F(g, 2), F(law.m), F(3 * law.m)):
                if u - dd >= 0:
                    ga = law.Pstar(u) - law.Pstar(u - dd) - dd * law.ER(u) / law.Q
                    st["avg_checks"] += 1
                    if ga < 0:
                        st["avg_FAIL"] += 1
                    if w4 is None or ga < w4[0]:
                        w4 = (ga, tuple(w) if len(w) < 12 else ("len", len(w)), u, dd)
        # density identity on a few intervals
        for a, b in ((F(0), F(law.m)), (F(1, 3), F(law.L)), (F(-law.L - 1), F(law.L + 1))):
            lhs = law.Pstar(b) - law.Pstar(a)
            rhs = law.int_ER(a, b) / law.Q
            st["density_checks"] += 1
            if lhs != rhs:
                st["density_FAIL"] += 1
    return st, w1, w2, w3, w4


def load_cells():
    rows = {}
    for fn in ("logs/gplus_cert_A.out", "logs/gplus_cert_B.out"):
        with open(fn) as f:
            for line in f:
                if line.startswith("cell "):
                    a, b, k = line.split()[1:4]
                    rows[F(a)] = (F(a), F(b), F(k))
    return rows


def T3(quick):
    rows = load_cells()
    st = Counter()
    worst_chain = worst_slack = None
    shapes = []
    for n in range(4, 400 if not quick else 120, 3):
        shapes.append([1] * n)
    for a in (2, 5, 10, 20):
        for b in (10, 30, 80, 200):
            shapes.append([2] * a + [1] * b)
    for a, b, c in [(1, 2, 30), (2, 5, 60), (4, 4, 100), (6, 10, 40), (3, 0, 150)]:
        shapes.append([3] * a + [2] * b + [1] * c)
    shapes += [[4] * 30 + [1] * 50, [5] + [1] * 120, [3] * 40]
    for w in shapes:
        r = s_test.Residual(w)
        Q, m = r.Q, r.m
        sq = sqrt_bounds(Q)
        for j in range(16, 700, 1 if not quick else 3):
            mu = F(j, 1024)
            h = m / mu
            zl, zu = sq[0] / h, sq[1] / h
            if zl < F(1, 2) or zu >= 8:
                continue
            a = int(zl * C.ZDEN)
            if F(a + 1, C.ZDEN) < zu:          # straddles a cell edge: skip
                continue
            if F(a, C.ZDEN) not in rows:
                continue
            z1, z2, kc = rows[F(a, C.ZDEN)]
            if mu > kc + F(4, 1024) or mu < kc - F(40, 1024):
                continue
            slack = F(r.s_slack_at(h), r.total)
            gam, err = C.box(z1, z2, mu, mu + F(1, 10 ** 9))
            lb = F(gam - err, C.S)
            st["chain_checks"] += 1
            if slack < lb:
                st["chain_FAIL"] += 1
            if mu <= kc:
                st["inside_kappa"] += 1
                if slack < 0:
                    st["S_FAIL_inside"] += 1
                if worst_slack is None or slack < worst_slack[0]:
                    worst_slack = (slack, len(w), max(w), h, mu, float(zl))
            else:
                st["outside_kappa"] += 1
                if slack < 0:
                    st["S_neg_outside"] += 1
            gap = slack - lb
            if worst_chain is None or gap < worst_chain[0]:
                worst_chain = (gap, len(w), max(w), h, mu, float(zl), float(lb), float(slack))
    return st, worst_chain, worst_slack


def main():
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    st, w1, w2, w3, w4 = T1T2(quick)
    print("T1/T2 stats:", dict(st))
    print("T1 L1 min rigorous gap: %.3e  at %s u=%s" % (float(w1[0]), w1[1], w1[2]))
    print("T1 L2 min rigorous gap: %.3e  at %s u=%s" % (float(w2[0]), w2[1], w2[2]))
    print("T2 q<=M min gap: %s at %s u=%s" % (w3[0], w3[1], w3[2]))
    print("T2 averaging min gap: %.3e at %s u=%s d=%s" % (float(w4[0]), w4[1], w4[2], w4[3]))
    s3, wc, ws = T3(quick)
    print("T3 stats:", dict(s3))
    print("T3 min (slack - certified lb): %.4e  n=%d m=%d h=%s mu=%s z~%.4f lb=%.4f slack=%.4f" % (
        float(wc[0]), wc[1], wc[2], wc[3], wc[4], wc[5], wc[6], wc[7]))
    if ws:
        print("T3 min exact S slack inside kappa: %s (%.5f) n=%d m=%d h=%s mu=%s z~%.4f" % (
            ws[0], float(ws[0]), ws[1], ws[2], ws[3], ws[4], ws[5]))
    bad = st["L1_negative_lowerbound"] + st["L2_negative_lowerbound"] + st["q<=M_FAIL"] + \
        st["avg_FAIL"] + st["density_FAIL"] + s3["chain_FAIL"] + s3["S_FAIL_inside"]
    print("VIOLATIONS (incl. undecided-negative lower bounds):", bad)


if __name__ == "__main__":
    main()
