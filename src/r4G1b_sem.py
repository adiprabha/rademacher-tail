"""Auditor R4-G1b: end-to-end SEMANTIC test of the leaves of zero.cpp on real configurations (exact rationals).

For random admissible n = 0 configurations with at most KMAX residual steps, trace them to every certified leaf
containing them (tree dump of the instrumented copy) and check, for the actual vector:
  (1) cell bounds: D*H_p(y) <= H_i (my_H from the text) for every tested real y in the closed cell, exterior <= 3C;
  (2) E N(X)/(4C) equals the exact tail probability of the whole sum, and E H_p(X) <= 0, Pr <= 1/8;
  (3) for piecewise-linear leaves (F from the dump): G(x) = x f(x) - H_p(x) >= 0 at all tested x, and (S) with
      V* = B/(2J^2) at every actual pair (X_i - w_i, X_i + w_i); and E[X f(X)] <= E G(X);
  (4) hypotheses used by the leaf for this vector: steps of X <= cap, Var X <= U*, t_k >= tau_k, caps G1.7 hold.

    python3 -m src.r4G1b_sem <tree_all.out> <seed> <n> [KMAX]
"""
import bisect
import itertools
import random
import sys
from fractions import Fraction as Fr

from src import r4G1b_check as ck

W = ck.W
D = ck.D


def b_of(v, d):
    return (v + (d - 1) ** 2 / 2 - 1) / 2


def gen(rng, kmax):
    style = rng.randrange(9)
    den = rng.choice([1, 2, 4, 8, 16, 32, 256, 7, 768, 1000])
    K = rng.randint(1, kmax)
    if style == 0:
        s = [Fr(1)] * K
    elif style == 1:
        x = Fr(rng.randint(1, den), den)
        s = [x] * K
    elif style == 2:
        s = sorted([Fr(rng.randint(0, den), den) for _ in range(K)], reverse=True)
    elif style == 3:
        s = sorted([Fr(8 * rng.randint(0, 32), W) for _ in range(K)], reverse=True)
    elif style == 4:
        s = sorted([Fr(8 * rng.randint(1, 32), W) + Fr(rng.choice([-1, 1]), 10 ** 6) for _ in range(K)], reverse=True)
        s = [min(x, Fr(1)) for x in s]
    elif style == 5:
        x = Fr(rng.randint(max(1, den // 2), den), den)
        y = x * Fr(rng.randint(0, 8), 8)
        k1 = rng.randint(1, K)
        s = [x] * k1 + [y] * (K - k1)
    elif style == 6:
        s = [Fr(1)] * rng.randint(1, min(K, 4))
        s += sorted([Fr(rng.randint(0, den), den) for _ in range(K - len(s))], reverse=True)
    else:
        s = sorted([Fr(rng.randint(den // 2, den), den) for _ in range(K)], reverse=True)
    v = sum(x * x for x in s)
    if not (Fr(1, 4) <= v <= 10) or s[0] <= 0:
        return None
    opts = []
    for dd in (Fr(0), Fr(1), Fr(rng.randint(0, 16), 16), Fr(rng.randint(0, 1000), 1000)):
        if b_of(v, dd) >= s[0]:
            opts.append(dd)
    for dr in (Fr(2), Fr(2) + Fr(rng.randint(0, 3000), 1000), Fr(9)):
        if b_of(v, dr) >= s[0]:
            opts.append(dr)
    q2 = 2 * (1 + 2 * s[0] - v)
    if 0 <= q2 <= 1:
        g = Fr(int((float(q2) ** 0.5) * 10 ** 9) + 1, 10 ** 9)
        while g * g < q2:
            g += Fr(1, 10 ** 9)
        if g <= 1:
            opts.append(1 - g)
            opts.append(1 - g)
    if not opts:
        return None
    return s, v, rng.choice(opts)


def inbox(box, s, v, d):
    if not (Fr(box[0], W) <= v <= Fr(box[1], W)):
        return False
    if ck.is_ray(box):
        if d < 2:
            return False
    elif not (Fr(box[2], W) <= d <= Fr(box[3], W)):
        return False
    for i, (lo, hi) in enumerate(box[4]):
        x = s[i] if i < len(s) else Fr(0)
        if not (lo <= x * W <= hi):
            return False
    return True


def leaf_semantics(box, cap, kind, J, Frec, s, v, d, fails, stats):
    m = len(box[4])
    C = 1 << m
    mb = ck.my_bounds(box)
    N, M, B = ck.cert_params(mb, cap, J)
    H = ck.my_H(mb, J, N)
    b = b_of(v, d)
    a = b + d
    T = 1 + a + b
    r = [s[i] if i < len(s) else Fr(0) for i in range(m)]
    xs = [x for x in s[m:] if x > 0]
    p = [a, b] + r
    varX = sum(x * x for x in xs)
    # (4) hypotheses for this vector
    if T * T != 2 * (sum(x * x for x in p) + varX):
        fails.append(('normalisation', box))
    if not (a >= b >= (r[0] if r else Fr(0)) and all(r[i] >= r[i + 1] for i in range(m - 1))):
        fails.append(('ordering', box))
    if any(x * W > cap for x in xs):
        fails.append(('X step above cap', box, cap))
    if varX > mb['Ustar']:
        fails.append(('VarX above U*', box))
    tk = (Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b)
    if any(tk[k] < mb['tau'][k] for k in range(4)):
        fails.append(('threshold below tau', box, [str(x) for x in tk], [str(x) for x in mb['tau']]))
    # scores
    S, lead, grp = ck.rows_for(m)
    us = []
    ug = []
    for row in range(len(lead)):
        k = int(lead[row])
        u = -tk[k] + sum(int(S[row][i]) * r[i] for i in range(m))
        us.append(u)
        if grp[row]:
            ug.append(u)
    us.sort()
    ug.sort()
    n_all = len(us)

    def Nof(y, arr=us):          # #{u : u + y > 0} = #{u > -y}
        return len(arr) - bisect.bisect_right(arr, -y)

    def Hp(y):
        return Nof(y) + Nof(-y) - C

    # test points
    pts = set()
    for i in range(N + 2):
        pts.add(Fr(i, J))
        pts.add(Fr(2 * i + 1, 2 * J))
    eps = Fr(1, 10 ** 12)
    for u in us:
        au = abs(u)
        if au <= Fr(N, J) + 1:
            pts.update((au, au + eps, max(Fr(0), au - eps)))
    for y in pts:
        hy = Hp(y)
        if hy > 3 * C:
            fails.append(('H>3C', box))
        jy = J * y
        i0 = jy.numerator // jy.denominator
        cells = {i0}
        if jy == i0 and i0 > 0:
            cells.add(i0 - 1)
        for i in cells:
            bound = H[i] if i < N else H[N]
            if D * hy > bound:
                fails.append(('cell bound violated', box, str(y), hy, bound, i))
        if ug:
            cnt = Nof(y, ug) + Nof(-y, ug)
            if cnt > ck.CAPS[m]:
                fails.append(('cap violated', box, str(y), cnt))
    stats['cellpts'] += len(pts)
    # (2) exact expectations
    nx = len(xs)
    xvals = [Fr(0)]
    for w in xs:
        xvals = [x + w for x in xvals] + [x - w for x in xvals]
    EH = sum(Hp(x) for x in xvals)
    EN = sum(Nof(x) for x in xvals)
    if EH > 0:
        fails.append(('E H(X) > 0', box, [str(x) for x in s], str(d)))
    if 8 * EN > 4 * C * len(xvals):
        fails.append(('TARGET violated', [str(x) for x in s], str(d)))
    stats['EHmax'] = max(stats['EHmax'], Fr(EH, len(xvals) * C))
    # (3) piecewise-linear semantics
    if kind == 2 and Frec is not None:
        F = Frec[5]
        assert (Frec[0], Frec[1], Frec[2], Frec[3], Frec[4]) == (J, N, M, B, cap)

        def f(x):
            sg = 1
            if x < 0:
                sg, x = -1, -x
            jx = J * x
            if jx >= N:
                return sg * Fr(J * F[N], D)
            i = jx.numerator // jx.denominator
            fr = jx - i
            return sg * Fr(J, D) * (F[i] + fr * (F[i + 1] - F[i]))

        def G(x):
            return x * f(x) - Hp(x)
        Vs = Fr(B, 2 * J * J)
        if varX > Vs:
            fails.append(('VarX > V*', box))
        gcache = {}

        def Gc(x):
            if x not in gcache:
                gcache[x] = G(x)
                if gcache[x] < 0:
                    fails.append(('G<0', box, str(x)))
            return gcache[x]
        lhs = Fr(0)
        for x in xvals:
            lhs += x * f(x)
        EG = sum(Gc(x) for x in xvals)
        if lhs > EG:
            fails.append(('E X f(X) > E G(X)', box))
        # (S) at every actual pair
        for idx, w in enumerate(xs):
            rest = xs[:idx] + xs[idx + 1:]
            base = [Fr(0)]
            for w2 in rest:
                base = [x + w2 for x in base] + [x - w2 for x in base]
            for x0 in set(base):
                x, y = x0 - w, x0 + w
                if 2 * Vs * (f(y) - f(x)) > (y - x) * (Gc(x) + Gc(y)):
                    fails.append(('(S) violated at actual pair', box, str(x), str(y)))
                stats['Spairs'] += 1
        stats['pl'] += 1


def main():
    path, seed, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 11
    nodes, fs = ck.parse(path)
    ch = ck.children_of(nodes)
    roots = ch[0]
    rng = random.Random(seed)
    fails = []
    stats = dict(cellpts=0, EHmax=Fr(-10 ** 9), Spairs=0, pl=0, leaves=0, cf=0, dq=0, dl=0, pes=0, ray=0, pad=0)

    def walk(nid, s, v, d):
        par, act, ex, box = nodes[nid]
        m = len(box[4])
        sm = s[m] if m < len(s) else Fr(0)
        if act in ('PS', 'PB'):
            fails.append(('ESCAPE-pruned', nid))
        elif act == 'CF':
            stats['cf'] += 1
            if not (s[0] ** 2 / v <= Fr(347, 1000) ** 2 and 1 / v >= Fr(7, 20) ** 2):
                fails.append(('conditional hypotheses', nid))
        elif act in ('DQ', 'DL'):
            stats['leaves'] += 1
            stats['dq' if act == 'DQ' else 'dl'] += 1
            stats['ray'] += 1 if ck.is_ray(box) else 0
            stats['pad'] += 1 if m > len(s) else 0
            leaf_semantics(box, ex[0], 1 if act == 'DQ' else 2, ex[1], fs.get(nid), s, v, d, fails, stats)
        elif act == 'BI':
            hit = 0
            for k in ch[nid]:
                if inbox(nodes[k][3], s, v, d):
                    hit += 1
                    walk(k, s, v, d)
            if not hit:
                fails.append(('ESCAPE-bisect', nid))
        elif act == 'PE':
            t, pcap = ex[0], ex[1]
            hit = 0
            if t > 0 and sm * W <= t:
                hit += 1
                stats['leaves'] += 1
                stats['pes'] += 1
                leaf_semantics(box, t, ex[2] // 100, ex[2] % 100, fs.get(-nid), s, v, d, fails, stats)
            for k in ch[nid]:
                if inbox(nodes[k][3], s, v, d):
                    hit += 1
                    walk(k, s, v, d)
            if not hit:
                fails.append(('ESCAPE-peel', nid))

    done = 0
    tries = 0
    while done < n and tries < 500 * n:
        tries += 1
        cfg = gen(rng, kmax)
        if cfg is None:
            continue
        s, v, d = cfg
        done += 1
        hits = 0
        for r in roots:
            if inbox(nodes[r][3], s, v, d):
                hits += 1
                walk(r, s, v, d)
        if not hits:
            fails.append(('ESCAPE-root', [str(x) for x in s], str(d)))
    print("seed", seed, "configs", done, "kmax", kmax)
    print("stats:", {k: (str(val) if isinstance(val, Fr) else val) for k, val in stats.items()})
    print("max E H(X)/C over leaves (must be <= 0):", float(stats['EHmax']))
    print("failures:", len(fails))
    for f in fails[:20]:
        print("  FAIL", f)
    print("SEMANTIC TEST", "PASSED" if not fails else "FAILED")


if __name__ == '__main__':
    main()
