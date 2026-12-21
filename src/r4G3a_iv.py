"""Auditor R4-G3a: small rigorous enclosure library (exact rationals, outward rounding).

Written from scratch by the auditor; does not import anything from src/ext_round4.
All functions take exact Fractions (or ints) and return Fractions (lo, hi) with lo <= true <= hi.

    python3 -m src.r4G3a_iv        # self-test against floats (sanity only, labelled NUMERICAL)
"""
from fractions import Fraction as F
from math import isqrt

P = 10 ** 40          # working grid
ULP = F(1, P)


def dn(x):
    x = F(x)
    return F((x.numerator * P) // x.denominator, P)


def up(x):
    x = F(x)
    return F(-((-x.numerator * P) // x.denominator), P)


def _machin():
    # pi = 16 atan(1/5) - 4 atan(1/239); alternating series, exact rational partial sums.
    def atan_inv(n, terms):
        # returns (lo, hi) for atan(1/n) from partial sums with an even / odd number of terms
        s = F(0)
        sums = []
        for k in range(terms + 1):
            s += F((-1) ** k, (2 * k + 1) * n ** (2 * k + 1))
            sums.append(s)
        a, b = sums[-1], sums[-2]
        return (min(a, b), max(a, b))
    a5 = atan_inv(5, 40)
    a239 = atan_inv(239, 14)
    lo = 16 * a5[0] - 4 * a239[1]
    hi = 16 * a5[1] - 4 * a239[0]
    return dn(lo), up(hi)


PI_LO, PI_HI = _machin()
assert PI_LO < PI_HI and PI_HI - PI_LO < F(1, 10 ** 38)
assert F(314159265358979323846, 10 ** 20) < PI_LO and PI_HI < F(314159265358979323847, 10 ** 20)


def sqrt_iv(x):
    """Enclosure of sqrt(x), x >= 0 exact Fraction."""
    x = F(x)
    assert x >= 0
    n = (x.numerator * P * P) // x.denominator      # floor(x P^2)
    r = isqrt(n)
    lo = F(r, P)
    if r * r == n and F(n, P * P) == x:
        return lo, lo
    return lo, F(r + 1, P)


def cos_pt(x):
    """Enclosure of cos(x) for an exact rational x, |x| <= 40."""
    x = abs(F(x))
    assert x <= 40
    if x == 0:
        return F(1), F(1)
    x0 = dn(x)                      # 0 <= x - x0 <= ULP, |cos x - cos x0| <= ULP
    X = x0.numerator * (P // x0.denominator)   # integer, x0 = X / P
    ylo = (X * X) // P              # floor(x0^2 P)
    yhi = -((-(X * X)) // P)
    tl = th = P                     # term_0 = 1 (scaled by P)
    lo = hi = P
    N = 70
    for n in range(1, N):
        d = (2 * n - 1) * (2 * n)
        tl = (tl * ylo) // (P * d)
        th = -((-(th * yhi)) // (P * d))
        if n % 2 == 1:
            lo -= th
            hi -= tl
        else:
            lo += tl
            hi += th
    # Lagrange remainder: |R| <= x0^(2N)/(2N)!  <= next term upper bound
    d = (2 * N - 1) * (2 * N)
    rem = -((-(th * yhi)) // (P * d)) + 1
    lo -= rem
    hi += rem
    lo_f = F(lo - 1, P)             # account for x -> x0 shift
    hi_f = F(hi + 1, P)
    return max(lo_f, F(-1)), min(hi_f, F(1))


def cos_iv(a, b):
    """Enclosure of {cos(x): a <= x <= b}, a <= b exact rationals, |a|,|b| <= 40."""
    a, b = F(a), F(b)
    assert a <= b
    ca, cb = cos_pt(a), cos_pt(b)
    lo = min(ca[0], cb[0])
    hi = max(ca[1], cb[1])
    # critical points n*pi possibly inside [a, b]
    n0 = int(a / PI_HI) - 2
    n1 = int(b / PI_LO) + 2
    for n in range(n0, n1 + 1):
        plo, phi_ = (n * PI_LO, n * PI_HI) if n >= 0 else (n * PI_HI, n * PI_LO)
        if plo <= b and phi_ >= a:      # n*pi may lie in [a,b]
            if n % 2 == 0:
                hi = F(1)
            else:
                lo = F(-1)
    return lo, hi


def exp_neg(a):
    """Enclosure of exp(-a) for exact rational a >= 0."""
    a = F(a)
    assert a >= 0
    if a > 90:
        return F(0), F(1, 10 ** 39)          # e^-90 < 1e-39
    a0, a1 = dn(a), up(a)
    # exp(a1) upper bound gives exp(-a) lower bound, etc.
    def exp_pos(x, upper):
        X = x.numerator * (P // x.denominator)
        term = P
        s = P
        N = 420
        for n in range(1, N):
            if upper:
                term = -((-(term * X)) // (P * n))
            else:
                term = (term * X) // (P * n)
            s += term
        if upper:
            # tail <= term_N * 1/(1 - x/N) <= 2 term_N since x <= 90 < N/2; add slack
            s += 2 * term + 2
        return s
    e_hi = exp_pos(a1, True)       # >= exp(a) * P
    e_lo = exp_pos(a0, False)      # <= exp(a) * P
    lo = F(P, e_hi)
    hi = F(P, e_lo)
    return dn(lo), up(hi)


def selftest():
    import math
    import random
    rng = random.Random(20261221)
    worst = 0.0
    for _ in range(2000):
        x = F(rng.randrange(-12 * 10 ** 6, 12 * 10 ** 6), 10 ** 6)
        lo, hi = cos_pt(x)
        assert lo <= hi and hi - lo < F(1, 10 ** 30), (x, lo, hi)
        v = math.cos(float(x))
        assert float(lo) - 1e-12 <= v <= float(hi) + 1e-12, (x, lo, hi, v)
        worst = max(worst, float(hi - lo))
    for _ in range(500):
        a = F(rng.randrange(0, 89 * 10 ** 6), 10 ** 6)
        lo, hi = exp_neg(a)
        v = math.exp(-float(a))
        assert lo <= hi
        assert float(lo) <= v * (1 + 1e-12) and v * (1 - 1e-12) <= float(hi), (a, lo, hi, v)
        assert float(hi - lo) <= 1e-30, (a, float(hi - lo))
    for _ in range(500):
        x = F(rng.randrange(0, 10 ** 9), 10 ** 6)
        lo, hi = sqrt_iv(x)
        assert lo * lo <= x <= hi * hi
    for _ in range(500):
        a = F(rng.randrange(-12 * 10 ** 6, 12 * 10 ** 6), 10 ** 6)
        b = a + F(rng.randrange(0, 4 * 10 ** 6), 10 ** 6)
        lo, hi = cos_iv(a, b)
        for i in range(21):
            x = float(a) + (float(b) - float(a)) * i / 20
            assert float(lo) - 1e-12 <= math.cos(x) <= float(hi) + 1e-12
    print("pi in [%s, %s] width %.2e" % (float(PI_LO), float(PI_HI), float(PI_HI - PI_LO)))
    print("cos_pt widest enclosure %.3e" % worst)
    print("r4G3a_iv selftest OK (float comparison is a sanity check only)")


if __name__ == "__main__":
    selftest()
