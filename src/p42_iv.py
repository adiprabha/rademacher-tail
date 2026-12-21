"""Rigorous fixed-point interval arithmetic and second-order jets (Phase 5, Task 1).

Every Iv is a pair of Python ints (lo, hi) meaning the closed real interval
[lo/2^P, hi/2^P].  All roundings are outward (floor for lo, ceil for hi).
Elementary functions are evaluated at exact fixed-point endpoints with
"ball" arithmetic at working precision WP = P + G and an explicit error
count in units of 2^-WP; the ball is then rounded outward to P bits.
No floats are used in any certified quantity (floats appear only to pick
a range-reduction integer k, which any value of k makes valid).
"""
from fractions import Fraction

P = 110          # fractional bits of an Iv
G = 40           # guard bits for elementary-function balls
WP = P + G
ONE = 1 << P


def _ceil_shift(x, s):
    return -((-x) >> s)


def _ceil_div(a, b):          # b > 0
    return -((-a) // b)


class Iv:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        assert lo <= hi, (lo, hi)
        self.lo = lo
        self.hi = hi

    @staticmethod
    def frac(q):
        q = Fraction(q)
        n, d = q.numerator << P, q.denominator
        return Iv(n // d, _ceil_div(n, d))

    @staticmethod
    def hull(*xs):
        return Iv(min(x.lo for x in xs), max(x.hi for x in xs))

    def __add__(self, o):
        if not isinstance(o, Iv):
            o = Iv.frac(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __sub__(self, o):
        if not isinstance(o, Iv):
            o = Iv.frac(o)
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Iv):
            o = Iv.frac(o)
        a, b, c, d = self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi
        return Iv(min(a, b, c, d) >> P, _ceil_shift(max(a, b, c, d), P))

    __rmul__ = __mul__

    def sqr(self):
        r = self * self
        if self.lo <= 0 <= self.hi:
            r = Iv(0, r.hi)
        return r

    def recip(self):
        if self.lo > 0:
            return Iv((1 << (2 * P)) // self.hi, _ceil_div(1 << (2 * P), self.lo))
        if self.hi < 0:
            return -((-self).recip())
        raise ZeroDivisionError("interval contains 0")

    def __truediv__(self, o):
        if not isinstance(o, Iv):
            o = Iv.frac(o)
        return self * o.recip()

    def width(self):
        return self.hi - self.lo

    def contains0(self):
        return self.lo <= 0 <= self.hi

    def fl(self):                        # for display only
        return (self.lo / ONE, self.hi / ONE)

    def flo(self):
        return Fraction(self.lo, ONE)

    def fhi(self):
        return Fraction(self.hi, ONE)

    def __repr__(self):
        return "Iv[%.17g, %.17g]" % self.fl()


def iv_max(a, b):
    return Iv(max(a.lo, b.lo), max(a.hi, b.hi))


def iv_abs(a):
    if a.lo >= 0:
        return a
    if a.hi <= 0:
        return -a
    return Iv(0, max(-a.lo, a.hi))


def intersect(a, b):
    lo, hi = max(a.lo, b.lo), min(a.hi, b.hi)
    assert lo <= hi, ("empty intersection: enclosures disagree", a, b)
    return Iv(lo, hi)


# ---------------------------------------------------------------- balls at WP
def _ball_to_iv(m, r):
    s = WP - P
    return Iv((m - r) >> s, _ceil_shift(m + r, s))


def _atan_inv(m, W):
    """ball (mid, rad) for atan(1/m) at scale 2^W, integer m >= 2."""
    s, k, t = 0, 0, (1 << W) // m
    m2 = m * m
    n = 0
    while t:
        term = t // (2 * k + 1)
        s += term if k % 2 == 0 else -term
        t //= m2
        k += 1
        n += 1
    return s, 2 * n + 2


def _atanh_inv(m, W):
    """ball for atanh(1/m) = sum 1/((2k+1) m^(2k+1)), m >= 2."""
    s, k, t = 0, 0, (1 << W) // m
    m2 = m * m
    n = 0
    while t:
        s += t // (2 * k + 1)
        t //= m2
        k += 1
        n += 1
    return s, 2 * n + 2


def _consts():
    a, ra = _atan_inv(5, WP)
    b, rb = _atan_inv(239, WP)
    pi_m, pi_r = 16 * a - 4 * b, 16 * ra + 4 * rb
    c, rc = _atanh_inv(3, WP)
    return (pi_m, pi_r), (2 * c, 2 * rc)


(PI_M, PI_R), (LN2_M, LN2_R) = _consts()
PI = _ball_to_iv(PI_M, PI_R)
LN2 = _ball_to_iv(LN2_M, LN2_R)
HALF_PI = PI * Fraction(1, 2)


def _exp_ball(X):
    """ball at WP for exp(X/2^P), X int."""
    s = max(0, X.bit_length() - P + 10)
    assert WP - P - s >= 0, "argument too large for exp"
    Y = X << (WP - P - s)                   # exact: y = X/2^(P+s), |y| < 2^-10
    S = 1 << WP
    term = 1 << WP
    n = 0
    while True:
        n += 1
        term = ((term * Y) >> WP) // n
        if term == 0:
            break
        S += term
    m, r = S, 4 * n + 8
    for _ in range(s):
        m, r = (m * m) >> WP, ((2 * abs(m) * r + r * r) >> WP) + 2
    return m, r


def exp_pt(X):
    return _ball_to_iv(*_exp_ball(X))


def exp_iv(I):
    return Iv(exp_pt(I.lo).lo, exp_pt(I.hi).hi)


def _log_ball(X):
    """ball for log(X/2^P), X > 0."""
    assert X > 0
    e = X.bit_length() - P - 1              # X/2^P in [2^e, 2^(e+1))
    sh = WP - P - e
    assert sh >= 0
    Mx = X << sh                            # exact: X/2^P / 2^e at scale WP, in [1,2)
    S1 = 1 << WP
    Z = ((Mx - S1) << WP) // (Mx + S1)      # z in [0,1/3), error <= 1 ulp
    Z2 = (Z * Z) >> WP
    s, t, k, n = 0, Z, 0, 0
    while t:
        s += t // (2 * k + 1)
        t = (t * Z2) >> WP
        k += 1
        n += 1
    # atanh'(z) <= 9/8 on [0,1/3]; the z error (<=1 ulp) moves the result <= 2 ulp
    m = e * LN2_M + 2 * s
    r = abs(e) * LN2_R + 2 * (3 * n + 4) + 4
    return m, r


def log_pt(X):
    return _ball_to_iv(*_log_ball(X))


def log_iv(I):
    return Iv(log_pt(I.lo).lo, log_pt(I.hi).hi)


def _sincos_ball(X):
    """balls (sin, cos) at WP for x = X/2^P."""
    xf = X / ONE
    k = round(xf / 1.5707963267948966)
    Xw = X << (WP - P)
    hm, hr = PI_M // 2, (PI_R + 1) // 2 + 1        # pi/2 ball
    rm, rr = Xw - k * hm, abs(k) * hr
    # sin, cos Taylor at rm (|r| < 0.8 + tiny)
    R2 = (rm * rm) >> WP
    s, t, n, i = 0, rm, 0, 1
    while t:
        s += t
        t = -(((t * R2) >> WP) // ((i + 1) * (i + 2)))
        i += 2
        n += 1
    c, t, i = 0, 1 << WP, 0
    nc = 0
    while t:
        c += t
        t = -(((t * R2) >> WP) // ((i + 1) * (i + 2)))
        i += 2
        nc += 1
    es = 4 * n + 6 + rr
    ec = 4 * nc + 6 + rr
    q = k % 4
    if q == 0:
        return (s, es), (c, ec)
    if q == 1:
        return (c, ec), (-s, es)
    if q == 2:
        return (-s, es), (-c, ec)
    return (-c, ec), (s, es)


def sin_pt(X):
    return _ball_to_iv(*_sincos_ball(X)[0])


def cos_pt(X):
    return _ball_to_iv(*_sincos_ball(X)[1])


def _hits(I, mults):
    """True if some point mult*pi (mult rational) may lie in I."""
    for m in mults:
        c = PI * Fraction(m)
        if c.lo <= I.hi and I.lo <= c.hi:
            return True
    return False


def _cands(I, off):
    """rationals off + 2j whose multiple of pi might be near I."""
    a, b = I.lo / ONE / 3.141592653589793, I.hi / ONE / 3.141592653589793
    j0, j1 = int((a - off) // 2) - 2, int((b - off) // 2) + 2
    return [Fraction(off) + 2 * j for j in range(j0, j1 + 1)]


def sin_iv(I):
    if I.hi - I.lo >= 6 * ONE:
        return Iv(-ONE, ONE)
    sa, sb = sin_pt(I.lo), sin_pt(I.hi)
    lo, hi = min(sa.lo, sb.lo), max(sa.hi, sb.hi)
    if _hits(I, _cands(I, Fraction(1, 2))):
        hi = ONE
    if _hits(I, _cands(I, Fraction(-1, 2))):
        lo = -ONE
    return Iv(max(lo, -ONE), min(hi, ONE))


def cos_iv(I):
    if I.hi - I.lo >= 6 * ONE:
        return Iv(-ONE, ONE)
    ca, cb = cos_pt(I.lo), cos_pt(I.hi)
    lo, hi = min(ca.lo, cb.lo), max(ca.hi, cb.hi)
    if _hits(I, _cands(I, 0)):
        hi = ONE
    if _hits(I, _cands(I, 1)):
        lo = -ONE
    return Iv(max(lo, -ONE), min(hi, ONE))


def sqrt_frac(q):
    """Iv enclosing sqrt(q), q >= 0 rational."""
    from math import isqrt
    q = Fraction(q)
    N = (q.numerator << (2 * P)) // q.denominator
    lo = isqrt(N)
    hi = lo + 1 if (q.numerator << (2 * P)) > lo * lo * q.denominator else lo
    return Iv(lo, hi + 1)


# --------------------------------------------------------- order-2 jets
class J:
    """(f, f', f'') enclosures over an input interval; d2 None = not C^2 there."""
    __slots__ = ("v", "d1", "d2")

    def __init__(self, v, d1=None, d2=None):
        self.v, self.d1, self.d2 = v, d1, d2

    @staticmethod
    def var(I):
        return J(I, Iv.frac(1), Iv.frac(0))

    @staticmethod
    def const(c):
        c = c if isinstance(c, Iv) else Iv.frac(c)
        return J(c, Iv.frac(0), Iv.frac(0))

    def smooth(self):
        return self.d2 is not None

    def __add__(self, o):
        if not isinstance(o, J):
            o = J.const(o)
        if self.smooth() and o.smooth():
            return J(self.v + o.v, self.d1 + o.d1, self.d2 + o.d2)
        return J(self.v + o.v)

    __radd__ = __add__

    def __neg__(self):
        if self.smooth():
            return J(-self.v, -self.d1, -self.d2)
        return J(-self.v)

    def __sub__(self, o):
        if not isinstance(o, J):
            o = J.const(o)
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, J):
            c = o if isinstance(o, Iv) else Iv.frac(o)
            if self.smooth():
                return J(self.v * c, self.d1 * c, self.d2 * c)
            return J(self.v * c)
        if self.smooth() and o.smooth():
            return J(self.v * o.v,
                     self.v * o.d1 + self.d1 * o.v,
                     self.v * o.d2 + (self.d1 * o.d1) * 2 + self.d2 * o.v)
        return J(self.v * o.v)

    __rmul__ = __mul__

    def comp(self, F0, F1, F2):
        if not self.smooth():
            return J(F0)
        return J(F0, F1 * self.d1, F2 * self.d1.sqr() + F1 * self.d2)


def jsin(f):
    s, c = sin_iv(f.v), cos_iv(f.v)
    return f.comp(s, c, -s) if f.smooth() else J(s)


def jcos(f):
    s, c = sin_iv(f.v), cos_iv(f.v)
    return f.comp(c, -s, -c) if f.smooth() else J(c)


def jexp(f):
    e = exp_iv(f.v)
    return f.comp(e, e, e) if f.smooth() else J(e)


def jlog(f):
    lg = log_iv(f.v)
    if not f.smooth():
        return J(lg)
    r = f.v.recip()
    return f.comp(lg, r, -r.sqr())


def jrecip(f):
    r = f.v.recip()
    if not f.smooth():
        return J(r)
    return f.comp(r, -r.sqr(), r.sqr() * r * 2)


def jabs(f):
    if f.v.lo >= 0:
        return f
    if f.v.hi <= 0:
        return -f
    return J(iv_abs(f.v))


# sinc S(z) = sin z / z by its power series, valid (with the stated tail) for |z| <= 1
_NS = 20
_SC = [Fraction((-1) ** n, 1) / _fact for n, _fact in
       ((n, __import__("math").factorial(2 * n + 1)) for n in range(_NS + 1))]
# tails beyond n=_NS of S, S', S'' are each <= 2/(2*_NS)! for |z| <= 1
_TAIL = Iv.frac(Fraction(-2, __import__("math").factorial(2 * _NS)))
_TAIL = Iv(_TAIL.lo, -_TAIL.lo)


def _poly(coeffs, z):
    """Horner on Iv, coeffs[i] multiplies z^i."""
    acc = Iv.frac(coeffs[-1])
    for c in reversed(coeffs[:-1]):
        acc = acc * z + Iv.frac(c)
    return acc


def jsinc(f):
    z = f.v
    assert -ONE <= z.lo and z.hi <= ONE, "sinc series used outside |z|<=1"
    z2 = z.sqr()
    S0 = _poly(_SC, z2) + _TAIL
    if not f.smooth():
        return J(S0)
    # S'(z) = z * sum_{n>=1} (-1)^n 2n z^(2n-2)/(2n+1)!
    c1 = [_SC[n] * 2 * n for n in range(1, _NS + 1)]
    S1 = z * _poly(c1, z2) + _TAIL
    # S''(z) = sum_{n>=1} (-1)^n 2n(2n-1) z^(2n-2)/(2n+1)!
    c2 = [_SC[n] * 2 * n * (2 * n - 1) for n in range(1, _NS + 1)]
    S2 = _poly(c2, z2) + _TAIL
    return f.comp(S0, S1, S2)
