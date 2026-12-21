"""Auditor R4-G3a, Stage 1 (blind): attack the checkable inequalities of packet G3 (a)-(h).

Written from the packet statement only, before reading the external document or its scripts.
Rigorous: every comparison is between outward-rounded rational enclosures (src.r4G3a_iv).
A reported FAIL is a rigorous violation; INCONCLUSIVE means enclosures overlap (not counted as pass).

    python3 -m src.r4G3a_blind <seed> <n_configs>
"""
import sys
import random
from fractions import Fraction as F

from src.r4G3a_iv import PI_LO, PI_HI, dn, up, sqrt_iv, cos_iv, exp_neg


def imul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return dn(min(c)), up(max(c))


def iprod(lst):
    r = (F(1), F(1))
    for x in lst:
        r = imul(r, x)
    return r


def ipow(a, n):
    r = (F(1), F(1))
    for _ in range(n):
        r = imul(r, a)
    return r


# ---------------------------------------------------------------- (a),(b),(c): exact rational
def thresholds(s, r):
    z = 1 / s + s * (1 - r) ** 2 / 2
    y = 1 / s + s * (1 + r) ** 2 / 2
    w = 2 / s + s * r * r
    return z, y, w


def test_boxes(rng, n):
    bad = 0
    for _ in range(n):
        l = F(rng.randrange(300, 2000), 1000)
        u = l + F(rng.randrange(0, 300), 1000)
        line = rng.random() < 0.3
        if line:
            p = q = F(1)
        else:
            p = F(rng.randrange(0, 1001), 1000)
            q = min(F(1), p + F(rng.randrange(0, 300), 1000))
        s = l + (u - l) * F(rng.randrange(0, 101), 100)
        if line:
            r = 1 + F(rng.randrange(0, 5000), 1000)
        else:
            r = p + (q - p) * F(rng.randrange(0, 101), 100)
        z, y, w = thresholds(s, r)
        # packet identities: y - z = 2 s r, w = y + z - s
        assert y - z == 2 * s * r and w == y + z - s
        for ext in (F(0), F(3, 5)):
            # the configuration is only admissible if z >= s + 2 c_*  (a_2 >= a_3); ext = 2*(3/10)
            if z < s + ext:
                continue
            z0 = max(l + ext, 1 / u + l * (1 - q) ** 2 / 2)
            y0 = max(z0 + 2 * l * p, 1 / u + l * (1 + p) ** 2 / 2)
            w0 = max(y0 + ext, 2 / u + l * p * p)
            if not (s >= l and z >= z0 and y >= y0 and w >= w0):
                bad += 1
                print("BOX FAIL", l, u, p, q, s, r, ext)
            if not line:
                cb = (1 / l + l * ((1 - p) ** 2 / 2 - 1)) / 2
                if not ((z - s) / 2 <= cb):
                    bad += 1
                    print("C-BOUND FAIL", l, u, p, q, s, r)
        # s >= 2 second-moment claim: with z,y,w >= s >= 2 the Chebyshev sum is <= 1
    return bad


# ---------------------------------------------------------------- random admissible vectors
def make_config(rng, cmax, kind):
    """Return list of weights w_i (exact rationals > 0); u_i = w_i / sqrt(sum w^2)."""
    if kind == 0:      # equal steps
        k = rng.randrange(max(1, int(1 / float(cmax) ** 2) + 1), 60)
        return [F(1)] * k
    if kind == 1:      # extremal-like: m steps at top, one remainder, a few tiny
        c = float(cmax) * (0.5 + 0.5 * rng.random())
        m = int(1 / c ** 2)
        rem = max(1e-6, 1 - m * c * c) ** 0.5
        w = [F(int(c * 10 ** 6), 10 ** 6)] * m + [F(max(1, int(rem * 10 ** 6)), 10 ** 6)]
        return w
    if kind == 2:      # k near-equal big steps plus dust
        k = rng.randrange(max(1, int(1 / float(cmax) ** 2) + 1), 30)
        w = [F(1000 + rng.randrange(-30, 31), 1000) for _ in range(k)]
        w += [F(rng.randrange(1, 200), 1000) for _ in range(rng.randrange(0, 25))]
        return w
    if kind == 3:      # random heavy-tailed
        n = rng.randrange(12, 80)
        return [F(rng.randrange(1, 1000), 1000) for _ in range(n)]
    # kind 4: two levels
    k1 = rng.randrange(1, 14)
    k2 = rng.randrange(1, 60)
    a = F(rng.randrange(500, 1000), 1000)
    b = F(rng.randrange(1, 500), 1000)
    return [a] * k1 + [b] * k2


def normalise(w):
    W = sum(x * x for x in w)
    slo, shi = sqrt_iv(W)
    return [(dn(x / shi), up(x / slo)) for x in w]


def phi_iv(t, u):
    return iprod([cos_iv(t * a, t * b) for (a, b) in u])


def low_bounds(t, c):
    """[lower, upper] claimed in (d) for all vectors with max u_i <= c, requires t c < pi/2 (checked)."""
    assert 2 * t * c < PI_LO
    m = int(1 / (c * c))                     # floor(1/c^2), exact
    rem = 1 - m * c * c
    assert 0 <= rem <= c * c
    rlo, rhi = sqrt_iv(rem)
    lower = imul(ipow(cos_iv(t * c, t * c), m), cos_iv(t * rlo, t * rhi))[0]
    upper = exp_neg(t * t / 2)[1]
    return lower, upper


def high_bound(t, c, k):
    """Upper enclosure of exp(-(t^2 + k pi^2 - 2 pi t min(kc, sqrt k))/2)."""
    M = min(k * c, sqrt_iv(F(k))[1])
    e = (t * t + k * PI_LO ** 2 - 2 * PI_HI * t * M) / 2
    if e <= 0:
        return F(1)
    return exp_neg(e)[1]


def test_freq(rng, n, omega, cap, jmax=15):
    stats = dict(low=0, high=0, fail=0, inconcl=0, minslack_low=None, minslack_high=None, kmax=0)
    for it in range(n):
        kind = rng.randrange(5)
        w = make_config(rng, cap, kind)
        u = normalise(w)
        cstar_hi = max(b for (a, b) in u)
        if cstar_hi > cap:
            continue
        # rounded-up c on a grid of 1/1000, as a class parameter; sometimes the exact extremal value
        c = F(-((-cstar_hi.numerator * 1000) // cstar_hi.denominator), 1000)
        if rng.random() < 0.3:
            c = cap
        c = min(c, cap) if c >= cstar_hi else cap
        for j in range(1, jmax + 1):
            t = omega * j
            ph = phi_iv(t, u)
            if 2 * t * c < PI_LO:
                lo, hi = low_bounds(t, c)
                stats["low"] += 1
                if ph[1] < lo or ph[0] > hi:
                    stats["fail"] += 1
                    print("LOW FAIL", kind, j, float(c), float(ph[0]), float(lo), float(hi))
                elif not (ph[0] >= lo and ph[1] <= hi):
                    stats["inconcl"] += 1
                sl = float(min(ph[0] - lo, hi - ph[1]))
                if stats["minslack_low"] is None or sl < stats["minslack_low"]:
                    stats["minslack_low"] = sl
            else:
                # exact k = #{t u_i > pi/2}; skip if undecidable
                k = 0
                und = False
                zero = False
                for (a, b) in u:
                    if 2 * t * a > PI_HI:
                        k += 1
                    elif 2 * t * b < PI_LO:
                        pass
                    else:
                        und = True
                    assert 2 * t * b < 3 * PI_LO, "argument beyond 3pi/2"
                if und:
                    continue
                stats["high"] += 1
                stats["kmax"] = max(stats["kmax"], k)
                B = high_bound(t, c, k)
                # sign claim
                if k % 2 == 0 and ph[1] < 0 or k % 2 == 1 and ph[0] > 0:
                    stats["fail"] += 1
                    print("SIGN FAIL", kind, j, k)
                absup = max(abs(ph[0]), abs(ph[1]))
                abslo = min(abs(ph[0]), abs(ph[1])) if ph[0] * ph[1] > 0 else F(0)
                if abslo > B:
                    stats["fail"] += 1
                    print("HIGH FAIL", kind, j, k, float(c), float(abslo), float(B))
                elif absup > B:
                    stats["inconcl"] += 1
                sl = float(B - absup)
                if stats["minslack_high"] is None or sl < stats["minslack_high"]:
                    stats["minslack_high"] = sl
                # parity enclosure over all k <= 52
                ev = max(high_bound(t, c, kk) for kk in range(0, 53, 2))
                od = max(high_bound(t, c, kk) for kk in range(1, 53, 2))
                if ph[0] > ev or ph[1] < -od:
                    stats["fail"] += 1
                    print("PARITY ENCLOSURE FAIL", kind, j, k)
    return stats


# ---------------------------------------------------------------- (h) single-lobe Taylor enclosure
def test_h(rng, n, omega=F(151, 200), cap=F(347, 1000), jmax=15):
    st = dict(configs=0, checks=0, fail=0, inconcl=0, skipped_lobe=0, minslack=None, ident_fail=0)
    tmax = omega * jmax
    dlo, dhi = PI_LO / (2 * tmax), PI_HI / (2 * tmax)
    for it in range(n):
        k = rng.randrange(1, 17)
        if rng.random() < 0.7:
            k = rng.randrange(9, 12)
        spread = rng.choice([0, 1, 3, 10, 30])
        w = [F(1000 + (rng.randrange(-spread, spread + 1) if spread else 0), 1000) for _ in range(k)]
        dust = rng.choice([0, 0, 1, 3, 8])
        w += [F(rng.randrange(1, 60), 1000) for _ in range(dust)]
        u = normalise(w)
        cst = max(b for a, b in u)
        if cst > cap:
            continue
        I = [x for x in u if x[0] > dhi]
        O = [x for x in u if x[1] < dlo]
        if len(I) + len(O) != len(u):
            continue
        kk = len(I)
        if kk == 0 or kk > 16:
            continue
        st["configs"] += 1
        D = (sum(a for a, b in I), sum(b for a, b in I))
        sk = sqrt_iv(F(kk))
        # identity sum_I (u-mu)^2 + sum_O u^2 = 1 - D^2/k, checked as enclosure overlap
        mu = (dn(D[0] / kk), up(D[1] / kk))
        lhs_lo = sum(max(F(0), min(abs(a - mu[1]), abs(b - mu[0])) if not (a <= mu[1] and b >= mu[0]) else F(0)) ** 2 for a, b in I) + sum(a * a for a, b in O)
        lhs_hi = sum(max(abs(b - mu[0]), abs(a - mu[1])) ** 2 for a, b in I) + sum(b * b for a, b in O)
        V = (1 - D[1] ** 2 / kk, 1 - D[0] ** 2 / kk)
        if lhs_lo > V[1] + F(1, 10 ** 30) or lhs_hi < V[0] - F(1, 10 ** 30):
            st["ident_fail"] += 1
        if D[0] <= sk[1] - F(35, 1000):
            continue                                   # generic row, not a slice
        S = F((D[0].numerator * 1000) // D[0].denominator, 1000)
        T = S + F(1, 1000)
        if D[1] > T:
            continue
        G2 = 1 - S * S / kk
        if G2 < 0:
            continue
        G = sqrt_iv(G2)[1]
        c = cap
        m0 = max(S / kk - G, dlo)
        m1 = min(T / kk + G, c)
        gO = min(G, dhi)
        for a, b in I:
            if b < m0 or a > m1:
                st["fail"] += 1
                print("STEP INTERVAL FAIL", kk, float(S), float(a), float(m0), float(m1))
        for a, b in O:
            if a > gO:
                st["fail"] += 1
                print("OTHER STEP FAIL", kk, float(S), float(a), float(gO))
        for j in range(1, jmax + 1):
            t = omega * j
            # single lobe: t[m0,m1] inside (-pi/2, pi/2) or (pi/2, 3pi/2); others inside first lobe
            if 2 * t * m1 < PI_LO:
                lobe = 0
            elif 2 * t * m0 > PI_HI and 2 * t * m1 < 3 * PI_LO:
                lobe = 1
            else:
                st["skipped_lobe"] += 1
                continue
            if not 2 * t * gO < PI_LO:
                st["skipped_lobe"] += 1
                continue
            cI = cos_iv(t * m0, t * m1)
            cO = cos_iv(F(0), t * gO)
            b_lo = min(min(abs(cI[0]), abs(cI[1])), cO[0])
            if b_lo <= 0:
                st["skipped_lobe"] += 1
                continue
            cm = cos_iv(t * mu[0], t * mu[1])
            acm = (min(abs(cm[0]), abs(cm[1])), max(abs(cm[0]), abs(cm[1])))
            pk = ipow(acm, kk)
            lower = pk[0] * exp_neg(t * t * V[1] / (2 * b_lo * b_lo))[0]
            upper = pk[1] * exp_neg(t * t * max(V[0], F(0)) / 2)[1]
            ph = phi_iv(t, u)
            sign_ok = (ph[0] > 0) if (lobe == 0 or kk % 2 == 0) else (ph[1] < 0)
            aph = (min(abs(ph[0]), abs(ph[1])), max(abs(ph[0]), abs(ph[1])))
            st["checks"] += 1
            if not sign_ok:
                st["fail"] += 1
                print("H SIGN FAIL", kk, j, lobe)
            if aph[1] < lower or aph[0] > upper:
                st["fail"] += 1
                print("H ENCLOSURE FAIL", kk, j, lobe, float(aph[0]), float(lower), float(upper))
            elif not (aph[0] >= lower and aph[1] <= upper):
                st["inconcl"] += 1
            sl = float(min(aph[0] - lower, upper - aph[1]))
            if st["minslack"] is None or sl < st["minslack"]:
                st["minslack"] = sl
    return st


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = random.Random(seed)
    print("seed", seed, "n", n)
    print("(a)-(c) box tests: violations =", test_boxes(rng, 20 * n))
    print("(d),(e) omega=7/10, c<=3/10 :", test_freq(rng, n, F(7, 10), F(3, 10)))
    print("(d),(e) omega=151/200, c<=347/1000 (generic bound, t c < 3pi/2 still) :",
          test_freq(rng, n, F(151, 200), F(347, 1000)))
    print("(h) single-lobe Taylor enclosure, omega=151/200 :", test_h(rng, n))


if __name__ == "__main__":
    main()
