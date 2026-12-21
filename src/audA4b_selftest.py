"""Auditor A4b: self-tests of the exact toolkit (audA4b_lib) against known answers, plus a
NUMERICAL (float) stress test of Lemma B (boxes for phi) on a t-grid.

    python3 -m src.audA4b_selftest
"""
import math
import random
from fractions import Fraction as F
from src.audA4b_lib import (pmul, peval, sturm_chain, sturm_count, isolate_roots,
                            max_on_interval, bernstein_coeffs, bern_certify, cheb_monomials,
                            pi_enclosure, sqrt2_enclosure, lambda_enclosure, cos_lower,
                            cos_upper, exp_lower, exp_upper, exp_neg_upper, exp_neg_lower)


def exact_tests():
    # Sturm on a polynomial with a double root: (x-1/3)(x+1/2)^2(x^2+1)(x-2)
    p = [F(1)]
    for f in ([F(-1, 3), F(1)], [F(1, 2), F(1)], [F(1, 2), F(1)], [F(1), F(0), F(1)], [F(-2), F(1)]):
        p = pmul(p, f)
    ch = sturm_chain(p)
    assert sturm_count(ch, F(-1), F(1)) == 2
    assert sturm_count(ch, F(-1), F(3)) == 3
    assert sturm_count(ch, F(0), F(1, 4)) == 0
    assert sturm_count(ch, F(-1), F(0)) == 1
    iso = isolate_roots(p, F(-1), F(3), F(1, 10 ** 12))
    assert len(iso) == 3
    for (l, r), true in zip(iso, (F(-1, 2), F(1, 3), F(2))):
        assert l <= true <= r and r - l <= F(1, 10 ** 12)
    # Chebyshev: T_9 has 9 simple roots in (-1,1), max 1, T_n(1) = 1, T_n(-1) = (-1)^n
    T = cheb_monomials(9)
    assert sturm_count(sturm_chain(T[9]), F(-1), F(1)) == 9
    assert all(peval(T[n], F(1)) == 1 and peval(T[n], F(-1)) == (-1) ** n for n in range(10))
    # T_9(cos x) = cos 9x at a rational-cosine point: cos x = 3/5 -> compare with recurrence
    c, cs = F(3, 5), [F(1), F(3, 5)]
    for n in range(2, 10):
        cs.append(2 * c * cs[-1] - cs[-2])
    assert all(peval(T[n], c) == cs[n] for n in range(10))
    # max_on_interval on T_4 over [-9/10, 9/10]: max is 1 (at 0)
    L, U, x = max_on_interval(T[4], F(-9, 10), F(9, 10))
    assert L <= 1 <= U and U - L < F(1, 10 ** 20)
    # Bernstein: coefficients of x^2 on [0,1] are 0, 0, 1; enclosure property on random pieces
    assert bernstein_coeffs([F(0), F(0), F(1)], 0, 1) == [0, 0, 1]
    rnd = random.Random(5)
    for _ in range(50):
        q = [F(rnd.randint(-9, 9)) for _ in range(7)]
        a = F(rnd.randint(-10, 9), 10)
        b = a + F(rnd.randint(1, 10), 10)
        mb = max(bernstein_coeffs(q, a, b))
        assert all(peval(q, a + (b - a) * F(k, 20)) <= mb for k in range(21))
        # the two endpoints are Bernstein coefficients
        bc = bernstein_coeffs(q, a, b)
        assert bc[0] == peval(q, a) and bc[-1] == peval(q, b)
    assert bern_certify(T[9], F(-1), F(1), F(1) + F(1, 1000)) >= 1
    # enclosures against 50-digit reference strings (typed from standard tables)
    pl, ph = pi_enclosure()
    ref_pi = F(31415926535897932384626433832795028841971693993751, 10 ** 49)
    # ref_pi = pi truncated to 49 decimals, so ref_pi <= pi < ref_pi + 10^-49
    assert pl < ref_pi + F(1, 10 ** 49) and ref_pi < ph and ph - pl < F(1, 10 ** 45)
    sl, sh = sqrt2_enclosure()
    assert sl * sl < 2 < sh * sh and sh - sl == F(1, 10 ** 50)
    ll, lh = lambda_enclosure()
    assert (2 * ll) ** 2 * 2 < ph ** 2 and (2 * lh) ** 2 * 2 > pl ** 2       # lambda^2 = pi^2/8
    assert lh - ll < F(1, 10 ** 44)
    # cos / exp enclosures bracket, and agree with libm to 1e-13 (float used only as a witness)
    for x in (F(0), F(1, 7), F(5, 18), F(5, 9), F(7, 5)):
        lo, hi = cos_lower(x), cos_upper(x)
        assert lo <= hi and hi - lo < F(1, 10 ** 20)
        assert abs(float(lo) - math.cos(float(x))) < 1e-13
    for u in (F(0), F(1, 2), F(9), F(123, 8), F(35, 2)):
        lo, hi = exp_lower(u), exp_upper(u)
        assert lo <= hi and (hi - lo) / lo < F(1, 10 ** 20)
        assert abs(float(lo) / math.exp(float(u)) - 1) < 1e-13
        a, b = exp_neg_lower(u), exp_neg_upper(u)
        assert a <= b and abs(float(b) / math.exp(-float(u)) - 1) < 1e-13
    print("exact toolkit self-tests: all passed")


def box_stress(seed=11, nvec=4000):
    rnd = random.Random(seed)
    viol = 0
    checks = 0
    tight_lo = 9.0
    tight_hi = 9.0
    for it in range(nvec):
        k = rnd.randint(0, 15)                       # coordinates equal to 1/4
        m = rnd.randint(1, 40)
        rest = [rnd.random() ** rnd.choice((1, 3)) + 1e-3 for _ in range(m)]
        mass = 1 - k / 16.0
        s = math.sqrt(sum(x * x for x in rest))
        rest = [x * math.sqrt(mass) / s for x in rest]
        if max(rest) > 0.25:
            continue
        a = [0.25] * k + rest
        for g in range(1, 200):
            t = 4 * math.pi * g / 200
            phi = 1.0
            for x in a:
                phi *= math.cos(x * t)
            checks += 1
            if t < 2 * math.pi:
                lo, hi = math.cos(t / 4) ** 16, math.exp(-t * t / 2)
                viol += not (lo - 1e-12 <= phi <= hi + 1e-12)
                tight_lo = min(tight_lo, phi - lo)
                tight_hi = min(tight_hi, hi - phi)
            else:
                hi = math.exp(-(4 * math.pi - t) ** 2 / 2)
                viol += not (abs(phi) <= hi + 1e-12)
                tight_hi = min(tight_hi, hi - abs(phi))
    print(f"NUMERICAL Lemma-B stress: seed {seed}, {checks} (vector,t) checks, violations {viol}, "
          f"min slack lower {tight_lo:.3e}, upper {tight_hi:.3e}")
    # the extremal vector (1/4)^16 exactly attains the lower bound
    assert viol == 0


if __name__ == "__main__":
    exact_tests()
    box_stress()
