"""Reviewer XA (round 6): exact helpers.  Integer vectors only; every comparison with sqrt(2*S)
is done by squaring or in the quadratic field Q(sqrt(D)), D = 2*sum(a_i^2).  No floats decide anything
(floats are used only to guess a floor, which is then corrected by exact comparisons)."""
import math
import random
from fractions import Fraction as Fr


def dist(entries):
    """Exact distribution (dict value -> count) of sum of +-entries."""
    d = {0: 1}
    for t in entries:
        nd = {}
        for k, c in d.items():
            nd[k + t] = nd.get(k + t, 0) + c
            nd[k - t] = nd.get(k - t, 0) + c
        d = nd
    return d


def analyse(vec):
    """vec: positive integers.  Returns None if h = 0, else a dict of exact integer data."""
    vec = sorted(vec, reverse=True)
    a1, a2 = vec[0], vec[1]
    p, d = a1 + a2, a1 - a2
    S = sum(t * t for t in vec)
    D = 2 * S
    if D <= p * p:
        return None
    res = vec[2:]
    big = [t for t in res if (t + p) ** 2 > D]
    small = [t for t in res if (t + p) ** 2 <= D]
    W = sum(t * t for t in small)
    lhs = 10 * (D + p * p) - W                      # v < 10  <=>  W < 10 h^2
    v_lt10 = lhs > 0 and lhs * lhs > 400 * p * p * D
    v_le10 = lhs >= 0 and lhs * lhs >= 400 * p * p * D
    dR = dist(res)
    c0 = T2 = T3 = T4 = 0
    for R, c in dR.items():
        R = abs(R)
        if (R + p) ** 2 <= D:
            c0 += c
        if (R + d) ** 2 > D:
            T2 += c
        if R > d and (R - d) ** 2 > D:
            T3 += c
        if R > p and (R - p) ** 2 > D:
            T4 += c
    return dict(vec=vec, p=p, d=d, D=D, big=big, small=small, n=len(big), W=W, v_lt10=v_lt10,
                v_le10=v_le10, c0=c0, T=T2 + T3 + T4, tot=2 ** len(res), Tparts=(T2, T3, T4))


class QF:
    """p + q*sqrt(D), p, q rational, exact sign."""
    __slots__ = ("p", "q", "D")

    def __init__(self, p, q, D):
        self.p, self.q, self.D = Fr(p), Fr(q), D

    def _c(self, o):
        return o if isinstance(o, QF) else QF(o, 0, self.D)

    def __add__(self, o):
        o = self._c(o)
        return QF(self.p + o.p, self.q + o.q, self.D)
    __radd__ = __add__

    def __neg__(self):
        return QF(-self.p, -self.q, self.D)

    def __sub__(self, o):
        o = self._c(o)
        return QF(self.p - o.p, self.q - o.q, self.D)

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        return QF(self.p * o.p + self.q * o.q * self.D, self.p * o.q + self.q * o.p, self.D)
    __rmul__ = __mul__

    def inv(self):
        den = self.p * self.p - self.q * self.q * self.D
        return QF(self.p / den, -self.q / den, self.D)

    def __truediv__(self, o):
        return self * self._c(o).inv()

    def __rtruediv__(self, o):
        return self._c(o) * self.inv()

    def sign(self):
        p, q = self.p, self.q
        sp = (p > 0) - (p < 0)
        sq = (q > 0) - (q < 0)
        if sq == 0:
            return sp
        if sp == 0 or sp == sq:
            return sq
        c = p * p - q * q * self.D
        if c == 0:
            return 0
        return sp if c > 0 else sq

    def __lt__(self, o): return (self - o).sign() < 0
    def __le__(self, o): return (self - o).sign() <= 0
    def __gt__(self, o): return (self - o).sign() > 0
    def __ge__(self, o): return (self - o).sign() >= 0
    def __eq__(self, o): return (self - o).sign() == 0
    def __ne__(self, o): return (self - o).sign() != 0
    __hash__ = None

    def floor(self):
        g = math.floor(float(self.p) + float(self.q) * math.sqrt(self.D))
        while self < g:
            g -= 1
        while self >= g + 1:
            g += 1
        return g

    def __repr__(self):
        return "%.9g" % (float(self.p) + float(self.q) * math.sqrt(self.D))


def qmax(*xs):
    m = xs[0]
    for t in xs[1:]:
        if t > m:
            m = t
    return m


def qmin(*xs):
    m = xs[0]
    for t in xs[1:]:
        if t < m:
            m = t
    return m


# ---------------------------------------------------------------- generators (floats only propose)
def _smalls(rng, v, w, m):
    """m scaled small steps, the largest equal to w, squares summing to about v (best effort)."""
    if m <= 1 or v <= w * w:
        return [w] + [w * rng.random() for _ in range(max(0, m - 1)) if rng.random() < 0.3]
    tau = (v - w * w) / (w * w)
    be = [rng.random() + 0.05 for _ in range(m - 1)]
    for _ in range(30):
        sc = tau / sum(be)
        be = [min(1.0, t * sc) for t in be]
    return [w] + [w * math.sqrt(t) for t in be]


def gen(rng, n, vt=None, wt=None, mmax=9, H=None, tight=None):
    """Propose an integer vector with n big residual entries; caller classifies exactly."""
    H = H or rng.choice([7, 12, 20, 40, 60, 97, 150, 400])
    if wt is None:
        wt = rng.choice([1.0, rng.random(), 0.3 + 0.7 * rng.random(), rng.random() ** 2])
    wt = max(wt, 1.5 / H)
    if vt is None:
        vt = rng.choice([rng.random() * 3, rng.random() * 10, 1.5 + rng.random(), rng.random()])
    m = int(math.ceil(vt / (wt * wt))) + rng.choice([0, 0, 1])
    m = max(1, min(m, mmax))
    if rng.random() < 0.04:
        us = []
    else:
        us = _smalls(rng, vt, wt, m)
    v = sum(t * t for t in us)
    if tight is None:
        tight = rng.random() < 0.6
    if n == 1:
        cs = [1 + (rng.choice([0.01, 0.05, 0.2, 0.5]) * rng.random() if tight else 2 * rng.random())]
    else:
        c2 = 1 + (rng.choice([0.01, 0.05, 0.2]) * rng.random() if tight else 1.5 * rng.random())
        x = rng.choice([0.0, 0.0, rng.random() * 0.2, rng.random(), 2 * rng.random()])
        cs = [c2 + x, c2]
    c1 = cs[0]
    base = sum(t * t for t in cs) + v - 1          # 2b = base + (d-1)^2/2
    need = max(0.0, 2 * c1 - base)                 # (d-1)^2/2 >= need  for b >= c1
    e = need + (rng.choice([0.0, 0.001, 0.02, 0.2]) * rng.random() if tight else 3 * rng.random())
    rt = math.sqrt(2 * e)
    d = 1 + rt if (rt > 1 or rng.random() < 0.5) else 1 - rt
    b = (base + e) / 2
    a = b + d
    vec = [round(a * H), round(b * H)] + [round(t * H) for t in cs] + [max(1, round(t * H)) for t in us]
    return sorted(vec, reverse=True)
