"""Auditor L: own rigorous enclosures of Phi (normal CDF) with exact rationals.

Independent of src/gauss_phi.py and src/gplus_*.py.  All bounds are outward rounded
to the dyadic grid 2^-RB.  phi_iv(x) -> (lo, hi) with lo <= Phi(x) <= hi.
"""
from fractions import Fraction as F
from math import isqrt, ceil, floor
from functools import lru_cache

RB = 110                      # output grid 2^-RB
XB = 40                       # argument grid 2^-XB
PI_LO = F(314159265358979323846, 10**20)
PI_HI = PI_LO + F(1, 10**20)
_P = 120
SQ2PI_LO = F(isqrt((2 * PI_LO.numerator * 4**_P) // PI_LO.denominator), 2**_P)
SQ2PI_HI = F(isqrt(-(-2 * PI_HI.numerator * 4**_P // PI_HI.denominator)) + 1, 2**_P)
assert SQ2PI_LO**2 <= 2 * PI_LO and SQ2PI_HI**2 >= 2 * PI_HI


def rd(x, b=RB):
    return F(floor(x * 2**b), 2**b)


def ru(x, b=RB):
    return F(ceil(x * 2**b), 2**b)


FP = 200                     # fixed-point bits for internal interval arithmetic
ONE = 1 << FP


def _mul(al, ah, bl, bh):
    # nonnegative intervals
    return (al * bl) >> FP, -((-(ah * bh)) >> FP)


def _div(al, ah, n):
    return al // n, -((-ah) // n)


def _toint(x):
    return (x.numerator << FP) // x.denominator, -((-(x.numerator << FP)) // x.denominator)


def _series(x):
    """Enclose S(x) = int_0^x exp(-u^2/2) du, x >= 0 rational, by the alternating Taylor series
    (fixed point, outward rounding)."""
    xl, xh = _toint(x)
    hl, hh = _mul(xl, xh, xl, xh)
    hl, hh = hl // 2, -((-hh) // 2)                 # x^2/2
    tl, th = xl, xh                                 # x^{2k+1}/(2^k k!)
    sl = sh = 0
    k = 0
    x2h = x * x / 2
    tol = ONE >> (RB + 6)
    while True:
        al, ah = _div(tl, th, 2 * k + 1)
        nl, nh = _mul(tl, th, hl, hh)
        nl, nh = _div(nl, nh, k + 1)
        bl, bh = _div(nl, nh, 2 * k + 3)
        if k % 2 == 0:
            sl += al; sh += ah
        else:
            sl -= ah; sh -= al
        if x2h < k + 1 and bh < tol:
            # exact terms decrease from k+1 on: ratio x2h(2j+1)/((j+1)(2j+3)) < 1 for j >= k
            return F(sl - bh - 1, ONE), F(sh + bh + 1, ONE)
        tl, th = nl, nh
        k += 1


def _expneg(y):
    """Enclose exp(-y), y >= 0 rational: exp(-y/k)^k, series for u = y/k <= 1."""
    if y == 0:
        return F(1), F(1)
    k = max(1, ceil(y))
    ul, uh = _toint(F(y) / k)
    sl = sh = 0
    tl = th = ONE
    j = 0
    while True:
        if j % 2 == 0:
            sl += tl; sh += th
        else:
            sl -= th; sh -= tl
        tl, th = _mul(tl, th, ul, uh)
        tl, th = _div(tl, th, j + 1)
        if th < (ONE >> (RB + 30)):
            sl -= th + 1; sh += th + 1
            break
        j += 1
    sl = max(sl, 0)
    pl, ph = ONE, ONE
    e = k
    while e:
        if e & 1:
            pl, ph = _mul(pl, ph, sl, sh)
        sl, sh = _mul(sl, sh, sl, sh)
        e >>= 1
    return F(max(pl - 1, 0), ONE), F(ph + 1, ONE)


@lru_cache(maxsize=None)
def _phi_pt(x):
    """Enclosure of Phi at a dyadic x >= 0."""
    if x <= 7:
        slo, shi = _series(x)
        return rd(F(1, 2) + slo / SQ2PI_HI), ru(F(1, 2) + shi / SQ2PI_LO)
    elo, ehi = _expneg(x * x / 2)
    dlo, dhi = elo / SQ2PI_HI, ehi / SQ2PI_LO          # density phi(x)
    tail_lo = dlo * x / (x * x + 1)
    tail_hi = dhi / x
    return rd(1 - tail_hi), ru(1 - tail_lo)


def phi_iv(xlo, xhi=None):
    """Enclosure of Phi over [xlo, xhi] (monotone): (lo, hi) with lo <= Phi(x) <= hi."""
    if xhi is None:
        xhi = xlo
    a, b = rd(F(xlo), XB), ru(F(xhi), XB)
    lo = _phi_pt(a)[0] if a >= 0 else 1 - _phi_pt(-a)[1]
    hi = _phi_pt(b)[1] if b >= 0 else 1 - _phi_pt(-b)[0]
    return lo, hi


def sqrt_iv(q, bits=80):
    """Enclosure of sqrt(q), q >= 0 rational."""
    q = F(q)
    n, d = q.numerator, q.denominator
    lo = F(isqrt(n * 4**bits // d), 2**bits)
    hi = F(isqrt(-(-n * 4**bits // d)) + 1, 2**bits)
    assert lo * lo <= q <= hi * hi
    return lo, hi


if __name__ == "__main__":
    # self-test against known decimal values (Phi(1) = 0.8413447460685429..., Phi(2)=0.9772498680518208)
    for x, ref in [(0, 0.5), (1, 0.8413447460685429), (2, 0.9772498680518208),
                   (3, 0.9986501019683699), (F(13, 2), 1 - 4.016000583859e-11), (8, 1 - 6.22096057e-16)]:
        lo, hi = phi_iv(F(x))
        print(x, float(lo), float(hi), float(hi - lo), lo <= F(ref) + F(1, 10**14) and hi >= F(ref) - F(1, 10**14))
    # continuity across the 7 switch
    a = phi_iv(F(7) - F(1, 2**40)); b = phi_iv(F(7) + F(1, 2**40))
    print("switch", float(1 - a[0]), float(1 - b[1]))
