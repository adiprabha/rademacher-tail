"""Reviewer XB (round 6): exact helpers for Theorem X (n = 1, 2 strictness).

Integer vectors only.  Every comparison with sqrt(2*S) (S = sum of squares) is
done by squaring integers, or inside the exact field Q(sqrt(m)), m = 2S.
"""
from fractions import Fraction as Fr
from math import isqrt


def dist(steps):
    """Exact law of sum(+-steps): dict value -> count (total 2**len)."""
    d = {0: 1}
    for t in steps:
        e = {}
        for val, c in d.items():
            e[val + t] = e.get(val + t, 0) + c
            e[val - t] = e.get(val - t, 0) + c
        d = e
    return d


def classify(vec):
    """vec: positive integers sorted decreasingly.  Returns dict or None (h <= 0)."""
    S = sum(t * t for t in vec)
    m = 2 * S
    a1, a2 = vec[0], vec[1]
    p, d = a1 + a2, a1 - a2
    if p * p >= m:
        return None
    res = list(vec[2:])
    big = [t for t in res if (t + p) ** 2 > m]        # t > h
    small = [t for t in res if (t + p) ** 2 <= m]     # t <= h
    W = sum(t * t for t in small)
    rhs = 10 * m + 10 * p * p - W                      # v<10 <=> 20 p sqrt(m) < rhs
    vlt10 = rhs > 0 and 400 * p * p * m < rhs * rhs
    veq10 = rhs > 0 and 400 * p * p * m == rhs * rhs
    return dict(m=m, p=p, d=d, big=big, small=small, W=W, n=len(big),
                vlt10=vlt10, veq10=veq10)


def counts(vec):
    """(#central, #T2, #T3, #T4, total) over the 2^(N-2) residual sign patterns."""
    S = sum(t * t for t in vec)
    m = 2 * S
    p, d = vec[0] + vec[1], vec[0] - vec[1]
    c0 = t2 = t3 = t4 = 0
    for val, c in dist(vec[2:]).items():
        r = abs(val)
        if (r + p) ** 2 <= m:
            c0 += c
        if (r + d) ** 2 > m:
            t2 += c
        if r - d > 0 and (r - d) ** 2 > m:
            t3 += c
        if r - p > 0 and (r - p) ** 2 > m:
            t4 += c
    return c0, t2, t3, t4, 2 ** (len(vec) - 2)


def tail_count(vec):
    """# of sign patterns of the whole vector with a.eps > sqrt(2S) (strict)."""
    m = 2 * sum(t * t for t in vec)
    return sum(c for val, c in dist(vec).items() if val > 0 and val * val > m)


# ---------------------------------------------------------------- Q(sqrt m)
class QS:
    """alpha + beta*sqrt(m), alpha, beta rational, m a fixed positive integer."""
    __slots__ = ("a", "b", "m")

    def __init__(self, a, b, m):
        self.a = Fr(a)
        self.b = Fr(b)
        self.m = m

    def _c(self, o):
        return o if isinstance(o, QS) else QS(o, 0, self.m)

    def __add__(self, o):
        o = self._c(o)
        return QS(self.a + o.a, self.b + o.b, self.m)
    __radd__ = __add__

    def __neg__(self):
        return QS(-self.a, -self.b, self.m)

    def __sub__(self, o):
        o = self._c(o)
        return QS(self.a - o.a, self.b - o.b, self.m)

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        return QS(self.a * o.a + self.b * o.b * self.m,
                  self.a * o.b + self.b * o.a, self.m)
    __rmul__ = __mul__

    def inv(self):
        nrm = self.a * self.a - self.b * self.b * self.m
        return QS(self.a / nrm, -self.b / nrm, self.m)

    def __truediv__(self, o):
        return self * self._c(o).inv()

    def __rtruediv__(self, o):
        return self._c(o) * self.inv()

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        diff = a * a - b * b * self.m          # sign(|a| - |b| sqrt m)
        s = (diff > 0) - (diff < 0)
        return s if a > 0 else -s

    def __eq__(self, o):
        return (self - o).sign() == 0

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __le__(self, o):
        return (self - o).sign() <= 0

    def __gt__(self, o):
        return (self - o).sign() > 0

    def __ge__(self, o):
        return (self - o).sign() >= 0

    def __float__(self):
        return float(self.a) + float(self.b) * self.m ** 0.5

    def __hash__(self):
        return hash((self.a, self.b))


def root(m):
    """sqrt(m) as an element of Q(sqrt m) (rational if m is a square)."""
    r = isqrt(m)
    return QS(r, 0, m) if r * r == m else QS(0, 1, m)


def qmax(*xs):
    best = xs[0]
    for t in xs[1:]:
        if t > best:
            best = t
    return best


def floor_qs(t):
    """Exact floor of a QS number."""
    i = int(float(t) // 1)
    while t < i:
        i -= 1
    while t >= i + 1:
        i += 1
    return i
