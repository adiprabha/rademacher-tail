"""Auditor S (Phase 5 Task 2): blind exact checks for statements A, B, C.

    python3 -m src.audS_blind A      # fake laws vs (i-a), (i-b), (ii)
    python3 -m src.audS_blind M N E  # Lemma M on integer lists, entries <= E, length <= N
    python3 -m src.audS_blind ENT NMAX  # ENT, equal weights n <= NMAX plus small mixed lists

Exact Fraction arithmetic only. Logs are bracketed by rational bounds.
"""
import itertools
import sys
from fractions import Fraction as F
from math import comb, isqrt

# ---------------------------------------------------------------- laws
# A law is a dict {|value| (Fraction): probability}; the signed law splits
# each nonzero atom symmetrically.


def var(law):
    return sum(p * v * v for v, p in law.items())


def peel(law_abs, m):
    """|m*eps + R'| law from |R'| law (R' symmetric, eps independent)."""
    out = {}
    for v, p in law_abs.items():
        if v == 0:
            out[abs(m)] = out.get(abs(m), 0) + p
            continue
        for w in (v + m, abs(v - m)):
            out[w] = out.get(w, 0) + p / 2
    return out


def signed(law_abs):
    out = {}
    for v, p in law_abs.items():
        if v == 0:
            out[F(0)] = out.get(F(0), 0) + p
        else:
            out[v] = out.get(v, 0) + p / 2
            out[-v] = out.get(-v, 0) + p / 2
    return out


def check_A(name, law_abs):
    """Y = R/sigma with sigma^2 = Var R.  All comparisons use squares (y^2 = v^2/s2)."""
    assert sum(law_abs.values()) == 1, name
    assert all(p > 0 for p in law_abs.values()), name
    s2 = var(law_abs)
    y2 = {v * v / s2: p for v, p in law_abs.items()}  # law of Y^2 (Y >= 0 part doubled)
    EY2 = sum(k * p for k, p in y2.items())
    assert EY2 == 1
    lev = sorted(set([F(0)] + list(y2)))
    # (i-a) p=2 and p=4, all a<=b in atom levels (sup over levels is attained there:
    # a^p P(|Y|>=a) is increasing on each (prev atom, atom]).
    worst_ia = {}
    for p in (2, 4):
        best = None
        for A2, B2 in itertools.combinations_with_replacement(lev, 2):
            lhs = (A2 ** (p // 2)) * sum(q for k, q in y2.items() if k >= A2) + \
                  (B2 ** (p // 2) - A2 ** (p // 2)) * sum(q for k, q in y2.items() if k >= B2)
            rhs = sum(q * k ** (p // 2) for k, q in y2.items())
            sl = rhs - lhs
            assert sl >= 0, (name, p, A2, B2, sl)
            if best is None or sl < best[0]:
                best = (sl, A2, B2)
        worst_ia[p] = best
    # (i-b): sum_k P(Y >= sqrt k) = sum_{y>0} P(Y=y) floor(y^2) = (1/2) sum_{|y|>0} floor
    ib = sum(q * (k.numerator // k.denominator) for k, q in y2.items() if k > 0) / 2
    assert ib <= F(1, 2), (name, ib)
    # (ii): signed law of Y on [0, inf), expressed via Y^2 levels.
    pos = {k: (q if k == 0 else q / 2) for k, q in y2.items()}   # P(Y = sqrt k), k=y^2
    # closed-form inf LHS - sup RHS (derived in memo): (1/2)P(Y=0)+E[(1-Y^2)1{0<Y<=1}]
    #   - E[(Y^2-1)1{Y>1}] = (1 - E Y^2)/2 = 0 at unit variance.
    infL = pos.get(F(0), F(0)) / 2 + sum(q * (1 - k) for k, q in pos.items() if 0 < k <= 1)
    supR = sum(q * (k - 1) for k, q in pos.items() if k > 1)
    margin = infL - supR
    assert margin == (1 - EY2) / 2 == 0
    # concrete finite level choices: c^2-levels = {0} u atoms in (0,1] u {1} (+ optional
    # midpoints), d^2-levels = {1} u atoms > 1 (+ optional midpoints).  Check both RHS.
    def bracket(lo, hi):  # P(Y in <lo,hi>) with half endpoints, in Y^2 coordinates
        s = sum(q for k, q in pos.items() if lo < k < hi)
        if lo == hi:
            return pos.get(lo, F(0))
        return s + (pos.get(lo, F(0)) + pos.get(hi, F(0))) / 2

    def tail_ge(d2):
        return sum(q for k, q in pos.items() if k >= d2)

    cat = [k for k in pos if 0 < k < 1]
    dat = [k for k in pos if k > 1]
    worst_ii = None
    variants = 0
    for cmid in (False, True):
        for dmid in (False, True):
            cs = sorted(set([F(0), F(1)] + cat))
            if cmid:
                cs = sorted(set(cs + [(u + w) / 2 for u, w in zip(cs, cs[1:])]))
            ds = sorted(set([F(1)] + dat))
            if dmid:
                ds = sorted(set(ds + [(u + w) / 2 for u, w in zip(ds, ds[1:])] + [ds[-1] + 1]))
            # all subsets of interior levels (small) -> exhaustive over these finite menus
            ci, di = cs[1:-1], ds[1:]
            for rc in range(len(ci) + 1):
                for csub in itertools.combinations(ci, rc):
                    c = [F(0)] + list(csub) + [F(1)]
                    L = sum((1 - c[i]) * bracket(c[i], c[i + 1]) for i in range(len(c) - 1))
                    for rd in range(len(di) + 1):
                        for dsub in itertools.combinations(di, rd):
                            d = [F(1)] + list(dsub)
                            R1 = sum((d[i] - d[i - 1]) * tail_ge(d[i]) for i in range(1, len(d)))
                            R2 = 0
                            for i in range(1, len(d)):
                                hi = d[i + 1] if i + 1 < len(d) else None
                                if hi is None:
                                    s = sum(q for k, q in pos.items() if k > d[i]) + pos.get(d[i], F(0)) / 2
                                else:
                                    s = bracket(d[i], hi)
                                R2 += (d[i] - 1) * s
                            variants += 1
                            sl = L - max(R1, R2)
                            assert sl >= margin, (name, c, d, sl)
                            if worst_ii is None or sl < worst_ii[0]:
                                worst_ii = (sl, c, d)
    print(f"{name}: Var={s2} EY^2={EY2} atoms(Y^2)={sorted(y2)}")
    print(f"  (i-a) min slack p=2: {worst_ia[2][0]} at (a^2,b^2)=({worst_ia[2][1]},{worst_ia[2][2]}); "
          f"p=4: {worst_ia[4][0]}")
    print(f"  (i-b) sum = {ib} <= 1/2, slack {F(1, 2) - ib}")
    print(f"  (ii) inf LHS = {infL}, sup RHS = {supR}, margin {margin}; finite menus {variants}, "
          f"min finite slack {worst_ii[0]}")


def run_A():
    f = F
    laws = {}
    # C-0015: |R| in {0,7/10,9/10,21/10} w.p. 1/4,1/4,15/32,1/32 (memos/duality.md l.17)
    laws["C-0015 R"] = {f(0): f(1, 4), f(7, 10): f(1, 4), f(9, 10): f(15, 32), f(21, 10): f(1, 32)}
    # C-0022: R' = {11/20: 461/840, 31/20: 379/840}; R = (1/2)eps + R'
    rp = {f(11, 20): f(461, 840), f(31, 20): f(379, 840)}
    laws["C-0022 R'"] = rp
    laws["C-0022 R"] = peel(rp, f(1, 2))
    # C-0028: |R3| in {0,2}, P(2)=23/100
    laws["C-0028 R3"] = {f(0): f(77, 100), f(2): f(23, 100)}
    # C-0033: |R'| = 251/1000, 1751/1000, 13/4 ; R = (3/4)eps + R'
    p1 = f(824826677641, 1496693698500)
    p3 = f(3517, 996799)
    rp = {f(251, 1000): p1, f(1751, 1000): 1 - p1 - p3, f(13, 4): p3}
    assert var(rp) == f(23, 16), var(rp)
    laws["C-0033 R'"] = rp
    laws["C-0033 R"] = peel(rp, f(3, 4))
    assert var(laws["C-0033 R"]) == 2
    assert var(laws["C-0022 R"]) == f(3, 2) and var(laws["C-0015 R"]) == f(16, 25)
    assert var(laws["C-0028 R3"]) == f(23, 25)
    for k, v in laws.items():
        check_A(k, v)


# ---------------------------------------------------------------- Lemma M
def dist(ws):
    d = {0: 1}
    for w in ws:
        nd = {}
        for s, c in d.items():
            nd[s + w] = nd.get(s + w, 0) + c
            nd[s - w] = nd.get(s - w, 0) + c
        d = nd
    return d, 2 ** len(ws)


def dfact(k):
    r = 1
    for j in range(1, 2 * k, 2):
        r *= j
    return r


def run_M(N, E):
    worst = {}
    cnt = 0
    for n in range(1, N + 1):
        for ws in itertools.combinations_with_replacement(range(1, E + 1), n):
            d, tot = dist(ws)
            q = sum(w * w for w in ws)
            for k in range(1, 7):
                m = F(sum(c * s ** (2 * k) for s, c in d.items()), tot)
                b = dfact(k) * q ** k
                assert m <= b, (ws, k)
                r = m / b
                if k not in worst or r > worst[k][0]:
                    worst[k] = (r, ws)
                cnt += 1
    print(f"Lemma M: {cnt} checks (n<= {N}, entries 1..{E}, k=1..6), 0 violations")
    for k in sorted(worst):
        print(f"  k={k}: max ratio {float(worst[k][0]):.6f} at {worst[k][1]}")


# ---------------------------------------------------------------- ENT
LOG_TERMS = 60


def atanh2_bounds(z):
    """bounds for 2*atanh(z), 0 <= z <= 1/3 (rational)."""
    s = F(0)
    zp = z
    z2 = z * z
    for k in range(LOG_TERMS):
        s += zp / (2 * k + 1)
        zp *= z2
    tail = zp / ((2 * LOG_TERMS + 1) * (1 - z2))
    return 2 * s, 2 * (s + tail)


L2 = atanh2_bounds(F(1, 3))  # log 2


def log_bounds(r):
    """rational lo <= log r <= hi for rational r > 0."""
    r = F(r)
    assert r > 0
    e = 0
    while r >= 2:
        r /= 2
        e += 1
    while r < 1:
        r *= 2
        e -= 1
    lo, hi = atanh2_bounds((r - 1) / (r + 1))   # r in [1,2) -> z in [0,1/3)
    if e >= 0:
        return lo + e * L2[0], hi + e * L2[1]
    return lo + e * L2[1], hi + e * L2[0]


# Euler gamma: 0.57721566490153286060651209... (standard constant; bracket width 1e-20)
GAM = (F(57721566490153286060, 10 ** 20), F(57721566490153286061, 10 ** 20))
CONST = (2 - GAM[1] - L2[1], 2 - GAM[0] - L2[0])   # 2 - gamma - log 2


def ent_bounds(ws):
    """bounds on E[S^2 log(S^2/q)] / q for integer weights."""
    d, tot = dist(ws)
    q = sum(w * w for w in ws)
    lo = hi = F(0)
    for s, c in d.items():
        if s == 0:
            continue
        a, b = log_bounds(F(s * s, q))
        wt = F(c * s * s, tot * q)
        lo += wt * a
        hi += wt * b
    return lo, hi


def run_ENT(NMAX):
    print(f"constant 2-gamma-log2 in [{float(CONST[0]):.15f}, {float(CONST[1]):.15f}]")
    prev = None
    mono = True
    for n in range(1, NMAX + 1):
        # equal weights: closed form via binomial
        lo = hi = F(0)
        for k in range(n + 1):
            j = n - 2 * k
            if j == 0:
                continue
            a, b = log_bounds(F(j * j, n))
            wt = F(comb(n, k) * j * j, 2 ** n * n)
            lo += wt * a
            hi += wt * b
        assert hi < CONST[0], n
        gap_lo = CONST[0] - hi
        if prev is not None and not (hi < prev):
            mono = False
        prev = hi
        if n <= 12 or n % 10 == 0 or n == NMAX:
            print(f"  n={n}: E/q in [{float(lo):.12f},{float(hi):.12f}], gap >= {float(gap_lo):.3e}, n*gap ~ {float(n*gap_lo):.4f}")
    print(f"  equal weights n=1..{NMAX}: all strictly below the constant; upper brackets strictly increasing in n: {mono}")
    # mixed lists
    worst = None
    cnt = 0
    for n in range(1, 8):
        for ws in itertools.combinations_with_replacement(range(1, 6), n):
            lo, hi = ent_bounds(ws)
            assert hi < CONST[0], ws
            cnt += 1
            if worst is None or hi > worst[0]:
                worst = (hi, ws)
    for ws in [(1,) * 20 + (2,), (1,) * 30 + (3,), (1,) * 24 + (2,) * 3, (2,) * 10 + (1,) * 10]:
        lo, hi = ent_bounds(ws)
        assert hi < CONST[0], ws
        cnt += 1
        if hi > worst[0]:
            worst = (hi, ws)
    print(f"  mixed lists: {cnt} vectors (n<=7 entries<=5 + 4 long), 0 violations; max upper bracket {float(worst[0]):.12f} at {worst[1]}")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "A":
        run_A()
    elif mode == "M":
        run_M(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "ENT":
        run_ENT(int(sys.argv[2]))
