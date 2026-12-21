"""Audit G: independent exact cross-check of Theorem R (reflection route, diffuse regime).

Written by the auditor without reusing src/refl_*.py code. Exact Fractions/integers only.
Run from repo root:  python3 -m src.audit_refl

A1  rigorous exponential enclosures (alternating Taylor of e^{-y} at y = x/2^k, raised to 2^k):
    base case 4(2z+2-3c)T0(z) <= 3(1-c) at (c,z)=(1/2,3); Z(c) recomputed per c.
A2  grid certificate recomputed with own g and own exp bounds, for every table pair (c, z0):
    on [z0, Z(c)] with mesh 1/1000: g_c(Tup(z_i)) >= z_{i+1}^2.
A3  interval comparison (L2), EXHAUSTIVE in u: for integer lists and h on a 1/4-grid
    (m < h), every u >= h where an endpoint of [u, u+2(h-m)] sits on an atom:
    #{R in [u,u+2(h-m)]} <= #{R in [-h,h)}.
A4  covering (Cov) #{|R|<=y_K} <= (2K+1)#{|R|<=h}, Lemma 3 p > 3(1-c)/(4(2z+2-3c)),
    Lemma 4 Q >= h^2 g_c(p), all with c = m/h < 1.
A5  S itself (rational h, exact) whenever (m/h, sqrt(Q)/h) lies in a vouched region.
A6  family (s,s,r^n): exact regime test and exact strict target fraction via poly.hit_counts.
"""
import hashlib
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement

from src import poly

# ---------------------------------------------------------------- A1 exponentials
def exp_neg_up(x, k=8, N=24):
    """Rigorous rational upper bound on e^{-x}, x >= 0 rational.
    For 0 <= y, the even-degree alternating Taylor polynomial P_{2N}(y) >= e^{-y} (Lagrange remainder
    (-1)^{2N+1} y^{2N+1} e^{-xi}/(2N+1)! <= 0). Positive for y <= 1, and e^{-x} = (e^{-x/2^k})^{2^k}."""
    x = F(x)
    k = max(k, int(x).bit_length() + 1)
    y = x / (2 ** k)
    s, t = F(0), F(1)
    for j in range(2 * N + 1):
        s += t
        t = -t * y / (j + 1)
    assert s > 0
    # round up to keep sizes small (still an upper bound), then square k times
    D = 10 ** 30
    u = F(-((-s.numerator * D) // s.denominator), D)
    for _ in range(k):
        u = u * u
        u = F(-((-u.numerator * D) // u.denominator), D)
    return u


EH = exp_neg_up(F(1, 2))


def T0up(z):
    return 2 * exp_neg_up(z * z / 2) * (1 + EH) + 2 * exp_neg_up(2 * z * z)


def Tup(z):
    b = z + 1 / (2 * z)
    return 2 * exp_neg_up(z * z / 2) + 2 * exp_neg_up(b * b / 2) + 2 * exp_neg_up(2 * z * z)


def tail_lemma(c, Z):
    return Z >= F(3, 2) and 4 * (2 * Z + 2 - 3 * c) * T0up(Z) <= 3 * (1 - c)


def g(c, p):
    """sum_{K>=0} (s_K^2 - s_{K-1}^2)(1-(2K+1)p)^+, s_K = 1+2K(1-c), s_{-1}=0. p>0."""
    out, K, sprev = F(0), 0, F(0)
    while True:
        f = 1 - (2 * K + 1) * p
        if f <= 0:
            return out
        sK = 1 + 2 * K * (1 - c)
        out += (sK * sK - sprev * sprev) * f
        sprev, K = sK, K + 1


TABLE = [(F(1, 100), F(240, 100)), (F(1, 10), F(242, 100)), (F(1, 4), F(247, 100)), (F(1, 3), F(251, 100)),
         (F(1, 2), F(260, 100)), (F(2, 3), F(272, 100)), (F(3, 4), F(282, 100)), (F(9, 10), F(313, 100)),
         (F(99, 100), F(385, 100))]


def a1_a2(out):
    v = 4 * F(13, 2) * T0up(F(3))
    out("A1 base case (1/2,3): 4*6.5*T0up(3) = %.6f (exact upper bound) <= 3/2 : %s" % (float(v), v <= F(3, 2)))
    vouched = []
    for c, z0 in TABLE:
        Z = F(3, 2)
        while not tail_lemma(c, Z):
            Z += F(1, 100)
        z, dz, ok, worst = z0, F(1, 1000), True, None
        while z < Z:
            z1 = min(z + dz, Z)
            gg = g(c, Tup(z))
            r = gg / (z1 * z1)
            worst = r if worst is None else min(worst, r)
            if r < 1:
                ok = False
                break
            z = z1
        out("A2 c=%s z0=%s Z(c)=%s grid_ok=%s min g/z^2=%.6f" % (c, float(z0), float(Z), ok, float(worst)))
        if ok:
            vouched.append((c, z0))
    return vouched


# ---------------------------------------------------------------- distributions
class Dist:
    def __init__(self, w):
        self.w = w
        self.Q = sum(x * x for x in w)
        self.m = max(w)
        self.L = sum(w)
        co = poly.subset_counts(w)
        self.atoms = {}
        for j, cnt in enumerate(co):
            if cnt:
                v = self.L - 2 * j
                self.atoms[v] = self.atoms.get(v, 0) + cnt
        self.av = sorted(self.atoms)
        self.total = 2 ** len(w)

    def count(self, lo, hi, lo_closed=True, hi_closed=True):
        s = 0
        for v in self.av:
            if v < lo or (v == lo and not lo_closed):
                continue
            if v > hi or (v == hi and not hi_closed):
                break
            s += self.atoms[v]
        return s

    def H(self, x):  # #{|R| > x}
        return self.total - self.count(-x, x)


def lists():
    for k in range(1, 11):
        for combo in combinations_with_replacement((4, 3, 2, 1), k):
            yield combo
    for n in list(range(11, 120)) + [150, 200, 300, 400, 600]:
        yield (1,) * n
    for n in range(11, 90, 3):
        yield (2,) * n
        yield (3,) + (1,) * n
        yield (2, 2) + (1,) * n
        yield (5,) + (2,) * n
    for a in range(2, 12, 3):
        for b in (10, 30, 60):
            yield (3,) * a + (1,) * b
            yield (4,) * a + (1,) * b
    for n in (15, 17, 20, 25):
        yield (7,) + (6,) * n
        yield (10, 9) + (7,) * n


def regime_hit(D, h, regions):
    m, Q = D.m, D.Q
    for c, z0 in regions:
        if m <= c * h and Q >= z0 * z0 * h * h:
            return True
    return False


def a3_a6(out, vouched):
    st = {k: [0, 0] for k in ("A3", "A4cov", "A4L3", "A4L4", "A5")}
    worst3 = None
    for w in lists():
        D = Dist(w)
        m, Q, L = D.m, D.Q, D.L
        step = F(1, 4) if L <= 60 else F(max(1, L // 60), 2)
        hs = set()
        x = F(m) + F(1, 4)
        while x <= L + 1:
            hs.add(x)
            x += step
        hs.add(F(2 * m))  # m = h/2 exactly
        for h in sorted(hs):
            if h <= m:
                continue
            p = D.count(-h, h)
            img = D.count(-h, h, True, False)
            ell = 2 * (h - m)
            # A3 exhaustive over u >= h
            cand = {h}
            for v in D.av:
                if v >= h:
                    cand.add(F(v))
                if v - ell >= h:
                    cand.add(F(v) - ell)
            if L <= 60 or len(cand) < 200:
                for u in cand:
                    lhs = D.count(u, u + ell)
                    st["A3"][0] += 1
                    if lhs > img:
                        st["A3"][1] += 1
                        out("A3 FAIL %s h=%s u=%s %d>%d" % (w, h, u, lhs, img))
                    elif lhs:
                        r = F(img - lhs, D.total)
                        if worst3 is None or r < worst3[0]:
                            worst3 = (r, w if len(w) < 12 else "len%d:%s" % (len(w), w[:3]), h, u)
            # A4
            c = F(m) / h
            K = 0
            while True:
                yK = h + 2 * K * (h - m)   # uses actual l = 2(h-m) (>= 2(1-c)h)
                st["A4cov"][0] += 1
                if D.count(-yK, yK) > (2 * K + 1) * p:
                    st["A4cov"][1] += 1
                    out("A4cov FAIL %s h=%s K=%d" % (w, h, K))
                if yK > L:
                    break
                K += 1
            pp = F(p, D.total)
            rhs = 3 * (1 - c) - 4 * pp * (2 - 3 * c)   # p > 3(1-c)/(4(2z+2-3c)) <=> 8 p z > rhs
            st["A4L3"][0] += 1
            if not (rhs <= 0 or 64 * pp * pp * Q > rhs * rhs * h * h):
                st["A4L3"][1] += 1
                out("A4L3 FAIL %s h=%s" % (w, h))
            st["A4L4"][0] += 1
            if pp == 0 or Q < h * h * g(c, pp):
                st["A4L4"][1] += 1
                out("A4L4 FAIL %s h=%s" % (w, h))
            # A5 S in vouched regions (plus the base region (1/2, 3))
            if regime_hit(D, h, vouched + [(F(1, 2), F(3))]):
                A = max(h + 2 * m, Q / h)
                B = max(h + 2 * m, Q / h + h / 2)
                C = max(h + 4 * m, 2 * Q / h)
                sl = p - D.H(A) - D.H(B) - D.H(C)
                st["A5"][0] += 1
                if sl < 0:
                    st["A5"][1] += 1
                    out("A5 FAIL %s h=%s slack=%s" % (w, h, sl))
    for k, (n, b) in st.items():
        out("%s checks=%d failures=%d" % (k, n, b))
    out("A3 tightest nonzero window: slack/2^n=%.6g list=%s h=%s u=%s" % (float(worst3[0]), worst3[1], worst3[2], worst3[3]))
    return sum(b for _, b in st.values())


def in_region(s, r, n, c, z0):
    """exact: r <= c h and sqrt(Q) >= z0 h with h = sqrt(2 N2) - 2s (integer s, r)."""
    N2 = 2 * s * s + n * r * r
    Q = n * r * r
    # r <= c(sqrt(2N2) - 2s)  <=>  (r + 2cs)^2 <= c^2 2N2   (both sides >= 0)
    ok_m = (r + 2 * c * s) ** 2 <= c * c * 2 * N2
    # sqrt(Q)/z0 + 2s >= sqrt(2N2)  <=>  Q/z0^2 + 4s sqrt(Q)/z0 + 4s^2 >= 2N2
    rest = 2 * N2 - 4 * s * s - F(Q) / (z0 * z0)
    ok_z = rest <= 0 or 16 * s * s * Q >= rest * rest * z0 * z0
    return ok_m and ok_z


def a6(out):
    picks = [(65, 12, 13)]
    for n in (17, 20, 24):
        for r in range(1, 6):
            hit = [s for s in range(1, 400) if in_region(s, r, n, F(9, 10), F(313, 100))]
            if hit:
                picks.append((hit[0], r, n))
                picks.append((hit[-1], r, n))
                break
    bad = 0
    for s, r, n in picks:
        stc, inc, tot = poly.hit_counts((s, s) + (r,) * n)
        fr = F(stc, tot)
        ok = fr <= F(1, 8)
        bad += not ok
        out("A6 (%d,%d,%d^%d) in(9/10,3.13)=%s in(1/2,3)=%s strict Pr=%s (%.5f) <=1/8: %s"
            % (s, s, r, n, in_region(s, r, n, F(9, 10), F(313, 100)), in_region(s, r, n, F(1, 2), F(3)),
               fr, float(fr), ok))
    return bad


def main():
    H = hashlib.sha256()

    def out(sline):
        print(sline, flush=True)
        H.update((sline + "\n").encode())
    vouched = a1_a2(out)
    bad = a3_a6(out, vouched)
    bad += a6(out)
    out("TOTAL failures=%d" % bad)
    print("digest", H.hexdigest())
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
