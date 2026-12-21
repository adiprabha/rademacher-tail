"""Theorem G3 certificates (three-step Gaussian route; memos/route_gauss3.md).

Unit vector, sorted magnitudes a >= b >= c >= |a4| >= ..., Q3 = 1-a^2-b^2-c^2 = s^2 > 0,
h = sqrt2 - a - b, W = R3/s, m' = |a4|/s, L3' = sum_{i>=4}|a_i|^3/s^3 <= m'.
E3 (C-0025) + Lemma ZB (C-0029) give, for every such vector,
   1 - 8 Pr(X > sqrt2) >= Gam3s(a,b,c; m') - (4+sqrt(2 pi)) L3'
   Gam3s = Phi((c+h)/s - m') - Phi((c-h)/s + m') - sum_{6 T} Phibar(T/s - m'),
   T in sqrt2 - {a-b+c, -a+b+c, a-b-c, -a+b-c, -a-b+c, -a-b-c}.
Gam3s is nonincreasing in m' (no level depends on m'), so testing at m' = kappa covers [0, kappa].

Cell test (box [a0,a1]x[b0,b1]x[c0,c1], s clipped to a dyadic band [sl, su], kappa = j/D):
every argument is bounded by exact integer interval arithmetic in units 2^-S; Phi is read from the
rigorous grid of src.gauss_phi (lower bounds at floor indices, upper bounds at ceil indices); the
comparison  window_lo - sum tail_hi >= ceil(K_S * kappa * 2^OUT)  is an integer comparison.
A failing box is split into 8 children up to MAXDEPTH extra levels.

Run: python3 -m src.gauss3_cert [bands|table|point a b c]   (all decisions exact; floats only printed)
"""
import hashlib
import math
import sys
from fractions import Fraction as F

from src import gauss_phi as G
from src.gauss_cert import K_S

D = G.D                      # Phi grid 1/4096
NMAX = G.TMAX * D
ONE = 1 << G.OUT
S = 48
SC = 1 << S
R2LO = math.isqrt(2 << (2 * S))
R2HI = R2LO + 1

PHI_HI = [G.phi_hi_at_index(j) for j in range(NMAX + 1)]   # upper bounds on 2^OUT Phi(j/D)


def phi_lo(j):
    if j >= 0:
        return G.PHI_LO[min(j, NMAX)]
    return ONE - PHI_HI[-j] if -j <= NMAX else 0


def phi_hi(j):
    if j >= 0:
        return PHI_HI[j] if j <= NMAX else ONE
    return ONE - G.PHI_LO[min(-j, NMAX)]


def fl_div(n, s):            # floor(n*D/s) for s > 0
    return (n * D) // s


def ce_div(n, s):            # ceil(n*D/s)
    return -((-n * D) // s)


def lo_idx(n_lo, slo, shi):
    """floor-index of a lower bound of N/s, N >= n_lo, s in [slo, shi]."""
    return fl_div(n_lo, shi) if n_lo >= 0 else fl_div(n_lo, slo)


def hi_idx(n_hi, slo, shi):
    return ce_div(n_hi, slo) if n_hi >= 0 else ce_div(n_hi, shi)


def isqrt_ceil(x):
    r = math.isqrt(x)
    return r if r * r == x else r + 1


def err_int(j):
    """ceil(K_S * (j/D) * 2^OUT)."""
    v = K_S * F(j, D) * ONE
    return -((-v.numerator) // v.denominator)


ERR = {}


def gam_lo(A0, A1, B0, B1, C0, C1, slo, shi, j):
    """integer lower bound (2^-OUT units) of Gam3s over the box at m' = j/D; s in [slo, shi] (2^-S units)."""
    h_lo = R2LO - A1 - B1
    # window
    w_hi_idx = lo_idx(C0 + h_lo, slo, shi) - j          # (c+h)/s - m'  (lower)
    w_lo_idx = hi_idx(C1 - h_lo, slo, shi) + j          # (c-h)/s + m'  (upper)
    val = phi_lo(w_hi_idx) - phi_hi(w_lo_idx)
    if val <= 0:
        return val
    # six tails: lower bounds of numerators sqrt2 - x_sigma
    for n in (R2LO - A1 + B0 - C1, R2LO + A0 - B1 - C1, R2LO - A1 + B0 + C0,
              R2LO + A0 - B1 + C0, R2LO + A0 + B0 - C1, R2LO + A0 + B0 + C0):
        val -= ONE - phi_lo(lo_idx(n, slo, shi) - j)
    return val


def test_box(i, jb, k, g, sl, su, kap, depth):
    """True if Gam3s >= K_S*kap on every sorted point of box (level g) with s in [sl, su] (2^-S units)."""
    sh = S - g
    A0, A1 = i << sh, (i + 1) << sh
    B0, B1 = jb << sh, (jb + 1) << sh
    C0, C1 = k << sh, (k + 1) << sh
    if A1 < B0 or B1 < C0:
        return True                       # no sorted point
    s2hi = SC * SC - A0 * A0 - B0 * B0 - C0 * C0
    if s2hi <= 0:
        return True
    shi = isqrt_ceil(s2hi)
    s2lo = SC * SC - A1 * A1 - B1 * B1 - C1 * C1
    slo = math.isqrt(s2lo) if s2lo > 0 else 0
    if shi < sl or slo > su:
        return True                       # disjoint from band
    slo, shi = max(slo, sl), min(shi, su)
    if slo <= 0:
        return False
    if kap not in ERR:
        ERR[kap] = err_int(kap)
    if gam_lo(A0, A1, B0, B1, C0, C1, slo, shi, kap) >= ERR[kap]:
        return True
    if depth == 0:
        return False
    for di in (0, 1):
        for dj in (0, 1):
            for dk in (0, 1):
                if not test_box(2 * i + di, 2 * jb + dj, 2 * k + dk, g + 1, sl, su, kap, depth - 1):
                    return False
    return True


G0 = 5                                   # base level: boxes of width 1/32
MAXDEPTH = 5                             # finest width 1/1024
BANDS = [(F(1, 8), F(3, 16)), (F(3, 16), F(1, 4)), (F(1, 4), F(5, 16)), (F(5, 16), F(3, 8)),
         (F(3, 8), F(1, 2)), (F(1, 2), F(5, 8)), (F(5, 8), F(3, 4)), (F(3, 4), F(1))]


def band_ok(sl, su, kap, depth=MAXDEPTH):
    sli, sui = int(sl * SC), int(su * SC)
    n = 1 << G0
    fails = []
    for i in range(n):
        for jb in range(i + 1):
            for k in range(jb + 1):
                if not test_box(i, jb, k, G0, sli, sui, kap, depth):
                    fails.append((i, jb, k))
                    return False, fails
    return True, fails


def bands(starts):
    """For each band, the largest kap = j/D (j from the start list, descending by 1/D*step) that certifies."""
    out = []
    for (sl, su), j0 in zip(BANDS, starts):
        j = j0
        while j > 0:
            ok, fails = band_ok(sl, su, j)
            print("  band s in [%s,%s]  kappa=%d/%d (%.5f): %s %s" % (sl, su, j, D, j / D,
                  "CERTIFIED" if ok else "fail", fails[:1]), flush=True)
            if ok:
                break
            j -= max(1, j // 16)
        out.append((sl, su, j))
    return out


def main():
    args = sys.argv[1:]
    if args and args[0] == "point":
        a, b, c = (F(x) for x in args[1:4])
        print("point", a, b, c)
        return
    starts = [4, 36, 80, 104, 124, 156, 180, 188]
    if args and args[0] == "bands":
        res = bands(starts)
        h = hashlib.sha256(repr(res).encode()).hexdigest()
        print("BANDS:", [(str(a), str(b), "%d/%d" % (j, D)) for a, b, j in res], "digest", h)


if __name__ == "__main__":
    main()
