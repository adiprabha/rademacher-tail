"""Auditor CVA: exact tracer/attacker for worker CV's n=0 cover certificates.

For each exact rational configuration (h-units: a>=b>=r_1>=...>=0, r_i<=1, normalized) it
 1. computes the exact strict tail by enumeration (must be <= 1/8);
 2. applies the d -> 2-d reduction for d in (1,2) and checks the tail does not decrease;
 3. traces the (reduced) configuration through the tree using box containment only (raw boxes),
    failing if no child contains it, or if it lands in a pruned leaf;
 4. at the leaf: checks the point satisfies the auditor's derived bounds (tau, U, cap, hi/lo),
    the black-box hypotheses on the point for K, and for Q/L recomputes H_i (python port of the
    auditor's derivation) and checks actual H(y) <= H_i on the support of X, the Q inequality or
    G>=0 and (S) on every actual pair (X_i-w, X_i+w), and E H(X) <= 0.
Usage: python3 -m src.r5CVA_trace SEED NRAND NEXT certfile...
"""
import sys, random
from fractions import Fraction as Fr
from collections import defaultdict

W = 256


def load(files):
    nodes, ch, roots = {}, defaultdict(list), []
    for fi, fn in enumerate(files):
        with open(fn, 'rb') as f:
            off = 0
            for line in f:
                if line[:1] == b'R':
                    off += len(line); continue
                head, _, tail = line.partition(b'|')
                t = head.split()
                nid, par, kind = int(t[0]), int(t[1]), t[2].decode()
                vals = list(map(int, t[3:]))
                vlo, vhi, dlo, dhi, ray, cap, m = vals[:7]
                lo = vals[7::2][:m]; hi = vals[8::2][:m]
                data = tuple(map(int, tail.split())) if kind == 'Q' else ((fi, off) if kind == 'L' else None)
                nodes[nid] = (kind, (vlo, vhi, dlo, dhi, ray, cap, m, tuple(lo), tuple(hi)), data)
                if par == -1: roots.append(nid)
                else: ch[par].append(nid)
                off += len(line)
    return nodes, ch, roots


def contains(box, v, d, r):
    vlo, vhi, dlo, dhi, ray, cap, m, lo, hi = box
    if not (Fr(vlo, W) <= v <= Fr(vhi, W)): return False
    if ray:
        if d < 2: return False
    elif not (Fr(dlo, W) <= d <= Fr(dhi, W)): return False
    rr = list(r) + [Fr(0)] * (m + 1)
    for k in range(m):
        if not (Fr(lo[k], W) <= rr[k] <= Fr(hi[k], W)): return False
    return rr[m] <= Fr(cap, W)


def fdiv(a, b): return a // b
def cdiv(a, b): return -((-a) // b)


def isqrt_ceil(x):
    if x <= 0: return 0
    import math
    r = math.isqrt(x)
    return r if r * r == x else r + 1


def derive(box):
    vlo, vhi, dlo, dhi, ray, cap, m, lo, hi = box
    ub = W
    if not ray:
        num = 2 * W * vhi + (W - dlo) ** 2 - 2 * W * W
        if num <= 0: return None
        ub = min(ub, cdiv(num, 4 * W))
    H = []
    for k in range(m): ub = min(hi[k], ub); H.append(ub)
    c = min(cap, ub)
    L = [0] * m
    for k in range(m - 1, -1, -1):
        L[k] = max(0, lo[k], L[k + 1] if k + 1 < m else 0)
    if any(L[k] > H[k] for k in range(m)): return None
    U = W * vhi - sum(x * x for x in L)
    if U < 0: return None
    c = max(0, min(c, isqrt_ceil(U)))
    if c == 0 and W * vlo > sum(x * x for x in H): return None
    W2 = 2 * W * W
    lo1 = L[0] if m else 0
    t2 = max(W2 + 4 * W * lo1, 2 * W * vlo + (W * W if ray else (W - dhi) ** 2))
    t3 = max(t2 + 4 * W * dlo, 2 * W * vlo + (W + dlo) ** 2)
    return dict(lo=L, hi=H, cap=c, U=U, Ustar=max(1, U), tau=[W2, t2, t3, t2 + t3 - W2])


def group(m, neg):
    pc = bin(neg).count('1')
    if m == 3: return pc == 1 and neg != 1
    if m == 4: return (pc == 1 and neg < 16) or neg == 48
    if m == 6: return pc == 2
    if m == 8: return (not neg & 1) and pc == 3
    return False


CAP = {3: 5, 4: 9, 6: 42, 8: 112}


def cellH(box, dv, J, N):
    m = box[6]; C = 1 << m; W2 = 2 * W * W
    allc = [0] * N; gc = [0] * N
    for neg in range(1 << (m + 2)):
        lead = (neg & 1) * 2 + ((neg >> 1) & 1)
        Sp = sum(-dv['lo'][k] if (neg >> (2 + k)) & 1 else dv['hi'][k] for k in range(m))
        Q = dv['tau'][lead] - 2 * W * Sp
        arr = gc if group(m, neg) else allc
        for i in range(N):
            if W2 * (i + 1) > J * Q: arr[i] += 1      # win at +|y| possible
            if -W2 * i > J * Q: arr[i] += 1           # win at -|y| possible
    cap = CAP.get(m, 10 ** 9)
    Hs = [min(allc[i] + min(gc[i], cap) - C, 3 * C) for i in range(N)]
    return Hs + [3 * C]


def dist(ws):
    D = {Fr(0): Fr(1)}
    for w in ws:
        E = defaultdict(Fr)
        for x, p in D.items(): E[x + w] += p / 2; E[x - w] += p / 2
        D = dict(E)
    return D


def tail(a, b, r):
    T = 1 + a + b
    D = dist([a, b] + list(r))
    return sum(p for x, p in D.items() if x > T)


def Hactual(a, b, peeled, y):
    T = 1 + a + b; p = [a, b] + list(peeled); m = len(peeled); C = 1 << m
    cnt = 0
    for neg in range(1 << (m + 2)):
        s = sum(-p[k] if (neg >> k) & 1 else p[k] for k in range(m + 2))
        if s - T + y > 0: cnt += 1
        if s - T - y > 0: cnt += 1
    return cnt - C


def thresholds(a, b): return [Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b]


class Fail(Exception): pass


def eval_leaf(files, nid, node, a, b, v, d, r, stats):
    kind, box, data = node
    m = box[6]; rr = list(r) + [Fr(0)] * (m + 1)
    if kind == 'P': raise Fail('point in pruned box %d' % nid)
    dv = derive(box)
    if dv is None: raise Fail('point in box the auditor derives empty %d' % nid)
    # derived bounds on point
    t = thresholds(a, b)
    for k in range(4):
        if t[k] < Fr(dv['tau'][k], 2 * W * W): raise Fail('tau%d violated %d' % (k + 1, nid))
    for k in range(m):
        if not (Fr(dv['lo'][k], W) <= rr[k] <= Fr(dv['hi'][k], W)): raise Fail('tightened r violated %d' % nid)
    rest = [x for x in r[m:] if x > 0]
    varX = sum(x * x for x in rest)
    if varX > Fr(dv['U'], W * W): raise Fail('U violated %d' % nid)
    if rest and rest[0] > Fr(dv['cap'], W): raise Fail('cap violated %d' % nid)
    if kind == 'K':
        c = r[0]
        if not (v > 0 and c * c / v <= Fr(347, 1000) ** 2 and 1 / v >= Fr(7, 20) ** 2):
            raise Fail('black-box hypotheses fail on point %d' % nid)
        stats['K'] += 1; return
    peeled = rr[:m]
    DX = dist(rest)
    if kind == 'Q':
        J, tn, td = data; tq = Fr(tn, td)
    else:
        fi, off = data
        with open(files[fi], 'rb') as f:
            f.seek(off); line = f.readline()
        vals = list(map(int, line.partition(b'|')[2].split()))
        J, Dd, N = vals[0], vals[1], vals[2]; F = [0] + vals[3:3 + N]
    N = 6 * J if box[1] * 2 <= 7 * W else 16 * J
    Hs = cellH(box, dv, J, N)
    Bq = cdiv(2 * J * J * dv['Ustar'], W * W)
    if Fr(Bq, 2 * J * J) < varX: raise Fail('B < 2J^2 VarX %d' % nid)
    Hc = {}
    EH = Fr(0)
    for y, p in DX.items():
        Hy = Hactual(a, b, peeled, y); Hc[y] = Hy; EH += p * Hy
        ay = abs(y) * J
        cells = [min(int(ay), N)]
        if ay == int(ay) and int(ay) >= 1: cells.append(min(int(ay) - 1, N))
        for i in cells:
            if Hy > Hs[i]: raise Fail('H(y)>H_i %d y=%s i=%d' % (nid, y, i))
        if kind == 'Q' and Hy > tq * (2 * J * J * y * y - Bq): raise Fail('Q at point %d' % nid)
    if EH > 0: raise Fail('E H(X) > 0 at leaf %d' % nid)
    if kind == 'L':
        def f(x):
            s = 1 if x >= 0 else -1; z = abs(x) * J
            if z >= N: return s * Fr(J * F[N], Dd)
            i = int(z); fr = z - i
            return s * Fr(J, Dd) * (F[i] + fr * (F[i + 1] - F[i]))
        def G(x):
            hx = Hc[x] if x in Hc else Hactual(a, b, peeled, x)
            return x * f(x) - hx
        Vs = Fr(Bq, 2 * J * J)
        for idx, w in enumerate(sorted(set(rest))):
            k = rest.index(w); others = rest[:k] + rest[k + 1:]
            for x in dist(others):
                lo_, hi_ = x - w, x + w
                gl, gh = G(lo_), G(hi_)
                if gl < 0 or gh < 0: raise Fail('G<0 at %d' % nid)
                if 2 * Vs * (f(hi_) - f(lo_)) > (hi_ - lo_) * (gl + gh): raise Fail('(S) fails at pair %d' % nid)
        if not rest and G(Fr(0)) < 0: raise Fail('G(0)<0 %d' % nid)
    stats[kind] += 1


def trace(nodes, ch, rootidx, files, a, b, r, stats):
    v = sum(x * x for x in r); d = a - b
    cand = [n for n in rootidx if contains(nodes[n][1], v, d, r)]
    if not cand: raise Fail('no root contains point')
    nid = cand[0]; depth = 0
    while True:
        node = nodes[nid]
        if node[0] in 'PKQL':
            eval_leaf(files, nid, node, a, b, v, d, r, stats); return nid, node[1][6]
        nxt = [c for c in ch[nid] if contains(nodes[c][1], v, d, r)]
        if not nxt: raise Fail('point in no child of %d (%s)' % (nid, node[0]))
        nid = nxt[0]; depth += 1


def make(r, d):
    r = sorted([x for x in r], reverse=True)
    v = sum(x * x for x in r)
    b = (v + (d - 1) ** 2 / 2 - 1) / 2
    a = b + d
    if b <= 0 or (r and b < r[0]) or any(x > 1 or x < 0 for x in r): return None
    return a, b, r


def rq(rng, lo, hi, den=None):
    den = den or rng.choice([7, 64, 97, 256, 1000, 4099, 65536])
    return Fr(rng.randint(int(lo * den), int(hi * den)), den)


def gen_random(rng):
    while True:
        k = rng.randint(1, 11)
        r = [rq(rng, 0, 1) for _ in range(k)]
        d = rq(rng, 0, rng.choice([1, 2, 3, 6]))
        c = make(r, d)
        if c and Fr(1, 4) <= sum(x * x for x in c[2]) <= 10: return c


def gen_extreme(rng, i):
    eps = Fr(rng.randint(-50, 50), rng.choice([256 * 64, 10 ** 6, 3 * 2 ** 20]))
    typ = i % 8
    import os
    if os.environ.get('CVA_MODE') == 'deep': typ = [0, 0, 8, 8, 9][i % 5]
    while True:
        if typ == 0:   # many weights near 1/2, d near 0
            k = rng.randint(5, 9); r = [Fr(1, 2) + Fr(rng.randint(-8, 8), 4096) for _ in range(k)]; d = abs(eps)
        elif typ == 1: # d near 1
            k = rng.randint(1, 9); r = [rq(rng, 0, 1) for _ in range(k)]; d = 1 + eps
        elif typ == 2: # d near 2 (both sides)
            k = rng.randint(1, 9); r = [rq(rng, 0, 1) for _ in range(k)]; d = 2 + eps
        elif typ == 3: # v = 1/4 exactly
            choices = [[Fr(1, 2)], [Fr(1, 4)] * 4, [Fr(3, 10), Fr(4, 10)] , [Fr(1, 2) - 0, ]]
            r = list(rng.choice(choices)); d = rq(rng, 0, 3)
        elif typ == 4: # v = 7/2 exactly
            choices = [[Fr(1)] * 3 + [Fr(1, 2)] * 2, [Fr(1, 2)] * 14, [Fr(1)] * 2 + [Fr(3, 5), Fr(4, 5)] + [Fr(1, 2)] * 2,
                       [Fr(1)] * 3 + [Fr(1, 2), Fr(1, 2)]]
            r = list(rng.choice(choices)); d = rng.choice([Fr(0), Fr(1), Fr(2), rq(rng, 0, 1), rq(rng, 2, 5)])
        elif typ == 5: # v = 10 exactly
            choices = [[Fr(1)] * 10, [Fr(1)] * 9 + [Fr(3, 5), Fr(4, 5)], [Fr(1)] * 8 + [Fr(3, 5), Fr(4, 5)] * 2]
            r = list(rng.choice(choices)); d = rng.choice([Fr(0), Fr(1), Fr(2), rq(rng, 0, 1), rq(rng, 2, 7)])
        elif typ == 6: # ties at grid points / root boundaries
            k = rng.randint(1, 8); x = Fr(rng.randint(1, W), W); r = [x] * k
            d = Fr(rng.randint(0, 16), 16) if rng.random() < 0.8 else Fr(2)
        elif typ == 8: # black-box region: many small weights, few distinct values
            w1 = Fr(rng.randint(40, 90), 256); w2 = w1 - Fr(rng.randint(0, 20), 256)
            r = [w1] * rng.randint(1, 8) + [w2] * rng.randint(5, 25); d = rng.choice([rq(rng, 0, 1), rq(rng, 2, 4), rq(rng, 1, 2)])
        elif typ == 9: # 6-9 weights near 1/2 plus a tail of small ones, d near 0 or 2
            k = rng.randint(6, 9); r = [Fr(1, 2) + Fr(rng.randint(-16, 16), 4096) for _ in range(k)] + [Fr(rng.randint(1, 60), 256)] * rng.randint(0, 3)
            d = rng.choice([abs(eps), 2 + abs(eps), Fr(1) - abs(eps)])
        else:          # few residual weights (fewer than peel depth), small v
            k = rng.randint(1, 3); r = [rq(rng, 0, 1) for _ in range(k)]; d = rq(rng, 0, 1)
        c = make(r, d)
        if c and Fr(1, 4) <= sum(x * x for x in c[2]) <= 10: return c
        eps = Fr(rng.randint(-50, 50), 10 ** 6)


def main():
    seed, nrand, next_ = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
    rng = random.Random(seed)
    nodes, ch, roots = load(files)
    stats = defaultdict(int); fails = 0; depthhist = defaultdict(int); kinds = defaultdict(int)
    worst = Fr(0); wcfg = None
    cfgs = [gen_random(rng) for _ in range(nrand)] + [gen_extreme(rng, i) for i in range(next_)]
    for j, (a, b, r) in enumerate(cfgs):
        try:
            p = tail(a, b, r)
            if p > Fr(1, 8): raise Fail('TAIL > 1/8 (counterexample?)')
            if p > worst: worst, wcfg = p, (a, b, r)
            d = a - b
            if 1 < d < 2:
                a2 = b + 2 - d
                if tail(a2, b, r) < p: raise Fail('reduction decreased tail')
                a = a2
            nid, m = trace(nodes, ch, roots, files, a, b, r, stats)
            depthhist[m] += 1; kinds[nodes[nid][0]] += 1
        except Fail as e:
            fails += 1; print('FAIL cfg', j, 'a=%s b=%s r=%s' % (a, b, [str(x) for x in r]), e)
    print('configs=%d fails=%d leafkinds=%s peel_depths=%s worst_tail=%s' % (len(cfgs), fails, dict(kinds), dict(sorted(depthhist.items())), worst))
    if wcfg: print('worst cfg a=%s b=%s r=%s' % (wcfg[0], wcfg[1], [str(x) for x in wcfg[2]]))


if __name__ == '__main__':
    main()
