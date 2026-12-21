"""Auditor A4b, Stage 1 by-product: the same route with threshold alpha = 1/sqrt(m), m integer.

    python3 -m src.audA4b_ext design M      NUMERICAL: float LP, prints integer coefficients
    python3 -m src.audA4b_ext cert M c0 c1 ... c9     EXACT certificate (scale 10^6)

Lemma B for max|a_i| <= alpha = 1/sqrt(m), t = j*lambda:
   0 <= t < pi sqrt(m)/2:            cos(t/sqrt m)^m <= phi(t) <= exp(-t^2/2)
   pi sqrt(m)/2 <= t <= pi sqrt(m):  |phi(t)| <= exp(-(pi sqrt(m) - t)^2/2)
"""
import sys
from fractions import Fraction as F
from math import isqrt


def design(m):
    import numpy as np
    from src.audA4b_design import design as lp
    K = float(np.sqrt(m))
    best = None
    for d in (9, 10, 11):
        val, c, lo, hi = lp(d, K)
        print(f"NUMERICAL: m={m} alpha={1 / K:.6f} degree {d}: LP worst case {val:.8f} "
              f"(need > {0.75 + 2 * np.exp(-9):.8f})")
        print("   c*1e6 =", " ".join(str(int(np.floor(x * 1e6 + 0.5))) for x in c))


def cert(m, C):
    from src.audA4b_lib import (cheb_to_mono, peval, sturm_chain, sturm_count, padd,
                                bern_certify, pi_enclosure, lambda_enclosure, cos_lower,
                                exp_neg_upper, dec, down, up)
    SCALE = 10 ** 6
    P = [c / SCALE for c in cheb_to_mono(C)]
    Q = padd(P, [F(-1)])
    assert peval(P, F(-1)) < 0 and peval(P, F(0)) < 0
    assert sturm_count(sturm_chain(P), F(-1), F(0)) == 0
    assert peval(Q, F(0)) < 0 and peval(Q, F(1)) < 0
    assert sturm_count(sturm_chain(Q), F(0), F(1)) == 0
    bern_certify(P, F(-1), F(0), F(0))
    bern_certify(P, F(0), F(1), F(1))
    print("P < 0 on [-1,0], P < 1 on [0,1]: Sturm and adaptive Bernstein agree (exact)")
    pl, ph = pi_enclosure()
    ll, lh = lambda_enclosure()
    r = isqrt(m * 10 ** 80)
    sl, sh = F(r, 10 ** 40), F(r + 1, 10 ** 40)          # sl <= sqrt(m) < sh
    assert sl * sl <= m < sh * sh
    total = F(0)
    for j in range(len(C)):
        if j == 0:
            lo = hi = F(1)
        elif j * lh < pl * sl / 2:                         # t < pi sqrt(m)/2
            hi = exp_neg_upper((j * ll) ** 2 / 2)
            x = j * lh / sl                                # >= t/sqrt(m)
            if x * x <= 2 and x < pl / 2:
                c = cos_lower(x)
                assert c > 0
                lo = c ** m
            else:
                lo = F(0)
        else:
            assert j * ll > ph * sh / 2 and j * lh < pl * sl
            s = pl * sl - j * lh
            assert s > 0
            hi = exp_neg_upper(s * s / 2)
            lo = -hi
        use = lo if C[j] > 0 else hi
        total += F(C[j], SCALE) * use
        print("j=%d c=%8d lo=%s hi=%s" % (j, C[j], dec(lo, 12), dec(hi, 12)))
    tail = 2 * exp_neg_upper(F(9))
    final = total - tail
    print("sum c_j bound_j >= %s ; 2e^-9 <= %s ; Pr(|Y| < sqrt2) >= %s" % (
        dec(total, 12), dec(tail, 12), dec(final, 12)))
    assert final > F(3, 4)
    print(f"CERTIFIED (exact): max|a_i| <= 1/sqrt({m}) implies Pr(|Y| < sqrt2) > 3/4")


if __name__ == "__main__":
    if sys.argv[1] == "design":
        design(int(sys.argv[2]))
    else:
        cert(int(sys.argv[2]), [int(x) for x in sys.argv[3:]])
