"""Auditor J: independent exact cross-check of Theorem G (route_gauss).

Run from repo root:  python3 -m src.audit_gauss [part ...]
Parts: slack  (own rigorous Gaussian-slack bounds at a few z)
       v2     (normal-approximation lemma on exact integer Rademacher sums)
       cover  (own re-certification of the z-cover with their kappa)
       s      (condition S on integer residuals with mu just below kappa)
       v4     (exact counts for unit vectors meeting V4)
All enclosures are exact rationals with outward rounding to 2^-P; no floats in any decision.
Independent of src/gauss_phi.py (not imported).
"""
import sys
from fractions import Fraction as F
from math import comb, isqrt

P = 220
ONE = 1 << P


def rd(x, up):
    """Round Fraction x outward to the 2^-P grid."""
    n = x.numerator * ONE
    q, r = divmod(n, x.denominator)
    if up and r:
        q += 1
    return F(q, ONE)


# ---------- pi and sqrt(2 pi) ----------
def _atan_inv(k, terms):
    """partial sums of atan(1/k): returns (lo, hi) bracketing atan(1/k) (alternating series)."""
    s = F(0)
    sums = []
    for j in range(terms):
        s += F((-1) ** j, (2 * j + 1) * k ** (2 * j + 1))
        sums.append(s)
    a, b = sums[-1], sums[-2]
    return min(a, b), max(a, b)


def _pi_iv():
    a = _atan_inv(5, 60)
    b = _atan_inv(239, 30)
    lo = 16 * a[0] - 4 * b[1]
    hi = 16 * a[1] - 4 * b[0]
    return rd(lo, False), rd(hi, True)


PI_LO, PI_HI = _pi_iv()
assert F(333, 106) < PI_LO < PI_HI < F(355, 113)


def sqrt_iv(lo, hi):
    """rational interval containing sqrt of every value in [lo, hi] (lo >= 0)."""
    def fl(x):  # floor(sqrt(x) * 2^P) / 2^P, as a lower bound
        n = (x.numerator * ONE * ONE) // x.denominator
        return F(isqrt(n), ONE)
    l = fl(lo)
    u = fl(hi) + F(1, ONE)
    assert l * l <= lo and u * u >= hi
    return l, u


S2PI_LO, S2PI_HI = sqrt_iv(2 * PI_LO, 2 * PI_HI)


# ---------- exp enclosures ----------
def exp_lo(y):
    """lower bound for e^y, y >= 0 rational (positive Taylor partial sum, floors)."""
    s, t, k = F(0), F(1), 0
    while True:
        s += t
        k += 1
        t = rd(t * y / k, False)
        if t * ONE < 1 and k > y:
            return s


def exp_hi(y):
    """upper bound for e^y, y >= 0: partial sum (ceils) + geometric tail bound."""
    s, t, k = F(0), F(1), 0
    while True:
        s += t
        k += 1
        t = rd(t * y / k, True)
        if k >= 2 * y + 2 and t * ONE <= 1:
            # remaining terms t, t*y/(k+1), ... ratio <= 1/2
            return s + 2 * t


# ---------- Phi enclosures ----------
def _phi_upper_tail(x):
    """upper bound for Phibar(x), x > 0, via Mills: Phibar <= phi(x)/x."""
    return rd(1 / (x * S2PI_LO * exp_lo(x * x / 2)), True)


def Phi_iv(x):
    """(lo, hi) with lo <= Phi(x) <= hi for rational x."""
    x = F(x)
    if x < 0:
        lo, hi = Phi_iv(-x)
        return 1 - hi, 1 - lo
    if x == 0:
        return F(1, 2), F(1, 2)
    if x >= 9:
        return 1 - _phi_upper_tail(x), F(1)
    # Phi(x) - 1/2 = phi(x) * sum_k x^(2k+1)/(2k+1)!!   (positive terms)
    x2 = x * x
    slo = F(0); shi = F(0)
    tl = rd(x, False); th = rd(x, True); k = 0
    while True:
        slo += tl; shi += th
        tl = rd(tl * x2 / (2 * k + 3), False)
        th = rd(th * x2 / (2 * k + 3), True)
        k += 1
        if x2 / (2 * k + 1) <= F(1, 2) and th * ONE <= 1:
            shi += 2 * th
            break
    elo = 1 / exp_hi(x2 / 2)
    ehi = 1 / exp_lo(x2 / 2)
    lo = F(1, 2) + rd(elo * slo / S2PI_HI, False)
    hi = F(1, 2) + rd(ehi * shi / S2PI_LO, True)
    return lo, min(hi, F(1))


def Phi_lo(x):
    return Phi_iv(x)[0]


def Phi_hi(x):
    return Phi_iv(x)[1]


def Phibar_hi(x):
    x = F(x)
    if x >= 9:
        return _phi_upper_tail(x)
    return 1 - Phi_lo(x)


def Phibar_lo(x):
    return 1 - Phi_hi(x)


# ---------- Gaussian slack, own formulation ----------
def slack_lo(z0, z1, mu1):
    """Rigorous lower bound, valid for ALL z in [z0,z1] (0<z0) and ALL mu in [0,mu1], of
       G(z,mu) = 2Phi((1-mu)/z) - 1 - 2[Phibar(alpha-mu/z)+Phibar(beta-mu/z)+Phibar(gamma-mu/z)],
       alpha = max((1+2mu)/z, z), beta = max((1+2mu)/z, z+1/(2z)), gamma = max((1+4mu)/z, 2z).
       Lower bounds on the tail arguments:
         alpha - mu/z >= max((1+mu)/z, z - mu/z) >= max(1/z1, z0 - mu1/z0)
         beta  - mu/z >= max(1/z1, z0 + 1/(2 z1) - mu1/z0)
         gamma - mu/z >= max(1/z1 + 3*0/z1, 2 z0 - mu1/z0)   [(1+3mu)/z >= 1/z1]
    """
    z0, z1, mu1 = F(z0), F(z1), F(mu1)
    first = 2 * Phi_lo((1 - mu1) / z1) - 1
    a = max(1 / z1, z0 - mu1 / z0)
    b = max(1 / z1, z0 + 1 / (2 * z1) - mu1 / z0)
    c = max(1 / z1, 2 * z0 - mu1 / z0)
    return first - 2 * (Phibar_hi(a) + Phibar_hi(b) + Phibar_hi(c))


C_MINE = F(1) + S2PI_HI / 4  # e_mine <= C_MINE*s3 + (2/3)*s4  <= C_MINE*m' + (2/3)m'^2


def e_mine_hi(mp):
    """my own normal-approx error bound as function of an upper bound mp on m' (s3<=m', s4<=m'^2)."""
    return C_MINE * mp + F(2, 3) * mp * mp


def part_slack():
    print("== own Gaussian slack at selected z (mu over whole [0,mu1]) ==")
    print("C_MINE (1+sqrt(2pi)/4) upper =", float(C_MINE))
    for z, mu in [(F(1, 2), F(1, 2) * F(123, 1000)), (F(1, 2), F(25, 1024)), (F(1), F(25, 1024)),
                  (F(2), F(25, 1024)), (F(4), F(25, 1024)), (F(8), F(25, 1024)), (F(8), F(27, 250)),
                  (F(8), F(47, 1024)), (F(8), F(22, 125))]:
        g = slack_lo(z, z, mu)
        mp = mu / z
        print(f"z={z} mu1={mu} slack_lo={float(g):.6f} slack/m'={float(g / mp):.4f} "
              f"8*e_mine/m'={float(8 * e_mine_hi(mp) / mp):.4f} own_pass={g >= 8 * e_mine_hi(mp)}")


# ---------- shared helpers ----------
K_S_MINE = 4 + S2PI_HI            # >= 4 + sqrt(2 pi) = 8*(1+sqrt(2pi)/4)/2
C8_BE = 8 * F(5606, 10000)
GRID = 4096
_cache = {}


def Phi_lo_grid(x):
    """lower bound of Phi(x), x >= 0, via floor to my 1/4096 grid (Phi increasing)."""
    j = (F(x).numerator * GRID) // F(x).denominator
    j = max(j, 0)
    if ("lo", j) not in _cache:
        _cache[("lo", j)] = Phi_lo(F(j, GRID))
    return _cache[("lo", j)]


def Phibar_hi_grid(x):
    """upper bound of Phibar(x), x >= 0, via floor to grid; Mills for x >= 6."""
    x = F(x)
    if x >= 6:
        j = (x.numerator * 64) // x.denominator
        key = ("mills", j)
        if key not in _cache:
            _cache[key] = _phi_upper_tail(F(j, 64))
        return _cache[key]
    j = (x.numerator * GRID) // x.denominator
    key = ("bar", j)
    if key not in _cache:
        _cache[key] = 1 - Phi_lo(F(j, GRID))
    return _cache[key]


def slack_s_lo(z0, z1, mu0, mu1):
    """lower bound of Gamma_s over z in [z0,z1], mu in [mu0,mu1] (mu1 < 1/2); own derivation."""
    first = 2 * Phi_lo_grid((1 - mu1) / z1) - 1
    a = max((1 + mu0) / z1, z0 - mu1 / z0)
    b = max((1 + mu0) / z1, z0 + (F(1, 2) - mu1) / z1)
    c = max((1 + 3 * mu0) / z1, 2 * z0 - mu1 / z0)
    return first - 2 * (Phibar_hi_grid(a) + Phibar_hi_grid(b) + Phibar_hi_grid(c))


def slack_be_lo(z0, z1, mu0):
    """lower bound of unshifted Gamma over z in [z0,z1], mu >= mu0 (Gamma nondecreasing in mu)."""
    first = 2 * Phi_lo_grid(1 / z1) - 1
    a = max((1 + 2 * mu0) / z1, z0)
    b = max((1 + 2 * mu0) / z1, z0 + 1 / (2 * z1))
    c = max((1 + 4 * mu0) / z1, 2 * z0)
    return first - 2 * (Phibar_hi_grid(a) + Phibar_hi_grid(b) + Phibar_hi_grid(c))


def read_cells():
    rows = []
    with open("logs/gauss_cert_cells.txt") as f:
        for line in f:
            if not line.startswith("#"):
                rows.append(tuple(F(v) for v in line.split()))
    return rows


def part_cover():
    """re-certify every cell kappa (BE and self) with MY enclosures and a finer mu-staircase (1/2048);
    also report whether one more 1/1024 step would still certify (honesty of the boundary)."""
    print("== own re-certification of logs/gauss_cert_cells.txt ==")
    rows = read_cells()
    assert len(rows) == 3840 and rows[0][0] == F(1, 2) and rows[-1][1] == 8
    for r0, r1 in zip(rows, rows[1:]):
        assert r0[1] == r1[0]
    STEP = F(1, 2048)
    bad = []
    min_ex_s = min_ex_b = None
    extra_s = extra_b = 0
    for (z0, z1, kb, ks) in rows:
        # self
        j = 0
        while j * STEP < ks:
            m0, m1 = j * STEP, (j + 1) * STEP
            ex = slack_s_lo(z0, z1, m0, m1) - K_S_MINE * m1 / z0
            if ex < 0:
                bad.append(("self", z0, z1, ks, m0)); break
            j += 1
        ex = slack_s_lo(z0, z1, ks - STEP, ks) - K_S_MINE * ks / z0
        min_ex_s = ex if min_ex_s is None else min(min_ex_s, ex)
        nxt = ks + F(1, 1024)
        if slack_s_lo(z0, z1, ks, nxt) - K_S_MINE * nxt / z0 >= 0:
            extra_s += 1
        # BE
        j = 0
        while j * STEP < kb:
            m0, m1 = j * STEP, (j + 1) * STEP
            if slack_be_lo(z0, z1, m0) - C8_BE * m1 / z0 < 0:
                bad.append(("be", z0, z1, kb, m0)); break
            j += 1
        ex = slack_be_lo(z0, z1, kb - STEP) - C8_BE * kb / z0
        min_ex_b = ex if min_ex_b is None else min(min_ex_b, ex)
        nxt = kb + F(1, 1024)
        if slack_be_lo(z0, z1, kb) - C8_BE * nxt / z0 >= 0:
            extra_b += 1
    print("cells:", len(rows), " failures under my enclosures:", len(bad), bad[:5])
    print("min excess at kappa (self, BE): %.3e %.3e" % (float(min_ex_s), float(min_ex_b)))
    print("cells where kappa+1/1024 would ALSO pass my bound (self, BE):", extra_s, extra_b)
    # analytic pieces, own numbers
    c1 = F(123, 1000)
    lhs = 2 * Phi_lo(2 - c1) - 1 - 6 * Phibar_hi(F(2)) - K_S_MINE * c1
    print("z<=1/2 self, c=123/1000: margin %.6f  (c=124/1000: %.6f)" % (
        float(lhs), float(2 * Phi_lo(2 - F(124, 1000)) - 1 - 6 * Phibar_hi(F(2)) - K_S_MINE * F(124, 1000))))
    cb = F(91, 500)
    print("z<=1/2 BE, c=91/500: margin %.6f" % float(1 - 8 * Phibar_hi(F(2)) - C8_BE * cb))
    phi18_lo = 1 / (S2PI_HI * exp_hi(F(1, 128)))
    phi7_hi = 1 / (S2PI_LO * exp_lo(F(49, 2)))
    phi8_hi = 1 / (S2PI_LO * exp_lo(F(32)))
    k = F(27, 250)
    print("z>=8 self, 27/250: margin %.3e" % float(2 * (1 - k) * phi18_lo - 6 * F(256, 255) * phi7_hi - K_S_MINE * k))
    k = F(22, 125)
    print("z>=8 BE, 22/125: margin %.3e" % float(2 * phi18_lo - 6 * phi8_hi - C8_BE * k))


def dist(blocks):
    """exact law of sum of w*eps over blocks [(w, mult)]: dict value -> count."""
    d = {0: 1}
    for w, k in blocks:
        b = {}
        c = 1
        for j in range(k + 1):
            b[w * (k - 2 * j)] = c
            c = c * (k - j) // (j + 1)
        nd = {}
        for s, c in d.items():
            for t, c2 in b.items():
                nd[s + t] = nd.get(s + t, 0) + c * c2
        d = nd
    return d


def _rd64(x, up):
    n = x.numerator << 64
    q, r = divmod(n, x.denominator)
    return F(q + (1 if up and r else 0), 1 << 64)


def part_v2():
    """Lemma ZB on exact laws: Phi(t-m')-e <= P(W<t) <= P(W<=t) <= Phi(t+m')+e, e=(1+sqrt(2pi)/4)L3'/2."""
    print("== V2 / Lemma ZB on exact integer Rademacher sums ==")
    lists = [[(1, n)] for n in range(1, 201)]
    lists += [[(K, a), (1, b)] for K in (2, 3, 5, 10) for a in (1, 2, 5, 20) for b in (1, 4, 30, 120)]
    lists += [[(K, 1), (1, b)] for K in (1, 2, 4, 8, 16, 40) for b in (2, 9, 50, 300)]
    lists += [[(K, 1), (1, b)] for K in (3, 6, 12) for b in (3, 8, 27)]
    lists += [[(7, 3), (5, 3), (2, 4)], [(9, 1), (8, 1), (1, 60)], [(4, 3)], [(1, 3)], [(2, 1), (1, 2)]]
    worst = (None, None)
    checks = 0
    viol = []
    for bl in lists:
        d = dist(bl)
        tot = sum(d.values())
        Q = sum(w * w * k for w, k in bl)
        m = max(w for w, k in bl)
        L3 = sum(w ** 3 * k for w, k in bl)
        rq_lo, rq_hi = sqrt_iv(F(Q), F(Q))
        Lp_lo = F(L3) / (Q * rq_hi)        # lower bound on L3' (makes e smaller: stricter test)
        e_lo = (1 + S2PI_LO / 4) * Lp_lo / 2
        cum = 0
        for v in sorted(d):
            c = d[v]
            Fle, Flt = F(cum + c, tot), F(cum, tot)
            # upper: P(W<=t) <= Phi((v+m)/sqrtQ) + e  -> need lower bound of Phi at lower end of arg
            num = v + m
            arg_lo = _rd64(F(num) / (rq_hi if num >= 0 else rq_lo), False)
            gap_u = Phi_lo(arg_lo) + e_lo - Fle
            num = v - m
            arg_hi = _rd64(F(num) / (rq_lo if num >= 0 else rq_hi), True)
            gap_l = Flt - (Phi_hi(arg_hi) - e_lo)
            for g, side in ((gap_u, "upper"), (gap_l, "lower")):
                checks += 1
                r = (e_lo - g) / Lp_lo   # = observed deviation / L3'
                if worst[0] is None or r > worst[0]:
                    worst = (r, (bl, v, side))
                if g < 0:
                    viol.append((bl, v, side, float(g)))
            cum += c
    print("laws:", len(lists), " atom checks:", checks, " violations:", len(viol), viol[:3])
    print("max observed [P - Phi(t+-m')]/L3' = %.4f  vs allowed e/L3' = %.4f ; at %s" % (
        float(worst[0]), float((1 + S2PI_LO / 4) / 2), worst[1]))


def s_check(blocks, h):
    d = dist(blocks)
    tot = sum(d.values())
    Q = sum(w * w * k for w, k in blocks)
    m = max(w for w, k in blocks)
    A = max(h + 2 * m, Q / h)
    B = max(h + 2 * m, Q / h + h / 2)
    C = max(h + 4 * m, 2 * Q / h)
    p = hA = hB = hC = 0
    for v, c in d.items():
        av = abs(v)
        if av <= h:
            p += c
        if av > A:
            hA += c
        if av > B:
            hB += c
        if av > C:
            hC += c
    return F(p - hA - hB - hC, tot), Q, m


def kappa_self_at(rows, x):
    """kappa_self valid at x = z^2 (exact rational x): min over cells whose closed z-range contains z."""
    if x <= F(1, 4):
        return None  # caller uses 123/1000 z branch
    if x >= 64:
        return F(27, 250)
    ks = [r[3] for r in rows if r[0] ** 2 <= x <= r[1] ** 2]
    return min(ks)


def part_s():
    """S on integer residuals with mu = kappa_self (or just below) across x in [1/16, 64+]."""
    print("== S at mu <= kappa_self on exact integer residuals ==")
    rows = read_cells()
    worst = None
    n_inst = 0
    fails = []
    # (a) z in [1/2, 8]: every 16th cell, mu = kappa_cell exactly, block shapes ones / (2,ones) / (3,ones)
    for idx in list(range(0, 3840, 16)) + [1380, 1381, 1382, 1383, 1384, 1385, 1386, 1387, 1388, 1389, 1390]:
        z0, z1, kb, ks = rows[idx]
        zm = (z0 + z1) / 2
        for shape in ("ones", "two", "three"):
            m = {"ones": 1, "two": 2, "three": 3}[shape]
            h = m / ks
            # Q in [ (z0 h)^2, (z1 h)^2 ]; pick integer Q target near middle
            Qt = int((zm * h) ** 2)
            if Qt > 15000:
                continue
            if shape == "ones":
                blocks = [(1, Qt)]
            elif shape == "two":
                blocks = [(2, 3), (1, Qt - 12)]
            else:
                blocks = [(3, 2), (2, 2), (1, Qt - 26)]
            Q = sum(w * w * k for w, k in blocks)
            x = F(Q) / (h * h)
            if not (z0 ** 2 <= x <= z1 ** 2):
                continue
            if kappa_self_at(rows, x) < m / h:
                continue
            sl, _, _ = s_check(blocks, h)
            n_inst += 1
            if worst is None or sl < worst[0]:
                worst = (sl, blocks, h, float(x))
            if sl < 0:
                fails.append((blocks, h))
    # (b) z <= 1/2 : kappa = 123/1000 z  <=> m <= 0.123 sqrt(Q); ones with n=67 (m'=0.1222)
    for n in (67, 80, 150):
        for k in range(0, 9):
            # z from 1/4 to 1/2
            zt = F(1, 4) + F(k, 32)
            h = F(isqrt(int(F(n) / (zt * zt) * 10 ** 6)), 1000)
            x = F(n) / (h * h)
            if not (F(1, 16) <= x <= F(1, 4)):
                continue
            assert 1 <= F(123, 1000) ** 2 * n  # m <= 0.123 sqrt(Q)
            sl, _, _ = s_check([(1, n)], h)
            n_inst += 1
            if worst is None or sl < worst[0]:
                worst = (sl, [(1, n)], h, float(x))
            if sl < 0:
                fails.append(([(1, n)], h))
    # (c) x >= 64 : kappa = 27/250
    for Q in (5500, 7000, 12000):
        h = F(250, 27)
        sl, _, _ = s_check([(1, Q)], h)
        n_inst += 1
        if sl < 0:
            fails.append(([(1, Q)], h))
        if worst is None or sl < worst[0]:
            worst = (sl, [(1, Q)], h, float(F(Q) / h / h))
    print("instances:", n_inst, " S failures:", len(fails), fails[:3])
    print("min S slack %.5f at blocks=%s h=%s x=%.4f" % (float(worst[0]), worst[1], worst[2], worst[3]))


def part_v4():
    """unit vectors w/N meeting the V4 envelope; exact Pr(sum > sqrt2) by counting."""
    print("== V4 spot checks (exact counts) ==")
    cases = [(50, 30, 6600), (70, 1, 5099), (180, 40, 6000), (120, 120, 11200), (2, 1, 4000), (99, 3, 189)]
    for w1, w2, n in cases:
        N2 = w1 * w1 + w2 * w2 + n
        # envelope check, exact: w3=1 <= (25/1024)(sqrt(2 N2) - w1 - w2) and 1 <= 0.123 sqrt(n)
        s2_lo, _ = sqrt_iv(F(2 * N2), F(2 * N2))
        env = (F(25, 1024) * (s2_lo - w1 - w2) >= 1) and (F(123, 1000) ** 2 * n >= 1)
        thr = isqrt(2 * N2) + 1   # T > sqrt(2) N  <=>  T >= thr (2N^2 never a square)
        cnt = 0
        for s1 in (1, -1):
            for s2 in (1, -1):
                o = s1 * w1 + s2 * w2
                # residual r = n - 2j >= thr - o
                for j in range(n + 1):
                    if n - 2 * j + o >= thr:
                        cnt += comb(n, j)
                    else:
                        break
        pr = F(cnt, 4 << n)
        print(f"w=({w1},{w2},1^{n}) envelope_ok={env} Pr={float(pr):.6f} <=1/8: {pr <= F(1, 8)}")


def part_phicmp():
    """compare src.gauss_phi tables (their enclosure) with my independent enclosure on a sample."""
    from src import gauss_phi as GP
    OUTS = F(1, 1 << GP.OUT)
    bad = 0
    worst_gap = F(0)
    js = list(range(0, 8 * 4096 + 1, 97)) + [4096, 8192, 2048, 32768, 1, 2, 3]
    for j in js:
        t = F(j, 4096)
        lo, hi = Phi_iv(t)
        their_lo = GP.PHI_LO[j] * OUTS
        their_bar_hi = GP.PHIBAR_HI[j] * OUTS
        if their_lo > hi or their_bar_hi < 1 - hi:
            bad += 1
        worst_gap = max(worst_gap, lo - their_lo)
    print("phicmp: %d grid points; their lower bound above my upper bound: %d; max(my_lo - their_lo) = %.3e"
          % (len(js), bad, float(worst_gap)))
    print("their PI enclosure inside mine:", PI_LO <= GP.PI[1] and GP.PI[0] <= PI_HI,
          " their 1/sqrt(2pi) lo/hi consistent:",
          F(GP.INV_SQRT2PI_LO, 1 << GP.P) <= 1 / S2PI_LO and F(GP.INV_SQRT2PI_HI, 1 << GP.P) >= 1 / S2PI_HI)


def part_lemmaG():
    """own check of G(t)=e^{t^2/2}Phi(t)Phibar(t) <= 1/4 on [12/25, 8/5] (cells 1/1024, my enclosures);
    (i) e^{6/25} <= 4/pi and (iii) 2pi > 25/4 rechecked with my constants."""
    worst = F(0)
    for j in range(int(F(12, 25) * 1024), int(F(8, 5) * 1024) + 1):
        t1, t2 = F(j, 1024), F(j + 1, 1024)
        g = exp_hi(t2 * t2 / 2) * Phi_hi(t2) * (1 - Phi_lo(t1))
        worst = max(worst, g)
    print("lemmaG cells max upper bound %.6f  <=1/4: %s ; (i) %s ; (iii) %s" % (
        float(worst), worst <= F(1, 4), exp_hi(F(6, 25)) <= 4 / PI_HI, 2 * PI_LO > F(25, 4)))


if __name__ == "__main__":
    parts = sys.argv[1:] or ["slack", "phicmp", "v4", "s", "v2", "cover"]
    for p in parts:
        globals()["part_" + p]()
