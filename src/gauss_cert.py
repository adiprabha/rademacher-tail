"""Theorem G certificates: kappa_BE (conditional on Tyurin 0.5606) and kappa_self (unconditional).

Scale h = 1.  x = Q/h^2, z = sqrt(x), mu = m/h.  W = R/sqrt(Q).
S(R,h):  P(|W| <= 1/z) >= P(|W| > alpha) + P(|W| > beta) + P(|W| > gamma),
   alpha = max(1+2mu, x)/z, beta = max(1+2mu, x+1/2)/z, gamma = max(1+4mu, 2x)/z.

G-BE  : |P(W<=t) - Phi(t)| <= delta := C_T L3/Q^{3/2} <= C_T mu/z  (C_T = 0.5606).
        Slack >= Gam_BE(z,mu) - 8 delta,
        Gam_BE = 2Phi(1/z)-1 - 2[Phibar(alpha)+Phibar(beta)+Phibar(gamma)].
G-self: Phi(t-m') - e <= P(W<=t) <= Phi(t+m') + e,  m' = mu/z, 8e <= (4+sqrt(2pi)) L3' <= K_s mu/z.
        Slack >= Gam_s - 8e,  Gam_s = 2Phi((1-mu)/z)-1 - 2[Phibar(alpha-m')+Phibar(beta-m')+Phibar(gamma-m')].

Certification on z-cells [z1,z2] (width 1/ZDEN) in [ZLO, ZHI], mu-staircase mu_j = j/MUDEN:
for mu in [mu_j, mu_{j+1}] every term is bounded using the monotonicity in z and mu
(see memos/route_gauss.md, section "Proof"); kappa_cell = mu_J where J is the first failing step.
Analytic pieces: z <= 1/2 (kappa = c z) and z >= 8 (constant kappa).

All decisions are exact integer / Fraction comparisons; floats only in printed summaries.
Run: python3 -m src.gauss_cert
"""
import hashlib
import sys
from fractions import Fraction as F

from src import gauss_phi as G
from src.ana_diffuse import exp_pos_bounds, sqrt_iv

OUTS = 1 << G.OUT
C_T = F(5606, 10000)
SQRT2PI_HI = sqrt_iv(2 * G.PI[1])[1]
K_S = 4 + SQRT2PI_HI                    # >= 4 + sqrt(2 pi)
ZDEN = 512
MUDEN = 1024
ZLO, ZHI = F(1, 2), F(8)


def ceil_out(fr):
    """ceil(fr * 2^OUT) as int."""
    v = fr * OUTS
    return -((-v.numerator) // v.denominator)


def gam_be_lo(z1, z2, mu):
    """integer lower bound (over 2^OUT) of Gam_BE(z, mu') for z in [z1,z2], mu' >= mu."""
    first = 2 * G.Phi_lo(1 / z2) - OUTS
    a = max((1 + 2 * mu) / z2, z1)
    b = max((1 + 2 * mu) / z2, z1 + 1 / (2 * z2))
    c = max((1 + 4 * mu) / z2, 2 * z1)
    return first - 2 * (G.Phibar_hi(a) + G.Phibar_hi(b) + G.Phibar_hi(c))


def gam_s_lo(z1, z2, mu0, mu1):
    """integer lower bound (over 2^OUT) of Gam_s(z, mu) for z in [z1,z2], mu in [mu0,mu1]."""
    assert mu1 < F(1, 2)
    first = 2 * G.Phi_lo((1 - mu1) / z2) - OUTS
    a = max((1 + mu0) / z2, z1 - mu1 / z1)
    b = max((1 + mu0) / z2, z1 + (F(1, 2) - mu1) / z2)
    c = max((1 + 3 * mu0) / z2, 2 * z1 - mu1 / z1)
    return first - 2 * (G.Phibar_hi(a) + G.Phibar_hi(b) + G.Phibar_hi(c))


def kappa_cell_be(z1, z2, jmax=400):
    j = 0
    while j < jmax:
        mu0, mu1 = F(j, MUDEN), F(j + 1, MUDEN)
        if gam_be_lo(z1, z2, mu0) < ceil_out(8 * C_T * mu1 / z1):
            break
        j += 1
    return F(j, MUDEN)


def kappa_cell_s(z1, z2, jmax=400):
    j = 0
    while j < jmax:
        mu0, mu1 = F(j, MUDEN), F(j + 1, MUDEN)
        if gam_s_lo(z1, z2, mu0, mu1) < ceil_out(K_S * mu1 / z1):
            break
        j += 1
    return F(j, MUDEN)


def phi_density_lo(t):
    """lower bound on phi(t) = e^{-t^2/2}/sqrt(2pi), t Fraction."""
    return F(G.INV_SQRT2PI_LO, 1 << G.P) / exp_pos_bounds(t * t / 2)[1]


def phi_density_hi(t):
    return F(G.INV_SQRT2PI_HI, 1 << G.P) / exp_pos_bounds(t * t / 2, terms=200)[0]


def small_z():
    """kappa = c z on (0, 1/2]: largest c = k/1000 passing."""
    pb2 = F(G.Phibar_hi(2), OUTS)
    c_be = (1 - 8 * pb2) / (8 * C_T)
    c_be = F(int(c_be * 1000), 1000)
    k = 0
    while True:
        c = F(k + 1, 1000)
        lhs = 2 * F(G.Phi_lo(2 - c), OUTS) - 1 - 6 * pb2
        if lhs < K_S * c:
            break
        k += 1
    return c_be, F(k, 1000)


def large_z():
    """constant kappa for z >= 8."""
    p18 = phi_density_lo(F(1, 8))
    p8 = phi_density_hi(F(8))
    p7 = phi_density_hi(F(7))
    k_be = (2 * p18 - 6 * p8) / (8 * C_T)
    k_be = F(int(k_be * 1000), 1000)
    k = 0
    while True:
        kap = F(k + 1, 1000)
        assert kap <= F(1, 4)
        lhs = 2 * (1 - kap) * p18 - 6 * p7 * F(256, 255)
        if lhs < K_S * kap:
            break
        k += 1
    return k_be, F(k, 1000)


def main():
    lem = G.lemma_G()
    print("Lemma G (sup e^{z^2/2}Phi Phibar <= 1/4):", lem["ok"],
          " grid worst %.6f" % float(lem["ii_worst"]))
    print("K_S = 4+sqrt(2pi) upper:", float(K_S), " C_T =", C_T)
    c_be, c_s = small_z()
    print("small z (0,1/2]: kappa_BE = %s z, kappa_self = %s z" % (c_be, c_s))
    k_be_inf, k_s_inf = large_z()
    print("large z >= 8: kappa_BE = %s, kappa_self = %s" % (k_be_inf, k_s_inf))
    h = hashlib.sha256()
    rows = []
    a0, a1 = int(ZLO * ZDEN), int(ZHI * ZDEN)
    for a in range(a0, a1):
        z1, z2 = F(a, ZDEN), F(a + 1, ZDEN)
        kb = kappa_cell_be(z1, z2)
        ks = kappa_cell_s(z1, z2)
        rows.append((z1, z2, kb, ks))
        h.update(("%s %s %s %s\n" % (z1, z2, kb, ks)).encode())
    with open("logs/gauss_cert_cells.txt", "w") as f:
        f.write("# z1 z2 kappa_BE kappa_self  (cells of Theorem G; mu <= kappa on z in [z1,z2] => S)\n")
        for r in rows:
            f.write("%s %s %s %s\n" % r)
    # summary bands in z
    bands = [F(1, 2), F(5, 8), F(3, 4), F(7, 8), F(15, 16), F(1), F(17, 16), F(9, 8), F(5, 4),
             F(3, 2), F(7, 4), F(2), F(5, 2), F(3), F(4), F(5), F(6), F(8)]
    print("band z-range | x-range | min kappa_BE | min kappa_self")
    for lo, hi in zip(bands, bands[1:]):
        sel = [r for r in rows if r[0] >= lo and r[1] <= hi]
        kb = min(r[2] for r in sel)
        ks = min(r[3] for r in sel)
        print("  z in [%s,%s]  x in [%s,%s]  %s (%.4f)  %s (%.4f)"
              % (lo, hi, lo * lo, hi * hi, kb, float(kb), ks, float(ks)))
    wb = min(rows, key=lambda r: r[2])
    ws = min(rows, key=lambda r: r[3])
    print("global min kappa_BE on [1/2,8]: %s at z in [%s,%s]" % (wb[2], wb[0], wb[1]))
    print("global min kappa_self on [1/2,8]: %s at z in [%s,%s]" % (ws[3], ws[0], ws[1]))
    print("cells:", len(rows), " digest:", h.hexdigest())
    ok = lem["ok"] and all(r[2] > 0 and r[3] > 0 for r in rows)
    print("ALL CERTIFIED:", ok)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
