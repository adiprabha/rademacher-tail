"""Auditor B3: rigorous rational enclosures of exp and of
   I_eta(D, v) = int_0^D exp((1+eta) t - v t^2/2) dt
and C_eta(D, v) = exp((D^2/2 - D) v) * (1 + v + v * I_eta(D, v)).
Pure Fractions; exp(q) enclosed by Taylor series with explicit remainder after
argument reduction q = m * (q/m), so every returned pair (lo, hi) satisfies
lo <= true value <= hi exactly.
"""
from fractions import Fraction as Fr


def _exp_small(q, terms=30):
    """Enclosure of e^q for |q| <= 1/2."""
    assert abs(q) <= Fr(1, 2)
    s = Fr(0)
    term = Fr(1)
    for k in range(terms):
        s += term
        term = term * q / (k + 1)
    # remainder |R| <= |q|^N/N! * e^{1/2} <= 2|term|
    r = 2 * abs(term)
    return s - r, s + r


def exp_enc(q, terms=30):
    q = Fr(q)
    m = 1
    while abs(q) / m > Fr(1, 2):
        m *= 2
    lo, hi = _exp_small(q / m, terms)
    lo = max(lo, Fr(0))
    # round to keep sizes bounded (outward)
    lo, hi = _round_down(lo), _round_up(hi)
    while m > 1:
        lo, hi = _round_down(lo * lo), _round_up(hi * hi)
        m //= 2
    return lo, hi


DEN = 10 ** 40


def _round_down(x):
    return Fr((x.numerator * DEN) // x.denominator, DEN)


def _round_up(x):
    return Fr(-((-x.numerator * DEN) // x.denominator), DEN)


def integral_upper(eta, D, v, N=400):
    """Rigorous upper bound for I_eta(D,v): log-concave integrand, max on each cell
    at the cell endpoint nearest to the mode t* = (1+eta)/v (or t* itself)."""
    eta, D, v = Fr(eta), Fr(D), Fr(v)
    tstar = (1 + eta) / v if v > 0 else None
    tot = Fr(0)
    h = D / N
    for k in range(N):
        a, b = k * h, (k + 1) * h
        if tstar is None:
            t = b
        elif tstar <= a:
            t = a
        elif tstar >= b:
            t = b
        else:
            t = tstar
        tot += h * exp_enc((1 + eta) * t - v * t * t / 2)[1]
    return tot


def integral_lower(eta, D, v, N=400):
    eta, D, v = Fr(eta), Fr(D), Fr(v)
    tstar = (1 + eta) / v if v > 0 else None
    tot = Fr(0)
    h = D / N
    for k in range(N):
        a, b = k * h, (k + 1) * h
        ga = (1 + eta) * a - v * a * a / 2
        gb = (1 + eta) * b - v * b * b / 2
        tot += h * exp_enc(min(ga, gb))[0]   # concave exponent: min at an endpoint
    return tot


def C_upper(eta, D, v, N=400):
    D, v = Fr(D), Fr(v)
    return exp_enc((D * D / 2 - D) * v)[1] * (1 + v + v * integral_upper(eta, D, v, N))


def C_lower(eta, D, v, N=400):
    D, v = Fr(D), Fr(v)
    return exp_enc((D * D / 2 - D) * v)[0] * (1 + v + v * integral_lower(eta, D, v, N))


if __name__ == "__main__":
    import math
    for q in [Fr(-9), Fr(1, 3), Fr(5), Fr(-1, 7)]:
        lo, hi = exp_enc(q)
        assert lo <= hi
        print(q, float(lo), float(hi), math.exp(q))
    print(float(integral_lower(0, 2, 1, 100)), float(integral_upper(0, 2, 1, 100)))
