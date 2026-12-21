"""Auditor W (C-0048 replay, P11): lattice-unimodality tester + exact evaluator.

Residual r (nonneg ints).  g = gcd, W = sum r.  Law of R = sum r_i e_i lives on W - 2 g j,
j = 0..W/g, mass c_j = #subsets of r/g of weight j.  Any admissible grid d(p+2Z) containing
the support has d | g; a strictly finer grid interleaves zero-mass points, so (unless R == 0)
unimodality on some grid <=> c_0 <= c_1 <= ... <= c_floor(W/2g)  (the coarsest grid).
Heads x >= y >= max r, real.  Strict hit: u = v + s1 x + s2 y, u > 0 and u^2 > 2 N^2.

usage: python3 -m src.audW_p11 <mode>
"""
import itertools
import math
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from functools import reduce

from src import poly

getcontext().prec = 90


def law(r):
    r = [abs(int(w)) for w in r if w]
    if not r:
        return [0], [1]
    g = reduce(math.gcd, r)
    c = poly.subset_counts([w // g for w in r])
    W = sum(r)
    vals = [W - 2 * g * j for j in range(len(c))]      # decreasing
    return vals, c


def unimodal(r):
    vals, c = law(r)
    if len(c) == 1:
        return True
    half = (len(c) - 1) // 2
    return all(c[j] <= c[j + 1] for j in range(half))


class Eval:
    """Pr(X > sqrt2 N) for heads (x,y) and fixed integer residual, exact."""

    def __init__(self, r):
        self.r = list(r)
        self.Q = sum(w * w for w in r)
        vals, c = law(r)
        self.v = vals[::-1]          # increasing
        cnt = c[::-1]
        self.suf = [0] * (len(cnt) + 1)    # suf[i] = sum cnt[i:]
        for i in range(len(cnt) - 1, -1, -1):
            self.suf[i] = self.suf[i + 1] + cnt[i]
        self.tot = self.suf[0]

    def _count(self, hit):
        lo, hi = 0, len(self.v)          # first index with hit True (hit monotone in v)
        while lo < hi:
            mid = (lo + hi) // 2
            if hit(self.v[mid]):
                hi = mid
            else:
                lo = mid + 1
        return self.suf[lo]

    def rational(self, x, y):
        N2 = x * x + y * y + self.Q
        c = 0
        for t in (x + y, x - y, -x + y, -x - y):
            c += self._count(lambda v: v + t > 0 and (v + t) ** 2 > 2 * N2)
        return Fraction(c, 4 * self.tot)

    def sqrt_heads(self, m1, m2):
        """heads sqrt(m1) >= sqrt(m2), integers; decided with 90-digit Decimal, ambiguity flagged."""
        D = 2 * (m1 + m2 + self.Q)
        s1, s2, sD = Decimal(m1).sqrt(), Decimal(m2).sqrt(), Decimal(D).sqrt()
        amb = [0]
        def mk(e1, e2):
            def hit(v):
                val = Decimal(v) + e1 * s1 + e2 * s2 - sD
                if abs(val) < Decimal("1e-70"):
                    amb[0] += 1
                    return exact_zero_or_sign(v, e1, m1, e2, m2, D)
                return val > 0
            return hit
        c = 0
        for e1, e2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            c += self._count(mk(e1, e2))
        return Fraction(c, 4 * self.tot), amb[0]


def exact_zero_or_sign(v, e1, m1, e2, m2, D):
    r1, r2 = math.isqrt(m1), math.isqrt(m2)
    if r1 * r1 == m1 and r2 * r2 == m2:
        u = v + e1 * r1 + e2 * r2
        return u > 0 and u * u > D
    raise RuntimeError(f"ambiguous sign v={v} e=({e1},{e2}) m=({m1},{m2}) D={D}")


class Log:
    def __init__(self, name):
        self.name, self.n, self.viol, self.eq, self.minsl, self.loc = name, 0, [], [], None, None
        self.skipped_nonuni = 0

    def add(self, key, P):
        self.n += 1
        if P > Fraction(1, 8):
            self.viol.append((key, P))
        elif P == Fraction(1, 8):
            self.eq.append(key)
        else:
            s = Fraction(1, 8) - P
            if self.minsl is None or s < self.minsl:
                self.minsl, self.loc = s, key

    def report(self, show_eq=25):
        print(f"[{self.name}] cases={self.n} violations={len(self.viol)} equalities={len(self.eq)} "
              f"nonunimodal_skipped={self.skipped_nonuni}")
        if self.minsl is not None:
            print(f"   min positive slack {float(self.minsl):.6e} = {self.minsl} at {self.loc}")
        for v in self.viol[:10]:
            print("   VIOLATION", v)
        hist = {}
        for e in self.eq:
            hist[len(e[-1])] = hist.get(len(e[-1]), 0) + 1
        print("   equalities by residual length:", dict(sorted(hist.items())))
        long_ = [e for e in self.eq if len(e[-1]) >= 2]
        def atom0(rr):
            vals, c = law(rr)
            return any(v == 0 and cc > 0 for v, cc in zip(vals, c))
        print("   equalities whose residual has an atom at 0:", sum(1 for e in self.eq if atom0(e[-1])))
        dres = sorted({e[-1] for e in long_}, key=lambda t: (len(t), t))
        print(f"   distinct residuals (len>=2) with an equality: {len(dres)}:", dres[:show_eq])
        for e in long_[:6]:
            print("   EQ(len>=2) e.g.", e)
        sys.stdout.flush()


def int_case(L, r, x, y):
    w = [x, y] + list(r)
    s, i, tot = poly.hit_counts(w)
    L.add((x, y, tuple(r)), Fraction(s, tot))


def selftest():
    # unimodality tester sanity and evaluator vs poly on integer heads
    from src import enum as sign_enum
    assert unimodal([]) and unimodal([5]) and unimodal([1, 1]) and unimodal([2, 2, 2])
    assert not unimodal([3, 1]) and not unimodal([3, 1, 1])
    assert unimodal([1, 1, 1])
    bad = 0
    rng = random.Random(1)
    for _ in range(400):
        r = [rng.randint(0, 5) for _ in range(rng.randint(0, 6))]
        m = max(r, default=0)
        x = rng.randint(max(m, 1), m + 6); y = rng.randint(max(m, 1), x)
        P1 = Eval(r).rational(Fraction(x), Fraction(y))
        s, i, t = sign_enum.hit_counts([x, y] + r)
        bad += P1 != Fraction(s, t)
        P2, a = Eval(r).sqrt_heads(x * x, y * y) if (x * x + y * y + sum(w*w for w in r)) else (P1, 0)
        bad += P2 != P1
    print("selftest: unimodal asserts ok; evaluator mismatches vs src.enum:", bad)


def structured():
    L = Log("P11 structured residuals, integer heads")
    res = []
    for c in range(1, 13):
        for i in range(0, 34):
            res.append((c,) + (1,) * i)
    for j in range(0, 10):
        for i in range(0, 25):
            res.append((2,) * j + (1,) * i)
    for i in range(0, 30):
        res.append((3, 2) + (1,) * i)
        res.append((3, 3) + (1,) * i)
        res.append((4, 2) + (1,) * i)
    for w in range(1, 13):
        for j in range(1, 17):
            res.append((w,) * j)
    seen = set()
    for r in res:
        if r in seen:
            continue
        seen.add(r)
        if not unimodal(r):
            L.skipped_nonuni += 1
            continue
        m = max(r, default=1)
        S = sum(r)
        ys = sorted({m, m + 1, m + 2, 2 * m, 3 * m + 1, S, S + 1})
        for y in ys:
            for x in sorted({y, y + 1, y + 2, 2 * y, y + m, S + y, 4 * y + S, 10 * (S + y)}):
                int_case(L, r, x, y)
    L.report(40)
    # characterise the observed equalities
    shapes = {}
    for (x, y, r) in L.eq:
        shapes.setdefault((x - y, r[:2], len(r)), 0)
    print("   distinct (x-y, first two residual, len) among equalities:", len(shapes))


def exhaustive_small():
    L = Log("P11 exhaustive: residual multisets weights<=6 len<=7, heads y<=x<=max+8")
    for n in range(0, 8):
        for r in itertools.combinations_with_replacement(range(1, 7), n):
            r = tuple(sorted(r, reverse=True))
            if not unimodal(r):
                L.skipped_nonuni += 1
                continue
            m = max(r, default=1)
            for y in range(m, m + 9):
                for x in range(y, m + 9):
                    if x == 0:
                        continue
                    int_case(L, r, x, y)
    L.report(60)
    return L


def random_int():
    rng = random.Random(20261221)
    L = Log("P11 random integer: residual len<=16 weights<=12, heads >= max (seed 20261221)")
    tried = 0
    while L.n < 30000 and tried < 400000:
        tried += 1
        n = rng.randint(1, 16)
        mode = rng.random()
        if mode < 0.4:
            r = [rng.randint(1, 12) for _ in range(n)]
        elif mode < 0.7:
            r = [rng.choice([1, 1, 1, 2, 2, 3]) for _ in range(n)]
        else:
            c = rng.randint(2, 12)
            r = [c] + [1] * n
        if not unimodal(r):
            L.skipped_nonuni += 1
            continue
        r.sort(reverse=True)
        m = r[0]
        y = rng.choice([m, m, m + 1, rng.randint(m, 3 * m + 5)])
        x = rng.choice([y, y + 1, rng.randint(y, y + 3 * m + 10), rng.randint(y, 6 * (y + sum(r)))])
        if len(r) + 2 > 18:
            r = r[:16]
            if not unimodal(r):
                continue
        int_case(L, r, x, y)
    L.report(30)


def real_heads():
    rng = random.Random(777)
    L = Log("P11 real heads: rational (den<=64) and sqrt(m) heads, residual from structured list")
    res = [(1,), (1, 1), (1, 1, 1), (2, 1, 1, 1, 1), (2, 2, 1, 1), (2, 2, 2), (3, 2, 1, 1, 1), (3,) + (1,) * 6,
           (1,) * 5, (1,) * 8, (2,) * 3 + (1,) * 4, (4,) + (1,) * 13, (3, 3, 3), (5, 5), (2, 1, 1), (1,) * 12]
    res = [r for r in res if unimodal(r)]
    amb_total = 0
    for r in res:
        E = Eval(r)
        m = max(r)
        S = sum(r)
        Q = sum(w * w for w in r)
        # rational heads: random + structured near y = m (heads barely larger than residual max)
        for _ in range(3000):
            den = rng.randint(1, 64)
            y = Fraction(rng.randint(m * den, (3 * m + S + 2) * den), den)
            x = Fraction(rng.randint(int(y * den), int((y + 2 * S + 4) * den)), den)
            L.add(("rat", x, y, r), E.rational(x, y))
        for num in range(0, 200):
            y = m + Fraction(num, 50)
            for dx in (0, Fraction(1, 997), Fraction(1, 7), Fraction(1, 2), 1, 2, Fraction(S, 2), S):
                x = y + dx
                L.add(("rat", x, y, r), E.rational(x, y))
        # sqrt heads
        for _ in range(1500):
            m2 = rng.randint(m * m, (2 * m + S) ** 2)
            m1 = rng.randint(m2, m2 + (2 * S + 2) ** 2)
            P, amb = E.sqrt_heads(m1, m2)
            amb_total += amb
            L.add(("sqrt", m1, m2, r), P)
    L.report(40)
    print("   ambiguous decimal decisions:", amb_total)


if __name__ == "__main__":
    {"selftest": selftest, "structured": structured, "exhaustive": exhaustive_small,
     "random": random_int, "real": real_heads, "eqcrit": lambda: None}[sys.argv[1]]()


def eqcrit():
    """observed-criterion test: Pr=1/8 iff R has no atom at 0, Pr(R > sqrt2N-x-y) = 1/2 and
    the patterns (+,-),(-,+),(-,-) contribute nothing (integer heads, exhaustive small box)."""
    mism = []
    n = 0
    for nn in range(1, 8):
        for r in itertools.combinations_with_replacement(range(1, 7), nn):
            r = tuple(sorted(r, reverse=True))
            if not unimodal(r):
                continue
            E = Eval(r)
            vals, c = law(r)
            atom = any(v == 0 and cc for v, cc in zip(vals, c))
            m = max(r)
            for y in range(m, m + 9):
                for x in range(y, m + 13):
                    N2 = x * x + y * y + E.Q
                    P = E.rational(Fraction(x), Fraction(y))
                    t = x + y
                    ppp = E._count(lambda v: v + t > 0 and (v + t) ** 2 > 2 * N2)
                    others = 4 * E.tot * P - ppp
                    pred = (not atom) and 2 * ppp == E.tot and others == 0
                    n += 1
                    if (P == Fraction(1, 8)) != pred:
                        mism.append((x, y, r, P))
    print(f"eqcrit: cases={n} mismatches={len(mism)}", mism[:10])


if __name__ == "__main__" and sys.argv[1] == "eqcrit":
    eqcrit()
