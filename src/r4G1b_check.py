"""Auditor R4-G1b, Stage 3: independent exact checker for the recursion tree of zero.cpp (n = 0).

Input: the tree dump written by src/r4G1b_work/zero_instr (an instrumented COPY of src/ext_round4/zero.cpp;
logic unchanged, one line per cover() call, plus sampled F arrays).
Everything here is written from the TEXT of memos/external_round4.md sections 2-3 and my own Stage-1 derivations
(memos/audit_r4_G1b.md), not transcribed from zero.cpp: thresholds tau_i, U*, b-bound, groups and caps, cell
tests, quadratic test, corner tests (my own enumeration of the needed cell pairs), exact emptiness criterion.
All decisions are exact (Python ints / Fractions; numpy int64 only after magnitude asserts).

    python3 -m src.r4G1b_check tree <tree.out>                 # structure / exhaustiveness induction, every node
    python3 -m src.r4G1b_check leaves <tree.out> <mod> <res>   # re-verify certificates of leaves with id % mod == res
    python3 -m src.r4G1b_check trace <tree.out> <seed> <n>     # trace real configurations through the tree
"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from math import isqrt

import numpy as np

W = 256
D = 10 ** 8


# ----------------------------------------------------------------------------------------------- parsing
def parse(path):
    nodes = {}
    fs = {}
    with open(path) as fh:
        for line in fh:
            if line[0] == 'N':
                left, right = line.split('|')
                a = left.split()
                b = [int(x) for x in right.split()]
                nid, par, act = int(a[1]), int(a[2]), a[3]
                ex = [int(x) for x in a[4:8]]
                m = b[4]
                r = [(b[5 + 2 * i], b[6 + 2 * i]) for i in range(m)]
                assert len(b) == 5 + 2 * m
                nodes[nid] = (par, act, ex, (b[0], b[1], b[2], b[3], r))
            elif line[0] == 'F':
                a = line.split()
                fid = int(a[1])
                fs[fid] = (int(a[2]), int(a[3]), int(a[4]), int(a[5]), int(a[6]), [int(x) for x in a[7:]])
    return nodes, fs


# ----------------------------------------------------------------------------------------------- my own box logic
def my_sort(r):
    """ordering closure for r_1 >= r_2 >= ... : returns (L, U) or None if some L_i > U_i."""
    m = len(r)
    L = [x[0] for x in r]
    U = [x[1] for x in r]
    for i in range(m - 2, -1, -1):
        L[i] = max(L[i], L[i + 1])
    for i in range(1, m):
        U[i] = min(U[i], U[i - 1])
    for i in range(m):
        if L[i] > U[i]:
            return None
    return L, U


def is_ray(box):
    return box[2] == 2 * W and box[3] == 2 * W


def dsq(box):
    """exact (min, max) of (d-1)^2 over the d-range; max = None on the ray."""
    if is_ray(box):
        return Fr(1), None
    dl, du = Fr(box[2], W), Fr(box[3], W)
    mx = max((dl - 1) ** 2, (du - 1) ** 2)
    mn = Fr(0) if dl <= 1 <= du else min((dl - 1) ** 2, (du - 1) ** 2)
    return mn, mx


def exact_empty(box):
    """True iff NO admissible configuration lies in the box (criterion derived in the memo, section 4a)."""
    s = my_sort(box[4])
    if s is None:
        return True, 'order'
    L, U = s
    vhi = Fr(box[1], W)
    if sum(Fr(x, W) ** 2 for x in L) > vhi:
        return True, 'variance'
    if L and L[0] > W:
        return True, 'step>1'
    mn, mx = dsq(box)
    if mx is not None:
        bmax = (vhi + mx / 2 - 1) / 2
        need = Fr(L[0], W) if L else Fr(0)
        if bmax < need:
            return True, 'b<r1'
    return False, ''


def my_bounds(box):
    """tau (Fractions), U*, raw U, linear bound on unpeeled steps (Fraction), from the text / Stage 1."""
    s = my_sort(box[4])
    assert s is not None
    L, U = s
    vlo, vhi = Fr(box[0], W), Fr(box[1], W)
    mn, mx = dsq(box)
    dlo = Fr(2) if is_ray(box) else Fr(box[2], W)
    rminus = Fr(max(L), W) if L else Fr(0)
    t1 = Fr(1)
    t2 = max(1 + 2 * rminus, vlo + mn / 2)
    t3 = max(t2 + 2 * dlo, vlo + (1 + dlo) ** 2 / 2)
    t4 = t2 + t3 - 1
    Uraw = vhi - sum(Fr(x, W) ** 2 for x in L)
    Ustar = max(Fr(1, W * W), Uraw)
    lin = Fr(1)
    if mx is not None:
        lin = min(lin, (vhi + mx / 2 - 1) / 2)
    for u in U:
        lin = min(lin, Fr(u, W))
    return dict(L=L, U=U, tau=(t1, t2, t3, t4), Ustar=Ustar, Uraw=Uraw, lin=lin, vlo=vlo, vhi=vhi)


def cap_is_valid(mb, cap):
    """the code's integer cap (mesh units) bounds every unpeeled step: step <= lin and step^2 <= U*."""
    c = Fr(cap, W)
    return c >= mb['lin'] or c * c >= mb['Ustar']


_rows_cache = {}


def rows_for(m):
    """sign rows (leaders a,b then r_1..r_m), leader class index, group flag — group table from the text."""
    if m in _rows_cache:
        return _rows_cache[m]
    S = []
    lead = []
    grp = []
    for sa, sb in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        k = {(1, 1): 0, (1, -1): 1, (-1, 1): 2, (-1, -1): 3}[(sa, sb)]
        for s in itertools.product((1, -1), repeat=m):
            e = (sa, sb) + s
            g = False
            if m == 3:
                g = sa == 1 and sum(1 for x in e[1:] if x < 0) == 1
            elif m == 4:
                g = (sum(1 for x in e[:4] if x < 0) == 1 and e[4] == 1 and e[5] == 1) or \
                    (all(x == 1 for x in e[:4]) and e[4] == -1 and e[5] == -1)
            elif m == 6:
                g = sum(1 for x in e if x < 0) == 2
            elif m == 8:
                g = sa == 1 and sum(1 for x in e[1:] if x < 0) == 3
            S.append(s)
            lead.append(k)
            grp.append(g)
    S = np.array(S, dtype=np.int64).reshape(len(lead), m)
    out = (S, np.array(lead), np.array(grp, dtype=bool))
    ng = int(out[2].sum())
    assert ng == {3: 4, 4: 5, 6: 28, 8: 84}.get(m, 0)
    _rows_cache[m] = out
    return out


CAPS = {3: 5, 4: 9, 6: 42, 8: 112}


def my_H(mb, J, N):
    """H_i (0<=i<N) upper bound of D*H(y) on the closed cell i <= J|y| <= i+1; H_N = 3 C D."""
    L, U = mb['L'], mb['U']
    m = len(L)
    C = 1 << m
    S, lead, grp = rows_for(m)
    E = 2 * W * W
    tauE = []
    for t in mb['tau']:
        x = t * E
        assert x.denominator == 1
        tauE.append(int(x))
    tauE = np.array(tauE, dtype=np.int64)
    if m:
        Sp = np.where(S > 0, np.array(U, dtype=np.int64)[None, :], -np.array(L, dtype=np.int64)[None, :]).sum(axis=1)
    else:
        Sp = np.zeros(4, dtype=np.int64)
    tq = J * (tauE[lead] - 2 * W * Sp)          # = J * E * q   (exact integers, |.| < 2^40)
    cells = np.arange(N, dtype=np.int64)
    plus = (E * (cells + 1))[None, :] > tq[:, None]        # (i+1)/J > q
    minus = (-E * cells)[None, :] > tq[:, None]            # -i/J > q
    cnt = plus.astype(np.int64) + minus.astype(np.int64)
    free = cnt[~grp].sum(axis=0)
    if grp.any():
        g = np.minimum(cnt[grp].sum(axis=0), CAPS[m])
    else:
        g = 0
    H = (free + g - C) * D
    H = [int(x) for x in H] + [3 * C * D]
    return H


def my_quadratic(H, N, B, t):
    if t < 0:
        return False
    return all(H[i] <= t * (2 * i * i - B) for i in range(N + 1))


def my_pl(H, N, M, B, F):
    """my own enumeration of the corner tests needed for (S) (memo 3.3)."""
    if len(F) != N + 1 or F[0] != 0:
        return False
    if any(F[i] < F[i - 1] for i in range(1, N + 1)):
        return False
    G = [i * F[i] - H[i] for i in range(N + 1)]
    if min(G) < 0:
        return False
    assert max(F) <= 10 ** 11 and max(G) < 10 ** 14 and B <= 20480 and M <= 64
    f = np.array([-F[-x] if x < 0 else F[x] for x in range(-N, N + 1)], dtype=np.int64)      # index x+N
    g = np.array([G[max(i, -i - 1)] for i in range(-N - 1, N + 1)], dtype=np.int64)          # index i+N+1
    for k in range(1, M + 1):
        if k > 2 * N:
            break
        X = np.arange(-N, N - k + 1)
        Y = X + k
        dF = f[Y + N] - f[X + N]
        gXl, gXr = g[X - 1 + N + 1], g[X + N + 1]
        gYl, gYr = g[Y - 1 + N + 1], g[Y + N + 1]
        if k < M:
            rhs = np.minimum(gXl, gXr) + np.minimum(gYl, gYr)
        else:
            rhs = np.minimum(np.minimum(gXr + gYl, gXr + gYr), gXl + gYl)
        if (B * dF > k * rhs).any():
            return False
    return True


def cert_params(mb, cap, J):
    N = (16 if mb['vhi'] > Fr(7, 2) else 6) * J
    x = Fr(2 * J * cap, W)
    M = -(-x.numerator // x.denominator)
    y = 2 * J * J * mb['Ustar']
    B = -(-y.numerator // y.denominator)
    return N, M, B


def check_cert(box, cap, kind, J, tval, Frec):
    """returns 'ok', 'bad' or 'nof' (PL leaf whose F was not sampled)."""
    mb = my_bounds(box)
    N, M, B = cert_params(mb, cap, J)
    if kind == 1:
        H = my_H(mb, J, N)
        return 'ok' if my_quadratic(H, N, B, tval) else 'bad'
    if Frec is None:
        return 'nof'
    fJ, fN, fM, fB, fcap, F = Frec
    if (fJ, fN, fM, fB, fcap) != (J, N, M, B, cap):
        return 'bad'
    H = my_H(mb, J, N)
    return 'ok' if my_pl(H, N, M, B, F) else 'bad'


# ----------------------------------------------------------------------------------------------- tree check
def children_of(nodes):
    ch = {}
    for nid, (par, act, ex, box) in nodes.items():
        ch.setdefault(par, []).append(nid)
    for k in ch:
        ch[k].sort()
    return ch


def tree_check(path):
    nodes, fs = parse(path)
    ch = children_of(nodes)
    print("nodes", len(nodes), "F records", len(fs))
    acts = {}
    bad = []
    # roots
    roots = ch.get(0, [])
    vset = sorted(set((nodes[r][3][0], nodes[r][3][1]) for r in roots))
    dset = sorted(set((nodes[r][3][2], nodes[r][3][3]) for r in roots))
    assert all(nodes[r][3][4] == [] for r in roots)
    assert vset[0][0] == 64 and vset[-1][1] == 2560 and all(vset[i][1] == vset[i + 1][0] for i in range(len(vset) - 1))
    fin = [x for x in dset if x != (512, 512)]
    assert (512, 512) in dset and fin[0][0] == 0 and fin[-1][1] == 256 and all(fin[i][1] == fin[i + 1][0] for i in range(len(fin) - 1))
    assert len(roots) == len(vset) * len(dset) and len(set((nodes[r][3][0], nodes[r][3][2]) for r in roots)) == len(roots)
    print("roots:", len(roots), "v-intervals", len(vset), "[%d,%d]/W" % (vset[0][0], vset[-1][1]),
          "d-intervals", len(fin), "[%d,%d]/W + ray" % (fin[0][0], fin[-1][1]), "-> product cover OK")
    stats = dict(empty_not_pruned=0, cf=0, cap_checked=0, peel_small=0)
    prune_reason = {}
    depth_hist = {}
    for nid, (par, act, ex, box) in nodes.items():
        acts[act] = acts.get(act, 0) + 1
        m = len(box[4])
        depth_hist[m] = depth_hist.get(m, 0) + 1
        kids = ch.get(nid, [])
        emp, why = exact_empty(box)
        if act in ('PS', 'PB'):
            if not emp:
                bad.append((nid, 'pruned box is NOT empty', box))
            prune_reason[(act, why)] = prune_reason.get((act, why), 0) + 1
            if kids:
                bad.append((nid, 'pruned node has children'))
            continue
        if emp:
            stats['empty_not_pruned'] += 1
            # an empty box that is not pruned is harmless; my_bounds may not be meaningful — skip the rest
            if my_sort(box[4]) is None:
                bad.append((nid, 'order-inconsistent box not pruned'))
                continue
        mb = my_bounds(box)
        L, U = mb['L'], mb['U']
        if act == 'CF':
            c, pcap = ex[0], ex[1]
            stats['cf'] += 1
            if kids:
                bad.append((nid, 'CF node has children'))
            # c must bound the largest step of the WHOLE residual
            if m:
                okc = c >= U[0]
            else:
                okc = cap_is_valid(mb, c)
            trig = mb['vhi'] <= Fr(7, 2) and 10000 * Fr(c, W) ** 2 <= 1156 * mb['vlo']
            # consequences used by Section 6
            cs2 = Fr(c, W) ** 2 / mb['vlo']            # (c_*)^2 upper bound
            if not (okc and trig and cs2 <= Fr(17, 50) ** 2 and Fr(1) / mb['vhi'] >= Fr(2, 7) and Fr(2, 7) > Fr(7, 20) ** 2):
                bad.append((nid, 'conditional trigger not justified', box, c))
            continue
        if act in ('DQ', 'DL'):
            pcap = ex[0]
            if kids:
                bad.append((nid, 'leaf has children'))
            if not cap_is_valid(mb, pcap):
                bad.append((nid, 'cap does not bound unpeeled steps', box, pcap))
            if Fr(ex[3], W * W) < mb['Ustar']:
                bad.append((nid, 'V below U*', box))
            stats['cap_checked'] += 1
            continue
        if act == 'BI':
            which, t = ex[0], ex[1]
            if len(kids) != 2:
                bad.append((nid, 'bisect without 2 children'))
                continue
            sr = list(zip(L, U))
            exp = []
            for half in (0, 1):
                v = [box[0], box[1]]
                d = [box[2], box[3]]
                r = list(sr)
                if which == -1:
                    lo, hi = v
                    v = [lo, t] if half == 0 else [t, hi]
                elif which == -2:
                    lo, hi = d
                    if is_ray(box):
                        bad.append((nid, 'bisect of ray'))
                    d = [lo, t] if half == 0 else [t, hi]
                else:
                    lo, hi = r[which]
                    r[which] = (lo, t) if half == 0 else (t, hi)
                if not (lo < t < hi):
                    bad.append((nid, 'bisection point not interior', lo, t, hi))
                exp.append((v[0], v[1], d[0], d[1], r))
            got = [nodes[k][3] for k in kids]
            if got != exp:
                bad.append((nid, 'bisect children do not tile parent', exp, got))
            continue
        if act == 'PE':
            t, pcap, kj, tval = ex
            if not cap_is_valid(mb, pcap):
                bad.append((nid, 'peel: cap does not bound next step', box, pcap))
            if not (0 <= t < pcap):
                bad.append((nid, 'peel: bad t'))
            sr = list(zip(L, U))
            ivs = []
            for k in kids:
                kb = nodes[k][3]
                if (kb[0], kb[1], kb[2], kb[3]) != box[:4] or kb[4][:-1] != sr or len(kb[4]) != m + 1:
                    bad.append((nid, 'peel child box mismatch', k))
                ivs.append(kb[4][-1])
            ivs.sort()
            if not ivs or ivs[0][0] != t or ivs[-1][1] != pcap or any(ivs[i][1] != ivs[i + 1][0] for i in range(len(ivs) - 1)) \
                    or any(lo >= hi for lo, hi in ivs):
                bad.append((nid, 'peel intervals do not cover [t,cap]', ivs, t, pcap))
            if t > 0:
                stats['peel_small'] += 1
                if kj == 0:
                    bad.append((nid, 'peel t>0 without certificate record'))
            continue
        bad.append((nid, 'unknown action', act))
    print("actions:", sorted(acts.items()))
    print("depth histogram:", sorted(depth_hist.items()))
    print("prune reasons (code action, my exact reason):", sorted(prune_reason.items()))
    print("stats:", stats)
    print("structural failures:", len(bad))
    for b in bad[:20]:
        print("  BAD", b)
    print("TREE CHECK", "PASSED" if not bad else "FAILED")


def leaves_check(path, mod, res):
    nodes, fs = parse(path)
    cnt = dict(ok=0, bad=0, nof=0)
    kinds = {}
    badlist = []
    for nid, (par, act, ex, box) in nodes.items():
        if nid % mod != res:
            continue
        if act in ('DQ', 'DL'):
            pcap, J, tval = ex[0], ex[1], ex[2]
            kind = 1 if act == 'DQ' else 2
            r = check_cert(box, pcap, kind, J, tval, fs.get(nid))
            cnt[r] += 1
            kinds[(act, r)] = kinds.get((act, r), 0) + 1
            if r == 'bad':
                badlist.append((nid, act, box))
        elif act == 'PE' and ex[0] > 0:
            t, pcap, kj, tval = ex
            kind, J = kj // 100, kj % 100
            r = check_cert(box, t, kind, J, tval, fs.get(-nid))
            cnt[r] += 1
            kinds[('PE%d' % kind, r)] = kinds.get(('PE%d' % kind, r), 0) + 1
            if r == 'bad':
                badlist.append((nid, act, box))
    print("mod", mod, "res", res, "certificates:", cnt)
    print("by kind:", sorted(kinds.items()))
    for b in badlist[:20]:
        print("  BAD", b)
    print("LEAF CHECK", "PASSED" if not badlist else "FAILED")


# ----------------------------------------------------------------------------------------------- trace of real configurations
def trace(path, seed, n):
    nodes, fs = parse(path)
    ch = children_of(nodes)
    roots = ch[0]
    rng = random.Random(seed)

    def b_of(v, d):
        return (v + (d - 1) ** 2 / 2 - 1) / 2

    def gen():
        style = rng.randrange(10)
        den = rng.choice([1, 2, 4, 8, 16, 32, 256, 7, 3 * 256, 1000, 10 ** 6])
        K = rng.choice([1, 1, 2, 2, 3, 3, 4, 5, 6, 8, 9, 10, 12, 16, 20, 30, 40])
        if style == 0:
            s = [Fr(1)] * K
        elif style == 1:
            x = Fr(rng.randint(1, den), den)
            s = [x] * K
        elif style == 2:
            s = sorted([Fr(rng.randint(0, den), den) for _ in range(K)], reverse=True)
        elif style == 3:   # mesh-boundary values
            s = sorted([Fr(8 * rng.randint(0, 32), W) for _ in range(K)], reverse=True)
        elif style == 4:   # one big, many tiny
            s = [Fr(1)] + [Fr(1, 16)] * (K * 8)
        elif style == 5:   # just off mesh
            s = sorted([Fr(8 * rng.randint(1, 32), W) + Fr(rng.choice([-1, 1]), 10 ** 9) for _ in range(K)], reverse=True)
            s = [min(x, Fr(1)) for x in s]
        elif style == 6:   # two-valued
            x = Fr(rng.randint(1, den), den)
            y = x * Fr(rng.randint(0, 8), 8)
            k2 = rng.randint(0, 40)
            s = [x] * K + [y] * k2
        else:
            s = sorted([Fr(rng.randint(0, den), den) ** rng.choice([1, 2]) for _ in range(K)], reverse=True)
        v = sum(x * x for x in s)
        if not (Fr(1, 4) <= v <= 10) or not s or s[0] <= 0:
            return None
        # d: in [0,1] or ray, with b >= s_1
        opts = []
        dd = rng.choice([Fr(0), Fr(1), Fr(rng.randint(0, 16), 16), Fr(rng.randint(0, 10 ** 6), 10 ** 6), Fr(rng.randint(0, 256), 256)])
        if b_of(v, dd) >= s[0]:
            opts.append(dd)
        dr = rng.choice([Fr(2), Fr(3), Fr(2) + Fr(rng.randint(0, 10 ** 6), 10 ** 5), Fr(50)])
        if b_of(v, dr) >= s[0]:
            opts.append(dr)
        # near-extremal b = s_1 (+ tiny) on [0,1]: (d-1)^2 = 2(1 + 2 s_1 - v) (+eps)
        q2 = 2 * (1 + 2 * s[0] - v)
        if 0 <= q2 <= 1:
            # rational d with (d-1)^2 >= q2, as close as possible from a float guess (exactly verified)
            g = Fr(int((float(q2) ** 0.5) * 10 ** 12) + 1, 10 ** 12)
            while g * g < q2:
                g += Fr(1, 10 ** 12)
            if g <= 1:
                opts.append(1 - g)
        if not opts:
            return None
        return s, v, rng.choice(opts)

    def walk(nid, s, v, d, out):
        par, act, ex, box = nodes[nid]
        m = len(box[4])
        sm = s[m] if m < len(s) else Fr(0)        # padded zero
        if act in ('PS', 'PB'):
            out.append(('ESCAPE-pruned', nid))
            return
        if act == 'CF':
            # hypotheses of Section 6 for THIS configuration
            cstar2 = s[0] ** 2 / v
            if not (cstar2 <= Fr(347, 1000) ** 2 and 1 / v >= Fr(7, 20) ** 2):
                out.append(('ESCAPE-conditional-hypotheses', nid))
            else:
                out.append(('CF', nid))
            return
        if act in ('DQ', 'DL'):
            if sm * W > ex[0]:
                out.append(('ESCAPE-leaf-cap', nid))
            else:
                out.append((act, nid))
            return
        if act == 'BI':
            hit = 0
            for k in ch[nid]:
                if inbox(nodes[k][3], s, v, d):
                    hit += 1
                    walk(k, s, v, d, out)
            if not hit:
                out.append(('ESCAPE-bisect', nid))
            return
        if act == 'PE':
            t, pcap = ex[0], ex[1]
            hit = 0
            if t > 0 and sm * W <= t:
                out.append(('PEsmall', nid))
                hit += 1
            for k in ch[nid]:
                if inbox(nodes[k][3], s, v, d):
                    hit += 1
                    walk(k, s, v, d, out)
            if not hit:
                out.append(('ESCAPE-peel', nid, str(sm * W), t, pcap))
            return

    def inbox(box, s, v, d):
        if not (Fr(box[0], W) <= v <= Fr(box[1], W)):
            return False
        if is_ray(box):
            if d < 2:
                return False
        elif not (Fr(box[2], W) <= d <= Fr(box[3], W)):
            return False
        for i, (lo, hi) in enumerate(box[4]):
            x = s[i] if i < len(s) else Fr(0)
            if not (lo <= x * W <= hi):
                return False
        return True

    done = 0
    esc = []
    hist = {}
    tries = 0
    while done < n and tries < 200 * n:
        tries += 1
        cfg = gen()
        if cfg is None:
            continue
        s, v, d = cfg
        done += 1
        out = []
        hits = 0
        for r in roots:
            if inbox(nodes[r][3], s, v, d):
                hits += 1
                walk(r, s, v, d, out)
        if hits == 0:
            esc.append(('ESCAPE-root', [str(x) for x in s[:6]], str(v), str(d)))
        for o in out:
            hist[o[0]] = hist.get(o[0], 0) + 1
            if o[0].startswith('ESCAPE'):
                esc.append((o, [str(x) for x in s[:8]], len(s), str(v), str(d)))
    print("seed", seed, "configurations traced:", done, "terminal hits:", sorted(hist.items()))
    print("escapes:", len(esc))
    for e in esc[:20]:
        print("  ", e)
    print("TRACE", "PASSED" if not esc else "FAILED")


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'tree':
        tree_check(sys.argv[2])
    elif mode == 'leaves':
        leaves_check(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif mode == 'trace':
        trace(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
