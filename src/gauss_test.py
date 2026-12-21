"""Falsification tests for Theorem G (memos/route_gauss.md).

T1  normal-approximation lemmas on exact Rademacher laws (integer weights):
      (ZB)  Phi(t-m') - e <= P(W<=t) <= Phi(t+m') + e,  e = (1+sqrt(2pi)/4) L3'/2   [G-self lemma]
      (BE)  |P(W<=t) - Phi(t)| <= 0.5606 L3'   at t = atoms of W and just below   [Tyurin, cited]
    rigorous: Phi enclosures from src.gauss_phi (floor/ceil grid lookups), sqrt via isqrt.
T2  the S chain on integer residuals in the band (x in [1/4,36], small mu): exact S slack
    (src.s_test.Residual counts) >= certified lower bound  Gam_lo - 8 delta  (BE)  and
    Gam_s_lo - K_S L3'  (self); and S slack >= 0 whenever mu <= kappa_cell.
T3  10^4 random z in [1/2,8] (seed 20261221): high-precision (decimal, 100 digits, independent
    series Phi(t) = 1/2 + phi(t) sum t^{2k+1}/(2k+1)!!) value of Gam_BE(z,0) >= certified cell
    lower bound; and at mu = kappa_cell(z): Gam_BE(z,mu) - 8 C_T mu/z >= 0, Gam_s(z,mu) - K_S mu/z >= 0.
    [NUMERICAL: decimal evaluation is not interval arithmetic.]
Run: python3 -m src.gauss_test
"""
import math
import random
from decimal import Decimal, getcontext
from fractions import Fraction as F

from src import gauss_phi as G
from src import gauss_cert as C
from src import s_test
from src.ana_diffuse import sqrt_iv

OUTS = 1 << G.OUT


def phi_hi(t):
    """>= 2^OUT Phi(t) for t >= 0 (ceil grid index)."""
    if t <= 0:
        return OUTS >> 1 if t == 0 else None
    t = F(t)
    j = -((-(t.numerator * G.D)) // t.denominator)
    if j > G.TMAX * G.D:
        return OUTS
    return G.phi_hi_at_index(j)


def Phi_lo_signed(t):
    """lower bound of 2^OUT Phi(t), any real rational t."""
    if t >= 0:
        return G.Phi_lo(t)
    return OUTS - phi_hi(-t)


def Phi_hi_signed(t):
    if t >= 0:
        return phi_hi(t)
    return OUTS - G.Phi_lo(-t)


def law(weights):
    r = s_test.Residual(weights)
    coeffs = s_test.poly.subset_counts(r.w)
    vals = {}
    for j, c in enumerate(coeffs):
        if c:
            vals[r.L - 2 * j] = vals.get(r.L - 2 * j, 0) + c
    return r, sorted(vals.items())


def t1(lists):
    worst_zb, worst_be, n_checks = None, None, 0
    sq = sqrt_iv
    for w in lists:
        r, atoms = law(w)
        Q, m, tot = r.Q, r.m, r.total
        L3 = sum(x ** 3 for x in r.w)
        sQ_lo, sQ_hi = sq(F(Q))
        Lp_hi = F(L3) / (Q * sQ_lo)                 # L3' = L3/Q^{3/2}
        Lp_lo0 = F(L3) / (Q * sQ_hi)
        e_lo = (1 + F(25066, 10000) / 4) * Lp_lo0 / 2      # sqrt(2pi) > 2.5066
        cum = 0
        for v, c in atoms:
            # points: just below v (P(W<=t) = cum) and at v (cum + c)
            for val, cdf in ((v, cum + c), (v, cum)):
                below = cdf == cum
                Pw = F(cdf, tot)
                # t = v/sqrt(Q) (or t -> v^- for 'below').  t +- m' = (v +- m)/sqrt(Q)
                # interval enclosures of (v+-m)/sqrt(Q) and v/sqrt(Q)
                def enc(num):
                    a, b = F(num) / sQ_hi, F(num) / sQ_lo
                    return (min(a, b), max(a, b))
                lo_minus = enc(v - m)
                hi_plus = enc(v + m)
                tv = enc(v)
                # ZB lower: P(W<=t) >= Phi(t - m') - e  (for 'below', t -> v^-, use same t: P(W<v) >= Phi(t-m')-e
                #   holds by continuity from the left since Phi continuous)
                lb = F(Phi_hi_signed(lo_minus[1]), OUTS) - e_lo
                ub = F(Phi_lo_signed(hi_plus[0]), OUTS) + e_lo
                # lb is an UPPER estimate of the true lower bound, ub a LOWER estimate of the true upper bound:
                # testing Pw >= lb and Pw <= ub is therefore a stricter (conservative) test.
                gap = min(Pw - lb, ub - Pw)
                if worst_zb is None or gap < worst_zb[0]:
                    worst_zb = (gap, w if len(w) < 12 else ("len", len(w), max(w)), v, below)
                assert gap >= 0, ("ZB violated", w, v, below, float(gap))
                # BE (Tyurin): |P - Phi(t)| <= 0.5606 L3'  ; stricter test with L3' lower, Phi at extreme
                Lp_lo = F(L3) / (Q * sQ_hi)
                d1 = Pw - F(Phi_hi_signed(tv[1]), OUTS)
                d2 = F(Phi_lo_signed(tv[0]), OUTS) - Pw
                beg = C.C_T * Lp_lo - max(d1, d2)
                if worst_be is None or beg < worst_be[0]:
                    worst_be = (beg, w if len(w) < 12 else ("len", len(w), max(w)), v, below,
                                float(max(d1, d2) / Lp_lo))
                assert beg >= 0, ("BE violated", w, v)
                n_checks += 1
            cum += c
    return n_checks, worst_zb, worst_be


def kappa_table():
    rows = []
    with open("logs/gauss_cert_cells.txt") as f:
        for line in f:
            if line.startswith("#"):
                continue
            z1, z2, kb, ks = line.split()
            rows.append((F(z1), F(z2), F(kb), F(ks)))
    return rows


def kappa_at(rows, zl, zu):
    """min kappa over cells meeting [zl,zu] (rows sorted, width 1/512 starting 1/2)."""
    a = int(zl * 512) - 256
    b = int(zu * 512) - 256
    sel = rows[max(a, 0):min(b, len(rows) - 1) + 1]
    if not sel:
        return F(0), F(0)
    return min(r[2] for r in sel), min(r[3] for r in sel)


def t2(lists, rows):
    stats = {"checks": 0, "in_kappa_be": 0, "in_kappa_s": 0}
    worst_be = worst_s = worst_slack = None
    for w in lists:
        r = s_test.Residual(w)
        Q, m, tot = r.Q, r.m, r.total
        L3 = sum(x ** 3 for x in r.w)
        sQ_lo, sQ_hi = sqrt_iv(F(Q))
        Lp_hi = F(L3) / (Q * sQ_lo)
        hs = set()
        hlo, hhi = max(sQ_lo / 6, F(10 * m)), 2 * sQ_hi
        k0, k1 = int(hlo * 2) + 1, int(hhi * 2)
        step = max(1, (k1 - k0) // 150)
        for k in range(k0, k1 + 1, step):
            hs.add(F(k, 2))
        for k in range(max(1, int(Q / hhi)), int(Q / hlo) + 1, max(1, int(Q / hlo - Q / hhi) // 60)):
            hs.add(F(Q, k))
        for h in sorted(hs):
            if h <= 0:
                continue
            mu = F(m) / h
            zl, zu = sQ_lo / h, sQ_hi / h
            if zl < F(1, 2) or zu >= 8:
                continue
            z1 = F(int(zl * 512), 512)
            z2 = F(math.ceil(zu * 512), 512)
            if z2 <= z1:
                z2 = z1 + F(1, 512)
            slack = F(r.s_slack_at(h), tot)
            lb_be = F(C.gam_be_lo(z1, z2, mu), OUTS) - 8 * C.C_T * Lp_hi
            if mu < F(1, 2):
                lb_s = F(C.gam_s_lo(z1, z2, mu, mu), OUTS) - C.K_S * Lp_hi
            else:
                lb_s = F(-10)
            stats["checks"] += 1
            gb, gs = slack - lb_be, slack - lb_s
            assert gb >= 0, ("BE chain violated", w, h)
            assert gs >= 0, ("self chain violated", w, h)
            kb, ks = kappa_at(rows, zl, zu)
            if mu <= kb:
                stats["in_kappa_be"] += 1
                assert slack >= 0
                if worst_slack is None or slack < worst_slack[0]:
                    worst_slack = (slack, len(w), max(w), h, float(mu), float(zl))
            if mu <= ks:
                stats["in_kappa_s"] += 1
            if worst_be is None or gb < worst_be[0]:
                worst_be = (gb, len(w), max(w), h, float(mu), float(zl), float(lb_be), float(slack))
            if worst_s is None or gs < worst_s[0]:
                worst_s = (gs, len(w), max(w), h, float(mu), float(zl), float(lb_s), float(slack))
    return stats, worst_be, worst_s, worst_slack


# ---------------- T3: independent high-precision evaluation (decimal) ----------------
getcontext().prec = 100


def _pi_dec():
    def atan_inv(n):
        x = Decimal(1) / n
        x2 = x * x
        s, term, k = Decimal(0), x, 0
        while term > Decimal(10) ** -105:
            s += term / (2 * k + 1) if k % 2 == 0 else -term / (2 * k + 1)
            term *= x2
            k += 1
        return s
    return 16 * atan_inv(5) - 4 * atan_inv(239)


PI_D = _pi_dec()
ISQ2PI = 1 / (2 * PI_D).sqrt()


def Phibar_dec(t):
    t = Decimal(t)
    if t > 9:
        return ISQ2PI * (-(t * t) / 2).exp() / t        # Mills upper bound
    s, term, k = Decimal(0), t, 0
    while term > Decimal(10) ** -95 * (1 + s):
        s += term
        k += 1
        term = term * t * t / (2 * k + 1)
    return Decimal("0.5") - ISQ2PI * (-(t * t) / 2).exp() * s


def gam_be_true(z, mu):
    z, mu = Decimal(z), Decimal(mu)
    x = z * z
    a = max(1 + 2 * mu, x) / z
    b = max(1 + 2 * mu, x + Decimal("0.5")) / z
    c = max(1 + 4 * mu, 2 * x) / z
    return 1 - 2 * Phibar_dec(1 / z) - 2 * (Phibar_dec(a) + Phibar_dec(b) + Phibar_dec(c))


def gam_s_true(z, mu):
    z, mu = Decimal(z), Decimal(mu)
    x = z * z
    mp = mu / z
    a = max(1 + 2 * mu, x) / z - mp
    b = max(1 + 2 * mu, x + Decimal("0.5")) / z - mp
    c = max(1 + 4 * mu, 2 * x) / z - mp
    return 1 - 2 * Phibar_dec((1 - mu) / z) - 2 * (Phibar_dec(a) + Phibar_dec(b) + Phibar_dec(c))


def t3(rows, n=10000, seed=20261221):
    rng = random.Random(seed)
    worst_gap = worst_be = worst_s = None
    for i in range(n):
        if i % 5 == 0:
            zf = F(rng.randrange(0, 2 ** 30), 2 ** 30) * F(3, 10) + F(9, 10)   # dense near z = 1
        else:
            zf = F(1, 2) + F(rng.randrange(0, 2 ** 30), 2 ** 30) * F(15, 2)
        a = int(zf * 512)
        z1, z2, kb, ks = rows[a - 256]
        assert z1 <= zf <= z2
        zd = Decimal(zf.numerator) / Decimal(zf.denominator)
        g_true = gam_be_true(zd, 0)
        g_cert = Decimal(C.gam_be_lo(z1, z2, F(0))) / Decimal(OUTS)
        gap = g_true - g_cert
        if worst_gap is None or gap < worst_gap[0]:
            worst_gap = (gap, float(zf))
        assert gap >= 0, ("certified Gamma exceeds true", float(zf))
        kbd = Decimal(kb.numerator) / kb.denominator
        ksd = Decimal(ks.numerator) / ks.denominator
        mb = gam_be_true(zd, kbd) - 8 * Decimal("0.5606") * kbd / zd
        ms = gam_s_true(zd, ksd) - (4 + (2 * PI_D).sqrt()) * ksd / zd
        if worst_be is None or mb < worst_be[0]:
            worst_be = (mb, float(zf), float(kb))
        if worst_s is None or ms < worst_s[0]:
            worst_s = (ms, float(zf), float(ks))
        assert mb >= 0 and ms >= 0
    return worst_gap, worst_be, worst_s


def main():
    rows = kappa_table()
    small = []
    for n in range(1, 13):
        for w in ([1] * n, [2] + [1] * (n - 1), [3] + [1] * (n - 1), [2] * (n // 2) + [1] * (n - n // 2)):
            small.append(w)
    big = [[1] * n for n in (50, 51, 100, 101, 146, 200, 301, 400, 401, 800, 801)]
    big += [[2] * k + [1] * k for k in (20, 60, 150)]
    big += [[3] * k + [2] * k + [1] * k for k in (20, 50, 100)]
    big += [[5, 4, 3, 2, 1] * k for k in (10, 30)]
    big += [[2] + [1] * n for n in (100, 400)] + [[7] + [1] * 400, [4] * 3 + [1] * 300]
    n1, wz, wb = t1(small + big)
    print("T1 lemma checks:", n1)
    print("  ZB (G-self lemma) min gap: %.3e  at %s" % (float(wz[0]), wz[1:]))
    print("  BE (Tyurin) min gap: %.3e at %s ; max |P-Phi|/L3' seen = %.4f" % (float(wb[0]), wb[1:4], wb[4]))
    chain = [[1] * n for n in (100, 101, 146, 200, 201, 299, 400, 401, 600, 800, 801, 1200, 1201)]
    chain += [[2] * k + [1] * k for k in (60, 150, 300)]
    chain += [[3] * k + [2] * k + [1] * k for k in (50, 100, 200)]
    chain += [[5, 4, 3, 2, 1] * k for k in (30, 80)]
    chain += [[2] + [1] * n for n in (400, 1000)] + [[4] * 3 + [1] * 600]
    st, wbe, ws, wsl = t2(chain, rows)
    print("T2 chain checks:", st)
    print("  min (S slack - BE predicted LB) = %.4e at len=%s max=%s h=%s mu=%.4f z=%.4f LB=%.4f slack=%.4f"
          % (float(wbe[0]), *wbe[1:4], *wbe[4:]))
    print("  min (S slack - self predicted LB) = %.4e at len=%s max=%s h=%s mu=%.4f z=%.4f LB=%.4f slack=%.4f"
          % (float(ws[0]), *ws[1:4], *ws[4:]))
    if wsl:
        print("  min S slack inside kappa_BE region: %.4f at len=%s max=%s h=%s mu=%.4f z=%.4f" %
              (float(wsl[0]), *wsl[1:4], *wsl[4:]))
    g, b, s = t3(rows)
    print("T3 (10^4 random z, NUMERICAL decimal-100): min(Gam_true - Gam_cert) = %.3e at z=%.5f" % (float(g[0]), g[1]))
    print("  min Gam_BE(z,kappa) - 8*0.5606*kappa/z = %.3e at z=%.5f kappa=%.5f" % (float(b[0]), b[1], b[2]))
    print("  min Gam_s(z,kappa) - K_S*kappa/z      = %.3e at z=%.5f kappa=%.5f" % (float(s[0]), s[1], s[2]))
    print("ALL TESTS PASSED")


if __name__ == "__main__":
    main()
