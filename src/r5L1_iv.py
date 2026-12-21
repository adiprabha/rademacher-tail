"""Reviewer L1 (round 5): rigorous rational enclosures of exp, used by r5L1_t10 / r5L1_fals.

exp_iv(a) returns Fractions (lo, hi) with lo <= e^a <= hi, for rational a.
Proof of enclosure: b = a/2^s with |b| <= 1/2; S = sum_{j<=K} b^j/j!;
|e^b - S| <= |b|^(K+1)/(K+1)! * e^|b| <= 2|b|^(K+1)/(K+1)!  (e^(1/2) < 2).
So e^b in [S-r, S+r], S-r > 0. Squaring s times is monotone on positives, and
outward rounding (floor lo, ceil hi to multiples of 2^-P) keeps the enclosure.
"""
from fractions import Fraction as Fr
import math

P = 96
SCALE = 1 << P


def _down(q):
    return Fr(math.floor(q * SCALE), SCALE)


def _up(q):
    return Fr(math.ceil(q * SCALE), SCALE)


def exp_iv(a, K=28):
    a = Fr(a)
    s = 0
    while abs(a) > Fr(1, 2) * (1 << s):
        s += 1
    b = a / (1 << s)
    S = Fr(0)
    term = Fr(1)
    for j in range(K + 1):
        S += term
        term = term * b / (j + 1)
    r = 2 * abs(b) ** (K + 1) / math.factorial(K + 1)
    lo, hi = _down(S - r), _up(S + r)
    assert lo > 0
    for _ in range(s):
        lo, hi = _down(lo * lo), _up(hi * hi)
    return lo, hi


def exp_hi(a):
    return exp_iv(a)[1]


def exp_lo(a):
    return exp_iv(a)[0]


def sqrt_hi(q):
    """rational r >= sqrt(q) for rational q >= 0 (verified by r*r >= q)."""
    q = Fr(q)
    r = _up(Fr(math.isqrt(math.ceil(q * SCALE * SCALE)) + 1, SCALE))
    assert r * r >= q
    return r


def selftest():
    import random
    rnd = random.Random(1)
    for _ in range(200):
        a = Fr(rnd.randint(-4000, 4000), rnd.randint(1, 300))
        lo, hi = exp_iv(a)
        x = math.exp(float(a))
        assert lo <= hi and float(lo) <= x * (1 + 1e-12) and float(hi) >= x * (1 - 1e-12), a
    # e^1 known digits: 2.718281828459045235360287...
    lo, hi = exp_iv(1)
    assert lo <= Fr(2718281828459045235360, 10**21) + Fr(1, 10**21) and hi >= Fr(2718281828459045235360, 10**21)
    print("exp_iv selftest ok; width at a=1:", float(hi - lo))


if __name__ == "__main__":
    selftest()
