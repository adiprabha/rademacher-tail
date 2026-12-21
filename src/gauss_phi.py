"""Rigorous enclosures of the standard normal cdf on a dyadic grid (Theorem G support).

Phi(t) = 1/2 + (1/sqrt(2 pi)) * S(t),  S(t) = sum_k (-1)^k t^{2k+1} / (2^k k! (2k+1)).

For t = j/D (D = 2^LOGD) the series is summed in fixed point (scale 2^P) with two
directed-rounding sequences (floor / ceil).  Once k+1 > t^2/2 the terms decrease
(ratio t^2(2k+1)/(2(k+1)(2k+3)) < 1), so after the last included term K the true
tail has modulus <= T_{K+1}; we widen by an upper bound of T_{K+1}.
1/sqrt(2 pi) is enclosed from pi via Machin (src.ana_diffuse.PI, audited) and isqrt.

All enclosures are returned as integers over 2^OUT (outward rounded):
    PHI_LO[j] <= 2^OUT * Phi(j/D),   PHIBAR_HI[j] >= 2^OUT * Phibar(j/D).
Monotone use: for real t >= 0, Phi(t) >= Phi(floor(tD)/D), Phibar(t) <= Phibar(floor(tD)/D);
for t > TMAX use index TMAX*D.

Also: lemma_G() certifies sup_{z>=0} e^{z^2/2} Phi(z) Phibar(z) <= 1/4 (Stein bound
sup f_z <= sqrt(2pi)/4 used by the unconditional route).
"""
import math
from fractions import Fraction as F

from src.ana_diffuse import PI, exp_pos_bounds

LOGD = 12
D = 1 << LOGD
TMAX = 8
P = 320            # working fixed-point bits
OUT = 96           # output bits

# rigorous enclosure of 1/sqrt(2 pi) as integers over 2^P
_two_pi_lo, _two_pi_hi = 2 * PI[0], 2 * PI[1]


def _inv_sqrt_bounds():
    # c = 1/sqrt(2pi): c^2 = 1/(2pi). lo: floor(sqrt(2^(2P)/two_pi_hi)); hi: ceil(sqrt(2^(2P)/two_pi_lo))
    num_lo = (1 << (2 * P)) * _two_pi_hi.denominator // _two_pi_hi.numerator
    lo = math.isqrt(num_lo)
    q = F(1 << (2 * P)) / _two_pi_lo
    qc = -((-q.numerator) // q.denominator)
    hi = math.isqrt(qc)
    if hi * hi < qc:
        hi += 1
    return lo, hi


INV_SQRT2PI_LO, INV_SQRT2PI_HI = _inv_sqrt_bounds()   # over 2^P


def series_S(j):
    """(lo, hi) integers over 2^P enclosing S(j/D)."""
    if j == 0:
        return 0, 0
    one = 1 << P
    t2_num, t2_den = j * j, D * D
    ulo = uhi = j << (P - LOGD)          # exact t * 2^P
    slo = shi = 0
    k = 0
    while True:
        tlo = ulo // (2 * k + 1)
        thi = -((-uhi) // (2 * k + 1))
        if k % 2 == 0:
            slo += tlo
            shi += thi
        else:
            slo -= thi
            shi -= tlo
        # next u
        k += 1
        ulo = (ulo * t2_num) // (t2_den * 2 * k)
        uhi = -((-(uhi * t2_num)) // (t2_den * 2 * k))
        nthi = -((-uhi) // (2 * k + 1))
        if 2 * k > t2_num / t2_den + 2 and nthi <= 1:
            # terms decreasing from index k-1 on; tail modulus <= T_k <= nthi
            return slo - nthi, shi + nthi
        assert k < 4000


def _build():
    n = TMAX * D
    phi_lo = [0] * (n + 1)
    phibar_hi = [0] * (n + 1)
    half = 1 << (OUT - 1)
    sh = 2 * P - OUT
    for j in range(n + 1):
        slo, shi = series_S(j)
        # Phi in [1/2 + slo*c_lo, 1/2 + shi*c_hi]  (slo >= 0 for j > 0 checked)
        assert slo >= 0
        lo = half + ((slo * INV_SQRT2PI_LO) >> sh)
        hi = half + -((-(shi * INV_SQRT2PI_HI)) >> sh)
        phi_lo[j] = lo
        phibar_hi[j] = (1 << OUT) - lo
        assert lo <= hi
    return phi_lo, phibar_hi


PHI_LO, PHIBAR_HI = _build()
PHI_HI_CACHE = {}


def phi_hi_at_index(j):
    """upper bound on 2^OUT * Phi(j/D) (only used in tests / lemma_G)."""
    if j not in PHI_HI_CACHE:
        slo, shi = series_S(j)
        PHI_HI_CACHE[j] = (1 << (OUT - 1)) + -((-(shi * INV_SQRT2PI_HI)) >> (2 * P - OUT))
    return PHI_HI_CACHE[j]


def idx(t):
    """grid index for a Fraction/int t >= 0 (floor(tD), clipped to TMAX*D)."""
    if t <= 0:
        return 0
    t = F(t)
    j = (t.numerator * D) // t.denominator
    return min(j, TMAX * D)


def Phi_lo(t):
    """integer over 2^OUT, <= 2^OUT Phi(t), valid for t >= 0."""
    assert t >= 0
    return PHI_LO[idx(t)]


def Phibar_hi(t):
    """integer over 2^OUT, >= 2^OUT Phibar(t), valid for t >= 0."""
    assert t >= 0
    return PHIBAR_HI[idx(t)]


def Phibar_lo_exact(j):
    """lower bound on 2^OUT * Phibar(j/D) (tests)."""
    return (1 << OUT) - phi_hi_at_index(j)


# ---------------- Lemma: e^{z^2/2} Phi(z) Phibar(z) <= 1/4 for z >= 0 ----------------
def lemma_G():
    """Certify G(z) = e^{z^2/2}Phi(z)Phibar(z) <= 1/4 for all z >= 0.  Returns a report dict.

    (i)  z^2 <= 6/25: analytic, needs e^{6/25} <= 4/pi (checked exactly).
    (ii) z in [12/25, 8/5]: cells [z1,z2] of width 1/D: G <= e^{z2^2/2} Phi(z2) Phibar(z1).
    (iii) z >= 8/5: G <= e^{z^2/2}Phibar(z) <= 1/(z sqrt(2pi)) <= 1/((8/5) sqrt(2pi)) < 1/4.
    """
    rep = {}
    e_hi = exp_pos_bounds(F(6, 25))[1]
    rep["i"] = e_hi <= 4 / PI[1]
    assert F(12, 25) ** 2 <= F(6, 25)
    j1 = (12 * D) // 25          # floor(12/25 D) -> start cell at j1/D <= 12/25
    j2 = (8 * D) // 5 + 1
    worst = F(0)
    ok = True
    quarter = F(1, 4)
    for j in range(j1, j2):
        z2 = F(j + 1, D)
        ehi = exp_pos_bounds(z2 * z2 / 2)[1]
        g = ehi * F(phi_hi_at_index(j + 1), 1 << OUT) * F(PHIBAR_HI[j], 1 << OUT)
        if g > worst:
            worst = g
        if g > quarter:
            ok = False
    rep["ii"] = ok
    rep["ii_worst"] = worst
    # (iii) 1/((8/5) sqrt(2pi)) < 1/4  <=>  sqrt(2pi) > 5/2 <=> 2pi > 25/4
    rep["iii"] = 2 * PI[0] > F(25, 4)
    rep["ok"] = rep["i"] and rep["ii"] and rep["iii"]
    return rep
