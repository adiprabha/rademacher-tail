"""Auditor CVB: exact epsilon-aware tracer for the n=0 cover certificates (round 6, budget 1 - EN/ED).

Builds on the structure of src/r5CVA_trace.py (auditor CVA, not the cover's author); all bound formulas re-derived
(memos/audit_cover_n0_eps.md Stage 1). Fractions only. For each exact configuration (h-units, a>=b>=r_1>=...>=0, r_i<=1,
normalised, 1/4<=v<=10):
 1. S4 = sum of the four strict two-sided tails of R by enumeration; must be <= 1 - eps (original AND reflected vector);
    for 1<d<2 the reflection must not decrease S4;
 2. trace by raw-box containment to a leaf (never P, never "no child");
 3. at the leaf: derived tau/U/cap/tightened bounds hold at the point; K: eps<=eps_K, c_*<=347/1000, 7/20<=s<=2;
    Q/L: H(y)<=H_i on the support of X (both cells at cell boundaries), identity C*(S4-1) = E H(X), E H(X)+eps*C<=0,
    Q: pointwise K-inequality with the stored t (scale A or B), L: G_eps>=0 and (S) at every actual pair, scale D or D*ED.
Usage: python3 -m src.r6CVB_trace SEED NRAND NEXT EN ED certfile...
"""
import sys, random, math, bisect
from fractions import Fraction as Fr
from collections import defaultdict

W = 256
EPSK = Fr(3940830351171, 10 ** 18)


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


def cdiv(a, b): return -((-a) // b)


def isqrt_ceil(x):
    if x <= 0: return 0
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
    da = [0] * (N + 2); dg = [0] * (N + 2)
    for neg in range(1 << (m + 2)):
        lead = (neg & 1) * 2 + ((neg >> 1) & 1)
        Sp = sum(-dv['lo'][k] if (neg >> (2 + k)) & 1 else dv['hi'][k] for k in range(m))
        Q = dv['tau'][lead] - 2 * W * Sp
        arr = dg if group(m, neg) else da
        i0 = (J * Q) // W2                      # win at +|y| possible on cell i iff (i+1)/J > q iff i >= i0
        a = max(0, i0)
        if a < N: arr[a] += 1; arr[N] -= 1
        bnd = min(N - 1, -i0 - 1)               # win at -|y| possible iff -i/J > q iff i <= -i0-1
        if bnd >= 0: arr[0] += 1; arr[bnd + 1] -= 1
    cap = CAP.get(m, 10 ** 9)
    Hs = []; ca = cg = 0
    for i in range(N):
        ca += da[i]; cg += dg[i]
        Hs.append(min(ca + min(cg, cap) - C, 3 * C))
    return Hs + [3 * C]


def dist(ws):
    D = {Fr(0): Fr(1)}
    for w in ws:
        E = defaultdict(Fr)
        for x, p in D.items(): E[x + w] += p / 2; E[x - w] += p / 2
        D = dict(E)
    return D


def S4(a, b, r):
    D = dist([x for x in r if x > 0])
    ts = [Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b]
    return sum(p for x, p in D.items() for t in ts if abs(x) > t)


class Fail(Exception): pass


def eval_leaf(files, nid, node, a, b, v, d, r, stats, eps, s4):
    kind, box, data = node
    m = box[6]; rr = list(r) + [Fr(0)] * (m + 1)
    if kind == 'P': raise Fail('point in pruned box %d' % nid)
    if kind not in 'KQL': raise Fail('bad leaf kind %d' % nid)
    dv = derive(box)
    if dv is None: raise Fail('point in box derived empty %d' % nid)
    t = [Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b]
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
        if not (eps <= EPSK): raise Fail('K leaf with eps above its margin %d' % nid)
        if not (v >= Fr(1, 4) and c * c / v <= Fr(347, 1000) ** 2 and 1 / v >= Fr(7, 20) ** 2 and b >= c):
            raise Fail('black-box hypotheses fail on point %d' % nid)
        stats['K'] += 1; return
    peeled = rr[:m]; C = 1 << m; T = 1 + a + b
    p = [a, b] + peeled
    sums = sorted(sum(-p[k] if (neg >> k) & 1 else p[k] for k in range(m + 2)) - T for neg in range(1 << (m + 2)))
    def Hact(y):   # N(y)+N(-y)-C, N(y) = #{u + y > 0}
        return (len(sums) - bisect.bisect_right(sums, -y)) + (len(sums) - bisect.bisect_right(sums, y)) - C
    DX = dist(rest)
    if kind == 'Q':
        J, tn, td = data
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
    Hc = {}; EH = Fr(0)
    okA = okB = True
    for y, pr in DX.items():
        Hy = Hact(y); Hc[y] = Hy; EH += pr * Hy
        ay = abs(y) * J; ia = int(ay)
        cells = [min(ia, N)]
        if ay == ia and ia >= 1: cells.append(min(ia - 1, N))
        for i in cells:
            if Hy > Hs[i]: raise Fail('H(y)>H_i %d y=%s i=%d' % (nid, y, i))
        if kind == 'Q':
            lhs = Hy + eps * C; w = 2 * J * J * y * y - Bq
            if lhs > Fr(tn, td) * w: okA = False
            if lhs > Fr(tn, td) / eps.denominator * w: okB = False
    if EH != C * (s4 - 1): raise Fail('identity C(S4-1)=E H(X) fails %d' % nid)
    if EH + eps * C > 0: raise Fail('E H(X) + eps C > 0 at leaf %d' % nid)
    if kind == 'Q' and not (okA or okB): raise Fail('Q pointwise fails at %d' % nid)
    if kind == 'L':
        ok_any = False
        for Delta in ([Dd] if eps.denominator == 1 else [Dd * eps.denominator, Dd]):
            def f(x):
                s = 1 if x >= 0 else -1; z = abs(x) * J
                if z >= N: return s * Fr(J * F[N], Delta)
                i = int(z); fr = z - i
                return s * Fr(J, Delta) * (F[i] + fr * (F[i + 1] - F[i]))
            def G(x):
                hx = Hc[x] if x in Hc else Hact(x)
                return x * f(x) - hx - eps * C
            Vs = Fr(Bq, 2 * J * J); ok = True
            for w in sorted(set(rest)):
                k = rest.index(w); others = rest[:k] + rest[k + 1:]
                for x in dist(others):
                    lo_, hi_ = x - w, x + w
                    gl, gh = G(lo_), G(hi_)
                    if gl < 0 or gh < 0 or 2 * Vs * (f(hi_) - f(lo_)) > (hi_ - lo_) * (gl + gh): ok = False; break
                if not ok: break
            if not rest and G(Fr(0)) < 0: ok = False
            if ok: ok_any = True; break
        if not ok_any: raise Fail('L: G<0 or (S) fails at an actual pair, leaf %d' % nid)
    stats[kind] += 1


def trace(nodes, ch, rootidx, files, a, b, r, stats, eps, s4):
    v = sum(x * x for x in r); d = a - b
    cand = [n for n in rootidx if contains(nodes[n][1], v, d, r)]
    if not cand: raise Fail('no root contains point')
    nid = cand[-1] if len(cand) > 1 and (len(r) % 2) else cand[0]   # on shared boundaries exercise both roots
    while True:
        node = nodes[nid]
        if node[0] in 'PKQL':
            eval_leaf(files, nid, node, a, b, v, d, r, stats, eps, s4); return nid, node[1][6]
        nxt = [c for c in ch[nid] if contains(nodes[c][1], v, d, r)]
        if not nxt: raise Fail('point in no child of %d (%s)' % (nid, node[0]))
        nid = nxt[-1] if (len(nxt) > 1 and nid % 2) else nxt[0]


def make(r, d):
    r = sorted(r, reverse=True)
    v = sum(x * x for x in r)
    b = (v + (d - 1) ** 2 / 2 - 1) / 2
    a = b + d
    if b <= 0 or (r and b < r[0]) or any(x > 1 or x < 0 for x in r) or d < 0: return None
    if not (Fr(1, 4) <= v <= 10): return None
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
        if c: return c


def near(xf, den, j=0):
    return Fr(math.ceil(xf * den) + j, den)


def gen_extreme(rng, i):
    typ = i % 12
    for _ in range(100000):
        den = rng.choice([4096, 10 ** 6, 65536, 3 * 2 ** 20]); j = rng.randint(0, 3)
        if typ == 0:    # near (1^N): all N weights equal; a=b>=x, d=0 (or tiny)
            Nn = rng.randint(5, 14); h = math.sqrt(2 * Nn) - 2; x = near(1 / h, den, j)
            r = [x] * (Nn - 2); d = Fr(0) if rng.random() < 0.7 else Fr(rng.randint(0, 3), den)
            if Nn == 11 and rng.random() < 0.5: d = Fr(0)
        elif typ == 1:  # near (2,1^k): a=2x, b=x, residual x^(k-1)
            k = rng.randint(4, 10); h = math.sqrt(2 * (4 + k)) - 3; x = near(1 / h, den, 0)
            if x > 1: x = Fr(1)
            r = [x] * (k - 1); d = x - Fr(j + rng.randint(0, 6), den)
        elif typ == 2:  # many equal small steps
            k = rng.randint(12, 60); x = Fr(rng.randint(20, 120), 256 * rng.choice([1, 3]))
            r = [x] * k; d = rng.choice([Fr(0), Fr(1), Fr(2), rq(rng, 0, 1), rq(rng, 1, 2), rq(rng, 2, 5)])
        elif typ == 3:  # a_3 = h exactly (r_1 = 1), possibly several
            r = [Fr(1)] * rng.randint(1, 4) + [rq(rng, 0, 1) for _ in range(rng.randint(0, 6))]
            d = rng.choice([Fr(0), Fr(1), Fr(2), rq(rng, 0, 1), rq(rng, 1, 2), rq(rng, 2, 6)])
        elif typ == 4:  # v = 1/4 exactly (forces the ray)
            r = list(rng.choice([[Fr(1, 2)], [Fr(1, 4)] * 4, [Fr(3, 10), Fr(4, 10)], [Fr(1, 6)] * 9, [Fr(1, 10)] * 25, [Fr(1, 8)] * 16]))
            d = rng.choice([rq(rng, 2, 8), Fr(3), Fr(4), Fr(1) + Fr(math.ceil(math.sqrt(2 * (1 + 2 * float(r[0])) - 0.5) * den), den)])
        elif typ == 5:  # v = 10 exactly
            r = list(rng.choice([[Fr(1)] * 10, [Fr(1)] * 9 + [Fr(3, 5), Fr(4, 5)], [Fr(1)] * 8 + [Fr(3, 5), Fr(4, 5)] * 2, [Fr(1, 2)] * 40, [Fr(1)] * 5 + [Fr(1, 2)] * 20]))
            d = rng.choice([Fr(0), Fr(1), Fr(2), rq(rng, 0, 1), rq(rng, 1, 2), rq(rng, 2, 7)])
        elif typ == 6:  # d = 0, 1, 2 exactly, generic residual
            r = [rq(rng, 0, 1) for _ in range(rng.randint(1, 10))]; d = Fr(rng.choice([0, 1, 2]))
        elif typ == 7:  # ties at mesh points / root boundaries
            k = rng.randint(1, 9); x = Fr(rng.randint(1, W), W); r = [x] * k
            d = Fr(rng.randint(0, 16), 16) if rng.random() < 0.8 else Fr(2)
        elif typ == 8:  # black-box region: two small values
            w1 = Fr(rng.randint(40, 90), 256); w2 = w1 - Fr(rng.randint(0, 20), 256)
            r = [w1] * rng.randint(1, 8) + [w2] * rng.randint(5, 25); d = rng.choice([rq(rng, 0, 1), rq(rng, 2, 4), rq(rng, 1, 2)])
        elif typ == 9:  # 6-9 weights near 1/2 plus small ones, d near 0, 1, 2
            k = rng.randint(6, 9); r = [Fr(1, 2) + Fr(rng.randint(-16, 16), 4096) for _ in range(k)] + [Fr(rng.randint(1, 60), 256)] * rng.randint(0, 3)
            e = Fr(rng.randint(0, 50), 10 ** 6); d = rng.choice([e, 2 + e, Fr(1) - e, Fr(1) + e, 2 - e])
        elif typ == 10: # v = 7/2 exactly and K/Q interface
            r = list(rng.choice([[Fr(1)] * 3 + [Fr(1, 2)] * 2, [Fr(1, 2)] * 14, [Fr(1)] * 2 + [Fr(3, 5), Fr(4, 5)] + [Fr(1, 2)] * 2, [Fr(1, 4)] * 56]))
            d = rng.choice([Fr(0), Fr(1), Fr(2), rq(rng, 0, 1), rq(rng, 2, 5)])
        else:           # equal weights family (k copies of x) with x up to 1, 8..12 copies (deep peel)
            k = rng.randint(8, 12); x = rq(rng, Fr(1, 3), 1); r = [x] * k; d = rng.choice([Fr(0), rq(rng, 0, 1), rq(rng, 2, 3)])
        c = make(r, d)
        if c: return c
    raise RuntimeError('generator stuck typ %d' % typ)


def main():
    seed, nrand, next_, EN, ED = (int(x) for x in sys.argv[1:6]); files = sys.argv[6:]
    eps = Fr(EN, ED)
    if eps.denominator != ED and EN != 0: raise SystemExit('give eps in lowest terms')
    rng = random.Random(seed)
    nodes, ch, roots = load(files)
    print('loaded nodes=%d roots=%d eps=%s' % (len(nodes), len(roots), eps), flush=True)
    stats = defaultdict(int); fails = 0; depthhist = defaultdict(int); kinds = defaultdict(int); typfail = defaultdict(int)
    worst = Fr(0); wcfg = None; nrefl = 0; nray = 0; bnd = defaultdict(int)
    cfgs = [('rand', gen_random(rng)) for _ in range(nrand)] + [('ext%d' % (i % 12), gen_extreme(rng, i)) for i in range(next_)]
    for j, (lab, (a, b, r)) in enumerate(cfgs):
        try:
            v = sum(x * x for x in r); d = a - b
            if (1 + a + b) ** 2 != 2 * (a * a + b * b + v): raise Fail('normalisation')
            s4 = S4(a, b, r)
            if s4 > 1 - eps: raise Fail('S4 > 1 - eps (COUNTEREXAMPLE to (M)?) S4=%s' % s4)
            if s4 > worst: worst, wcfg = s4, (a, b, r)
            if v == Fr(1, 4): bnd['v=1/4'] += 1
            if v == 10: bnd['v=10'] += 1
            if d in (0, 1, 2): bnd['d=%s' % d] += 1
            if r[0] == 1: bnd['a3=h'] += 1
            if 1 < d < 2:
                a2 = b + 2 - d
                s4b = S4(a2, b, r)
                if s4b < s4: raise Fail('reflection decreased S4')
                if s4b > 1 - eps: raise Fail('reflected S4 > 1 - eps')
                a, s4 = a2, s4b; nrefl += 1
            if a - b >= 2: nray += 1
            nid, m = trace(nodes, ch, roots, files, a, b, r, stats, eps, s4)
            depthhist[m] += 1; kinds[nodes[nid][0]] += 1
        except Fail as e:
            fails += 1; typfail[lab] += 1
            if fails <= 30: print('FAIL cfg', j, lab, 'a=%s b=%s r=%s' % (a, b, [str(x) for x in r]), e, flush=True)
    print('configs=%d fails=%d leafkinds=%s peel_depths=%s reflected=%d ray=%d boundary_hits=%s fail_by_type=%s' % (
        len(cfgs), fails, dict(kinds), dict(sorted(depthhist.items())), nrefl, nray, dict(bnd), dict(typfail)))
    print('worst S4=%s (=%.6f), 1-eps=%.9f' % (worst, float(worst), float(1 - eps)))
    if wcfg: print('worst cfg a=%s b=%s r=%s' % (wcfg[0], wcfg[1], [str(x) for x in wcfg[2]]))


if __name__ == '__main__':
    main()
