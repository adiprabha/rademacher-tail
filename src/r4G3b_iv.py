"""R4-G3b auditor: rigorous rational interval tools (own code, independent of src/ext_round4).

All enclosures are exact-rational with outward rounding to a 2^-B grid.
  PI_LO, PI_HI      : Machin formula, alternating-series remainder
  cos_iv(ylo, yhi)  : enclosure of cos on [ylo, yhi] for |y| <= 16 (narrow intervals; Lipschitz widening)
  exp_iv(x)         : enclosure of exp at rational x
  sqrt_iv(q)        : enclosure of sqrt at rational q >= 0
  imul, ipow        : interval product / integer power
"""
from fractions import Fraction as F
from math import isqrt, factorial

B = 96
ONE = 1 << B


def dn(x):
    """largest grid point <= x"""
    x = F(x)
    return F((x.numerator << B) // x.denominator, ONE)


def up(x):
    x = F(x)
    return F(-((-(x.numerator << B)) // x.denominator), ONE)


def _atan_inv(n, terms=120):
    """enclosure of atan(1/n), n >= 2 integer, alternating series"""
    s = F(0)
    for k in range(terms):
        s += F((-1) ** k, (2 * k + 1) * n ** (2 * k + 1))
    rem = F(1, (2 * terms + 1) * n ** (2 * terms + 1))
    return s - rem, s + rem


def _pi():
    a_lo, a_hi = _atan_inv(5)
    b_lo, b_hi = _atan_inv(239)
    return dn(16 * a_lo - 4 * b_hi), up(16 * a_hi - 4 * b_lo)


PI_LO, PI_HI = _pi()
assert F(314159265358979, 10 ** 14) < PI_LO < PI_HI < F(314159265358980, 10 ** 14)

_NCOS = 50
_COS_REM = up(F(16 ** (2 * _NCOS + 2), factorial(2 * _NCOS + 2)))


def cos_iv(ylo, yhi=None):
    """enclosure of {cos y : ylo <= y <= yhi}; intended for narrow intervals."""
    if yhi is None:
        yhi = ylo
    ylo, yhi = F(ylo), F(yhi)
    assert ylo <= yhi
    mid = dn((ylo + yhi) / 2)
    lip = max(mid - ylo, yhi - mid)
    assert abs(mid) <= 16
    Y = mid.numerator * (ONE // mid.denominator)        # mid = Y / 2^B exactly
    q = Y * Y
    D = 1 << (2 * B)
    num, den = 1, 1
    for n in range(_NCOS - 1, -1, -1):
        m = (2 * n + 1) * (2 * n + 2)
        num, den = den * D * m - q * num, den * D * m
    lo = F((num << B) // den, ONE)
    hi = lo + F(1, ONE)
    lo = lo - _COS_REM - lip
    hi = hi + _COS_REM + lip
    return max(dn(lo), F(-1)), min(up(hi), F(1))


_NEXP = 40
_EXP_REM = F(2, factorial(_NEXP + 1))


def _exp_small(x):
    """enclosure of exp(x) for 0 <= x <= 1, x on the 2^-B grid (integer Horner, exact partial sum)"""
    assert 0 <= x <= 1
    assert ONE % x.denominator == 0
    Y = x.numerator * (ONE // x.denominator)
    num, den = 1, 1
    for n in range(_NEXP - 1, -1, -1):
        num, den = den * ONE * (n + 1) + Y * num, den * ONE * (n + 1)
    lo = F((num << B) // den, ONE)
    # partial sum S_N <= e^x <= S_N + 2 x^(N+1)/(N+1)!
    return lo, up(lo + F(1, ONE) + _EXP_REM)


def exp_iv(x):
    """enclosure (lo, hi) of exp(x) at rational x (any sign)."""
    x = F(x)
    neg = x < 0
    ax = -x if neg else x
    xl, xh = dn(ax), up(ax)
    r = 0
    while (xh / (1 << r)) > 1:
        r += 1
    lo, _ = _exp_small(dn(xl / (1 << r)))
    _, hi = _exp_small(min(up(xh / (1 << r)), F(1)))
    for _ in range(r):
        lo, hi = dn(lo * lo), up(hi * hi)
    if neg:
        return dn(1 / hi), up(1 / lo)
    return lo, hi


def sqrt_iv(q):
    q = F(q)
    assert q >= 0
    n = (q.numerator << (2 * B)) // q.denominator          # floor(q * 4^B)
    r = isqrt(n)
    lo = F(r, ONE)
    hi = F(r + 1, ONE)
    if r * r == n and q.denominator * n == (q.numerator << (2 * B)):
        hi = lo
    return lo, hi


def imul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return dn(min(c)), up(max(c))


def ipow(a, m):
    """enclosure of {x^m : x in a}, m >= 0 integer"""
    lo, hi = a
    if m == 0:
        return F(1), F(1)
    res = (F(1), F(1))
    base = (lo, hi)
    e = m
    # sign-aware: work with magnitude interval when the interval has a sign
    if lo >= 0 or hi <= 0:
        mag = (lo, hi) if lo >= 0 else (-hi, -lo)
        rl, rh = F(1), F(1)
        bl, bh = mag
        while e:
            if e & 1:
                rl, rh = dn(rl * bl), up(rh * bh)
            bl, bh = dn(bl * bl), up(bh * bh)
            e >>= 1
        if hi <= 0 and (m & 1):
            return -rh, -rl
        return rl, rh
    # straddles zero: |x| <= mx, so x^m in [-mx^m, mx^m] (crude but rigorous; [0, mx^m] for even m)
    mx = max(-lo, hi)
    top = ipow((mx, mx), m)[1]
    if m & 1:
        return -top, top
    return F(0), top


def phi_iv(groups, t):
    """rigorous enclosure of prod cos(t a_i / sqrt Q) for integer steps given as [(a, mult), ...]."""
    Q = sum(m * a * a for a, m in groups)
    slo, shi = sqrt_iv(Q)
    res = (F(1), F(1))
    t = F(t)
    for a, m in groups:
        if a == 0:
            continue
        c = cos_iv(t * a / shi, t * a / slo)
        res = imul(res, ipow(c, m))
    return res


if __name__ == "__main__":
    import math
    print("pi in [%s, %s]" % (float(PI_LO), float(PI_HI)))
    for y in (F(0), F(1, 3), F(63, 20), F(453, 40), F(15)):
        lo, hi = cos_iv(y)
        assert lo <= hi and abs(float(lo) - math.cos(float(y))) < 1e-12, (y, float(lo), math.cos(float(y)))
        assert hi - lo < F(1, 10 ** 20)
    for x in (F(0), F(1, 2), F(-7, 3), F(-60), F(25, 2)):
        lo, hi = exp_iv(x)
        assert lo <= hi and abs(float(lo) - math.exp(float(x))) < 1e-9 * max(1.0, math.exp(float(x)))
        assert (hi - lo) < F(1, 10 ** 15) * max(F(1), hi)
    lo, hi = sqrt_iv(2)
    assert lo * lo < 2 < hi * hi
    g = [(3, 5), (1, 40), (7, 1)]
    lo, hi = phi_iv(g, F(21, 2))
    Q = sum(m * a * a for a, m in g)
    fl = 1.0
    for a, m in g:
        fl *= math.cos(10.5 * a / math.sqrt(Q)) ** m
    assert abs(float(lo) - fl) < 1e-12 and hi - lo < F(1, 10 ** 15), (float(lo), fl)
    print("r4G3b_iv self-test OK")
