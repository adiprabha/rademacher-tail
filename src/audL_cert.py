"""Auditor L, Step D: independent rigorous re-certification of kappa_+ >= 5/32 on z-cells.

Uses only src/audL_phi (own enclosures).  For a z-cell [z1,z2] and mu-cell [ma,mb] (mb <= 5/32):
  slack(S) >= Gamma_s(z,mu) + 2 sum_k D(t_k)                         (route_gplus (0), rederived)
  D(t)  >= -m'^2 [eta(t)/3 + (t/2) M(t)],  eta(t) = 6 Phi(t)/(t^4+6t^2+3)   (L1)
  D(t)  <=  m'^2 (2+t^2)/3                                            (L2)
  M nonincreasing on [0,inf), M <= 1/2, M(t) <= [P(t-d<W*<=t)]/d       (L3)
Box: m'^2 <= (mb/z1)^2 rounded up to (K/4096)^2;  each t_k in [lo,hi];  M(t) <= Mb(g) with
g = floor_{1/1024}(lo) and Mb a two-level averaging bound (inner level uses M <= 1/2).
Output: one line per z-cell: z1 z2 status min_margin(float) n_subcells.
"""
import sys
from fractions import Fraction as F
from math import floor, ceil
from functools import lru_cache
from src.audL_phi import phi_iv

G = 16  # Phi argument grid 2^-G for caching (outward)


def PL(x):  # lower bound of Phi(x)
    return phi_iv(F(floor(x * 2**G), 2**G))[0]


def PH(x):  # upper bound of Phi(x)
    return phi_iv(F(ceil(x * 2**G), 2**G))[1]


def eta_hi(lo, hi):
    """upper bound of eta on [lo,hi], lo >= 0."""
    l2 = lo * lo
    return 6 * PH(hi) / (l2 * l2 + 6 * l2 + 3)


QK = 4
DELTAS = [F(j, 64) for j in range(1, 97)]
TG = 1024


@lru_cache(maxsize=None)
def Mb1(gi, K):
    """upper bound for M(t), t >= gi/TG, m' <= K/4096; inner M(t-d) <= 1/2."""
    t = F(gi, TG)
    mp2 = F(K * K, 4096**2)
    best = F(1, 2)
    for d in DELTAS:
        if d > t:
            break
        s = t - d
        v = (PH(t) - PL(s) + mp2 * ((2 + t * t) / 3 + eta_hi(s, s) / 3 + s / 4)) / d
        if v < best:
            best = v
    return best


@lru_cache(maxsize=None)
def Mb2(gi, K):
    """second level: inner M(t-d) <= Mb1(t-d) (t-d on the 1/1024 grid since d in (1/64)Z)."""
    t = F(gi, TG)
    mp2 = F(K * K, 4096**2)
    best = Mb1(gi, K)
    for d in DELTAS:
        if d > t:
            break
        s = t - d
        si = gi - int(d * TG)
        v = (PH(t) - PL(s) + mp2 * ((2 + t * t) / 3 + eta_hi(s, s) / 3 + (s / 2) * Mb1(si, K))) / d
        if v < best:
            best = v
    return best


def box(z1, z2, ma, mb, q=1, crude=False):
    """rigorous lower bound of slack over z in [z1,z2], mu in [ma,mb] (0 <= ma <= mb <= 1/2)."""
    assert 0 <= ma <= mb <= F(1, 2) and 0 < z1 < z2
    # levels: (lo, hi)
    t1 = ((1 - mb) / z2, (1 - ma) / z1)
    t2 = (max((1 + ma) / z2, z1 - mb / z1), max((1 + mb) / z1, z2 - ma / z2))
    t3 = (max((1 + ma) / z2, z1 + (F(1, 2) - mb) / z2), max((1 + mb) / z1, z2 + (F(1, 2) - ma) / z1))
    t4 = (max((1 + 3 * ma) / z2, 2 * z1 - mb / z1), max((1 + 3 * mb) / z1, 2 * z2 - ma / z2))
    gam = 2 * PL(t1[0]) - 1 - 2 * ((1 - PL(t2[0])) + (1 - PL(t3[0])) + (1 - PL(t4[0])))
    K = ceil(ceil(mb / z1 * 4096) / q) * q          # m' <= K/4096 (rounded up to a multiple of q)
    mp2 = F(K * K, 4096**2)
    err = F(0)
    for lo, hi in (t1, t2, t3, t4):
        assert lo >= 0
        gi = floor(lo * TG)
        M = F(1, 2) if (crude or gi == 0) else Mb2(gi, K)
        err += eta_hi(lo, hi) / 3 + (hi / 2) * M
    return gam - 2 * mp2 * err


def cert_cell(z1, z2, kap, depth=0, maxdepth=6):
    """certify mu in [0,kap] on [z1,z2]; returns (ok, min_margin, nboxes)."""
    nmu = 10
    edges = [kap * j / nmu for j in range(nmu + 1)]
    ok, mn, nb = True, None, 0
    stack = [(z1, z2, a, b, 0) for a, b in zip(edges, edges[1:])]
    while stack:
        a1, a2, ma, mb, dp = stack.pop()
        v = box(a1, a2, ma, mb, crude=True)          # M <= 1/2 (L3)
        if v < 0:
            v = box(a1, a2, ma, mb, q=QK)
        if v < 0 and QK > 1:
            v = box(a1, a2, ma, mb, q=1)
        nb += 1
        if v >= 0:
            mn = v if mn is None or v < mn else mn
            continue
        if dp >= maxdepth:
            return False, v, nb
        zm, mm = (a1 + a2) / 2, (ma + mb) / 2
        stack += [(a1, zm, ma, mm, dp + 1), (zm, a2, ma, mm, dp + 1),
                  (a1, zm, mm, mb, dp + 1), (zm, a2, mm, mb, dp + 1)]
    return ok, mn, nb


def main():
    # args: list of cell indices j (cell [1/2 + j/512, 1/2 + (j+1)/512]) given as "a:b:step" ranges
    kap = F(5, 32)
    cells = set()
    for spec in sys.argv[1:]:
        a, b, s = (int(u) for u in spec.split(":"))
        cells.update(range(a, b, s))
    fails = 0
    worst = None
    for j in sorted(cells):
        z1 = F(1, 2) + F(j, 512)
        z2 = z1 + F(1, 512)
        ok, mn, nb = cert_cell(z1, z2, kap)
        print(j, z1, z2, "OK" if ok else "FAIL", float(mn), nb, flush=True)
        if not ok:
            fails += 1
        elif worst is None or mn < worst[0]:
            worst = (mn, j)
    print("cells", len(cells), "fails", fails, "worst", float(worst[0]) if worst else None,
          "at cell", worst[1] if worst else None)


if __name__ == "__main__":
    main()
