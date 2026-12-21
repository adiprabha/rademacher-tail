"""Auditor X blind rederivation of (A): exact-rational cell certificate for the large-k part.

Scaled variables (k = 1 after dividing by sqrt k):  sig = s/sqrt k, gam = c/sqrt k, kap = (K1-K2)/sqrt k.
u = 2K2/sqrt k = ((kap-sig)^2 + 2gam^2 + 2 - 2sig^2)/(2sig)  (exact, from (s+K1+K2)^2 = 2N^2), u >= 2gam; v = u + 2kap.
For k >= K0 = 625 (eps0 = 1/25) a cell is certified if some b in (0,2) satisfies, for j = 1..8 with e = j-2+b > 0,
    e^3 * (1 + eps0^2/3)  <=  (9/4) * b * (Pi_j - j*eps0)^2 ,   Pi_j - j*eps0 > 0,
where Pi_j = sum of the j smallest scaled threshold lower bounds (clipped at 0).  See memos/rederive_A.md.
Mode P (d >= 0): thresholds sig-+gam, sig+u-+gam, sig+v-+gam, sig+u+v-+gam; domain 1/10<=sig<=2, 0<=gam<=sig, kap>=0.
Mode M (d < 0, reduced instance after the log-concave shift): thresholds 0, 2sig (pair credit: l(0)+l(t2') > 2s-2),
    Bm = ((kap-sig)^2 + 2(gam-sig)^2 + 2)/(2sig) - 2eps, Bp = 2sig + u - 2eps, Cm/Cp = Bm/Bp + 2kap, Dm/Dp = Bm/Bp + u + 2kap;
    domain 1/10<=sig<=2, gam>=sig, kap>=0.
usage: python3 -m src.rdA_cert P|M [R]   (eps0 = 1/R, K0 = R^2; default R = 25)
"""
import sys
from fractions import Fraction as F

EPS = F(1, 25) if len(sys.argv) < 3 else F(1, int(sys.argv[2]))   # eps0 = 1/sqrt(K0)
FAC = 1 + EPS * EPS / 3
BS = [F(i, 64) for i in range(1, 128)]          # candidate b in (0, 2)
INF = None


def minsq(a0, a1, b0, b1):
    """min of (x-y)^2 over x in [a0,a1] (a1 may be None = inf), y in [b0,b1]."""
    if a1 is not None and a1 < b0:
        return (b0 - a1) ** 2
    if a0 > b1:
        return (a0 - b1) ** 2
    return F(0)


def ulow(s0, s1, g0, g1, k0, k1):
    n = minsq(k0, k1, s0, s1) + 2 * g0 * g0 + 2 - 2 * s1 * s1
    q = n / (2 * s1) if n >= 0 else n / (2 * s0)
    return max(2 * g0, q)


def thresholds(mode, s0, s1, g0, g1, k0, k1):
    u = ulow(s0, s1, g0, g1, k0, k1)
    v = u + 2 * k0
    if mode == "P":
        gm = g1 if g1 is not None else None
        a = s0 - min(g1, s0)            # sig - gam >= 0 in this mode
        ys = [a, s0 + g0, s0 + u - g1, s0 + u + g0, s0 + v - g1, s0 + v + g0, s0 + u + v - g1, s0 + u + v + g0]
    else:
        bm = (minsq(k0, k1, s0, s1) + 2 * minsq(g0, g1, s0, s1) + 2) / (2 * s1) - 2 * EPS
        bm = max(bm, 2 * s0 - 2 * EPS)
        bp = 2 * s0 + u - 2 * EPS
        # actual order is 0 <= t2' <= t3' <= ... ; l(0) + l(t2') > 2s - 2, so the pair is credited 2*sig
        # (its two -1 lattice losses are the 2*eps0 taken in certify); the other six get the -2 shift in-bound.
        rest = [bm, bp, bm + 2 * k0, bp + 2 * k0, bm + u + 2 * k0, bp + u + 2 * k0]
        return [F(0), 2 * s0] + sorted(max(F(0), y) for y in rest)
    return sorted(max(F(0), y) for y in ys)


def certify(ys):
    P = [F(0)]
    for y in ys:
        P.append(P[-1] + y)
    for b in BS:
        ok = True
        for j in range(1, 9):
            e = j - 2 + b
            if e <= 0:
                continue
            m = P[j] - j * EPS
            if m <= 0 or e ** 3 * FAC > F(9, 4) * b * m * m:
                ok = False
                break
        if ok:
            return b
    return None


def run(mode):
    stack = []
    # sig in [1/10, 2]; kap in [0, 8] plus tail [8, inf); gam: P -> [0, sig] (use [0,2] clipped), M -> [sig, 4] plus tail [4, inf)
    sig_cuts = [F(1, 10)] + [F(i, 10) for i in range(2, 21)]
    for i in range(len(sig_cuts) - 1):
        s0, s1 = sig_cuts[i], sig_cuts[i + 1]
        kaps = [(F(j, 2), F(j + 1, 2)) for j in range(16)] + [(F(8), None)]
        if mode == "P":
            gams = [(F(j, 10), F(j + 1, 10)) for j in range(20)]
        else:
            gams = [(F(j, 10), F(j + 1, 10)) for j in range(1, 40)] + [(F(4), None)]
        for g0, g1 in gams:
            if mode == "P" and g0 > s1:
                continue
            if mode == "M" and g1 is not None and g1 < s0:
                continue
            for k0, k1 in kaps:
                stack.append((s0, s1, g0, g1, k0, k1, 0))
    ncert = 0
    minb = None
    fails = 0
    while stack:
        s0, s1, g0, g1, k0, k1, d = stack.pop()
        if mode == "P":
            g1e = min(g1, s1)
            if g0 > g1e:
                continue
        else:
            g1e = g1
            g0 = max(g0, s0)
        ys = thresholds(mode, s0, s1, g0, g1e, k0, k1)
        b = certify(ys)
        if b is not None:
            ncert += 1
            continue
        if d >= 14:
            fails += 1
            print("UNCERTIFIED", mode, [str(x) for x in (s0, s1, g0, g1e, k0, k1)], flush=True)
            continue
        # bisect the widest finite coordinate (relative to its range)
        ws = [(s1 - s0) * 2, ((g1e - g0) if g1e is not None else F(10**9)), ((k1 - k0) if k1 is not None else F(10**9)) / 2]
        if g1e is None:
            ws[1] = F(-1)   # do not split the gam tail
        if k1 is None:
            ws[2] = F(-1)
        i = max(range(3), key=lambda t: ws[t])
        if ws[i] <= 0:
            fails += 1
            print("UNCERTIFIED-TAIL", mode, [str(x) for x in (s0, s1, g0, g1e, k0, k1)], flush=True)
            continue
        if i == 0:
            m = (s0 + s1) / 2
            stack += [(s0, m, g0, g1, k0, k1, d + 1), (m, s1, g0, g1, k0, k1, d + 1)]
        elif i == 1:
            m = (g0 + g1e) / 2
            stack += [(s0, s1, g0, m, k0, k1, d + 1), (s0, s1, m, g1, k0, k1, d + 1)]
        else:
            m = (k0 + k1) / 2
            stack += [(s0, s1, g0, g1, k0, m, d + 1), (s0, s1, g0, g1, m, k1, d + 1)]
    print("DONE mode", mode, "certified_cells", ncert, "uncertified", fails)


if __name__ == "__main__":
    run(sys.argv[1])
