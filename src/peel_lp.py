"""Peel-off LP and two-block (domination + ramp) certificates (Task 4c, duality worker).

Integer-level form. X = K1 e1 + K2 e2 + sum_j c_j e_j + U, U = Rademacher sum of Uw (grid p + 2Z),
N = sum of squares, m1 = isqrt(2N) + 1. For pattern y = sigma.c and s in (K1+K2, K1-K2, K2-K1, -K1-K2)
the event {X > sqrt(2N)} is {U >= l}, l = m1 - s - y (exact, also if 2N is a square).
Target  <=>  A := sum_{sigma, s} T(l) <= 2^(r-1),  T(l) = Pr(U >= l).
A level l <= 0 is a NEGATIVE threshold; T(l) = 1 - T(x), x = 1 - l >= 1 (symmetry).

LP_uni(levels, K, M, p): sup of sum_l Pr(V >= l) over symmetric unimodal V on p + 2Z with
support in [-M, M] and E V^2 = K. Unimodal laws = mixtures of U_m (m = p, p+2, ..., M; E U_m^2 =
m(m+2)/3), so the LP value is the upper concave envelope of the points (m(m+2)/3, f(m)) at K; it is
returned exactly with the dual line (alpha, beta): f(m) <= alpha + beta m(m+2)/3 for all m is
VERIFIED in exact rationals, and the primal two-uniform law attaining it.

Domination (Lemma D, memos/mixture_peel.md): U lattice log-concave, integer x >= 1, y0 = least grid
point >= x, integer l >= x:  T(l) <= T(x) * T(l - y0 + p) / T(p).

Two-block certificate for one vector: negatives j (levels l_j <= 0, x_j = 1 - l_j); each positive
level is assigned to a block j with l >= x_j (dominated) or to the free block F. Sufficient:
  (D_j)  sum_{l in B_j} T(l - y0_j + p) <= T(p)          for each j,
  (F)    sum_{l in F} T(l) <= 2^(r-1) - #negatives.
'exact' mode uses the true T; 'lp' mode replaces left sides by LP_uni values and T(p) by 1/2.
"""
import sys
from fractions import Fraction as F
from itertools import product
from math import isqrt
from src import peel_core as P


def levels(K1, K2, cs, Uw):
    N = K1 * K1 + K2 * K2 + sum(c * c for c in cs) + sum(u * u for u in Uw)
    m1 = isqrt(2 * N) + 1
    out = []
    for sig in product((1, -1), repeat=len(cs)):
        y = sum(a * b for a, b in zip(sig, cs))
        out.append((sig, y, [m1 - s - y for s in (K1 + K2, K1 - K2, K2 - K1, -K1 - K2)]))
    return out


def unif_ge(m, l):
    """Pr(U_m >= l), U_m uniform on {-m, -m+2, ..., m}."""
    i0 = max(0, -((-(l + m)) // 2))   # ceil((l+m)/2)
    c = m + 1 - i0
    return F(max(0, min(m + 1, c)), m + 1)


def lp_uni(levs, K, M, p):
    """Exact sup over unimodal symmetric V on p+2Z, |V| <= M, E V^2 = K of sum Pr(V >= l)."""
    K = F(K)
    ms = list(range(p, M + 1, 2))
    g = [F(m * (m + 2), 3) for m in ms]
    f = [sum((unif_ge(m, l[0]) * l[1]) if isinstance(l, tuple) else unif_ge(m, l) for l in levs)
         for m in ms]
    if K > g[-1]:
        return None
    # float search for the best chord, then exact verification of the dual line
    gf = [float(x) for x in g]
    ff = [float(x) for x in f]
    Kf = float(K)
    best, arg = -1.0, None
    lo = [i for i in range(len(ms)) if g[i] <= K]
    hi = [i for i in range(len(ms)) if g[i] >= K]
    for i in lo:
        for j in hi:
            if g[j] == g[i]:
                v = ff[i]
            else:
                lam = (gf[j] - Kf) / (gf[j] - gf[i])
                v = lam * ff[i] + (1 - lam) * ff[j]
            if v > best + 1e-15:
                best, arg = v, (i, j)

    def exact_line(i, j):
        if g[i] == g[j]:
            return None
        beta = (f[j] - f[i]) / (g[j] - g[i])
        alpha = f[i] - beta * g[i]
        return alpha, beta

    def check(i, j):
        if g[i] == g[j]:          # K is exactly g(m): value f(m) needs a supporting line
            return None
        al, be = exact_line(i, j)
        if all(f[t] <= al + be * g[t] for t in range(len(ms))):
            return al, be
        return None

    i, j = arg
    line = check(i, j)
    if line is None:              # exact fallback
        bestv, arg = None, None
        for i in lo:
            for j in hi:
                if g[i] == g[j]:
                    v = f[i]
                else:
                    lam = (g[j] - K) / (g[j] - g[i])
                    v = lam * f[i] + (1 - lam) * f[j]
                if bestv is None or v > bestv:
                    bestv, arg = v, (i, j)
        i, j = arg
        if g[i] == g[j]:
            return bestv, ((ms[i], F(1)),), None
        line = exact_line(i, j)
        if not all(f[t] <= line[0] + line[1] * g[t] for t in range(len(ms))):
            line = None           # value still exact (max over all chords of a 2-constraint LP)
    lam = (g[j] - K) / (g[j] - g[i])
    val = lam * f[i] + (1 - lam) * f[j]
    return val, ((ms[i], lam), (ms[j], 1 - lam)), line


def two_block(K1, K2, cs, Uw, mode, M=None):
    """Returns (ok, info). mode 'exact' (true T, needs U log-concave) or 'lp'."""
    T = P.Tail(P.law(Uw))
    tot = T.tot
    Tf = lambda l: F(T.ge(l), tot)
    p = sum(Uw) % 2
    K = sum(u * u for u in Uw)
    if M is None:
        M = sum(Uw)
    r = len(cs)
    L = levels(K1, K2, cs, Uw)
    neg = []
    pos = []
    for sig, y, ls in L:
        for i, l in enumerate(ls):
            (neg if l <= 0 else pos).append((sig, i, l))
    cap_free = F(2 ** (r - 1) - len(neg))
    xs = [1 - l for (_, _, l) in neg]
    y0s = [x + ((x - p) % 2) for x in xs]
    # assignment search (exact costs): each positive level -> a block j with l >= x_j, or F.
    # DFS over levels with nonzero tail, largest first; natural assignment tried first.
    Tp = Tf(p)
    items = [(sig, l) for (sig, i, l) in pos if T.ge(l) > 0]
    items.sort(key=lambda t: -T.ge(t[1]))

    def opts(sig, l):
        o = []
        for j, (sj, _, _) in enumerate(neg):
            if l >= xs[j]:
                nat = (sig == sj or sig == tuple(-a for a in sj))
                o.append((0 if nat else 1, j))
        o.sort()
        return [j for _, j in o] + ['F']
    caps = [Tp] * len(neg) + [cap_free]
    used = [F(0)] * (len(neg) + 1)
    assign = [None] * len(items)
    found = [False]

    def dfs(t):
        if t == len(items):
            found[0] = True
            return True
        sig, l = items[t]
        for b in opts(sig, l):
            if b == 'F':
                c, bi = Tf(l), len(neg)
            else:
                c, bi = Tf(l - y0s[b] + p), b
            if used[bi] + c <= caps[bi]:
                used[bi] += c
                assign[t] = b
                if dfs(t + 1):
                    return True
                used[bi] -= c
        return False
    dfs(0)
    if not found[0]:              # keep the natural assignment for reporting
        assign = []
        for sig, l in items:
            o = opts(sig, l)
            assign.append(o[0] if (o[0] != 'F' and (sig == neg[o[0]][0] or sig == tuple(-a for a in neg[o[0]][0]))) else 'F')
    blocks = [[] for _ in neg]
    free = []
    for (sig, l), b in zip(items, assign):
        if b == 'F':
            free.append(l)
        else:
            blocks[b].append(l - y0s[b] + p)
    if mode == 'exact':
        return found[0], {'neg': len(neg), 'blocks': [sum(Tf(l) for l in B) for B in blocks],
                          'cap_block': Tp, 'F': sum(Tf(l) for l in free), 'cap_free': cap_free}

    def val(levs, _unused):
        if not levs:
            return F(0)
        if K == 0:
            return sum((Tf(l[0]) * l[1]) if isinstance(l, tuple) else Tf(l) for l in levs)
        return lp_uni(levs, K, M, p)[0]

    info = {'neg': len(neg), 'cap_free': cap_free}
    ok = True
    for j, B in enumerate(blocks):
        # linear form of (D_j): sup_V [sum_B Pr(V >= l) - Pr(V >= p)] <= 0
        v = val(B + [(p, -1)], True) if B else F(-1)
        info['D%d' % j] = (v, F(0))
        if v > 0:
            ok = False
    vF = val(free, False)
    info['F'] = (vF, cap_free)
    if vF > cap_free:
        ok = False
    return ok, info


def true_A(K1, K2, cs, Uw):
    tv, _ = P.peeled_value(K1, K2, cs, Uw)    # = 4 Pr = A / 2^r
    return tv


def direct_lp(K1, K2, cs, Uw, M=None):
    """LP_uni on all 4*2^r levels (no domination). Returns (value/2^r, law); target-type bound <= 1/2."""
    p = sum(Uw) % 2
    K = sum(u * u for u in Uw)
    if M is None:
        M = sum(Uw)
    levs = [l for _, _, ls in levels(K1, K2, cs, Uw) for l in ls]
    if K == 0:
        return F(sum(1 for l in levs if l <= 0), 2 ** len(cs)), None
    v, lawm, line = lp_uni(levs, K, M, p)
    return v / 2 ** len(cs), lawm


def verify_fake(K1, K2, cs, k, mix):
    """Explicit check of a fake law V = sum lam * U_m (exact): returns (E V^2, peeled objective)."""
    from collections import defaultdict
    mass = defaultdict(F)
    for m, lam in mix:
        for z in range(-m, m + 1, 2):
            mass[z] += F(lam) / (m + 1)
    var = sum(q * z * z for z, q in mass.items())
    N = K1 * K1 + K2 * K2 + sum(c * c for c in cs) + k
    m1 = isqrt(2 * N) + 1
    obj = F(0)
    for sig in product((1, -1), repeat=len(cs)):
        y = sum(a * b for a, b in zip(sig, cs))
        for s_ in (K1 + K2, K1 - K2, K2 - K1, -K1 - K2):
            obj += sum(q for z, q in mass.items() if z >= m1 - s_ - y)
    return var, obj / 2 ** len(cs), sum(mass.values())


def family(cs_list, K2max, DK, kmax, Mextra=0, Ubase=()):
    """Tabulate over (K1, K2, cs, 1^k)."""
    for cs in cs_list:
        stats = dict(n=0, direct_fail=0, tb_exact_fail=0, tb_lp_fail=0, eq=0, kmax_direct_fail=None, kmax_tb_lp_fail=None, both_fail=0, kmax_both_fail=None)
        lpfail_by_k = {}
        both_by_k = {}
        last_both = None
        worst_direct = (F(0), None)
        ex_tb_lp = None
        ex_tb_exact = None
        tight = []
        for k in range(0, kmax + 1):
            Uw = list(Ubase) + [1] * k
            if (Uw and all(u % 2 == 0 for u in Uw)) or P.lattice_class(Uw) != 'LC':
                continue
            for K2 in range(max(cs), K2max + 1):
                for K1 in range(K2, K2 + DK + 1):
                    stats['n'] += 1
                    if K2 < max(list(cs) + list(Ubase)):
                        continue
                    tv = true_A(K1, K2, list(cs), Uw)
                    if tv > F(1, 2):
                        print("COUNTEREXAMPLE", (K1, K2, cs, k), tv / 4, flush=True)
                    M = sum(Uw) + Mextra
                    dv, dl = direct_lp(K1, K2, list(cs), Uw, M)
                    if dv > F(1, 2):
                        stats['direct_fail'] += 1
                        stats['kmax_direct_fail'] = k
                        if dv - tv > worst_direct[0]:
                            worst_direct = (dv - tv, ((K1, K2, cs, k), tv, dv, dl))
                    ok_e, ie = two_block(K1, K2, list(cs), Uw, 'exact')
                    ok_l, il = two_block(K1, K2, list(cs), Uw, 'lp', M)
                    if not ok_e:
                        stats['tb_exact_fail'] += 1
                        ex_tb_exact = ex_tb_exact or ((K1, K2, cs, k), tv, ie)
                    if not ok_l:
                        stats['tb_lp_fail'] += 1
                        stats['kmax_tb_lp_fail'] = k
                        lpfail_by_k[k] = lpfail_by_k.get(k, 0) + 1
                        last_lp = ((K1, K2, cs, k), tv, il)
                        ex_tb_lp = ex_tb_lp or ((K1, K2, cs, k), tv, il)
                    if tv == F(1, 2):
                        stats['eq'] += 1
                    if dv > F(1, 2) and not ok_l:
                        stats['both_fail'] += 1
                        stats['kmax_both_fail'] = k
                        both_by_k[k] = both_by_k.get(k, 0) + 1
                        last_both = ((K1, K2, cs, k), tv, dv, il)
                    if F(1, 2) - tv <= F(1, 64) and k > 0:
                        tight.append(((K1, K2, cs, k), tv, dv, ok_l))
        print("family cs=%s, U=%s+1^k (LC only), K2<=%d, K1<=K2+%d, k<=%d, support bound M=sum(U)+%d" % (cs, list(Ubase), K2max, DK, kmax, Mextra))
        print("  ", stats)
        print("   largest LP-minus-true gap among direct-LP failures:", worst_direct)
        print("   first two-block(exact) failure:", ex_tb_exact)
        print("   first two-block(lp) failure:", ex_tb_lp)
        print("   two-block(lp) failures by k:", lpfail_by_k)
        print("   BOTH direct and two-block(lp) fail, by k:", both_by_k, "last:", last_both)
        if stats['tb_lp_fail']:
            print("   last two-block(lp) failure:", last_lp)
        print("   tight (1/2 - 4Pr <= 1/64, k>0): count", len(tight), "first 12:", tight[:12])
        sys.stdout.flush()


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "fake":
        for (K1, K2, cs, k, mix) in eval(sys.argv[2]):
            v, o, tot = verify_fake(K1, K2, cs, k, mix)
            print((K1, K2, cs, k), "law", mix, "mass", tot, "E V^2", v, "(=k?)", v == k,
                  "objective", o, "> 1/2:", o > F(1, 2), " true 4Pr:", true_A(K1, K2, list(cs), [1] * k))
    if which == "fam":
        cs_list = eval(sys.argv[2])
        family(cs_list, int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]),
               int(sys.argv[6]) if len(sys.argv) > 6 else 0,
               eval(sys.argv[7]) if len(sys.argv) > 7 else ())
