"""Theorem G+ certificates (second-order zero-bias route; memos/route_gplus.md).

Scale h = 1, x = Q/h^2, z = sqrt x, mu = m/h, W = R/sqrt(Q), m' = mu/z.
Lemma ZB2 (memos/route_gplus.md, section 2): with D(t) = P(W* <= t) - Phi(t), M(t) = E[W; W > t],
  (L1)  D(t) >= -m'^2 [ eta(t)/3 + (t/2) M(t) ],   t >= 0,   eta(t) = 6 Phi(t)/(t^4+6t^2+3)
  (L2)  D(t) <=  m'^2 (2+t^2)/3,                   t >= 0
  (L3)  M nonincreasing on [0,inf), M <= 1/2, and for 0 < delta <= t:
        M(t) <= [Phi(t) - Phi(t-delta) + D(t) - D(t-delta)] / delta.
Slack(S) >= Gam_s(z,mu) + 2 sum_k D(t_k), t_k in {(1-mu)/z, alpha-m', beta-m', gamma-m'}
(Gam_s and the t_k exactly as in route_gauss.md section 3).

Certification: z-cells [z1,z2] of width 1/ZDEN; mu-staircase mu_j = j/MUDEN; for each box
[z1,z2]x[mu_j,mu_{j+1}] an integer lower bound of Gam_s and integer upper bounds of -D(t_k)
over the box (t_k enclosed in [tlo,thi]; M(t) <= Mbar(floor_grid(tlo)) by monotonicity).
Mbar is a DP table on the grid t_i = i/TG for each m'-level k (m' <= k/KM), using L1-L3.
All quantities are integers over 2^OUT, every rounding is outward.  Floats only in printing.

Run: python3 -m src.gplus_cert [zlo_num zhi_num]   (z range in units 1/ZDEN; default 1/2..4)
"""
import hashlib
import sys
from fractions import Fraction as F

from src import gauss_phi as G

OUT = G.OUT
S = 1 << OUT
D = G.D                    # Phi grid 1/4096
NMAX = G.TMAX * D
TG = 64                    # Mbar grid 1/64
TSTEP = D // TG
NT = G.TMAX * TG           # Mbar grid 0..8
KM = 1024                  # m' levels
ZDEN = 512
MUDEN = 1024
DSET = [2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 40, 48, 64]   # delta = d/TG

_PHI_HI = {}


def phi_hi_idx(j):
    """int >= 2^OUT Phi(j/D), j grid index (j > NMAX -> 1)."""
    if j > NMAX:
        return S
    if j not in _PHI_HI:
        _PHI_HI[j] = G.phi_hi_at_index(j)
    return _PHI_HI[j]


def cdiv(a, b):
    return -((-a) // b)


def fceil(fr):
    return -((-fr.numerator) // fr.denominator)


def Phi_hi(t):
    """>= 2^OUT Phi(t), t >= 0 Fraction (ceil grid index)."""
    t = F(t)
    assert t >= 0
    j = cdiv(t.numerator * D, t.denominator)
    return phi_hi_idx(j)


def Phi_lo(t):
    return G.Phi_lo(t)


def Phibar_hi(t):
    return G.Phibar_hi(t)


# ---- grid tables for Mbar -------------------------------------------------------------
PH = [phi_hi_idx(i * TSTEP) for i in range(NT + 1)]
PL = [G.PHI_LO[i * TSTEP] for i in range(NT + 1)]
TG4 = TG ** 4
ETA = [cdiv(6 * PH[i] * TG4, i ** 4 + 6 * i * i * TG * TG + 3 * TG4) for i in range(NT + 1)]
AUP = [cdiv(S * (2 * TG * TG + i * i), 3 * TG * TG) for i in range(NT + 1)]   # >= S(2+t^2)/3
_MB = {}


def mbar_table(k):
    """Mb[i] >= 2^OUT * M(i/TG) for every residual with m' <= k/KM."""
    if k in _MB:
        return _MB[k]
    k2, den = k * k, KM * KM
    mb = [S // 2] * (NT + 1)
    for i in range(1, NT + 1):
        best = S // 2
        for d in DSET:
            if d > i:
                break
            j = i - d
            inner = AUP[i] + cdiv(ETA[j], 3) + cdiv(j * mb[j], 2 * TG)
            num = PH[i] - PL[j] + cdiv(k2 * inner, den)
            val = cdiv(num * TG, d)
            if val < best:
                best = val
        mb[i] = best
    _MB[k] = mb
    return mb


def mbar_at(k, tlo):
    """>= 2^OUT M(t) for all t >= tlo >= 0 (M nonincreasing)."""
    i = (tlo.numerator * TG) // tlo.denominator
    i = min(i, NT)
    return mbar_table(k)[i]


def negD_hi(k, tlo, thi):
    """int >= 2^OUT * sup_{t in [tlo,thi]} (-D(t)) for m' <= k/KM, 0 < tlo <= thi."""
    eta_hi = F(6 * Phi_hi(thi), 1) / (tlo ** 4 + 6 * tlo * tlo + 3)       # over S
    inner = eta_hi / 3 + thi / 2 * mbar_at(k, tlo)
    return fceil(inner * k * k / (KM * KM))


def box(z1, z2, mu0, mu1):
    """(Gam_lo, err_hi) ints over 2^OUT for the box; pass iff Gam_lo >= err_hi."""
    assert 0 <= mu0 < mu1 < 1
    half = F(1, 2)
    first = 2 * Phi_lo((1 - mu1) / z2) - S
    a_lo = max((1 + mu0) / z2, z1 - mu1 / z1)
    b_lo = max((1 + mu0) / z2, z1 + (half - mu1) / (z2 if mu1 <= half else z1))
    c_lo = max((1 + 3 * mu0) / z2, 2 * z1 - mu1 / z1)
    gam = first - 2 * (Phibar_hi(a_lo) + Phibar_hi(b_lo) + Phibar_hi(c_lo))
    t1 = ((1 - mu1) / z2, (1 - mu0) / z1)
    t2 = (a_lo, max((1 + mu1) / z1, z2 - mu0 / z2))
    t3 = (b_lo, max((1 + mu1) / z1, z2 + (half - mu0) / (z1 if mu0 <= half else z2)))
    t4 = (c_lo, max((1 + 3 * mu1) / z1, 2 * z2 - mu0 / z2))
    k = fceil(mu1 / z1 * KM)
    err = 2 * sum(negD_hi(k, lo, hi) for lo, hi in (t1, t2, t3, t4))
    return gam, err


def kappa_cell(z1, z2, jmax=900):
    j = 0
    while j < jmax:
        mu0, mu1 = F(j, MUDEN), F(j + 1, MUDEN)
        if mu0 > z2:            # box empty (mu <= z always); stop conservatively
            break
        g, e = box(z1, z2, mu0, mu1)
        if g < e:
            break
        j += 1
    return F(j, MUDEN)


def refine(zlo, zhi, zden, muden, target):
    """certify mu in [0, target] on every z-cell of width 1/zden in [zlo, zhi] (mu step 1/muden)."""
    ok = True
    worst = None
    a = int(zlo * zden)
    while F(a, zden) < zhi:
        z1, z2 = F(a, zden), F(a + 1, zden)
        j, J = 0, int(target * muden)
        while j < J:
            g, e = box(z1, z2, F(j, muden), F(j + 1, muden))
            if g < e:
                ok = False
                print("refine FAIL", z1, z2, F(j, muden))
                break
            if worst is None or g - e < worst[0]:
                worst = (g - e, z1, F(j, muden))
            j += 1
        a += 1
    print("refine z in [%s,%s] width 1/%d, mu step 1/%d up to %s: %s; min margin %.3e at z1=%s mu0=%s"
          % (zlo, zhi, zden, muden, target, "OK" if ok else "FAIL", worst[0] / S, worst[1], worst[2]))
    return ok


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "refine":
        zlo, zhi, zden, muden, target = (F(sys.argv[2]), F(sys.argv[3]), int(sys.argv[4]),
                                         int(sys.argv[5]), F(sys.argv[6]))
        sys.exit(0 if refine(zlo, zhi, zden, muden, target) else 1)
    a0 = int(sys.argv[1]) if len(sys.argv) > 1 else ZDEN // 2
    a1 = int(sys.argv[2]) if len(sys.argv) > 2 else 4 * ZDEN
    h = hashlib.sha256()
    rows = []
    for a in range(a0, a1):
        z1, z2 = F(a, ZDEN), F(a + 1, ZDEN)
        kc = kappa_cell(z1, z2)
        rows.append((z1, z2, kc))
        line = "%s %s %s\n" % (z1, z2, kc)
        h.update(line.encode())
        sys.stdout.write("cell " + line)
    ws = min(rows, key=lambda r: r[2])
    print("min kappa on z in [%s,%s]: %s (%.5f) at z in [%s,%s]"
          % (F(a0, ZDEN), F(a1, ZDEN), ws[2], float(ws[2]), ws[0], ws[1]))
    print("cells:", len(rows), " digest:", h.hexdigest())
    print("ALL POSITIVE:", all(r[2] > 0 for r in rows))


if __name__ == "__main__":
    main()
