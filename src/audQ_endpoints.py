"""Auditor Q (Phase 5 Task 3): endpoint / half-atom stress tests.  Independent code.

Part S: residual-level.  For integer Rademacher residuals R and rational h chosen so that an
atom of |R| sits EXACTLY at h, at a cut A/B/C, or at a peel breakpoint (and +-1/1024 off it),
check condition S (p = Pr(|R| <= h) inclusive, H strict) on every claimed S-region:
Theorem R pairs (C-0018), G+ envelope 5/32 on z in [1/2,8) (C-0034), G-self envelope (C-0029),
G-BE envelope (C-0030, conditional), LP-1 OK cells (C-0020/C-0021), LP-2 cells (C-0031/C-0032).

Part U: unit-vector level.  Integer vectors with sum w^2 = 2 j^2, so t = sqrt2*N = 2j is an
integer and every signed sum, h, every E3 level and every region boundary can be hit exactly.
Check the strict target, membership in P1..P7, C-0005, C-0006, and the intermediate
statements (S for P3 / P6(z>=1/2), packing inequality for P5, Tomaszewski for C-0005).
Part B: non-integer t, nearest integer vectors on both sides of the P3/P6/P7 boundaries.

Usage: python3 -m src.audQ_endpoints [S|U|B|all]
"""
import itertools
import json
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as Fr
from math import isqrt

from src import poly

TOTAL_VIOL = []


def law_abs(ws):
    """sorted distinct values of |R| and counts, total 2^n (R = sum w eps, integer w >= 0)."""
    c = poly.subset_counts(ws)
    W = len(c) - 1
    d = {}
    for j, k in enumerate(c):
        if k:
            v = abs(W - 2 * j)
            d[v] = d.get(v, 0) + k
    vals = sorted(d)
    cnt = [d[v] for v in vals]
    cum = [0]
    for k in cnt:
        cum.append(cum[-1] + k)
    return vals, cum, cum[-1]


def P_gt(L, x):  # #{|R| > x}
    vals, cum, tot = L
    i = bisect_right(vals, x)
    return tot - cum[i]


def P_le(L, x):
    vals, cum, tot = L
    return cum[bisect_right(vals, x)]


def S_slack(L, Q, m, h):
    A = max(h + 2 * m, Fr(Q) / h)
    B = max(h + 2 * m, Fr(Q) / h + h / 2)
    C = max(h + 4 * m, 2 * Fr(Q) / h)
    tot = L[2]
    return Fr(P_le(L, h) - P_gt(L, A) - P_gt(L, B) - P_gt(L, C), tot), (A, B, C)


# ---------------- claimed S-regions in (x, mu) ----------------
RPAIRS = [(Fr(1, 100), Fr(240, 100)), (Fr(1, 10), Fr(242, 100)), (Fr(1, 4), Fr(247, 100)),
          (Fr(1, 3), Fr(251, 100)), (Fr(1, 2), Fr(260, 100)), (Fr(2, 3), Fr(272, 100)),
          (Fr(3, 4), Fr(282, 100)), (Fr(9, 10), Fr(313, 100)), (Fr(99, 100), Fr(385, 100)),
          (Fr(1, 2), Fr(3))]


def load_cells():
    lp1 = []
    for line in open("logs/lp_cert_VFT.out"):
        if not line.startswith("OK "):
            continue
        p = line.split()
        xs = p[1][2:-1].split(",")
        ms = p[2][3:-1].split(",")
        t1 = Fr(p[6].split("=")[1]); t2 = Fr(p[7].split("=")[1])
        lp1.append((Fr(xs[0]), Fr(xs[1]), Fr(ms[0]), Fr(ms[1]), "T" if (t1 or t2) else "VF"))
    lp2 = []
    for c in json.load(open("logs/lp2_cells.json"))["cells"]:
        if c["status"] in ("new-uncond", "new-T"):
            lp2.append((Fr(c["x0"]), Fr(c["x1"]), Fr(c["mu0"]), Fr(c["mu1"]), c["status"]))
    print(f"[S] loaded LP-1 OK cells: {len(lp1)} (T: {sum(c[4]=='T' for c in lp1)}); LP-2 cells: {len(lp2)}")
    return bucket(lp1), bucket(lp2)


def regions(x, mu, lp1, lp2):
    out = []
    for c, z0 in RPAIRS:
        if mu <= c and x >= z0 * z0:
            out.append("R")
            break
    if mu <= Fr(5, 32) and Fr(1, 4) <= x < 64:
        out.append("G+")
    if mu <= Fr(25, 1024) and mu * mu <= Fr(123, 1000) ** 2 * x:
        out.append("Gself")
    if mu <= Fr(47, 1024) and mu * mu <= Fr(182, 1000) ** 2 * x:
        out.append("GBE")
    k = int(mu * 64)
    for (x0, x1, m0, m1, st) in lp1.get(k, ()):
        if x0 <= x <= x1 and m0 <= mu <= m1:
            out.append("LP1-" + st)
            break
    for (x0, x1, m0, m1, st) in lp2.get(k, ()):
        if x0 <= x <= x1 and m0 <= mu <= m1:
            out.append("LP2-" + st)
            break
    return out


def bucket(cells):
    from math import floor, ceil
    d = {}
    for c in cells:
        for k in range(floor(c[2] * 64), ceil(c[3] * 64) + 1):
            d.setdefault(k, []).append(c)
    return d


def residuals():
    seen = set()
    for n in range(1, 9):
        for comb in itertools.combinations_with_replacement(range(5, 0, -1), n):
            seen.add(tuple(sorted(comb, reverse=True)))
    for n in range(1, 201):
        seen.add((1,) * n)
    for n in range(1, 61):
        seen.add((3,) * n)
    for a in range(1, 21):
        for b in range(0, 101, 3):
            seen.add((2,) * a + (1,) * b)
    for k in range(2, 7):
        for b in range(1, 31):
            seen.add((k,) + (1,) * b)
    return sorted(seen, key=lambda w: (len(w), w))


def part_S():
    lp1, lp2 = load_cells()
    stats = {}
    nexact = 0
    nchecks = 0
    eps = Fr(1, 1024)
    for ws in residuals():
        L = law_abs(ws)
        Q = sum(w * w for w in ws)
        m = max(ws)
        atoms = [Fr(v) for v in L[0] if v > 0]
        H = set()
        for r in atoms:
            for c in (r, r - 2 * m, r - 4 * m, r - m, r + m, Fr(Q) / r, 2 * Fr(Q) / r):
                H.add(c)
            disc = r * r - 2 * Q
            if disc >= 0:
                s = isqrt(int(disc))
                if s * s == disc:
                    H |= {r + s, r - s}
        for k in range(1, 49):
            H.add(Fr(m * 32, k))           # mu = k/32 edges
        for k in range(1, 4 * 16 + 1):     # x = k/4 edges, h = sqrt(4Q/k) when rational
            num, den = 4 * Q, k
            if isqrt(num * den) ** 2 == num * den:
                H.add(Fr(isqrt(num * den), den))
        H2 = set()
        for h in H:
            for d in (0, eps, -eps):
                if h + d > 0:
                    H2.add(h + d)
        for h in H2:
            x = Fr(Q) / (h * h)
            mu = Fr(m) / h
            regs = regions(x, mu, lp1, lp2)
            if not regs:
                continue
            sl, (A, B, C) = S_slack(L, Q, m, h)
            vs = set(L[0])
            exact = h in vs or A in vs or B in vs or C in vs
            nexact += exact
            nchecks += 1
            for rg in regs:
                st = stats.setdefault(rg, [0, 0, None, None, 0])
                st[0] += 1
                st[4] += exact
                if st[2] is None or sl < st[2]:
                    st[2], st[3] = sl, (ws if len(ws) <= 12 else (ws[0], len(ws)), str(h))
                if sl < 0:
                    st[1] += 1
                    TOTAL_VIOL.append(("S", rg, ws, str(h), str(sl)))
    print(f"[S] (R,h) pairs in some claimed region: {nchecks}; with an atom exactly at h/A/B/C: {nexact}")
    for rg in sorted(stats):
        n, v, mn, wit, ex = stats[rg]
        print(f"[S] {rg:10s} hits={n:7d} exact-endpoint={ex:6d} violations={v} min_slack={float(mn):.6f} at {wit}")


# ---------------- unit vectors ----------------
def le_t(u, v, T2):
    """u <= v*t with t = sqrt(T2) >= 0 (integers / rationals)."""
    if v >= 0:
        return u <= 0 or u * u <= v * v * T2
    return u <= 0 and u * u >= v * v * T2


def lt_t(u, v, T2):
    return le_t(u, v, T2) and not (u * u == v * v * T2 and (u >= 0) == (v >= 0))


def membership(w):
    """w sorted nonincreasing positive integers.  Exact P1..P7, C-0005, C-0006 flags; equality flags."""
    w = list(w) + [0, 0, 0, 0]
    a, b, c, d = w[0], w[1], w[2], w[3]
    N2 = sum(x * x for x in w)
    T2 = 2 * N2
    Q = N2 - a * a - b * b
    Q3 = Q - c * c
    S1 = sum(w)
    L3 = S1 - a - b - c
    f, eq = {}, {}
    f["P1"] = 9 * a * a >= 8 * N2
    eq["P1"] = 9 * a * a == 8 * N2
    # h = t - a - b ; P2: k*Q <= (h + s_k)^2, s in {0, 2b, 2a, 2a+2b}, i.e. sqrt(kQ) - s <= h
    p2, e2 = True, False
    for k, s in ((1, 0), (2, 2 * b), (3, 2 * a), (4, 2 * a + 2 * b)):
        # sqrt(kQ) <= t - a - b + s  <=>  (a+b-s) + sqrt(kQ) <= t
        lhs_rat = a + b - s
        kq = k * Q
        # compare lhs_rat + sqrt(kq) <= sqrt(T2): both sides; do exact in Q(sqrt) by squaring twice
        ok, e = cmp_sum_sqrt(lhs_rat, kq, T2)
        p2 = p2 and ok
        e2 = e2 or e
    f["P2"] = p2
    eq["P2"] = e2 and p2
    # P3: Q>0, a3 <= h/2, sqrt Q >= 3h  <=>  2c + 2a + 2b <= 2t ... (2c <= t-a-b)
    c3a = le_t(2 * c + a + b, 1, T2)
    c3b, e3b = cmp_sum_sqrt(3 * (a + b), Q, T2, reverse=True)  # 3t - 3(a+b) <= sqrt(9Q)
    f["P3"] = Q > 0 and c3a and c3b
    eq["P3"] = f["P3"] and ((2 * c + a + b) ** 2 == T2 or e3b)
    f["P4"] = le_t(S1 - 2 * b, 1, T2)
    eq["P4"] = (S1 - 2 * b) ** 2 == T2
    # P5 packing: x_sigma for the six patterns
    xs = [a - b + c, -a + b + c, a - b - c, -a + b - c, -a - b + c, -a - b - c]
    act = [x for x in xs if L3 + x > 0 and (L3 + x) ** 2 > T2]  # T = t - x < L3  <=>  t < L3 + x
    if not act:
        f["P5"] = True; eq["P5"] = False
    else:
        u = len(act) * (L3 + 2 * d) + sum(act) + 2 * a + 2 * b
        f["P5"] = le_t(u, len(act) + 2, T2)
        eq["P5"] = u * u == (len(act) + 2) ** 2 * T2
    f["P6"] = le_t(32 * c + 5 * a + 5 * b, 5, T2)
    eq["P6"] = (32 * c + 5 * a + 5 * b) ** 2 == 25 * T2
    f["P7"] = 4 * Q3 >= N2 and 4096 ** 2 * d * d <= 151 ** 2 * Q3 and Q3 > 0
    eq["P7"] = f["P7"] and (4 * Q3 == N2 or 4096 ** 2 * d * d == 151 ** 2 * Q3)
    f["C5"] = le_t(S1 - 2 * a, 1, T2)
    eq["C5"] = (S1 - 2 * a) ** 2 == T2
    f["C6"] = 5000 ** 2 * a * a <= 413 ** 2 * N2
    eq["C6"] = 5000 ** 2 * a * a == 413 ** 2 * N2
    return f, eq, dict(a=a, b=b, c=c, d=d, N2=N2, T2=T2, Q=Q, Q3=Q3, L3=L3, act=act)


def cmp_sum_sqrt(r, q, T2, reverse=False):
    """not reverse: r + sqrt(q) <= sqrt(T2).  reverse: sqrt(T2) - ... i.e. sqrt(T2)*k <= r + sqrt(q)
    implemented for the P3 form  3t <= r + sqrt(q)  with k=3 folded into T2 scaling.
    Returns (holds, equality)."""
    if reverse:
        T2 = 9 * T2
        # sqrt(T2) <= r + sqrt(q)
        return sum_ge(r, q, T2)
    # r + sqrt(q) <= sqrt(T2)
    ok, e = sum_ge(r, q, T2)
    # sum_ge gives r + sqrt q >= sqrt T2; we want <=
    return (not ok) or e, e


def sum_ge(r, q, T2):
    """(r + sqrt(q) >= sqrt(T2), equality)  exact, q, T2 >= 0."""
    # r + sqrt q - sqrt T2 >= 0
    # case r >= 0: (r + sqrt q)^2 >= T2  <=> r^2 + q - T2 + 2 r sqrt q >= 0
    def sign_lin(u, v, s):  # sign of u + v sqrt(s)
        if v == 0 or s == 0:
            return (u > 0) - (u < 0)
        if u >= 0 and v >= 0:
            return 1 if (u > 0 or v > 0) else 0
        if u <= 0 and v <= 0:
            return -1
        uu, vv = u * u, v * v * s
        if u > 0:
            return (uu > vv) - (uu < vv)
        return (vv > uu) - (vv < uu)
    if r >= 0:
        sg = sign_lin(r * r + q - T2, 2 * r, q)
    else:
        # sqrt q - sqrt T2 >= -r = |r|  <=> sqrt q >= |r| + sqrt T2 <=> q >= r^2 + T2 + 2|r| sqrt T2
        sg = sign_lin(q - r * r - T2, -2 * (-r), T2)
    return sg >= 0, sg == 0


def tinteger_vectors():
    out = set()
    sq2 = set(2 * j * j for j in range(1, 400))
    for n in range(2, 10):
        for comb in itertools.combinations_with_replacement(range(7, 0, -1), n):
            if sum(x * x for x in comb) in sq2:
                out.add(tuple(sorted(comb, reverse=True)))
    for K1 in range(1, 31):
        for K2 in range(1, K1 + 1):
            for j in range(1, 80):
                k = 2 * j * j - K1 * K1 - K2 * K2
                if 0 <= k <= 300:
                    out.add((K1, K2) + (1,) * k)
    for K in range(1, 41):
        for j in range(1, 200):
            k = 2 * j * j - 3 * K * K
            if 0 <= k <= 600:
                out.add((K, K, K) + (1,) * k)
    for K1 in range(1, 17):
        for K2 in range(1, K1 + 1):
            for K3 in range(1, K2 + 1):
                for j in range(1, 40):
                    k = 2 * j * j - K1 * K1 - K2 * K2 - K3 * K3
                    if 0 <= k <= 120:
                        out.add((K1, K2, K3) + (1,) * k)
    for K1 in range(2, 11):
        for K2 in range(2, K1 + 1):
            for K3 in range(2, K2 + 1):
                for p in range(0, 9):
                    for j in range(1, 30):
                        q = 2 * j * j - K1 * K1 - K2 * K2 - K3 * K3 - 4 * p
                        if 0 <= q <= 60:
                            out.add(tuple(sorted((K1, K2, K3) + (2,) * p + (1,) * q, reverse=True)))
    # P7 family: long unit tails, incl. the exact boundary 4 Q3 = N^2 (k = 2 i^2, K1^2+K2^2+K3^2 = 6 i^2)
    for K1 in range(4, 41, 4):
        for K2 in range(2, K1 + 1, 6):
            for K3 in range(1, K2 + 1, 5):
                for j in range(1, 60):
                    k = 2 * j * j - K1 * K1 - K2 * K2 - K3 * K3
                    if 736 <= k <= 1500:
                        out.add((K1, K2, K3) + (1,) * k)
                        break
    for (K1, K2, K3) in ((40, 20, 20), (44, 28, 4), (36, 24, 24), (48, 12, 12), (28, 28, 28)):
        i2 = (K1 * K1 + K2 * K2 + K3 * K3) // 6
        if 6 * i2 == K1 * K1 + K2 * K2 + K3 * K3:
            out.add((K1, K2, K3) + (1,) * (2 * i2))
    for j in range(9, 16):           # 1^(2 j^2): a_max = 1/(sqrt2 j) <= 0.0826 for j >= 9
        out.add((1,) * (2 * j * j))
    return sorted(out, key=lambda w: (len(w), w))


def check_vector(w, stats, extra=True):
    s, i, tot = poly.hit_counts(w)
    pr = Fr(s, tot)
    f, eq, P = membership(w)
    for k, v in f.items():
        if not v:
            continue
        st = stats.setdefault(k, [0, 0, Fr(0), None, 0])
        st[0] += 1
        st[4] += eq[k]
        if pr > st[2]:
            st[2], st[3] = pr, (w if len(w) <= 10 else (w[:4], len(w)))
        if pr > Fr(1, 8):
            st[1] += 1
            TOTAL_VIOL.append(("U", k, w, str(pr)))
    if not extra:
        return pr, f
    # intermediate statements at integer t
    T2 = P["T2"]
    t = isqrt(T2)
    if t * t != T2:
        return pr, f
    a, b, c, d = P["a"], P["b"], P["c"], P["d"]
    h = t - a - b
    R = [x for x in w[2:] if x]
    if P["Q"] > 0 and (f["P3"] or f["P6"]):
        L = law_abs(R)
        Q, m = P["Q"], max(R)
        if f["P3"] or Q * 4 >= h * h:  # S claimed: P3 (Thm R) or P6 with z >= 1/2
            sl, _ = S_slack(L, Q, m, Fr(h))
            st = stats.setdefault("S@true-h", [0, 0, None, None, 0])
            st[0] += 1
            if st[2] is None or sl < st[2]:
                st[2], st[3] = sl, (w if len(w) <= 10 else (w[:4], len(w)))
            if sl < 0:
                st[1] += 1
                TOTAL_VIOL.append(("S@h", w, str(sl)))
    if f["P5"] and P["act"]:
        R3 = [x for x in w[3:] if x]
        L3 = law_abs_signed(R3)
        Ts = sorted(t - x for x in P["act"])
        lam = sum(P["L3"] - T + 2 * d for T in Ts)
        lhs = sum(cnt_gt(L3, T) for T in Ts)
        rhs = cnt_in(L3, c - h, c - h + lam, half_open=True)
        st = stats.setdefault("P5-packing", [0, 0, None, None, 0])
        st[0] += 1
        sl = Fr(rhs - lhs, L3[2])
        if st[2] is None or sl < st[2]:
            st[2], st[3] = sl, (w if len(w) <= 10 else (w[:4], len(w)))
        if lhs > rhs:
            st[1] += 1
            TOTAL_VIOL.append(("pack", w))
    if f["C5"]:
        R1 = [x for x in w[1:] if x]
        if R1:
            L1 = law_abs(R1)
            q = sum(x * x for x in R1)
            # Tomaszewski on R1/sigma: #{|R1|^2 <= q} >= tot/2
            vals, cum, tot = L1
            k = sum(cnt for v, cnt in zip(vals, [cum[i + 1] - cum[i] for i in range(len(vals))]) if v * v <= q)
            st = stats.setdefault("KK-Thm1.2", [0, 0, None, None, 0])
            st[0] += 1
            sl = Fr(k, tot) - Fr(1, 2)
            if st[2] is None or sl < st[2]:
                st[2], st[3] = sl, (w if len(w) <= 10 else (w[:4], len(w)))
            if 2 * k < tot:
                st[1] += 1
                TOTAL_VIOL.append(("KK", w))
    return pr, f


def law_abs_signed(ws):
    c = poly.subset_counts(ws)
    W = len(c) - 1
    vals = [W - 2 * j for j in range(len(c))][::-1]
    cnt = c[::-1]
    cum = [0]
    for k in cnt:
        cum.append(cum[-1] + k)
    return vals, cum, cum[-1]


def cnt_gt(L, x):
    vals, cum, tot = L
    return tot - cum[bisect_right(vals, x)]


def cnt_in(L, lo, hi, half_open):
    vals, cum, tot = L
    i = bisect_left(vals, lo)
    j = bisect_left(vals, hi) if half_open else bisect_right(vals, hi)
    return cum[j] - cum[i]


def report(stats, tag):
    for k in sorted(stats):
        n, v, mx, wit, ex = stats[k]
        print(f"[{tag}] {k:12s} n={n:7d} boundary-equalities={ex:5d} violations={v} "
              f"extreme={float(mx) if mx is not None else None:.6f} at {wit}")


def part_U():
    vecs = tinteger_vectors()
    stats = {}
    for w in vecs:
        check_vector(w, stats)
    print(f"[U] t-integer vectors (sum w^2 = 2 j^2): {len(vecs)}; 'extreme' = max strict Pr (regions) / min slack (S, packing, KK)")
    report(stats, "U")


def part_B():
    """non-integer t: for (a,b,c,1^k) and (a,b,c,d,1^k), the last c (resp d, k) inside and first outside."""
    stats_in, stats_out = {}, {}
    nv = 0
    for a in range(2, 25):
        for b in range(1, a + 1):
            for k in (0, 5, 20, 60, 150):
                # P6 boundary in c
                last = None
                for c in range(1, b + 1):
                    w = (a, b, c) + (1,) * k
                    if c < 1:
                        continue
                    f, eq, P = membership(tuple(sorted(w, reverse=True)))
                    if f["P6"]:
                        last = c
                    else:
                        break
                for c in ([last, last + 1] if last else [1]):
                    if c is None or c > b:
                        continue
                    w = tuple(sorted((a, b, c) + (1,) * k, reverse=True))
                    nv += 1
                    pr, f = check_vector(w, stats_in, extra=False)
    # P3 / P7 boundary: (a,b,1^k) scan in k, record the first k inside P3 and the one before
    for a in range(5, 40, 3):
        for b in range(1, a + 1, 2):
            prev = None
            for k in range(1, 400):
                w = (a, b) + (1,) * k
                f, eq, P = membership(w)
                if f["P3"] and prev is not None and not prev[1]["P3"]:
                    for ww in (prev[0], w):
                        nv += 1
                        check_vector(ww, stats_in, extra=False)
                prev = (w, f)
    for K in range(4, 30, 2):
        for d in range(1, 4):
            prev = None
            for k in range(0, 1200, 7):
                w = (K, K, K) + (d,) * 1 + (1,) * k
                w = tuple(sorted(w, reverse=True))
                f, eq, P = membership(w)
                if prev is not None and f["P7"] != prev[1]["P7"]:
                    for ww in (prev[0], w):
                        nv += 1
                        check_vector(ww, stats_in, extra=False)
                prev = (w, f)
    print(f"[B] near-boundary non-integer-t vectors: {nv}")
    report(stats_in, "B")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("S", "all"):
        part_S()
    if which in ("U", "UB", "all"):
        part_U()
    if which in ("B", "UB", "all"):
        part_B()
    print(f"TOTAL VIOLATIONS: {len(TOTAL_VIOL)}")
    for v in TOTAL_VIOL[:30]:
        print("VIOL", v)
