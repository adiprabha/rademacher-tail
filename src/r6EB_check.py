"""Reviewer EB, round 6: exact tests of B1-B8, O1, O2 and the C-0080(i) re-run.

Integer vector a (sorted desc, positive). Q = sum a_i^2, D = 2Q, r = sqrt(D) = sqrt2*||a||.
Every threshold is k + r with k integer; all comparisons are exact via gt_r / ge_r.
Usage: python3 -m src.r6EB_check b123 SEED NSAMP | b78 | o2 SEED NSAMP | exh N M
"""
import sys
import random
from fractions import Fraction as F
from itertools import product, combinations


def gt_r(n, D):  # n > sqrt(D)
    return n > 0 and n * n > D


def ge_r(n, D):  # n >= sqrt(D)
    return n >= 0 and n * n >= D


def dist(vals):
    d = {0: 1}
    for v in vals:
        nd = {}
        for s, c in d.items():
            nd[s + v] = nd.get(s + v, 0) + c
            nd[s - v] = nd.get(s - v, 0) + c
        d = nd
    return d


def prob(d, pred):
    tot = sum(d.values())
    return F(sum(c for s, c in d.items() if pred(s)), tot)


def tail(a, D):
    return prob(dist(a), lambda s: gt_r(s, D))


def boundary_patterns(a, D):
    out = []
    for eps in product((1, -1), repeat=len(a)):
        s = sum(x * e for x, e in zip(a, eps))
        if s >= 0 and s * s == D:
            out.append(eps)
    return out


def in_region(a):
    D = 2 * sum(x * x for x in a)
    return len(a) >= 3 and ge_r(a[0] + a[1] + a[2], D)


def c0_packet(a, D):  # Pr(|R| <= h), R = sum_{i>=3}, h = r - a1 - a2
    return prob(dist(a[2:]), lambda s: not gt_r(abs(s) + a[0] + a[1], D))


HEAD_I = [I for k in range(4) for I in combinations((0, 1, 2), k)]


def check_b123(a, stats):
    N = len(a)
    D = 2 * sum(x * x for x in a)
    s3 = a[0] + a[1] + a[2]
    assert ge_r(s3, D)
    T = tail(a, D)
    c0 = c0_packet(a, D)
    dY = dist(a[3:])
    # B1
    c0b1 = prob(dY, lambda Y: (not gt_r(s3 - Y, D)) and (not gt_r(Y - 2 * a[2] + s3, D)))
    assert c0 == c0b1, ("B1", a)
    # S6
    S6 = F(0)
    for I in HEAD_I:
        if I == () or I == (2,):
            continue
        AI = sum(a[i] for i in I)
        S6 += prob(dY, lambda Y, AI=AI: gt_r(Y - (2 * AI - s3), D))
    assert 1 - 8 * T == c0 - S6, ("B2a", a)
    # stopping events
    events = []

    def dfs(j, y, w):
        if j == N:
            return
        for e in (1, -1):
            yy = y + e * a[j]
            if not gt_r(s3 - yy, D):  # yy >= u
                events.append((j, yy, w + 1))
            else:
                dfs(j + 1, yy, w + 1)
    dfs(3, 0, 0)
    tot = F(0)
    c0sum = F(0)
    allzero = True
    anyC = False
    for (j, y, w) in events:
        stats["events"] += 1
        pw = F(1, 2 ** w)
        am = a[j]
        # facts: 0 <= y - u <= a_m ; y >= 0
        assert y >= 0 and ge_r(am + s3 - y, D), ("fact y", a, y)
        rest = a[j + 1:]
        cE = [a[0] - y, a[1] - y, a[2] - y] + rest
        assert sum(1 for x in cE if x != 0) <= N - 1
        C = sum(x * x for x in cE)
        # theta_E = r - 2y > 0 and 2||c||^2 <= theta^2
        assert not ge_r(2 * y, D), ("thetaE>0", a)
        rhs = D + 4 * y * y - 2 * C
        assert (rhs >= 0 and 16 * y * y * D <= rhs * rhs) if y > 0 else D >= 2 * C, ("norm", a)
        pE = prob(dist(cE), lambda S: gt_r(S + 2 * y, D))
        assert 8 * pE <= 1, ("pE", a)
        dYp = dist(rest)
        LE = F(0)
        for I in HEAD_I:
            if len(I) < 2:
                continue
            AI = sum(a[i] for i in I)
            k_hi = 2 * AI - s3 - y
            k_lo = k_hi - 2 * (len(I) - 1) * y
            LE += prob(dYp, lambda Z, kl=k_lo, kh=k_hi: gt_r(Z - kl, D) and not gt_r(Z - kh, D))
        assert LE >= 0
        # direct bracket from the expansion
        br = prob(dYp, lambda Z: not gt_r(s3 - y - Z, D))
        for I in HEAD_I:
            if I == ():
                continue
            AI = sum(a[i] for i in I)
            br -= prob(dYp, lambda Z, AI=AI: gt_r(Z - (2 * AI - s3 - y), D))
        assert br == (1 - 8 * pE) + LE, ("bracket", a)
        tot += pw * ((1 - 8 * pE) + LE)
        if pE != F(1, 8) or LE != 0:
            allzero = False
        # B3
        win_k = -2 * y - (a[0] - y) - (a[1] - y)
        assert win_k == -a[0] - a[1]
        c0E = prob(dYp, lambda Z: (not gt_r(s3 - y - Z, D)) and (not gt_r(Z - 2 * a[2] + s3 + y, D)))
        cm = prob(dist([a[2] - y] + rest), lambda X: not gt_r(abs(X) + a[0] + a[1], D))
        assert c0E == cm, ("B3 c0E", a)
        c0sum += pw * c0E
        # C_{c_E}(theta_E), top pair by |.|
        ab = sorted((abs(x) for x in cE), reverse=True)
        p1, p2 = ab[0], ab[1]
        CE = prob(dist(ab[2:]), lambda Z: not gt_r(abs(Z) + p1 + p2 + 2 * y, D))
        if CE > 0:
            anyC = True
            if a[2] - y < 0:
                stats["neg_entry_C>0"] += 1
        if p2 == ab[2] if len(ab) > 2 else False:
            stats["tie_top_pair"] += 1
    assert c0sum == c0, ("B3 sum", a)
    assert tot == 1 - 8 * T, ("B2 events", a)
    assert (T == F(1, 8)) == allzero, ("B2 iff", a)
    if anyC:
        assert T < F(1, 8), ("B5 consistency FAIL", a)
        stats["B5_trig"] += 1
    if c0 > 0 and ge_r(s3 + 2 * a[3] - a[1], D):
        assert T < F(1, 8), ("B6 consistency FAIL", a)
        stats["B6_trig"] += 1
    if T == F(1, 8):
        stats["equality"] += 1
        assert not boundary_patterns(a, D), ("O1 FAIL", a)
        if c0 != 0:
            stats.setdefault("ConjE_violations", []).append(list(a))
    else:
        assert T < F(1, 8)
    if c0 > 0:
        stats["c0pos"] += 1
    stats["vectors"] += 1


def run_b123(seed, nsamp):
    rng = random.Random(seed)
    stats = {k: 0 for k in ["events", "vectors", "equality", "c0pos", "B5_trig", "B6_trig",
                            "tie_top_pair", "neg_entry_C>0"]}
    special = [[11, 11, 11, 10, 8, 4], [91, 55, 55, 55, 41, 9], [15, 15, 5, 2],
               [313, 217, 104, 32, 32], [7, 7, 3, 3, 3, 1], [5, 5, 5, 1], [10, 9, 9, 1, 1],
               [4, 4, 4, 2, 2, 2, 2, 2, 2], [2, 2, 2, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2], [46, 27, 26, 5],
               [6, 5, 5, 1, 1, 1], [8, 3, 3, 1]]
    for K1 in range(1, 13):
        for K2 in range(1, K1 + 1):
            for k in range(2, 9):
                v = [K1, K2] + [1] * k
                D = 2 * sum(x * x for x in v)
                # a3 = 1 >= h = r - K1 - K2  <=>  K1+K2+1 >= r
                if in_region(v) and ge_r(K1 + K2 + 1, D):
                    special.append(v)
    nsp = 0
    for v in special:
        v = sorted(v, reverse=True)
        if in_region(v):
            check_b123(v, stats)
            nsp += 1
    print("special in-region vectors checked:", nsp, dict(stats))
    cnt = 0
    while stats["events"] < nsamp:
        N = rng.randint(4, 12)
        M = rng.choice([3, 5, 10, 30])
        v = sorted((rng.randint(1, M) for _ in range(N)), reverse=True)
        # bias toward region: inflate head
        if rng.random() < 0.7:
            b = rng.randint(1, 3 * M)
            v = sorted([x + b if i < 3 else x for i, x in enumerate(v)], reverse=True)
        if in_region(v):
            check_b123(v, stats)
            cnt += 1
    print("random in-region vectors:", cnt, "totals:", dict(stats))
    print("B1 B2 B3 all exact checks PASSED")


def run_b78():
    n3 = n3pos = 0
    for a1 in range(1, 41):
        for a2 in range(1, a1 + 1):
            for a3 in range(1, a2 + 1):
                a = [a1, a2, a3]
                if not in_region(a):
                    continue
                D = 2 * sum(x * x for x in a)
                n3 += 1
                c0 = c0_packet(a, D)
                u0 = (a1 + a2 + a3) ** 2 == D
                assert (c0 > 0) == u0
                T = tail(a, D)
                if u0:
                    n3pos += 1
                    assert T == 0
                else:
                    assert T == F(1, 8)
    print("B7 N=3 entries<=40: in-region", n3, "u=0 cases", n3pos, "PASS")
    n4 = n4pos = nbd = 0
    for a1 in range(1, 26):
        for a2 in range(1, a1 + 1):
            for a3 in range(1, a2 + 1):
                for a4 in range(1, a3 + 1):
                    a = [a1, a2, a3, a4]
                    if not in_region(a):
                        continue
                    D = 2 * sum(x * x for x in a)
                    n4 += 1
                    c0 = c0_packet(a, D)
                    s3 = a1 + a2 + a3
                    ule = ge_r(s3 - a4, D) is False or (s3 - a4) ** 2 == D or not gt_r(s3 - a4, D)
                    ule = not gt_r(s3 - a4, D)  # u <= a4 <=> s3 - a4 <= r
                    if (s3 - a4) >= 0 and (s3 - a4) ** 2 == D:
                        nbd += 1
                    assert (c0 > 0) == ule
                    T = tail(a, D)
                    assert T == (F(1, 16) if ule else F(1, 8))
                    if ule:
                        n4pos += 1
    print("B8 N=4 entries<=25: in-region", n4, "u<=a4 cases", n4pos, "u=a4 exactly", nbd, "PASS")


def simplex_feasible(cols, b):
    """Exact phase-1: exists lam>=0 with sum lam_j cols_j = b ?"""
    m = len(b)
    rows = []
    for i in range(m):
        sgn = -1 if b[i] < 0 else 1
        rows.append([F(sgn * c[i]) for c in cols] + [F(sgn * b[i])])
    n = len(cols)
    # tableau with artificials n..n+m-1
    T = [r[:-1] + [F(1) if k == i else F(0) for k in range(m)] + [r[-1]] for i, r in enumerate(rows)]
    basis = [n + i for i in range(m)]
    nv = n + m
    while True:
        # reduced costs for objective sum of artificials
        obj = [F(0)] * (nv + 1)
        for i in range(m):
            if basis[i] >= n:
                for k in range(nv + 1):
                    obj[k] += T[i][k]
        enter = None
        for k in range(n):  # Bland
            if k not in basis and obj[k] > 0:
                enter = k
                break
        if enter is None:
            return obj[nv] == 0
        best = None
        for i in range(m):
            if T[i][enter] > 0:
                ratio = T[i][nv] / T[i][enter]
                if best is None or ratio < best[0] or (ratio == best[0] and basis[i] < basis[best[1]]):
                    best = (ratio, i)
        i = best[1]
        piv = T[i][enter]
        T[i] = [x / piv for x in T[i]]
        for k in range(m):
            if k != i and T[k][enter] != 0:
                f = T[k][enter]
                T[k] = [x - f * y for x, y in zip(T[k], T[i])]
        basis[i] = enter


def o2_one(a, stats, fails):
    N = len(a)
    D = 2 * sum(x * x for x in a)
    d = dist(a)
    strict = sum(c for s, c in d.items() if gt_r(s, D))
    bd = sum(c for s, c in d.items() if s >= 0 and s * s == D)
    assert 8 * strict <= 2 ** N, ("C-FINAL", a)
    if bd == 0:
        return
    stats["with_boundary"] += 1
    r = next(s for s in d if s >= 0 and s * s == D)
    if 8 * (strict + bd) > 2 ** N:
        stats["incl_gt"] += 1
        B = boundary_patterns(a, D)
        cols = [[r * e for e in eps] + [1] for eps in B]
        rhs = [2 * x for x in a] + [1]
        if simplex_feasible(cols, rhs):
            stats["in_hull"] += 1
        else:
            fails.append(a)
    if len(a) >= 3 and 8 * strict == 2 ** N:
        fails.append(("O1", a))


def run_o2(seed, nsamp):
    rng = random.Random(seed)
    stats = {"vectors": 0, "with_boundary": 0, "incl_gt": 0, "in_hull": 0}
    fails = []
    ex = [[4, 1, 1], [1, 1], [2, 1, 1, 1, 1], [1] * 8]
    for a in ex:
        D = 2 * sum(x * x for x in a)
        d = dist(a)
        st = F(sum(c for s, c in d.items() if gt_r(s, D)), 2 ** len(a))
        B = boundary_patterns(a, D)
        r = next((s for s in d if s >= 0 and s * s == D), None)
        cols = [[r * e for e in eps] + [1] for eps in B]
        hull = simplex_feasible(cols, [2 * x for x in a] + [1]) if B else False
        print("example", a, "strict", st, "|B|", len(B), "inclusive", st + F(len(B), 2 ** len(a)), "in_hull", hull)
    while stats["vectors"] < nsamp:
        N = rng.randint(2, 12)
        M = rng.choice([1, 2, 2, 3, 3, 4])
        a = sorted((rng.randint(1, M) for _ in range(N)), reverse=True)
        stats["vectors"] += 1
        o2_one(a, stats, fails)
    print("O2 random:", stats, "fails:", fails[:20], "nfails", len(fails))


def run_exh(N, M):
    cnt = cpos = czero = 0
    maxpos = F(0)
    arg = None
    bad = []

    def rec(prefix, hi):
        nonlocal cnt, cpos, czero, maxpos, arg
        if len(prefix) == N:
            a = prefix
            if not in_region(a):
                return
            D = 2 * sum(x * x for x in a)
            cnt += 1
            c0 = c0_packet(a, D)
            T = tail(a, D)
            if c0 > 0:
                cpos += 1
                if T >= F(1, 8):
                    bad.append(list(a))
                if T > maxpos:
                    maxpos, arg = T, list(a)
            else:
                czero += 1
                if T != F(1, 8):
                    bad.append(("c0=0", list(a)))
            return
        for x in range(hi, 0, -1):
            rec(prefix + [x], x)
    rec([], M)
    print("exh N=%d M=%d in-region %d c0>0 %d c0=0 %d max tail(c0>0) %s at %s bad %s"
          % (N, M, cnt, cpos, czero, maxpos, arg, bad[:10]))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "b123":
        run_b123(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "b78":
        run_b78()
    elif cmd == "o2":
        run_o2(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "exh":
        run_exh(int(sys.argv[2]), int(sys.argv[3]))
