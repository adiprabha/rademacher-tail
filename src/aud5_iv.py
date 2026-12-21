"""Auditor P (Phase 5, Task 1): vectorised interval arithmetic with outward rounding.

Every elementary operation (+,-,*,/) is IEEE correctly rounded; we then widen by one
ulp outward with np.nextafter, so each IV [lo, hi] contains the exact real result.
sin/cos/exp/log are NOT taken from libm: they are evaluated by Taylor / atanh series
in this interval arithmetic with explicit truncation remainders, after exact or
interval range reduction.  Constants (pi, ln2, sqrt2, factorial reciprocals) come
from exact Fractions with checked enclosures.
Independent of src/p42_* (not read).
"""
from fractions import Fraction
import math
import numpy as np

NINF, PINF = -np.inf, np.inf


def dn(x):
    return np.nextafter(x, NINF)


def up(x):
    return np.nextafter(x, PINF)


class IV:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        lo = np.asarray(lo, dtype=np.float64)
        self.lo = lo
        self.hi = lo if hi is None else np.asarray(hi, dtype=np.float64)

    # arithmetic -------------------------------------------------------
    def __add__(self, o):
        o = _iv(o)
        return IV(dn(self.lo + o.lo), up(self.hi + o.hi))

    __radd__ = __add__

    def __neg__(self):
        return IV(-self.hi, -self.lo)

    def __sub__(self, o):
        o = _iv(o)
        return IV(dn(self.lo - o.hi), up(self.hi - o.lo))

    def __rsub__(self, o):
        return _iv(o) - self

    def __mul__(self, o):
        o = _iv(o)
        p1 = self.lo * o.lo
        p2 = self.lo * o.hi
        p3 = self.hi * o.lo
        p4 = self.hi * o.hi
        lo = np.minimum(np.minimum(p1, p2), np.minimum(p3, p4))
        hi = np.maximum(np.maximum(p1, p2), np.maximum(p3, p4))
        return IV(dn(lo), up(hi))

    __rmul__ = __mul__

    def recip(self):
        if np.any((self.lo <= 0) & (self.hi >= 0)):
            raise ZeroDivisionError("interval contains 0")
        return IV(dn(1.0 / self.hi), up(1.0 / self.lo))

    def __truediv__(self, o):
        return self * _iv(o).recip()

    def __rtruediv__(self, o):
        return _iv(o) * self.recip()

    def sqr(self):
        a, b = self.lo * self.lo, self.hi * self.hi
        lo = np.where(self.lo >= 0, a, np.where(self.hi <= 0, b, 0.0))
        hi = np.maximum(a, b)
        return IV(np.where(lo > 0, dn(lo), 0.0), up(hi))

    def mag(self):
        return np.maximum(np.abs(self.lo), np.abs(self.hi))

    def take(self, idx):
        return IV(self.lo[idx], self.hi[idx])

    def bcast(self, n):
        return IV(np.broadcast_to(self.lo, (n,)).copy(), np.broadcast_to(self.hi, (n,)).copy())

    def __repr__(self):
        return f"IV({self.lo!r}, {self.hi!r})"


def _iv(o):
    if isinstance(o, IV):
        return o
    if isinstance(o, Fraction):
        return frac_iv(o)
    if isinstance(o, int):
        return frac_iv(Fraction(o))
    raise TypeError("only IV / int / Fraction allowed (no bare floats)")


def frac_iv(F):
    f = float(F)
    lo, hi = dn(f), up(f)
    assert Fraction(float(lo)) <= F <= Fraction(float(hi))
    return IV(lo, hi)


def hull(a, b):
    return IV(np.minimum(a.lo, b.lo), np.maximum(a.hi, b.hi))


def where(m, a, b):
    return IV(np.where(m, a.lo, b.lo), np.where(m, a.hi, b.hi))


# ---------------------------------------------------------------- constants
def _arctan_inv(n, terms):
    """rigorous [lo, hi] Fractions for arctan(1/n), alternating series."""
    s = Fraction(0)
    for j in range(terms):
        s += Fraction((-1) ** j, (2 * j + 1) * n ** (2 * j + 1))
    nxt = Fraction(1, (2 * terms + 1) * n ** (2 * terms + 1))
    return (s - nxt, s + nxt)


def _pi_bounds():
    a5 = _arctan_inv(5, 30)
    a239 = _arctan_inv(239, 10)
    lo = 4 * (4 * a5[0] - a239[1])
    hi = 4 * (4 * a5[1] - a239[0])
    return lo, hi


PI_FR = _pi_bounds()
assert PI_FR[1] - PI_FR[0] < Fraction(1, 10 ** 30)


def _ln2_bounds():
    s = Fraction(0)
    K = 40
    for k in range(K):
        s += Fraction(2, (2 * k + 1) * 3 ** (2 * k + 1))
    tail = Fraction(2, (2 * K + 1) * 3 ** (2 * K + 1)) * Fraction(9, 8)
    return s, s + tail


LN2_FR = _ln2_bounds()


def frac_pair_iv(lo, hi):
    a, b = dn(float(lo)), up(float(hi))
    assert Fraction(float(a)) <= lo and Fraction(float(b)) >= hi
    return IV(a, b)


PI = frac_pair_iv(*PI_FR)
HPI = IV(PI.lo / 2, PI.hi / 2)          # exact scaling
LN2 = frac_pair_iv(*LN2_FR)
_s2 = math.sqrt(2.0)
SQRT2 = IV(dn(_s2), up(_s2))
assert Fraction(float(SQRT2.lo)) ** 2 < 2 < Fraction(float(SQRT2.hi)) ** 2
SQRT2PI_INV_FR = None  # Gaussian cdf is done in exact rationals in aud5_sanity


def _inv_fact(n):
    return frac_iv(Fraction(1, math.factorial(n)))


INVF = [_inv_fact(n) for n in range(60)]


# ---------------------------------------------------------------- thin functions
def _sincos_reduced(r):
    """sin r, cos r for an IV r with |r| <= 1 (Taylor, Lagrange remainder)."""
    assert np.all(np.maximum(np.abs(r.lo), np.abs(r.hi)) <= 1.0)
    z = r.sqr()
    # sin: r * sum_{j=0}^{12} (-1)^j z^j/(2j+1)!, remainder |r|^27/27!
    S = IV(np.zeros_like(z.lo))
    for j in range(12, -1, -1):
        c = INVF[2 * j + 1] if j % 2 == 0 else -INVF[2 * j + 1]
        S = c + z * S
    S = r * S
    remS = float(up(1.0 / math.factorial(27)))
    S = IV(dn(S.lo - remS), up(S.hi + remS))
    C = IV(np.zeros_like(z.lo))
    for j in range(12, -1, -1):
        c = INVF[2 * j] if j % 2 == 0 else -INVF[2 * j]
        C = c + z * C
    remC = float(up(1.0 / math.factorial(26)))
    C = IV(dn(C.lo - remC), up(C.hi + remC))
    return S, C


def sincos_thin(x):
    """rigorous enclosures of sin(x), cos(x) for a float array x (|x| < 1e6)."""
    x = np.asarray(x, dtype=np.float64)
    k = np.rint(x / (math.pi / 2))            # any integer is fine; correctness via IV
    r = IV(x) - IV(k) * HPI
    S, C = _sincos_reduced(r)
    m = np.mod(k, 4).astype(int)
    sin = IV(np.select([m == 0, m == 1, m == 2], [S.lo, C.lo, -S.hi], -C.hi),
             np.select([m == 0, m == 1, m == 2], [S.hi, C.hi, -S.lo], -C.lo))
    cos = IV(np.select([m == 0, m == 1, m == 2], [C.lo, -S.hi, -C.hi], S.lo),
             np.select([m == 0, m == 1, m == 2], [C.hi, -S.lo, -C.lo], S.hi))
    return clip1(sin), clip1(cos)


def clip1(a):
    return IV(np.clip(a.lo, -1.0, 1.0), np.clip(a.hi, -1.0, 1.0))


def exp_thin(x):
    """rigorous enclosure of exp(x), float array x with |x| <= 600."""
    x = np.asarray(x, dtype=np.float64)
    m = np.abs(x)
    assert np.all(m <= 600)
    _, e = np.frexp(m)
    s = np.maximum(e + 4, 0)
    r = np.ldexp(m, -s)                        # exact, r < 1/16
    R = IV(r)
    P = IV(np.zeros_like(r))
    for j in range(16, -1, -1):
        P = INVF[j] + R * P
    rem = 1e-28                                # >= 2 (1/16)^17/17!
    P = IV(P.lo, up(P.hi + rem))
    for i in range(int(s.max()) if s.size else 0):
        mask = i < s
        Q = P.sqr()
        P = where(mask, Q, P)
    neg = x < 0
    Pinv = P.recip()
    return where(neg, Pinv, P)


def log_thin(y):
    """rigorous enclosure of log(y), float array y > 0."""
    y = np.asarray(y, dtype=np.float64)
    assert np.all(y > 0)
    f, e = np.frexp(y)                         # y = f 2^e, f in [0.5, 1)
    small = f < 0.7071067811865476
    f = np.where(small, f * 2.0, f)            # exact
    e = np.where(small, e - 1, e).astype(np.float64)
    F = IV(f)
    z = (F - 1) / (F + 1)                      # |z| <= 0.1716
    z2 = z.sqr()
    S = IV(np.zeros_like(f))
    J = 22
    for j in range(J, -1, -1):
        S = frac_iv(Fraction(1, 2 * j + 1)) + z2 * S
    S = 2 * (z * S)
    rem = 1e-33                                # >= 2|z|^47/(47 (1-z^2)), |z|<=0.172
    S = IV(dn(S.lo - rem), up(S.hi + rem))
    return S + IV(e) * LN2


# ---------------------------------------------------------------- range functions on IV
def exp_iv(a):
    lo = exp_thin(a.lo).lo
    hi = exp_thin(a.hi).hi
    return IV(lo, hi)


def log_iv(a):
    return IV(log_thin(a.lo).lo, log_thin(a.hi).hi)


def _crit(a, shift):
    """possible integers m with m*pi + shift in [a.lo, a.hi]; returns (has_even, has_odd)."""
    ta = (IV(a.lo) - shift) / PI
    tb = (IV(a.hi) - shift) / PI
    mlo = np.ceil(ta.lo)
    mhi = np.floor(tb.hi)
    any_ = mlo <= mhi
    both = mhi - mlo >= 1
    even0 = np.mod(mlo, 2) == 0
    has_even = any_ & (both | even0)
    has_odd = any_ & (both | ~even0)
    return has_even, has_odd


ZERO = IV(np.float64(0.0))


def sin_iv(a):
    s1, _ = sincos_thin(a.lo)
    s2, _ = sincos_thin(a.hi)
    r = hull(s1, s2)
    ev, od = _crit(a, HPI)                     # critical points pi/2 + m pi
    return IV(np.where(od, -1.0, r.lo), np.where(ev, 1.0, r.hi))


def cos_iv(a):
    _, c1 = sincos_thin(a.lo)
    _, c2 = sincos_thin(a.hi)
    r = hull(c1, c2)
    ev, od = _crit(a, ZERO)                    # critical points m pi
    return IV(np.where(od, -1.0, r.lo), np.where(ev, 1.0, r.hi))


# sigma(y) = sin(y)/y and its first two derivatives, by power series, y in [0, 3.2]
_NS = 26


def _sig_coeffs():
    c0, c1, c2 = [], [], []
    for n in range(_NS + 1):
        base = Fraction((-1) ** n, math.factorial(2 * n + 1))
        c0.append((2 * n, frac_iv(base)))
        if n >= 1:
            c1.append((2 * n - 1, frac_iv(base * 2 * n)))
            c2.append((2 * n - 2, frac_iv(base * 2 * n * (2 * n - 1))))
    # tail bound: terms of index > _NS, y <= 3.2; successive ratio <= y^2 (2n+2)/((2n)(2n+2)(2n+3))... < 1/2
    Y = Fraction(16, 5)
    n = _NS + 1
    first = Y ** (2 * n) * (2 * n) * (2 * n) / math.factorial(2 * n + 1)
    tail = float(up(float(2 * first))) + 1e-300
    return c0, c1, c2, tail


SIGC = _sig_coeffs()


def _series(Y, coeffs, tail, powers):
    S = IV(np.zeros_like(Y.lo))
    for (m, c) in coeffs:
        S = S + c * powers[m]
    return IV(dn(S.lo - tail), up(S.hi + tail))


def sigma_jet_parts(Y):
    """ranges of sigma, sigma', sigma'' over IV Y subset [0, 3.2]."""
    assert np.all(Y.lo >= 0) and np.all(Y.hi <= 3.2)
    powers = [IV(np.ones_like(Y.lo))]
    for m in range(1, 2 * _NS + 1):
        p = powers[-1] * Y
        powers.append(IV(np.maximum(p.lo, 0.0), p.hi))   # Y >= 0
    c0, c1, c2, tail = SIGC
    s0 = _series(Y, c0, tail, powers)
    s1 = _series(Y, c1, tail, powers)
    s2 = _series(Y, c2, tail, powers)
    # sigma is decreasing on [0, pi] with sigma(0) = 1: intersect with that knowledge
    s0 = IV(np.maximum(s0.lo, -1.0), np.minimum(s0.hi, 1.0))
    return s0, s1, s2
