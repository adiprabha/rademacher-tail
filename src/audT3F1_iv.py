"""Auditor T3-F1: small rigorous interval arithmetic (own code, no floats, no third-party libs).

An IV is a pair of Python ints (lo, hi) meaning the real interval [lo/2^P, hi/2^P].
Every operation rounds outward, so the true value of any expression evaluated on
members of the inputs lies in the output interval.  Decisions are taken only on
interval endpoints (integers).

exp: argument reduction y = x/2^m with |y| <= 1/2, Taylor to N terms with the
remainder bound 2|y|^(N+1)/(N+1)!, then m interval squarings.
"""
from fractions import Fraction
from math import isqrt

P = 192
ONE = 1 << P


class IV:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        if lo > hi:
            raise ValueError("empty interval")
        self.lo = lo
        self.hi = hi

    # ---- constructors -------------------------------------------------
    @staticmethod
    def of(x):
        if isinstance(x, IV):
            return x
        if isinstance(x, int):
            return IV(x << P, x << P)
        if isinstance(x, Fraction):
            n, d = x.numerator, x.denominator
            lo = (n << P) // d
            hi = -((-(n << P)) // d)
            return IV(lo, hi)
        raise TypeError("IV.of: exact types only (int, Fraction), got %r" % type(x))

    @staticmethod
    def hull(a, b):
        a, b = IV.of(a), IV.of(b)
        return IV(min(a.lo, b.lo), max(a.hi, b.hi))

    # ---- arithmetic ---------------------------------------------------
    def __neg__(self):
        return IV(-self.hi, -self.lo)

    def __add__(self, o):
        o = IV.of(o)
        return IV(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __sub__(self, o):
        o = IV.of(o)
        return IV(self.lo - o.hi, self.hi - o.lo)

    def __rsub__(self, o):
        return IV.of(o) - self

    def __mul__(self, o):
        o = IV.of(o)
        c = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return IV(min(c) >> P, -((-max(c)) >> P))

    __rmul__ = __mul__

    def inv(self):
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval contains 0")
        # 1/[lo,hi] = [1/hi, 1/lo] (same sign)
        lo = (ONE * ONE) // self.hi
        hi = -((-(ONE * ONE)) // self.lo)
        return IV(lo, hi)

    def __truediv__(self, o):
        return self * IV.of(o).inv()

    def __rtruediv__(self, o):
        return IV.of(o) * self.inv()

    def sq(self):
        if self.lo >= 0:
            return IV((self.lo * self.lo) >> P, -((-(self.hi * self.hi)) >> P))
        if self.hi <= 0:
            return IV((self.hi * self.hi) >> P, -((-(self.lo * self.lo)) >> P))
        m = max(-self.lo, self.hi)
        return IV(0, -((-(m * m)) >> P))

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("sqrt of negative")
        lo = isqrt(self.lo << P)
        hi = isqrt(self.hi << P)
        if hi * hi < (self.hi << P):
            hi += 1
        return IV(lo, hi)

    # ---- comparisons (certain) ---------------------------------------
    def lt(self, o):
        """certainly self < o"""
        return self.hi < IV.of(o).lo

    def le(self, o):
        return self.hi <= IV.of(o).lo

    def gt(self, o):
        return self.lo > IV.of(o).hi

    def ge(self, o):
        return self.lo >= IV.of(o).hi

    # ---- diagnostics (floats for printing only) ----------------------
    def mid_float(self):
        return float(Fraction(self.lo + self.hi, 2 * ONE))

    def width_float(self):
        return float(Fraction(self.hi - self.lo, ONE))

    def width(self):
        """exact width as a Fraction (use this, not width_float, in any decision)."""
        return Fraction(self.hi - self.lo, ONE)

    def upper(self):
        return Fraction(self.hi, ONE)

    def lower(self):
        return Fraction(self.lo, ONE)

    def __repr__(self):
        return "IV[%.15g, %.15g]" % (float(Fraction(self.lo, ONE)), float(Fraction(self.hi, ONE)))


def _exp_point(k):
    """enclosure of exp(k/2^P) for an integer k (plain-int inner loop, outward rounding).

    |x| = |k|/2^P is reduced to y = |x|/2^m <= 2^-10; lower/upper Taylor sums of e^y are
    accumulated with floor/ceil rounding (all terms positive), the neglected tail is
    covered by +2 ulp once the upper term is <= 1 ulp (later terms at least halve),
    then m squarings; a negative argument is handled by one outward reciprocal."""
    kk = abs(k)
    m = 0
    while (kk >> m) > (ONE >> 10):
        m += 1
    ylo = kk >> m                      # floor(|x| 2^P / 2^m)
    yhi = -((-kk) >> m)                # ceil
    tlo = thi = ONE
    slo = shi = ONE
    j = 0
    while True:
        j += 1
        tlo = (tlo * ylo) // (ONE * j)
        thi = -((-(thi * yhi)) // (ONE * j))
        slo += tlo
        shi += thi
        if thi <= 1:
            break
        if j > 400:
            raise ArithmeticError("exp series did not terminate")
    shi += 2
    for _ in range(m):
        slo = (slo * slo) >> P
        shi = -((-(shi * shi)) >> P)
    if k >= 0:
        return IV(slo, shi)
    return IV((ONE * ONE) // shi, -((-(ONE * ONE)) // slo))


def exp(x):
    x = IV.of(x)
    lo = _exp_point(x.lo).lo
    hi = _exp_point(x.hi).hi
    return IV(lo, hi)


def cosh(x):
    x = IV.of(x)
    e = exp(x)
    return (e + e.inv()) * Fraction(1, 2)


def sinh(x):
    x = IV.of(x)
    e = exp(x)
    return (e - e.inv()) * Fraction(1, 2)


def tanh(x):
    x = IV.of(x)
    e2 = exp(x * 2)
    # tanh = 1 - 2/(e^{2x}+1), monotone increasing
    lo = 1 - (IV.of(2) / (IV(e2.lo, e2.lo) + 1))
    hi = 1 - (IV.of(2) / (IV(e2.hi, e2.hi) + 1))
    return IV(lo.lo, hi.hi)


def log(x):
    """enclosure of ln(x) for a positive interval, by bisection-free Newton + verification."""
    x = IV.of(x)
    if x.lo <= 0:
        raise ValueError("log of nonpositive")
    return IV(_log_point(x.lo, False), _log_point(x.hi, True))


def _log_point(k, upper):
    """integer L with L/2^P <= ln(k/2^P) (upper=False) or >= (upper=True), verified via exp."""
    # float seed only as a starting guess; the result is VERIFIED with interval exp below.
    import math
    guess = int(math.log(k) * ONE) - int(P * math.log(2) * ONE)
    # tighten by Newton steps in exact arithmetic: L <- L + (k - e^L)/e^L
    L = guess
    for _ in range(6):
        e = _exp_point(L)
        mid = (e.lo + e.hi) // 2
        L = L + ((k - mid) << P) // mid
    step = 1 << 8
    if upper:
        L += step
        while _exp_point(L).lo < k:      # need exp(L) >= k certainly
            L += step
        return L
    L -= step
    while _exp_point(L).hi > k:          # need exp(L) <= k certainly
        L -= step
    return L


def pi():
    """Machin: pi = 16 atan(1/5) - 4 atan(1/239), alternating series with explicit remainder."""
    def atan_inv(q, terms=140):
        s = IV.of(0)
        for j in range(terms):
            t = IV.of(Fraction(1, (2 * j + 1) * q ** (2 * j + 1)))
            s = s + t if j % 2 == 0 else s - t
        rem = IV.of(Fraction(1, (2 * terms + 1) * q ** (2 * terms + 1)))
        return IV(s.lo - rem.hi, s.hi + rem.hi)
    return atan_inv(5) * 16 - atan_inv(239) * 4


def integrate(f, a, b, pieces):
    """Rigorous enclosure of int_a^b f, f given as an interval function (natural extension).
    a, b Fractions.  Sum over equal pieces of width * f([piece])."""
    a = Fraction(a)
    b = Fraction(b)
    w = (b - a) / pieces
    tot = IV.of(0)
    for i in range(pieces):
        lo = a + i * w
        hi = lo + w
        box = IV(IV.of(lo).lo, IV.of(hi).hi)
        tot = tot + f(box) * IV.of(w)
    return tot


def selftest():
    e1 = exp(1)
    # e = 2.718281828459045235360287471352662497757...
    assert e1.lo < e1.hi and Fraction(2718281828459045235360287471352662497757, 10 ** 39) - e1.lower() < Fraction(1, 10 ** 38)
    assert e1.upper() - Fraction(2718281828459045235360287471352662497757, 10 ** 39) < Fraction(1, 10 ** 38)
    assert e1.lower() <= Fraction(2718281828459045235360287471352662497758, 10 ** 39)
    assert e1.upper() >= Fraction(2718281828459045235360287471352662497757, 10 ** 39)
    p = pi()
    assert p.lower() <= Fraction(3141592653589793238462643383279502884198, 10 ** 39)
    assert p.upper() >= Fraction(3141592653589793238462643383279502884197, 10 ** 39)
    assert p.width() < Fraction(1, 10 ** 50)
    l2 = log(2)
    assert l2.lower() <= Fraction(693147180559945309417232121458176568076, 10 ** 39)
    assert l2.upper() >= Fraction(693147180559945309417232121458176568075, 10 ** 39)
    assert l2.width() < Fraction(1, 10 ** 50)
    # exp(-37.5)*exp(37.5) contains 1
    x = exp(Fraction(-75, 2)) * exp(Fraction(75, 2))
    assert x.lo <= ONE <= x.hi and x.width() < Fraction(1, 10 ** 40)
    s = IV.of(2).sqrt()
    assert s.sq().lo <= 2 * ONE <= s.sq().hi
    # int_0^1 e^s ds = e - 1
    q = integrate(exp, 0, 1, 400)
    assert q.lo <= (e1 - 1).hi and q.hi >= (e1 - 1).lo and q.width() < Fraction(1, 100)
    th = tanh(Fraction(1, 2))
    T = Fraction(46211715726000975850231848364367254873, 10 ** 38)      # truncated digits
    assert th.lower() <= T + Fraction(1, 10 ** 38) and th.upper() >= T and th.width() < Fraction(1, 10 ** 50)
    print("audT3F1_iv selftest OK: e=%r pi=%r ln2=%r" % (e1, p, l2))


if __name__ == "__main__":
    selftest()
