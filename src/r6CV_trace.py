"""Round 6 budget copy: python3 -m src.r6CV_trace <seed> <count> <EN> <ED> certs...; checks four-tail sum <= 1-EN/ED.
Worker CV falsification tracer for the n = 0 cover (certificates from r5CV_cover).

    python3 -m src.r5CV_trace <seed> <count> cert1 [cert2 ...]

For each random exact rational configuration (h-units: residual weights r_1>=r_2>=..., all <= 1,
v = sum r^2 in [1/4,10], d >= 0, b = (v+(d-1)^2/2-1)/2 >= r_1, a = b+d):
  * exact strict-tail probability Pr(eta.p > T) by full enumeration, must be <= 1/8;
  * reduce d in (1,2) to 2-d, trace through the tree to a leaf containing the configuration;
  * evaluate the leaf certificate on the configuration exactly:
      P: must not happen (feasible point in a pruned box);
      K: black-box hypotheses c_*<=17/50, s>=sqrt(2/7) checked on the point;
      Q/L: actual thresholds >= tau, actual peeled weights in derived intervals, remaining steps
           <= cap, Var X <= U_*, actual H(y) <= H_i on every cell (H_i recomputed here, third
           implementation), Q: H_i <= t(2i^2-B); L: G_i >= 0 and inequality (S) at every actual
           pair (X_i - w, X_i + w) with the interpolated f; and E H(X) <= 0 exactly.
"""
import sys, random
from fractions import Fraction as Fr
from itertools import product
from bisect import bisect_left

W = 256
EN, ED = 0, 1


def load(paths):
    nodes = {}; children = {}; roots = {}
    for p in paths:
        with open(p, 'rb') as f:
            pending = None
            while True:
                off = f.tell(); line = f.readline()
                if not line:
                    break
                t = line.split()
                if t[0] == b'R':
                    pending = (int(t[1]), int(t[2])); continue
                nid = int(t[0]); par = int(t[1]); kind = t[2].decode()
                vals = list(map(int, t[3:10])); m = vals[6]
                lohi = list(map(int, t[10:10 + 2 * m]))
                rest = t[10 + 2 * m:]
                extra = None
                if kind == 'Q':
                    extra = (int(rest[1]), int(rest[2]), int(rest[3]))
                elif kind == 'L':
                    extra = (p, off)
                elif kind == 'X':
                    extra = int(rest[1])
                box = dict(vlo=vals[0], vhi=vals[1], dlo=vals[2], dhi=vals[3], ray=vals[4], cap=vals[5], m=m,
                           lo=lohi[0::2], hi=lohi[1::2])
                nodes[nid] = (kind, box, extra)
                if par >= 0:
                    children.setdefault(par, []).append(nid)
                if pending is not None:
                    roots[pending] = nid; pending = None
    return nodes, children, roots


def contains(box, cfg):
    r, d, v = cfg['r'], cfg['d'], cfg['v']
    if not (Fr(box['vlo'], W) <= v <= Fr(box['vhi'], W)):
        return False
    if box['ray']:
        if d < 2:
            return False
    elif not (Fr(box['dlo'], W) <= d <= Fr(box['dhi'], W)):
        return False
    m = box['m']
    rr = r + [Fr(0)] * (m + 1)
    for k in range(m):
        if not (Fr(box['lo'][k], W) <= rr[k] <= Fr(box['hi'][k], W)):
            return False
    return rr[m] <= Fr(box['cap'], W)


def derive(box):
    """Third implementation of the sound tightening (real-valued, Fractions)."""
    m = box['m']; vlo = Fr(box['vlo'], W); vhi = Fr(box['vhi'], W)
    ub = Fr(1)
    if not box['ray']:
        dlo = Fr(box['dlo'], W); dhi = Fr(box['dhi'], W)
        bmax = (vhi + (1 - dlo) ** 2 / 2 - 1) / 2
        if bmax <= 0:
            return None
        ub = min(ub, Fr(-((-bmax * W).numerator // (bmax * W).denominator), 1) / W)  # ceil to mesh
    hi = []; prev = ub
    for k in range(m):
        prev = min(Fr(box['hi'][k], W), prev); hi.append(prev)
    cap = min(Fr(box['cap'], W), prev)
    lo = [Fr(x, W) for x in box['lo']]
    for k in range(m - 2, -1, -1):
        lo[k] = max(lo[k], lo[k + 1])
    lo = [max(Fr(0), x) for x in lo]
    if any(lo[k] > hi[k] for k in range(m)):
        return None
    U = vhi - sum(x * x for x in lo)
    if U < 0:
        return None
    un = U * W * W  # integer
    s = int(un) ; import math
    cs = math.isqrt(int(un)); cs = cs if cs * cs == un else cs + 1
    cap = min(cap, Fr(cs, W))
    if cap == 0 and vlo > sum(x * x for x in hi):
        return None
    Ustar = max(Fr(1, W * W), U)
    rm = lo[0] if m else Fr(0)
    if not box['ray']:
        t2 = max(1 + 2 * rm, vlo + (1 - dhi) ** 2 / 2)
        t3 = max(t2 + 2 * dlo, vlo + (1 + dlo) ** 2 / 2)
    else:
        t2 = max(1 + 2 * rm, vlo + Fr(1, 2)); t3 = max(t2 + 4, vlo + Fr(9, 2))
    tau = [Fr(1), t2, t3, t2 + t3 - 1]
    return dict(lo=lo, hi=hi, cap=cap, U=Ustar, tau=tau, c1=hi[0] if m else cap)


def ingroup(m, lead, signs):
    neg = [lead >> 1 & 1, lead & 1] + [0 if s > 0 else 1 for s in signs]
    tot = sum(neg)
    if m == 3: return neg[0] == 0 and tot == 1
    if m == 4: return (tot == 1 and sum(neg[:4]) == 1) or (tot == 2 and neg[4] and neg[5])
    if m == 6: return tot == 2
    if m == 8: return neg[0] == 0 and tot == 3
    return False


CAPS = {3: 5, 4: 9, 6: 42, 8: 112}


def hcells(box, dv, J, N):
    m = box['m']; C = 2 ** m
    pats = []
    for lead in range(4):
        for signs in product((1, -1), repeat=m):
            S = sum(dv['hi'][k] if signs[k] > 0 else -dv['lo'][k] for k in range(m))
            pats.append((dv['tau'][lead] - S, m in CAPS and ingroup(m, lead, signs)))
    H = []
    for i in range(N):
        cnt = [0, 0]
        for q, g in pats:
            cnt[g] += (Fr(i + 1, J) > q) + (Fr(-i, J) > q)
        if m in CAPS:
            cnt[1] = min(cnt[1], CAPS[m])
        H.append(min(ED * (cnt[0] + cnt[1]), ED * 4 * C) - (ED - EN) * C)
    H.append(ED * 4 * C - (ED - EN) * C)
    return H


def actual_q(cfg, m):
    a, b, r = cfg['a'], cfg['b'], cfg['r']
    rr = r + [Fr(0)] * m
    t = [Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b]
    q = []
    for lead in range(4):
        for signs in product((1, -1), repeat=m):
            q.append(t[lead] - sum(sg * rr[k] for k, sg in enumerate(signs)))
    q.sort()
    return q


def actual_H(q, m, y):
    """exact H(y) = #{s+y>t} + #{s-y>t} - C, with q = t - s sorted"""
    return bisect_left(q, y) + bisect_left(q, -y) - 2 ** m


def sup_H_on(q, m, lo, hi):
    """exact sup of H over the closed interval [lo, hi] (H piecewise constant, breakpoints +-q)"""
    pts = sorted(set([lo, hi] + [abs(x) for x in q if lo <= abs(x) <= hi]))
    cand = pts + [(pts[i] + pts[i + 1]) / 2 for i in range(len(pts) - 1)]
    return max(actual_H(q, m, y) for y in cand)


def dist(ws):
    """exact law of sum of w*eps as dict value->prob"""
    dd = {Fr(0): Fr(1)}
    for w in ws:
        nd = {}
        for x, p in dd.items():
            for s in (w, -w):
                nd[x + s] = nd.get(x + s, 0) + p / 2
        dd = nd
    return dd


def exact_prob(cfg):
    a, b, r = cfg['a'], cfg['b'], cfg['r']
    T = 1 + a + b
    dl = dist([a, b] + r)
    return sum(p for x, p in dl.items() if x > T)


def read_F(extra):
    p, off = extra
    with open(p, 'rb') as f:
        f.seek(off); t = f.readline().split()
    i = t.index(b'|')
    J, D, N = int(t[i + 1]), int(t[i + 2]), int(t[i + 3])
    F = [0] + [int(x) for x in t[i + 4:i + 4 + N]]
    return J, D, N, F


def check_leaf(kind, box, extra, cfg):
    m = box['m']; r = cfg['r'] + [Fr(0)] * (m + 1)
    dv = derive(box)
    if kind == 'P':
        return 'feasible point in pruned box'
    if dv is None:
        return 'derive says infeasible but point exists'
    # derived bounds must hold on the point
    t = [Fr(1), 1 + 2 * cfg['b'], 1 + 2 * cfg['a'], 1 + 2 * cfg['a'] + 2 * cfg['b']]
    if any(t[k] < dv['tau'][k] for k in range(4)):
        return 'threshold bound violated'
    for k in range(m):
        if not (dv['lo'][k] <= r[k] <= dv['hi'][k]):
            return 'derived peeled interval violated'
    rest = [w for w in cfg['r'][m:] if w > 0]
    if rest and max(rest) > dv['cap']:
        return 'derived cap violated'
    VX = sum(w * w for w in rest)
    if VX > dv['U']:
        return 'U_* violated'
    if kind == 'K':
        if Fr(EN, ED) > 1 - Fr(999996059169648829, 10 ** 18):
            return 'eps exceeds black-box margin'
        ok = box['vhi'] * 2 <= 7 * W and cfg['v'] <= Fr(7, 2) and cfg['r'][0] ** 2 * 10000 <= 1156 * cfg['v']
        return None if ok else 'black-box hypotheses fail on point'
    if kind == 'Q':
        J, tn, td = extra
    else:
        J, D, N, F = read_F(extra)
    N = 6 * J if 2 * box['vhi'] <= 7 * W else 16 * J
    H = hcells(box, dv, J, N)
    # actual H <= H_i on each finite cell (exact supremum over the closed cell); exterior: H <= 3C always
    q = actual_q(cfg, m)
    for i in range(N):
        if ED * (sup_H_on(q, m, Fr(i, J), Fr(i + 1, J)) + 2 ** m) - (ED - EN) * 2 ** m > H[i]:
            return 'actual H exceeds cell bound at cell %d' % i
    Mx = -(-2 * J * dv['cap'].numerator // dv['cap'].denominator) if dv['cap'] > 0 else 1
    M = max(1, int(Mx)); B = -((-2 * J * J * dv['U']).numerator // (2 * J * J * dv['U']).denominator) if False else None
    Bf = 2 * J * J * dv['U']; B = -(-Bf.numerator // Bf.denominator)
    if kind == 'Q':
        if any(H[i] * td > tn * (2 * i * i - B) for i in range(N + 1)):
            return 'quadratic certificate fails'
    else:
        G = [i * F[i] - H[i] * D for i in range(N + 1)]
        if min(G) < 0:
            return 'G negative'
        def fgrid(z):  # F interpolated at grid coordinate z (Fraction), odd, constant beyond N
            s = 1 if z >= 0 else -1; z = abs(z)
            if z >= N: return s * F[N]
            i = int(z); fr = z - i
            return s * (F[i] + (F[i + 1] - F[i]) * fr)
        def gcell(z):
            j = z.numerator // z.denominator  # floor
            j = max(-N - 1, min(N, j))
            return G[j] if j >= 0 else G[-j - 1]
        for idx, w in enumerate(rest):
            others = rest[:idx] + rest[idx + 1:]
            for s in dist(others):
                x = (s - w) * J; y = (s + w) * J
                if B * (fgrid(y) - fgrid(x)) > (y - x) * (gcell(x) + gcell(y)):
                    return 'inequality (S) fails at an actual pair'
    # conclusion: E H(X) <= 0 exactly
    dX = dist(rest)
    EH = sum(p * actual_H(q, m, x) for x, p in dX.items())
    if EH + 2 ** m > (1 - Fr(EN, ED)) * 2 ** m:
        return 'E H_eps(X) > 0'
    return None


def trace(nodes, children, roots, cfg):
    v, d = cfg['v'], cfg['d']
    k = None
    for kk in range(156):
        if Fr(64 + 16 * kk, W) <= v <= Fr(80 + 16 * kk, W):
            k = kk; break
    if d >= 2:
        j = 16
    else:
        j = min(15, int(d * 16))
    nid = roots[(k, j)]
    path = 0
    while True:
        kind, box, extra = nodes[nid]
        if not contains(box, cfg):
            return None, 'config not in node box (gap)'
        if kind in 'XS':
            nxt = [c for c in children.get(nid, []) if contains(nodes[c][1], cfg)]
            if not nxt:
                return None, 'no child contains config'
            nid = random.choice(nxt); path += 1
            continue
        if kind == 'U':
            return kind, 'unresolved leaf'
        DEPTHS.append((path, box['m']))
        return kind, check_leaf(kind, box, extra, cfg)


HARD = False
DEPTHS = []


def rnd_cfg(rng):
    for _ in range(10000):
        if HARD:  # near-extremal region: several weights close to 1/2 (or to b), d close to 0
            k = rng.randint(4, 11)
            base = Fr(rng.randint(100, 160), W)
            r = sorted([base - Fr(rng.randint(0, 6), 4 * W) for _ in range(k)], reverse=True)
            v = sum(x * x for x in r)
            if not (Fr(1, 4) <= v <= 10):
                continue
            d = Fr(rng.randint(0, 40), 10 * W) if rng.random() < 0.8 else 2 - Fr(rng.randint(0, 40), 10 * W)
            b = (v + (d - 1) ** 2 / 2 - 1) / 2
            if b < r[0]:
                continue
            return dict(r=r, d=d, v=v, b=b, a=b + d)
        style = rng.random()
        nr = rng.randint(1, 11)
        if style < 0.3:  # near-equal weights, mesh-aligned
            base = Fr(rng.randint(40, 256), W)
            r = [base - Fr(rng.choice([0, 0, 0, 1]), W) for _ in range(nr)]
        elif style < 0.5:
            r = [Fr(rng.randint(1, 256), 256) for _ in range(nr)]
        else:
            r = [Fr(rng.randint(1, 10 ** 6), 10 ** 6) for _ in range(nr)]
        r.sort(reverse=True)
        v = sum(x * x for x in r)
        if not (Fr(1, 4) <= v <= 10):
            continue
        u = rng.random()
        if u < 0.6:
            d = Fr(rng.randint(0, 10 ** 4), 10 ** 4)
        elif u < 0.7:
            d = Fr(rng.randint(0, 16), 16)
        elif u < 0.85:
            d = 1 + Fr(rng.randint(0, 10 ** 4), 10 ** 4)
        else:
            d = 2 + Fr(rng.randint(0, 3 * 10 ** 4), 10 ** 4)
        b = (v + (d - 1) ** 2 / 2 - 1) / 2
        if b < r[0]:
            continue
        return dict(r=r, d=d, v=v, b=b, a=b + d)
    raise RuntimeError


def main():
    global HARD
    seed = int(sys.argv[1]); cnt = int(sys.argv[2])
    if seed < 0:
        HARD = True; seed = -seed
    random.seed(seed); rng = random.Random(seed)
    global EN, ED
    EN, ED = int(sys.argv[3]), int(sys.argv[4])
    nodes, children, roots = load(sys.argv[5:])
    worst = Fr(0)
    print('loaded', len(nodes), 'nodes', flush=True)
    stats = {}; fails = 0
    for it in range(cnt):
        cfg = rnd_cfg(rng)
        p = exact_prob(cfg)
        worst = max(worst, 8 * p)
        if 8 * p > 1 - Fr(EN, ED):
            print('TARGET VIOLATED', cfg); fails += 1
        c2 = dict(cfg)
        if 1 < cfg['d'] < 2:   # reduction d -> 2-d (b, residual kept, a replaced)
            c2['d'] = 2 - cfg['d']; c2['a'] = c2['b'] + c2['d']
            if exact_prob(c2) < p:
                print('REDUCTION MONOTONICITY VIOLATED', cfg); fails += 1
        kind, err = trace(nodes, children, roots, c2)
        stats[kind] = stats.get(kind, 0) + 1
        if err:
            fails += 1
            print('FAIL', it, kind, err, 'r=', [str(x) for x in cfg['r']], 'd=', cfg['d'], 'v=', cfg['v'])
        if (it + 1) % 250 == 0:
            print('progress', it + 1, stats, 'fails', fails, flush=True)
    print('largest exact four-tail sum seen', worst, float(worst))
    print('DONE count', cnt, 'leaf kinds', stats, 'fails', fails,
          'max tree depth', max(x[0] for x in DEPTHS), 'max peeled m', max(x[1] for x in DEPTHS),
          'leaves with m>=6', sum(1 for x in DEPTHS if x[1] >= 6))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
