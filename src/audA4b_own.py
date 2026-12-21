"""Auditor A4b, Stage 1: EXACT certificate for my own minorant (independent of the document).

    python3 -m src.audA4b_own

P(z) = 10^-6 sum_{j=0..9} C[j] T_j(z), C from my LP exploration (audA4b_design, degree 9) with
C[0] lowered by 10 units to restore strict feasibility after rounding.
Certified here, in exact rational arithmetic only:
  (i)   P < 0 on [-1, 0]  and  P < 1 on [0, 1]      (Sturm root counts + endpoint signs;
        cross-check: maxima via isolation of the roots of P')
  (ii)  rational boxes lo_j <= phi(j lambda) <= hi_j, j = 1..9, lambda = pi/(2 sqrt2)
  (iii) sum_j C[j] * (lo_j if C[j] > 0 else hi_j) / 10^6  -  2 e^-9  >  3/4.
"""
from fractions import Fraction as F
from src.audA4b_lib import (cheb_to_mono, peval, sturm_chain, sturm_count, max_on_interval,
                            pi_enclosure, sqrt2_enclosure, lambda_enclosure, cos_lower,
                            exp_neg_upper, dec, padd)

C = [392918 - 10, 665891, 130561, -186026, -121755, 103354, 74726, -40893, -65878, 47100]
SCALE = 10 ** 6


def boxes(nmax, verbose=True):
    """rational lo_j <= phi(j*lambda) <= hi_j valid for every a with max|a_i| <= 1/4, |a|=1."""
    pl, ph = pi_enclosure()
    sl, sh = sqrt2_enclosure()
    ll, lh = lambda_enclosure()
    assert pl < ph and sl < sh and ll < lh
    assert sl * sl < 2 < sh * sh                       # sqrt2 enclosure, exact check
    assert ll * 2 * sh <= pl and ph <= lh * 2 * sl     # lambda enclosure consistent
    if verbose:
        print("pi     in [%s, %s]" % (dec(pl, 40), dec(ph, 40)))
        print("sqrt2  in [%s, %s]" % (dec(sl, 40), dec(sh, 40)))
        print("lambda in [%s, %s]" % (dec(ll, 40), dec(lh, 40)))
    lo = {0: F(1)}
    hi = {0: F(1)}
    kind = {0: "exact 1"}
    for j in range(1, nmax + 1):
        if j * lh < 2 * pl:                           # t = j*lambda < 2 pi  (certified)
            # upper: phi <= exp(-t^2/2) <= exp(-(j*ll)^2/2)
            hi[j] = exp_neg_upper((j * ll) ** 2 / 2)
            x = j * lh / 4                            # >= t/4, cos decreasing on [0, pi/2]
            if x * x <= 2 and x < pl / 2:
                c = cos_lower(x)
                assert c > 0
                lo[j] = c ** 16
                kind[j] = "t<2pi: [cos(t/4)^16, exp(-t^2/2)]"
            else:
                lo[j] = F(0)
                kind[j] = "t<2pi: [0, exp(-t^2/2)]"
        else:
            assert j * ll > 2 * pl and j * lh < 4 * pl    # 2 pi < t < 4 pi  (certified)
            s = 4 * pl - j * lh                           # 0 < s <= 4 pi - t
            assert s > 0
            hi[j] = exp_neg_upper(s * s / 2)
            lo[j] = -hi[j]
            kind[j] = "2pi<t<4pi: |phi| <= exp(-(4pi-t)^2/2)"
    return lo, hi, kind


def main():
    P = [c / SCALE for c in cheb_to_mono(C)]
    Pm1 = padd(P, [F(-1)])
    print("own polynomial, Chebyshev coefficients * 10^6:", C)
    # (i) Sturm
    chP = sturm_chain(P)
    chQ = sturm_chain(Pm1)
    a, z, b = F(-1), F(0), F(1)
    print("P(-1) =", dec(peval(P, a)), " P(0) =", dec(peval(P, z)), " P(1) =", dec(peval(P, b)))
    assert peval(P, a) < 0 and peval(P, z) < 0
    n_neg = sturm_count(chP, a, z)
    print("distinct real roots of P in (-1, 0):", n_neg)
    assert n_neg == 0
    assert peval(Pm1, z) < 0 and peval(Pm1, b) < 0
    n_pos = sturm_count(chQ, z, b)
    print("distinct real roots of P - 1 in (0, 1):", n_pos)
    assert n_pos == 0
    print("=> P < 0 on [-1,0] and P < 1 on [0,1]   (Sturm, exact)")
    # cross-check by critical points
    L1, U1, x1 = max_on_interval(P, a, z)
    L2, U2, x2 = max_on_interval(P, z, b)
    print("max_[-1,0] P in [%s, %s] near z = %s" % (dec(L1), dec(U1), dec(x1, 8)))
    print("max_[0,1]  P in [%s, %s] near z = %s" % (dec(L2), dec(U2), dec(x2, 8)))
    assert U1 < 0 and U2 < 1
    # (ii) boxes
    lo, hi, kind = boxes(9)
    total = F(0)
    for j in range(10):
        use = lo[j] if C[j] > 0 else hi[j]
        total += F(C[j], SCALE) * use
        print("j=%d c=%8d  lo=%s hi=%s  use=%s  [%s]" % (
            j, C[j], dec(lo[j], 14), dec(hi[j], 14), "lo" if C[j] > 0 else "hi", kind[j]))
    tail = 2 * exp_neg_upper(F(9))
    print("sum_j c_j * bound_j        >= %s" % dec(total, 14))
    print("2 e^-9                     <= %s" % dec(tail, 14))
    final = total - tail
    print("Pr(|Y| < sqrt2)            >= %s" % dec(final, 14))
    assert final > F(3, 4)
    assert final > F(756, 1000)
    print("CERTIFIED (exact rationals): final bound > 0.756 > 3/4")


if __name__ == "__main__":
    main()
