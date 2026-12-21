"""R4-G3b Stage 1 (blind) attack on the packet statements G3 (d), (e), (h).

Every comparison is decided with rigorous rational intervals (src/r4G3b_iv.py).
A "VIOLATION" is printed only if an enclosure stated in the packet is rigorously violated
(the rigorous interval of phi lies partly strictly outside the stated enclosure by more than its own width).

    python3 -m src.r4G3b_blind [seed] [nrandom]
"""
import random
import sys
from fractions import Fraction as F

from src.r4G3b_iv import PI_LO, PI_HI, cos_iv, exp_iv, sqrt_iv, imul, ipow, phi_iv, dn, up

OMEGAS = (F(7, 10), F(151, 200))
CAPS = {F(7, 10): F(3, 10), F(151, 200): F(347, 1000)}


def exact_constants():
    out = []
    # 63/20 < 3 pi / 2
    out.append(("63/20 < 3pi/2", F(63, 20) < 3 * PI_LO / 2))
    out.append(("63/20 > pi (factor may pass the bottom of the lobe)", F(63, 20) > PI_HI))
    t61 = 15 * F(7, 10)
    out.append(("15*(7/10)*(3/10) == 63/20", t61 * F(3, 10) == F(63, 20)))
    # k < (2t/pi)^2
    k61_hi = 4 * t61 * t61 / (PI_LO * PI_LO)
    k61_lo = 4 * t61 * t61 / (PI_HI * PI_HI)
    out.append(("sec 6.1: 44 < (2t/pi)^2 < 45, so k <= 44", 44 < k61_lo and k61_hi < 45))
    t62 = 15 * F(151, 200)
    out.append(("sec 6.2: t c = %s < 3pi/2" % (t62 * F(347, 1000)), t62 * F(347, 1000) < 3 * PI_LO / 2))
    k62_hi = 4 * t62 * t62 / (PI_LO * PI_LO)
    k62_lo = 4 * t62 * t62 / (PI_HI * PI_HI)
    out.append(("sec 6.2: 51 < 1/delta^2 = (2t/pi)^2 < 52, so k <= 51 (packet says <= 52: true, not tight)",
                51 < k62_lo and k62_hi < 52))
    out.append(("cap 4: 4*7/10 < pi and 4*151/200 < pi", F(28, 10) < PI_LO and F(604, 200) < PI_LO))
    out.append(("8*(347/1000) < sqrt8 - 35/1000  (no slices needed for k <= 8)",
                (8 * F(347, 1000) + F(35, 1000)) ** 2 < 8))
    out.append(("9*(347/1000) > sqrt9 - 35/1000  (slices needed from k = 9)", 9 * F(347, 1000) > 3 - F(35, 1000)))
    return out


# ---------------------------------------------------------------- packet enclosures (my reading)

import functools


@functools.lru_cache(maxsize=None)
def low_bounds(t, c):
    """(d): requires t c < pi/2.  returns (L_lo, U_hi) rigorous outer values of the stated bounds"""
    assert t * c < PI_LO / 2
    m = int(1 / (c * c))                       # floor(1/c^2), exact
    assert m * c * c <= 1 < (m + 1) * c * c
    cl, _ = cos_iv(t * c)
    rest = 1 - m * c * c
    _, sh = sqrt_iv(rest)
    rl, _ = cos_iv(t * sh)
    assert cl > 0 and rl > 0
    L = dn(ipow((cl, cl), m)[0] * rl)
    _, U = exp_iv(-t * t / 2)
    return L, U


@functools.lru_cache(maxsize=None)
def high_bounds(t, c):
    """(e): phi(t) in [-max_{odd k} B_k, max_{even k} B_k], k over all 0 <= k < (2t/pi)^2."""
    kmax_bound = 4 * t * t / (PI_LO * PI_LO)
    K = int(kmax_bound)                         # superset of admissible k
    best = {0: F(0), 1: F(0)}
    for k in range(0, K + 1):
        # min(kc, sqrt k), upper bound
        _, sk = sqrt_iv(k)
        mn = min(k * c, sk)
        e = t * t + k * PI_LO * PI_LO - 2 * PI_HI * t * mn      # lower bound of exponent (may be < 0)
        _, b = exp_iv(-e / 2)
        b = min(b, F(1))
        if b > best[k & 1]:
            best[k & 1] = b
    return -best[1], best[0]


def tight_c(groups, Q):
    amax = max(a for a, m in groups)
    n = 1
    # smallest c = n/1000 with amax^2 <= c^2 Q
    while amax * amax * 10 ** 6 > n * n * Q:
        n += 1
    return F(n, 1000)


def check_config(groups, tag, stats, fail):
    Q = sum(m * a * a for a, m in groups)
    amax = max(a for a, m in groups)
    slo, shi = sqrt_iv(Q)
    phic = {}

    def phi_c(t):
        if t not in phic:
            phic[t] = phi_iv(groups, t)
        return phic[t]

    for om in OMEGAS:
        cap = CAPS[om]
        for c in sorted({cap, F(3, 10), tight_c(groups, Q)}):
            if amax * amax > c * c * Q:          # configuration not admissible for this c
                continue
            if c > cap:
                continue
            for j in range(0, 16):
                t = j * om
                p_lo, p_hi = phi_c(t)
                if t * c < PI_LO / 2:
                    L, U = low_bounds(t, c)
                    stats["low"] += 1
                    stats["low_min_margin"] = min(stats["low_min_margin"], p_lo - L)
                    stats["low_up_margin"] = min(stats["low_up_margin"], U - p_hi)
                    if p_hi < L or p_lo > U:
                        fail.append(("LOW", tag, str(om), str(c), j, float(p_lo), float(L), float(U)))
                else:
                    assert t * c < 3 * PI_LO / 2
                    lo, hi = high_bounds(t, c)
                    stats["high"] += 1
                    stats["high_margin"] = min(stats["high_margin"], hi - p_hi, p_lo - lo)
                    if p_lo > hi or p_hi < lo:
                        fail.append(("HIGH", tag, str(om), str(c), j, float(p_lo), float(lo), float(hi)))
                    # sign statement: sign = (-1)^k unless zero
                    k = 0
                    amb = False
                    for a, m in groups:
                        ylo, yhi = t * a / shi, t * a / slo
                        if ylo > PI_HI / 2:
                            k += m
                        elif yhi >= PI_LO / 2:
                            amb = True
                    if not amb:
                        stats["sign"] += 1
                        if (p_lo > 0 and k % 2 == 1) or (p_hi < 0 and k % 2 == 0):
                            fail.append(("SIGN", tag, str(om), j, k, float(p_lo)))
    # ---- (h): rows of the extension, omega = 151/200
    om = F(151, 200)
    cap = CAPS[om]
    if amax * amax > cap * cap * Q:
        return
    d_lo, d_hi = PI_LO / (30 * om), PI_HI / (30 * om)
    k = 0
    Dlo = F(0)
    Dhi = F(0)
    for a, m in groups:
        ulo, uhi = a / shi, a / slo
        if ulo > d_hi:
            k += m
            Dlo += m * ulo
            Dhi += m * uhi
        elif uhi >= d_lo:
            return                                  # membership in I ambiguous: skip
    stats["h_k_max"] = max(stats["h_k_max"], k)
    if not (1 <= k <= 16):
        return
    # D <= sqrt k and D <= k c
    if Dlo * Dlo > k or Dlo > k * cap:
        fail.append(("H-D", tag, k, float(Dlo)))
    S = F(int(Dlo * 1000), 1000)
    T = S + F(1, 1000)
    if Dhi > T:
        return                                      # slice ambiguous: skip
    _, G = sqrt_iv(1 - S * S / k)
    lo_step = max(S / k - G, d_lo)                  # lower bound of the stated lower end
    hi_step = min(T / k + G, cap)
    for a, m in groups:
        ulo, uhi = a / shi, a / slo
        if ulo > d_hi:
            if uhi < lo_step or ulo > hi_step:
                fail.append(("H-STEP", tag, k, float(ulo), float(lo_step), float(hi_step)))
        else:
            if ulo > min(G, d_hi):
                fail.append(("H-SMALL", tag, k, float(ulo), float(G)))
    stats["h_rows"] += 1
    mu = (Dlo / k, Dhi / k)
    V = (max(F(0), 1 - Dhi * Dhi / k), 1 - Dlo * Dlo / k)
    small_top = min(G, d_hi)
    for j in range(1, 16):
        t = j * om
        a_, b_ = t * lo_step, t * hi_step
        # single open lobe: some integer n with n pi - pi/2 < a_ and b_ < n pi + pi/2
        lobe = None
        for n in range(0, 4):
            if a_ > n * PI_HI - PI_LO / 2 and b_ < n * PI_LO + PI_LO / 2:
                lobe = n
        if lobe is None:
            continue
        ca = cos_iv(a_)
        cb = cos_iv(b_)
        b1 = min(min(abs(ca[0]), abs(ca[1])), min(abs(cb[0]), abs(cb[1])))
        if t * small_top >= PI_LO / 2:
            b2 = F(0)
        else:
            b2 = cos_iv(t * small_top)[0]
        p_lo, p_hi = phi_c(t)
        cm = cos_iv(t * mu[0], t * mu[1])
        cmk = ipow((min(abs(cm[0]), abs(cm[1])), max(abs(cm[0]), abs(cm[1]))), k)
        # upper: |phi| <= |cos(t mu)|^k exp(-t^2 V/2)
        _, eu = exp_iv(-t * t * V[0] / 2)
        upper = up(cmk[1] * eu)
        absphi_hi = max(abs(p_lo), abs(p_hi))
        absphi_lo = F(0) if p_lo <= 0 <= p_hi else min(abs(p_lo), abs(p_hi))
        stats["h_taylor_up"] += 1
        stats["h_up_margin"] = min(stats["h_up_margin"], upper - absphi_lo)
        if absphi_lo > upper:
            fail.append(("H-TAYLOR-UP", tag, k, j, float(absphi_lo), float(upper)))
        bb = min(b1, b2)
        if bb > 0:
            el, _ = exp_iv(-t * t * V[1] / (2 * bb * bb))
            lower = dn(cmk[0] * el)
            stats["h_taylor_lo"] += 1
            stats["h_lo_margin"] = min(stats["h_lo_margin"], absphi_hi - lower)
            if absphi_hi < lower:
                fail.append(("H-TAYLOR-LO", tag, k, j, float(absphi_hi), float(lower)))
            # sign = (sign cos(t mu))^k
            sgn = (-1) ** (lobe * k)
            if (sgn > 0 and p_hi < 0) or (sgn < 0 and p_lo > 0):
                fail.append(("H-SIGN", tag, k, j, float(p_lo)))


def families(rng, nrandom):
    # A. equal steps
    for n in list(range(9, 61)) + [100, 500, 5000]:
        yield "A:equal n=%d" % n, [(1, n)]
    # B. n equal big steps + tiny steps
    for n in range(9, 53):
        for M in (1, 100, 10000, 100000, 500000, 2000000):
            yield "B:n=%d,L=1000,M=%d" % (n, M), [(1000, n), (1, M)]
    # C. cap-extremal
    yield "C:0.3x11+0.1", [(300, 11), (100, 1)]
    yield "C:0.347x8+rest", [(347, 8), (192, 1)]
    yield "C:0.347x8+rest+tiny", [(3470, 8), (1917, 1), (1, 5000)]
    for m in range(1, 12):
        for cap in (300, 347):
            rest = 10 ** 6 - m * cap * cap
            if rest > 0:
                yield "C:%dx%d+tiny" % (cap, m), [(cap, m), (1, rest)]
                yield "C:%dx%d+10s" % (cap, m), [(cap, m), (10, rest // 100 + 1)]
    # D. near resonant (u ~ pi/t) and near zero (u ~ pi/2t) for each omega, j
    for om in OMEGAS:
        for j in range(1, 16):
            t = float(j * om)
            for target, name in ((3.141592653589793 / t, "pi"), (1.5707963267948966 / t, "pi/2"),
                                 (1.5707963267948966 / t * 1.001, "pi/2+"), (1.5707963267948966 / t * 0.999, "pi/2-"),
                                 (4.71238898038469 / t * 0.999, "3pi/2-")):
                if target > 0.347:
                    continue
                kfull = int(1 / target ** 2)
                for k in sorted({kfull, max(1, kfull - 1), max(1, kfull // 2), 1, 2}):
                    if k * target ** 2 >= 1:
                        continue
                    # k steps of L, filler M unit steps with L/sqrt(k L^2+M) = target
                    L = 2000
                    M = int(round(L * L / target ** 2 - k * L * L))
                    if M < 0:
                        continue
                    g = [(L, k)] + ([(1, M)] if M > 0 else [])
                    yield "D:om=%s j=%d %s k=%d" % (om, j, name, k), g
                    # filler as a few medium steps instead
                    if M > 0:
                        mm = max(1, int(round((M / 4) ** 0.5)))
                        if mm <= 0.3 * (k * L * L + 4 * mm * mm) ** 0.5:
                            yield "D2:om=%s j=%d %s k=%d" % (om, j, name, k), [(L, k), (mm, 4)]
    # F. steps around delta for the extension
    dl = 3.141592653589793 / 22.65
    for k in range(9, 17):
        for extra in range(0, 6):
            for eps in (0.999, 1.001):
                big = 1000
                small = int(round(big * dl * eps / 0.27))
                yield "F:k=%d extra=%d eps=%s" % (k, extra, eps), [(big, k)] + ([(small, extra)] if extra else [])
    # E. random
    for it in range(nrandom):
        nb = rng.randint(0, 20)
        base = rng.randint(200, 2000)
        spread = rng.choice([0, 1, 5, 30, 200])
        g = {}
        for _ in range(nb):
            a = max(1, base + rng.randint(-spread, spread))
            g[a] = g.get(a, 0) + 1
        ns = rng.choice([0, 1, 3, 10, 100, 1000])
        sm = rng.choice([1, 10, 50, 150, 300])
        for _ in range(min(ns, 12)):
            a = rng.randint(1, sm)
            g[a] = g.get(a, 0) + max(1, ns // 12)
        tiny = rng.choice([0, 0, 10 ** 3, 10 ** 5, 10 ** 6, 10 ** 7])
        if tiny:
            g[1] = g.get(1, 0) + tiny
        if not g:
            continue
        yield "E:random#%d" % it, sorted(g.items(), reverse=True)


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    nrandom = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    rng = random.Random(seed)
    print("R4-G3b blind attack; seed", seed, "nrandom", nrandom)
    ok = True
    for name, val in exact_constants():
        print("EXACT  %-80s %s" % (name, val))
        ok = ok and val
    big = F(10 ** 9)
    stats = dict(low=0, high=0, sign=0, low_min_margin=big, low_up_margin=big, high_margin=big,
                 h_rows=0, h_taylor_up=0, h_taylor_lo=0, h_up_margin=big, h_lo_margin=big, h_k_max=0)
    fail = []
    ncfg = 0
    nadm = 0
    for tag, g in families(rng, nrandom):
        Q = sum(m * a * a for a, m in g)
        amax = max(a for a, m in g)
        ncfg += 1
        if amax * amax * 10 ** 6 > 347 * 347 * Q:
            continue
        nadm += 1
        check_config(g, tag, stats, fail)
        if nadm % 100 == 0:
            print("  ... %d admissible configurations done, violations so far %d" % (nadm, len(fail)), flush=True)
    print("configurations generated", ncfg, "admissible (c_* <= 347/1000)", nadm)
    for kx in sorted(stats):
        v = stats[kx]
        print("  %-16s %s" % (kx, v if isinstance(v, int) else "%.3e" % float(v)))
    print("VIOLATIONS:", len(fail))
    for f in fail[:40]:
        print("  ", f)
    print("constants all true:", ok)
    print("RESULT:", "no violation of packet statements (d),(e),(h-enclosure)" if (ok and not fail) else "SEE ABOVE")


if __name__ == "__main__":
    main()
