"""Auditor R4-G1a, Stage 3: independent exact checker for the n = 0 recursion of external_round4.md, Section 3.

Input: the dump produced by the instrumented COPY src/r4G1a_work/zero_inst.cpp (tree + accepted certificates).
Everything here is re-derived from the TEXT (document lines 92-203) and my Stage-1 proofs, not from zero.cpp:
integer/Fraction arithmetic only (numpy int64 with explicit magnitude bounds).

    python3 -m src.r4G1a_check tree  <dump>                 # tiling/induction check of the whole tree (T1-T6)
    python3 -m src.r4G1a_check quad  <dump> [step]          # re-verify quadratic certificates (every step-th), own scorer
    python3 -m src.r4G1a_check lin   <dump>                 # re-verify dumped piecewise-linear certificates
    python3 -m src.r4G1a_check sem   <dump> <seed> <step>   # semantic soundness of cell bounds vs true configurations
    python3 -m src.r4G1a_check pts   <dump> <seed> <nleaf>  # (S) at random real points for dumped PL certificates
"""
import random
import sys
from fractions import Fraction as Fr

import numpy as np

W = 256
D = 10 ** 8
E = 2 * W * W
RAY = (2 * W, 2 * W)


# ------------------------------------------------------------------ parsing
class Node:
    __slots__ = ("id", "parent", "m", "v", "d", "r", "status", "X", "cert", "F", "H", "extra", "children", "extra_mut")

    def __init__(self, t):
        self.id, self.parent, self.m = int(t[1]), int(t[2]), int(t[3])
        self.v = (int(t[4]), int(t[5]))
        self.d = (int(t[6]), int(t[7]))
        rr = [int(x) for x in t[8:]]
        self.r = [(rr[2 * i], rr[2 * i + 1]) for i in range(self.m)]
        assert len(rr) == 2 * self.m
        self.status = None
        self.X = None
        self.cert = None
        self.F = None
        self.H = None
        self.extra = None
        self.children = []


def load(path, skip_rows=False):
    nodes = {}
    with open(path) as fh:
        for line in fh:
            if skip_rows and line[0] in "FH":
                continue
            t = line.split()
            k = t[0]
            if k == "N":
                n = Node(t)
                nodes[n.id] = n
                if n.parent >= 0:
                    nodes[n.parent].children.append(n.id)
                continue
            n = nodes[int(t[1])]
            if k == "P":
                assert n.status is None
                n.status = "P"
                n.extra = int(t[2])
            elif k == "X":
                n.X = tuple(int(x) for x in t[2:])            # cap, V, T0..T3
            elif k == "C":
                assert n.status is None
                n.status = "C"
                n.extra = int(t[2])
            elif k in "QL":
                assert n.cert is None
                n.cert = (k,) + tuple(int(x) for x in t[2:])  # kind, cap, J, N, M, B, t|z
            elif k == "F":
                n.F = [int(x) for x in t[2:]]
            elif k == "H":
                n.H = [int(x) for x in t[2:]]
            elif k == "M":
                n.extra_mut = tuple(int(x) for x in t[2:])
            elif k == "A":
                assert n.status is None
                n.status = "A"
            elif k == "B":
                assert n.status is None
                n.status = "B"
                n.extra = (int(t[2]), int(t[3]))
            elif k == "S":
                assert n.status is None
                n.status = "S"
                n.extra = (int(t[2]), int(t[3]))
            else:
                raise ValueError(line)
    return nodes


# ------------------------------------------------------------------ text formulas (independent implementation)
def normalise(r):
    """Text l.126: lower bounds on later weights propagate to earlier ones, upper bounds the other way.
    Returns (ranges, empty?)."""
    r = [list(x) for x in r]
    for i in range(len(r) - 2, -1, -1):
        r[i][0] = max(r[i][0], r[i + 1][0])
    for i in range(1, len(r)):
        r[i][1] = min(r[i][1], r[i - 1][1])
    empty = any(lo > hi for lo, hi in r)
    return [tuple(x) for x in r], empty


def text_bounds(v, d, r):
    """Quantities of text l.128-148 for a normalised box. All exact.
    Returns dict with: empty (proved empty by MY criteria), V (W^2 U* numerator before floor), T (2W^2 tau_i),
    bmaxW (Fraction or None on the ray), cap_ok(c): whether integer c/W is a valid bound for every unpeeled step."""
    ray = d == RAY
    if ray:
        zmin2 = W * W
        dlo = 2 * W
        bmaxW = None
    else:
        lo, hi = d
        assert 0 <= lo <= hi <= W
        zmin2 = 0 if lo <= W <= hi else min((lo - W) ** 2, (hi - W) ** 2)
        pmax2 = max((lo - W) ** 2, (hi - W) ** 2)
        dlo = lo
        # b <= (v_hi + max(d-1)^2/2 - 1)/2 ; times W:
        bmaxW = Fr(2 * v[1] * W + pmax2 - 2 * W * W, 4 * W)
    V = v[1] * W - sum(lo * lo for lo, _ in r)
    rminus = max([lo for lo, _ in r], default=0)
    T1 = 2 * W * W
    T2 = max(2 * W * (W + 2 * rminus), 2 * W * v[0] + zmin2)
    T3 = max(T2 + 4 * W * dlo, 2 * W * v[0] + (W + dlo) ** 2)
    T4 = T2 + T3 - 2 * W * W
    # emptiness by my own criteria (exact):
    empty = False
    why = ""
    if V < 0:
        empty, why = True, "v_hi < sum lo^2"
    if bmaxW is not None and bmaxW < 0:
        empty, why = True, "b_max < 0"
    run = Fr(W) if bmaxW is None else min(Fr(W), bmaxW)        # sup of s_1 * W
    for lo, hi in r:
        if lo > run:
            empty, why = True, "lo_i > min(1, b_max, earlier upper ends)"
        run = min(run, Fr(hi))
    Veff = max(1, V)

    def cap_ok(c):
        # c/W bounds every unpeeled step if c >= run (ordering, b, 1) or c^2 >= W^2 U* (variance)
        return c >= run or c * c >= Veff

    return dict(empty=empty, why=why, V=V, Veff=Veff, T=(T1, T2, T3, T4), bmaxW=bmaxW, run=run, cap_ok=cap_ok)


# group membership straight from the table (positions a, b, r_1..r_m; sign vectors as tuples of +-1)
def in_group(m, sa, sb, sr):
    minus_r = [i for i, s in enumerate(sr) if s < 0]
    if m == 3:
        return sa > 0 and (sb < 0) + len(minus_r) == 1
    if m == 4:
        first4 = (sa < 0) + (sb < 0) + (sr[0] < 0) + (sr[1] < 0)
        single = first4 == 1 and sr[2] > 0 and sr[3] > 0
        last2 = sa > 0 and sb > 0 and sr[0] > 0 and sr[1] > 0 and sr[2] < 0 and sr[3] < 0
        return single or last2
    if m == 6:
        return (sa < 0) + (sb < 0) + len(minus_r) == 2
    if m == 8:
        return sa > 0 and (sb < 0) + len(minus_r) == 3
    return False


CAP = {3: 5, 4: 9, 6: 42, 8: 112}
import os
if os.environ.get("R4G1A_CAPS"):          # mutation switch for testing the checker itself, e.g. "6:41"
    for item in os.environ["R4G1A_CAPS"].split(","):
        k_, v_ = item.split(":")
        CAP[int(k_)] = int(v_)
    print("MUTATED CAPS IN CHECKER:", CAP)
_rows_cache = {}


def rows(m):
    """all 4C sign rows: arrays leader index k (0:++ ,1: b flipped, 2: a flipped, 3: both), sign matrix for r, group flag."""
    if m in _rows_cache:
        return _rows_cache[m]
    C = 1 << m
    ks, sgn, grp = [], [], []
    for k, (sa, sb) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
        for mask in range(C):
            sr = tuple(1 if (mask >> i) & 1 else -1 for i in range(m))
            ks.append(k)
            sgn.append(sr)
            grp.append(in_group(m, sa, sb, sr))
    out = (np.array(ks), np.array(sgn, dtype=np.int64).reshape(4 * C, m), np.array(grp, dtype=bool))
    _rows_cache[m] = out
    return out


def my_scores(r, T, J, N):
    """Integer H_0..H_N from the text (l.173), naive per-cell comparisons.
    q = tau - S_+ with denominator 2W^2: qn = T_k - 2W*S_+W. Win at +|y| possible on cell i iff (i+1)/J > q,
    i.e. E(i+1) > J qn; at -|y| iff -i/J > q, i.e. -E i > J qn."""
    m = len(r)
    C = 1 << m
    ks, sgn, grp = rows(m)
    up = np.array([hi for _, hi in r], dtype=np.int64)
    lo = np.array([l for l, _ in r], dtype=np.int64)
    if m:
        Splus = (np.where(sgn > 0, up[None, :], 0) - np.where(sgn < 0, lo[None, :], 0)).sum(axis=1)
    else:
        Splus = np.zeros(4, dtype=np.int64)
    Tk = np.array(T, dtype=np.int64)[ks]
    t = J * (Tk - 2 * W * Splus)                       # |t| < 32*(4e6+1.1e6) < 2^31
    cells = np.arange(N, dtype=np.int64)
    plus = (E * (cells[None, :] + 1)) > t[:, None]
    minus = (-E * cells[None, :]) > t[:, None]
    cnt = plus.astype(np.int64) + minus.astype(np.int64)
    ung = cnt[~grp].sum(axis=0)
    g = cnt[grp].sum(axis=0) if grp.any() else np.zeros(N, dtype=np.int64)
    if m in CAP:
        g = np.minimum(g, CAP[m])
    H = [int(x) * D for x in (ung + g - C)]
    H.append(3 * C * D)
    return H


# ------------------------------------------------------------------ tree check
def cmd_tree(path):
    nodes = load(path)
    print(f"nodes {len(nodes)}")
    # T1: starting boxes
    roots = sorted((n.v, n.d) for n in nodes.values() if n.parent < 0)
    expect = sorted(((i, i + 16), (d, d + 16) if d < W else RAY) for i in range(64, 2560, 16) for d in range(0, W + 1, 16))
    assert roots == expect, "roots differ"
    vs = sorted(set(v for v, _ in roots))
    assert vs[0][0] == 64 and vs[-1][1] == 2560 and all(vs[i][1] == vs[i + 1][0] for i in range(len(vs) - 1))
    ds = sorted(set(d for _, d in roots if d != RAY))
    assert ds[0][0] == 0 and ds[-1][1] == W and all(ds[i][1] == ds[i + 1][0] for i in range(len(ds) - 1))
    assert all(n.m == 0 for n in nodes.values() if n.parent < 0)
    print(f"T1 roots: {len(roots)} start boxes = [64,2560]/W in steps of 16 x ([0,256]/W in steps of 16 + ray): tile OK")
    stat = {}
    n_cap_checks = 0
    min_u = 10 ** 9
    tzero = 0
    smaller = 0
    maxdepth = 0
    for n in nodes.values():
        stat[n.status] = stat.get(n.status, 0) + 1
        assert n.status in ("P", "C", "A", "B", "S"), (n.id, n.status)
        assert n.m <= 8
        maxdepth = max(maxdepth, n.m)
        r, empty1 = normalise(n.r)
        for lo, hi in n.r:
            assert 0 <= lo and hi >= 1 and hi <= W, (n.id, n.r)       # raw intervals: positive upper ends
            min_u = min(min_u, hi)
        if n.status == "P" and n.extra == 1:
            assert empty1, n.id
            assert not n.children
            continue
        assert not empty1, n.id
        tb = text_bounds(n.v, n.d, r)
        if n.status == "P":
            assert n.extra == 2 and tb["empty"], (n.id, n.v, n.d, r, "pruned box not empty by my criteria")
            assert not n.children
            continue
        # non-pruned: the code's bounds line must agree with the text formulas (thresholds, variance)
        cap, V, T0, T1_, T2_, T3_ = n.X
        assert (T0, T1_, T2_, T3_) == tb["T"], (n.id, n.X, tb["T"])
        assert V == tb["Veff"], (n.id, V, tb["Veff"])
        assert cap >= 1 and tb["cap_ok"](cap), (n.id, cap, tb["run"], tb["Veff"])
        n_cap_checks += 1
        # the code's cap must also not be smaller than needed: (only validity matters; record if strictly smaller
        # than every valid bound -> would be UNSAFE; cap_ok already asserts validity)
        if n.status == "C":
            c = n.extra
            assert n.v[1] <= 896 and 10000 * c * c <= 1156 * n.v[0] * W, n.id
            # c must bound the largest step of the WHOLE residual
            if n.m:
                assert c == r[0][1], (n.id, c, r)
            else:
                assert c == cap
            assert not n.children and n.cert is None
        elif n.status == "A":
            assert n.cert is not None and n.cert[1] == cap, n.id          # certificate at the full cap
            assert not n.children
        elif n.status == "B":
            which, t = n.extra
            assert n.cert is None
            assert len(n.children) == 2
            c1, c2 = nodes[n.children[0]], nodes[n.children[1]]
            if which == -2:
                lo, hi = n.v
                assert lo <= t <= hi
                assert c1.v == (lo, t) and c2.v == (t, hi) and c1.d == c2.d == n.d and c1.r == c2.r == r
            elif which == -1:
                assert n.d != RAY
                lo, hi = n.d
                assert lo <= t <= hi
                assert c1.d == (lo, t) and c2.d == (t, hi) and c1.v == c2.v == n.v and c1.r == c2.r == r
            else:
                lo, hi = r[which]
                assert lo <= t <= hi
                r1 = list(r)
                r1[which] = (lo, t)
                r2 = list(r)
                r2[which] = (t, hi)
                assert c1.r == r1 and c2.r == r2 and c1.v == c2.v == n.v and c1.d == c2.d == n.d
        elif n.status == "S":
            t, pcap = n.extra
            assert pcap == cap
            assert n.m < 8
            if t > 0:
                assert n.cert is not None and n.cert[1] == t and t < cap, n.id
                smaller += 1
            else:
                assert n.cert is None
                tzero += 1
            ivs = []
            for cid in n.children:
                c = nodes[cid]
                assert c.v == n.v and c.d == n.d and c.m == n.m + 1 and c.r[:-1] == r, (n.id, cid)
                ivs.append(c.r[-1])
            ivs.sort()
            assert ivs and ivs[0][0] == t and ivs[-1][1] == cap, (n.id, ivs, t, cap)
            assert all(ivs[i][1] == ivs[i + 1][0] for i in range(len(ivs) - 1)), (n.id, ivs)
            assert all(lo < hi for lo, hi in ivs)
    print(f"T2-T6 statuses {stat}; max depth {maxdepth}; min raw upper end of a peeled interval {min_u};")
    print(f"   cap validity checks {n_cap_checks} (cap >= min(1, b_max, earlier upper ends) or cap^2 >= W^2 U*): all OK")
    print(f"   peel nodes with a smaller-cap certificate: {smaller}; with t = 0 (intervals down to 0): {tzero}")
    print("   every pruned box is empty by my own exact criteria; every bisection/peel covers its parent (closed, shared ends)")
    print("TREE OK")
    return 0


# ------------------------------------------------------------------ certificates
def check_common(n, kind):
    """Shared validity conditions of a certificate line against the text; returns (r, tb, cap, J, N, M, B, last)."""
    r, empty1 = normalise(n.r)
    assert not empty1
    tb = text_bounds(n.v, n.d, r)
    k, cap, J, N, M, B, last = n.cert
    assert k == kind
    assert J in (8, 16, 32)
    assert N >= 1
    assert B * W * W >= 2 * J * J * tb["Veff"] and B > 0          # V* = B/(2J^2) >= U* > 0
    assert M * W >= 2 * J * cap and M >= 1                        # M/J >= 2c'
    assert 1 <= cap <= n.X[0]
    return r, tb, cap, J, N, M, B, last


def cmd_quad(path, step=1):
    nodes = load(path)
    cnt = {}
    tested = 0
    worst_margin = None
    for n in nodes.values():
        if n.cert is None or n.cert[0] != "Q":
            continue
        cnt.setdefault(n.m, [0, 0])[0] += 1
        if cnt[n.m][0] % step and cnt[n.m][0] > 60:
            continue
        r, tb, cap, J, N, M, B, t = check_common(n, "Q")
        assert t >= 0
        H = my_scores(r, tb["T"], J, N)
        for i in range(N + 1):
            assert H[i] <= t * (2 * i * i - B), (n.id, i, H[i], t, B)
        cnt[n.m][1] += 1
        tested += 1
    print(f"quadratic certificates re-verified with own scorer: {tested}; by m (total, tested): "
          + ", ".join(f"m={m}:{c[0]}/{c[1]}" for m, c in sorted(cnt.items())))
    print("QUAD OK")
    return 0


def my_verify(N, M, B, H, F):
    """Corner tests exactly as derived in Stage 1 (G1.3/G1.12). Returns number of corner comparisons."""
    assert len(F) == N + 1 and len(H) == N + 1
    assert F[0] == 0
    G = []
    for i in range(N + 1):
        if i:
            assert F[i] >= F[i - 1]
        G.append(i * F[i] - H[i])
        assert G[i] >= 0, ("G<0", i)

    def f(k):
        return F[k] if k >= 0 else -F[-k]

    def g(j):                      # signed cell j = [j, j+1); j = -N-1 left exterior, j = N right exterior
        return G[j] if j >= 0 else G[-j - 1]

    def corners(j):
        if j == -N - 1:
            return (-N,)
        if j == N:
            return (N,)
        return (j, j + 1)
    count = 0
    for i in range(-N - 1, N + 1):
        for j in range(i, min(i + M, N) + 1):
            rhs = g(i) + g(j)
            for x in corners(i):
                for y in corners(j):
                    if 0 < y - x <= M:
                        assert B * (f(y) - f(x)) <= (y - x) * rhs, ("corner", i, j, x, y)
                        count += 1
    return count


def cmd_lin(path):
    nodes = load(path)
    cnt = {}
    tot = 0
    ncorn = 0
    for n in nodes.values():
        if n.cert is None or n.cert[0] != "L":
            continue
        cnt.setdefault(n.m, [0, 0])[0] += 1
        if n.F is None:
            continue
        r, tb, cap, J, N, M, B, z = check_common(n, "L")
        H = my_scores(r, tb["T"], J, N)
        assert H == n.H, (n.id, "H row differs from own scorer")
        assert max(n.F) <= 100 * D
        ncorn += my_verify(N, M, B, H, n.F)
        cnt[n.m][1] += 1
        tot += 1
    print(f"piecewise-linear certificates re-verified (own scorer == dumped H row, own corner tests): {tot}, "
          f"{ncorn} corner comparisons; by m (total, tested): "
          + ", ".join(f"m={m}:{c[0]}/{c[1]}" for m, c in sorted(cnt.items())))
    print("LIN OK")
    return 0


# ------------------------------------------------------------------ semantic soundness of cell bounds
def true_H_check(n, r, tb, J, N, H, rng, nconf):
    """Sample true configurations in the box (exact, on the grid 1/(W K)); check D*H_true(y) <= H_i on closed cells.
    Returns (#feasible configs tested, max over tested of D*H_true - H_i (<= 0 required))."""
    m = len(r)
    C = 1 << m
    K = 8
    Q = 4 * (W * K) ** 2                       # common denominator of a, b, r, T, y
    ray = n.d == RAY
    ks, sgn, grp = rows(m)
    sa = np.array([1, 1, -1, -1])[ks]
    sb = np.array([1, -1, 1, -1])[ks]
    done = 0
    worst = None
    for trial in range(nconf * 6):
        if done >= nconf:
            break
        mode = rng.randint(0, 3)
        # v, d in units 1/(W K)
        if mode == 0:
            v = n.v[0] * K
        elif mode == 1:
            v = n.v[1] * K
        else:
            v = rng.randint(n.v[0] * K, n.v[1] * K)
        if ray:
            d = 2 * W * K if rng.random() < 0.5 else rng.randint(2 * W * K, 5 * W * K)
        else:
            dm = rng.randint(0, 2)
            d = n.d[0] * K if dm == 0 else n.d[1] * K if dm == 1 else rng.randint(n.d[0] * K, n.d[1] * K)
        rs = []
        rm = rng.randint(0, 3)
        prev = None
        for lo, hi in r:
            x = hi * K if rm == 0 else lo * K if rm == 1 else rng.randint(lo * K, hi * K)
            if prev is not None:
                x = min(x, prev)
            rs.append(x)
            prev = x
        WK = W * K
        # b = (v + (d-1)^2/2 - 1)/2 : in units 1/Q with Q = 4 WK^2:  bQ = 2*v*WK + (d-WK)^2 - 2 WK^2
        bQ = 2 * v * WK + (d - WK) ** 2 - 2 * WK * WK
        rQ = [x * 4 * WK for x in rs]
        if rs and bQ < rQ[0]:
            continue                            # b >= r_1 violated: not a configuration
        if bQ < 0:
            continue
        # Var X = v - sum r^2 >= 0 : v*WK >= sum rs^2 (units 1/WK^2)
        if v * WK < sum(x * x for x in rs):
            continue
        aQ = bQ + d * 4 * WK
        TQ = Q + aQ + bQ
        # identity check (1+a+b)^2 = 2(a^2+b^2+v)
        assert TQ * TQ == 2 * (aQ * aQ + bQ * bQ + v * 4 * WK * Q)
        if m:
            u = sa * aQ + sb * bQ + sgn @ np.array(rQ, dtype=np.int64) - TQ
        else:
            u = sa * aQ + sb * bQ - TQ
        assert abs(int(TQ)) < 2 ** 50
        us = np.sort(u)
        # y = k/(2J), k = 0..2N+4 ; yQ = k*Q/(2J)
        kk = np.arange(0, 2 * N + 5, dtype=np.int64)
        yQ = kk * (Q // (2 * J))
        # N(y) = #{u + y > 0} = #{u > -y};  N(-y) = #{u > y}
        Np = len(us) - np.searchsorted(us, -yQ, side="right")
        Nm = len(us) - np.searchsorted(us, yQ, side="right")
        Ht = (Np + Nm - C) * D
        for k in range(len(kk)):
            cells = []
            if k % 2:
                cells = [(k - 1) // 2]
            else:
                cells = [k // 2 - 1, k // 2]
            for ci in cells:
                if ci < 0:
                    continue
                bound = H[ci] if ci < N else H[N]
                diff = int(Ht[k]) - bound
                if worst is None or diff > worst:
                    worst = diff
                if diff > 0:
                    return done, diff, (v, d, rs, k, ci)
        done += 1
    return done, worst, None


def cmd_sem(path, seed, step):
    nodes = load(path)
    rng = random.Random(seed)
    cnt = {}
    leaves = confs = 0
    tight = 0
    for n in nodes.values():
        if n.cert is None:
            continue
        key = (n.cert[0], n.m)
        cnt[key] = cnt.get(key, 0) + 1
        if cnt[key] % step and cnt[key] > 25:
            continue
        r, tb, cap, J, N, M, B, last = check_common(n, n.cert[0])
        H = my_scores(r, tb["T"], J, N)
        done, worst, bad = true_H_check(n, r, tb, J, N, H, rng, 4)
        if bad is not None:
            print("SEMANTIC VIOLATION node", n.id, "m", n.m, "box", n.v, n.d, r, "J,N", J, N, "excess", worst, "at", bad)
            return 1
        leaves += 1
        confs += done
        if worst == 0:
            tight += 1
    print(f"semantic test: {leaves} certified boxes (all m, both kinds; ray and finite d), {confs} exact true configurations "
          f"inside them, y on the half-mesh k/(2J) up to beyond the window: D*H_true(y) <= H_i on every closed cell;"
          f" boxes where the bound is attained (excess 0): {tight}")
    print("SEM OK")
    return 0


# ------------------------------------------------------------------ (S) at random real points for PL certificates
def cmd_pts(path, seed, nleaf):
    nodes = load(path)
    rng = random.Random(seed)
    cand = [n for n in nodes.values() if n.F is not None]
    rng.shuffle(cand)
    npts = 0
    for n in cand[:nleaf]:
        r, tb, cap, J, N, M, B, z = check_common(n, "L")
        F, H = n.F, n.H
        G = [i * F[i] - H[i] for i in range(N + 1)]

        def f(x):          # mesh units x (Fraction); value F-units
            s = 1 if x >= 0 else -1
            ax = abs(x)
            if ax >= N:
                return s * Fr(F[N])
            k = ax.numerator // ax.denominator
            return s * (F[k] + (ax - k) * (F[k + 1] - F[k]))

        def gl(x):         # lower bound for D*G at x from the cell(s) containing |x| (closed cells)
            ax = abs(x)
            if ax > N:
                return G[N]
            k = ax.numerator // ax.denominator
            c = [min(k, N)]
            if ax == k and k >= 1:
                c.append(k - 1)
            return max(G[i] for i in c)
        twoc = Fr(2 * J * cap, W)              # allowed separation 2c' in mesh units (<= M)
        for _ in range(150):
            den = rng.choice([1, 2, 3, 5, 7, 64])
            x = Fr(rng.randint(-(N + 3) * den, (N + 3) * den), den)
            sep = twoc * Fr(rng.randint(1, 1000), 1000) if rng.random() < 0.7 else twoc
            y = x + sep
            # (S) scaled: B (f(y)-f(x)) <= (y-x)(G(x)+G(y)) in the integer units of the corner test
            assert B * (f(y) - f(x)) <= (y - x) * (gl(x) + gl(y)), (n.id, x, y)
            npts += 1
    print(f"(S) with the certificate's f and closed-cell lower bounds at {npts} random rational points "
          f"(separations in (0, 2c'], incl. exterior points) for {min(nleaf, len(cand))} dumped PL certificates: all hold")
    print("PTS OK")
    return 0


def cmd_mut(path):
    """Dump from zero_mut (MUT=3): for each dumped PL certificate the C++ verify decisions on three corrupted variants
    (F[(N+1)/2] += D; F[j] += D/10 for j >= (N+1)/2; H[N/4] += D).  Compare with my_verify decisions."""
    nodes = load(path)
    agree = 0
    acc = [0, 0, 0]
    tot = 0
    for n in nodes.values():
        if n.F is None:
            continue
        r, tb, cap, J, N, M, B, z = check_common(n, "L")
        mine = []
        for kind in range(3):
            F2 = list(n.F)
            H2 = list(n.H)
            if kind == 0:
                F2[(N + 1) // 2] += D
            if kind == 1:
                for j in range((N + 1) // 2, N + 1):
                    F2[j] += D // 10
            if kind == 2:
                H2[N // 4] += D
            try:
                my_verify(N, M, B, H2, F2)
                mine.append(1)
            except AssertionError:
                mine.append(0)
        assert tuple(mine) == n.extra_mut, (n.id, mine, n.extra_mut)
        for k in range(3):
            acc[k] += mine[k]
        tot += 1
        agree += 3
    print(f"mutation agreement: {tot} dumped PL certificates x 3 corrupted variants: my verifier and the C++ verify agree on "
          f"all {agree} accept/reject decisions; still accepted by kind (F one value +D, F upper half +D/10, H one cell +D): {acc}")
    print("MUT OK")
    return 0


def cmd_e2e(path, seed, step):
    """End-to-end falsification of the analytic glue ((S) + grid + integer scaling + quadratic test).
    A certificate for a box proves MORE than (9): for the step function hbar(y) = min over the closed cells containing
    J|y| of H_i/D (H_N beyond the window), E hbar(X) <= 0 for EVERY Rademacher sum X with Var X <= V* = B/(2J^2)
    (quadratic: no step restriction; piecewise linear: all steps <= M/(2J)).  Test with adversarial X built from
    one or two step sizes (exact binomial laws, integer arithmetic), including the largest allowed steps, atoms on
    cell boundaries, X = 0.  (First version used Fractions and ran > 10 min; killed, rewritten.)"""
    from math import isqrt
    nodes = load(path)
    rng = random.Random(seed)
    cnt = {}
    ncert = nX = 0
    worst = None          # largest E hbar(X) / (C D) seen (must be <= 0)
    NMAX = 1500
    for n in nodes.values():
        if n.cert is None:
            continue
        key = (n.cert[0], n.m)
        cnt[key] = cnt.get(key, 0) + 1
        if cnt[key] % step and cnt[key] > 12:
            continue
        r, tb, cap, J, N, M, B, last = check_common(n, n.cert[0])
        H = my_scores(r, tb["T"], J, N)
        C = 1 << n.m
        kind = n.cert[0]
        # hb_in[k] = bound for |y| strictly inside cell k (k < N), hb_bd[k] = bound at the lattice point k
        Hin = H[:N] + [H[N]]
        Hbd = [H[0]] + [min(H[k - 1], H[k]) for k in range(1, N + 1)]

        def hb(num, den):                      # J|y| = num/den >= 0
            k, rem = divmod(num, den)
            if k >= N:
                return Hbd[N] if (k == N and rem == 0) else H[N]
            return Hbd[k] if rem == 0 else Hin[k]
        # step sizes in mesh units as (p, q); variance budget sum (J s)^2 <= B/2 ; PL: J s <= M/2
        cands = []
        if kind == "L":
            cands = [(M, 2), (999 * M, 2000), (M, 4), (1, 2), (1, 1), (1, 3)]
            cands = [(p_, q_) for p_, q_ in cands if 2 * p_ <= M * q_]
        else:
            big = isqrt(B * 500000)            # floor(1000*sqrt(B/2))
            cands = [(big, 1000), (big, 2000), (1, 1), (1, 2), (7, 3), (max(1, big // 1000), 1)]
        laws = []
        for p_, q_ in cands:
            n1max = (B * q_ * q_) // (2 * p_ * p_)            # n1 * p^2/q^2 <= B/2
            for n1 in sorted(set([min(n1max, NMAX), max(min(n1max, NMAX) - 1, 0), 0, 1, 2, 3])):
                if n1 <= n1max:
                    laws.append(((p_, q_, n1), None))
        for _ in range(3):
            p_, q_ = rng.choice(cands)
            n1max = (B * q_ * q_) // (2 * p_ * p_)
            n1 = rng.randint(0, min(24, n1max))
            p2, q2 = p_ * rng.randint(1, 99), q_ * 100
            # remaining budget: B/2 - n1 p^2/q^2
            remn = B * q_ * q_ - 2 * n1 * p_ * p_             # over 2 q^2
            n2 = min(40, (remn * q2 * q2) // (2 * q_ * q_ * p2 * p2))
            laws.append(((p_, q_, n1), (p2, q2, n2)))
        for (p_, q_, n1), second in laws:
            tot = 0
            if second is None:
                cb = 1
                for k in range(n1 + 1):
                    tot += cb * hb(p_ * abs(2 * k - n1), q_)
                    cb = cb * (n1 - k) // (k + 1)
                den_pow = n1
                assert n1 * p_ * p_ * 2 <= B * q_ * q_
            else:
                p2, q2, n2 = second
                assert 2 * (n1 * p_ * p_ * q2 * q2 + n2 * p2 * p2 * q_ * q_) <= B * q_ * q_ * q2 * q2
                c1 = 1
                for k in range(n1 + 1):
                    c2 = 1
                    for l in range(n2 + 1):
                        num = abs(p_ * (2 * k - n1) * q2 + p2 * (2 * l - n2) * q_)
                        tot += c1 * c2 * hb(num, q_ * q2)
                        c2 = c2 * (n2 - l) // (l + 1)
                    c1 = c1 * (n1 - k) // (k + 1)
                den_pow = n1 + n2
            if tot > 0:
                print("E2E VIOLATION node", n.id, kind, "m", n.m, "J,N,M,B", J, N, M, B, "X", (p_, q_, n1), second, "sum", tot)
                return 1
            rel = Fr(tot, (2 ** den_pow) * C * D)
            if worst is None or rel > worst[0]:
                worst = (rel, n.id, kind, (p_, q_, n1), second)
            nX += 1
        ncert += 1
    print(f"end-to-end: {ncert} certificates (both kinds, all m), {nX} exact Rademacher laws X (one/two step sizes, largest "
          f"allowed steps, variance up to V* (n <= {NMAX} equal steps), atoms on cell boundaries, X=0): E hbar(X) <= 0 in every case; "
          f"largest E hbar(X)/C = {float(worst[0]):.6g} at node {worst[1]} ({worst[2]}), X = {worst[3]} {worst[4]}")
    print("E2E OK")
    return 0


def cmd_params(path):
    """All certificate lines: parameter relations required by the proof (and the text's choice of N*)."""
    nodes = load(path, skip_rows=True)
    tot = 0
    for n in nodes.values():
        if n.cert is None:
            continue
        r, tb, cap, J, N, M, B, last = check_common(n, n.cert[0])
        assert N == (16 if n.v[1] > 896 else 6) * J and N <= 512
        assert M == -((-2 * J * cap) // W) and M <= 64            # M = ceil(2 J c')
        assert B == -((-2 * J * J * tb["Veff"]) // (W * W)) and B <= 20480
        tot += 1
    print(f"parameter relations (J in {{8,16,32}}, N* rule, M = ceil(2Jc'), B = ceil(2J^2U*), 1 <= cap <= box cap) hold for all {tot} certificate lines")
    print("PARAMS OK")
    return 0


def cmd_linall(path, mod=1, res=0):
    """Streaming re-verification of every dumped PL certificate with node id % mod == res."""
    nodes = load(path, skip_rows=True)
    cnt = {}
    tot = ncorn = 0
    curF = None
    with open(path) as fh:
        for line in fh:
            c0 = line[0]
            if c0 == "F":
                t = line.split()
                nid = int(t[1])
                curF = (nid, [int(x) for x in t[2:]]) if nid % mod == res else None
            elif c0 == "H":
                if curF is None:
                    continue
                t = line.split()
                nid = int(t[1])
                assert nid == curF[0]
                Hd = [int(x) for x in t[2:]]
                n = nodes[nid]
                r, tb, cap, J, N, M, B, z = check_common(n, "L")
                H = my_scores(r, tb["T"], J, N)
                assert H == Hd, (nid, "H row differs from own scorer")
                assert max(curF[1]) <= 100 * D
                ncorn += my_verify(N, M, B, H, curF[1])
                cnt[n.m] = cnt.get(n.m, 0) + 1
                tot += 1
                curF = None
    nL = sum(1 for n in nodes.values() if n.cert is not None and n.cert[0] == "L")
    print(f"PL certificates in dump: {nL}; re-verified in this pass (id % {mod} == {res}): {tot}, {ncorn} corner comparisons; by m: "
          + ", ".join(f"m={m}:{c}" for m, c in sorted(cnt.items())))
    print("LINALL OK")
    return 0


def main():
    cmd = sys.argv[1]
    path = sys.argv[2]
    args = [int(x) for x in sys.argv[3:]]
    fn = {"tree": cmd_tree, "quad": cmd_quad, "lin": cmd_lin, "sem": cmd_sem, "pts": cmd_pts, "mut": cmd_mut, "e2e": cmd_e2e, "params": cmd_params, "linall": cmd_linall}[cmd]
    sys.exit(fn(path, *args))


if __name__ == "__main__":
    main()
