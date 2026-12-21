"""r6X_e3: tests for memos/equality_E3_escalation.md (E3': n in {1,2}, c0>0 => c0 > SumT).

Exact arithmetic only (int, Fraction, and Q(sqrt(D)) with exact sign).  Usage:
    python3 -m src.r6X_e3 tables
    python3 -m src.r6X_e3 lemmaP SEED COUNT
    python3 -m src.r6X_e3 rand SEED COUNT      # integer vectors, n=1 and n=2, COUNT each
    python3 -m src.r6X_e3 fixed                # named vectors + perturbed equality families
    python3 -m src.r6X_e3 rows SEED            # rational scaled instances aimed at every table row
    python3 -m src.r6X_e3 scan N M             # exhaustive sorted integer vectors
"""
import sys
import random
import itertools
from fractions import Fraction as Fr
from math import isqrt, sqrt, floor, comb
from functools import cmp_to_key

XKEY = cmp_to_key(lambda p, q: (p > q) - (p < q))

from src.ext_round4 import one as ONE
from src.ext_round4 import two as TWO


# ---------------------------------------------------------------- Q(sqrt D)
def field(D):
    rt = isqrt(D)
    square = rt * rt == D

    class E(object):
        __slots__ = ("p", "q")

        def __init__(self, p, q=0):
            p = Fr(p)
            q = Fr(q)
            if square:
                p = p + q * rt
                q = Fr(0)
            self.p = p
            self.q = q

        @staticmethod
        def c(o):
            return o if isinstance(o, E) else E(o)

        def __add__(s, o):
            o = E.c(o)
            return E(s.p + o.p, s.q + o.q)
        __radd__ = __add__

        def __neg__(s):
            return E(-s.p, -s.q)

        def __sub__(s, o):
            o = E.c(o)
            return E(s.p - o.p, s.q - o.q)

        def __rsub__(s, o):
            return E.c(o) - s

        def __mul__(s, o):
            o = E.c(o)
            return E(s.p * o.p + s.q * o.q * D, s.p * o.q + s.q * o.p)
        __rmul__ = __mul__

        def inv(s):
            n = s.p * s.p - s.q * s.q * D
            return E(s.p / n, -s.q / n)

        def __truediv__(s, o):
            return s * E.c(o).inv()

        def __rtruediv__(s, o):
            return E.c(o) * s.inv()

        def sign(s):
            p, q = s.p, s.q
            sp = (p > 0) - (p < 0)
            sq = (q > 0) - (q < 0)
            if sq == 0:
                return sp
            if sp == 0:
                return sq
            if sp == sq:
                return sp
            a = p * p
            b = q * q * D
            return sp if a > b else (sq if a < b else 0)

        def __lt__(s, o):
            return (s - o).sign() < 0

        def __le__(s, o):
            return (s - o).sign() <= 0

        def __gt__(s, o):
            return (s - o).sign() > 0

        def __ge__(s, o):
            return (s - o).sign() >= 0

        def __eq__(s, o):
            return (s - o).sign() == 0

        def __ne__(s, o):
            return (s - o).sign() != 0
        __hash__ = None

        def approx(s):
            return float(s.p) + float(s.q) * sqrt(D)

    return E, E(0, 1)


def fl(t):
    """exact floor of a Fraction/int or field element"""
    if isinstance(t, (int, Fr)):
        t = Fr(t)
        return t.numerator // t.denominator
    m = floor(t.approx())
    while t < m:
        m -= 1
    while t >= m + 1:
        m += 1
    return m


def mx(*xs):
    r = xs[0]
    for x in xs[1:]:
        if x > r:
            r = x
    return r


def mn(*xs):
    r = xs[0]
    for x in xs[1:]:
        if x < r:
            r = x
    return r


def need(cond, msg):
    if not cond:
        raise AssertionError(msg)


# ---------------------------------------------------------------- tables
def one_rows():
    out = []
    S = 10 ** 9
    for (N, a0, b0, r, R, Emul), data in ONE.n1_rows:
        M = Emul * N
        L = R if r else 0
        F = dict(enumerate(data, -L))
        A0 = max(2 * N, a0)
        B0 = max(2 * N, a0 + N // 2)
        C0 = max(B0 + 2 * N, 2 * a0 + N)
        T0 = [A0, B0, C0, A0 + 2 * N, B0 + 2 * N, C0 + 2 * N]
        Tc = T0 if r == 0 else [q + z for q in T0 for z in (-R, 2 * r - R)]
        Dl = {}
        for i in range(-L, M):
            Dl[i] = int(i < 2 * N + 2 * r - L) + int(r > 0 and R <= i < 2 * N - R) - sum(q <= i for q in Tc)
        i0 = max(i for i in F if F[i] == 0)
        neg = [i for i in range(1, M) if Dl[i] <= -1]
        istar = neg[0] if neg else M
        out.append(dict(N=N, a0=a0, b0=b0, r=r, R=R, M=M, L=L, F=F, T0=T0, Tc=Tc, D=Dl, i0=i0,
                        istar=istar, A0=A0, B0=B0, S=S, V=b0 * N - r * r))
    return out


def two_rows():
    out = []
    for l, u, J, B, G in TWO.ROWS_N2:
        M = 10 * J
        full = [G[max(0, min(i + J, len(G) - 1))] for i in range(-J, M + 1)]
        g = dict(zip(range(-J, M + 1), full))
        i0 = max(i for i in g if g[i] == 0)
        out.append(dict(l=l, u=u, J=J, B=B, g=g, M=M, i0=i0))
    return out


def S_tuple(w):
    return [mx(3, w), w + Fr(1, 2), w + 2, w + 2, w + Fr(5, 2), w + Fr(5, 2), 2 * w + 2,
            w + 4, w + Fr(9, 2), 2 * w + 4, 2 * w + 4, 2 * w + 6]


def cmd_tables():
    print("check_n1:", ONE.check_n1())
    print("check_n2:", TWO.check_n2())
    rows = one_rows()
    need(len(rows) == 84, "84 rows")
    kinds = {"r0": 0, "r>0, no tail possible (i0+R<A0)": 0, "r>0, stretch (i0+R>=A0)": 0}
    stretch = []
    for k, ro in enumerate(rows):
        N, r, R, M, F, i0, istar, A0, B0 = (ro[x] for x in ("N", "r", "R", "M", "F", "i0", "istar", "A0", "B0"))
        need(F[-ro["L"]] == 0 and i0 >= -ro["L"], "F starts at 0")
        need(i0 < M and F[M] > 0, "F_M > 0")
        need(all(F[i] > 0 for i in range(i0 + 1, M + 1)), "zero set is an initial segment")
        # TF1: F_i > 0 for every interior i >= 1 with D_i <= -1; D nonincreasing from max(R,0) on
        need(all(F[i] > 0 for i in range(1, M) if ro["D"][i] <= -1), "TF1")
        need(i0 < istar, "i0 < i*")
        st = max(R, 0) if r else 0
        need(all(ro["D"][i + 1] <= ro["D"][i] for i in range(st, M - 1)), "D monotone")
        need(all(ro["D"][i] <= -1 for i in range(istar, M)), "D<=-1 beyond i*")
        need(2 * N - R >= 1, "2N-R>=1")
        if r == 0:
            need(istar == min(A0, M), "i* = min(A0,M) for r=0")
            need(i0 < A0, "TF2: i0 < A0")
            kinds["r0"] += 1
        else:
            form = min(max(2 * N + 2 * r - R, A0 - R), A0 + 2 * r - R, B0 - R)
            need(istar == min(form, M), "i* formula")
            # TF3
            ok_a = i0 + R < A0
            ok_b = (i0 + R < 2 * N + 2 * r) and (i0 + R < A0 + 2 * r) and (i0 + R < B0)
            need(ok_a or ok_b, "TF3")
            need(i0 + R < min(max(2 * N + 2 * r, A0), A0 + 2 * r, B0), "TF3 compact")
            if ok_a:
                kinds["r>0, no tail possible (i0+R<A0)"] += 1
            else:
                kinds["r>0, stretch (i0+R>=A0)"] += 1
                stretch.append((k, N, ro["a0"], ro["b0"], r, R, i0, A0 - R, istar))
    print("one.py rows:", len(rows), kinds)
    r0 = [ro for ro in rows if ro["r"] == 0]
    rp = [ro for ro in rows if ro["r"] > 0]
    print("r=0 rows: max i0 = %d; min (A0 - i0) = %d (A0 >= 2N); min over rows of N: %d" % (
        max(ro["i0"] for ro in r0), min(ro["A0"] - ro["i0"] for ro in r0), min(ro["N"] for ro in r0)))
    print("r>0 rows: max i0 = %d; max (i0+R) = %d; min (A0 - (i0+R)) = %d; min (2N - (i0+R)) = %d; rows with i0+R<=0: %d" % (
        max(ro["i0"] for ro in rp), max(ro["i0"] + ro["R"] for ro in rp),
        min(ro["A0"] - ro["i0"] - ro["R"] for ro in rp), min(2 * ro["N"] - ro["i0"] - ro["R"] for ro in rp),
        sum(1 for ro in rp if ro["i0"] + ro["R"] <= 0)))
    print("rows where F vanishes at or beyond the first threshold A0-R (k,N,a0,b0,r,R,i0,A0-R,i*):")
    for s in stretch:
        print("   ", s)
    print("first positive index i0+1 per row (k:N,a0,b0,r,R -> i0, i*):")
    print("   ", "; ".join("%d:%d,%d,%d,%d,%d->%d,%d" % (k, ro["N"], ro["a0"], ro["b0"], ro["r"], ro["R"], ro["i0"], ro["istar"])
                           for k, ro in enumerate(rows)))
    rows2 = two_rows()
    need(len(rows2) == 16, "16 rows")
    for ro in rows2:
        l, J, i0 = ro["l"], ro["J"], ro["i0"]
        s1 = min(max(24, l), l + 4)          # 8 * min S(l/8)
        need(8 * i0 < J * s1, "TF4: last zero of g strictly below the least cutoff")
        need(all(ro["g"][i] > 0 for i in range(i0 + 1, ro["M"] + 1)), "zero set initial segment")
        need(min(S_tuple(Fr(l, 8))) == Fr(s1, 8), "s1")
        print("two.py row l=%d u=%d J=%d: last zero of g at t=%s, least cutoff of S(l/8)=%s, g(0)=%s" % (l, ro["u"], J, Fr(i0, J), Fr(s1, 8), Fr(ro["g"][0], ro["B"])))
        # TF-B: g(0) < 1, g(-1) = 0, cell bounds A_i >= 0 (so k(t) = t g(t) + H_l(t) >= 0 everywhere)
        need(ro["g"][0] < ro["B"] and ro["g"][-J] == 0, "TF-B: g(0) < 1")
        cuts = [max(l, 24), l + 4, l + 16, l + 16, l + 20, l + 20, 2 * l + 16, l + 32, l + 36, 2 * l + 32, 2 * l + 32, 2 * l + 48]
        need(sorted(Fr(c, 8) for c in cuts) == sorted(S_tuple(Fr(l, 8))), "cuts = 8*S(l/8)")
        gg = lambda i: ro["g"][max(-J, min(i, ro["M"]))]
        for i in range(-J - 1, ro["M"] + 1):
            hh = int(-J <= i < J) - sum(t * J < 8 * (i + 1) for t in cuts)
            if i == ro["M"]:
                hh = -12
            Ai = i * gg(i if i >= 0 else i + 1) + J * ro["B"] * hh
            if i == -J - 1:
                Ai = 0
            need(Ai >= 0, "A_i >= 0")
    need(rows2[0]["l"] == 8 and rows2[-1]["u"] == 80 and all(rows2[k]["u"] == rows2[k + 1]["l"] for k in range(15))
         and all(ro["l"] < ro["u"] for ro in rows2), "tiling of [8,80]")
    print("TF-B: max over rows of g(0) = %s; rows tile [8,80] with l<u" % max(Fr(ro["g"][0], ro["B"]) for ro in rows2))
    print("TF-A: for all 84 rows i0 + L < A0 (L = R if r>0 else 0); min margin A0 - L - i0 = %d" % min(ro["A0"] - ro["L"] - ro["i0"] for ro in rows))
    need(all(ro["i0"] + ro["L"] < ro["A0"] and ro["F"][ro["M"]] > 0 for ro in rows), "TF-A")
    print("TABLES OK")


# ---------------------------------------------------------------- shared helpers
def conv(steps):
    d = {0: 1}
    for s in steps:
        e = {}
        for k, c in d.items():
            e[k + s] = e.get(k + s, 0) + c
            e[k - s] = e.get(k - s, 0) + c
        d = e
    return d


def direct(a):
    """exact c0 and tails for a sorted positive integer vector; counts over 2^(N-2) residual patterns"""
    Q2 = 2 * sum(x * x for x in a)
    p0 = a[0] + a[1]
    d0 = a[0] - a[1]
    dist = conv(a[2:])
    c0 = T2 = T3 = T4 = 0
    for R, c in dist.items():
        R = abs(R)
        if (R + p0) ** 2 <= Q2:
            c0 += c
        if (R + d0) ** 2 > Q2:
            T2 += c
        if R - d0 > 0 and (R - d0) ** 2 > Q2:
            T3 += c
        if R - p0 > 0 and (R - p0) ** 2 > Q2:
            T4 += c
    big = [x for x in a[2:] if (x + p0) ** 2 > Q2]
    return c0, T2 + T3 + T4, len(big), Q2, p0


ROWS1 = None
ROWS2 = None
STAT = {}


def bump(k, n=1):
    STAT[k] = STAT.get(k, 0) + n


def f_eval(ro, y):
    """S * f(y) for a one.py row (piecewise linear, constant extensions)"""
    t = ro["N"] * y
    i = fl(t)
    F = ro["F"]
    if i < -ro["L"]:
        return F[-ro["L"]]
    if i >= ro["M"]:
        return F[ro["M"]]
    return F[i] + (t - i) * (F[i + 1] - F[i])


def g_eval(ro, t):
    """B * g(t) for a two.py row"""
    tt = ro["J"] * t
    i = fl(tt)
    g = ro["g"]
    if i < -ro["J"]:
        return 0
    if i >= ro["M"]:
        return g[ro["M"]]
    return g[i] + (tt - i) * (g[i + 1] - g[i])


# ---------------------------------------------------------------- n = 1
def n1_check(a, b, c, u, Ydist, Xdist, tag):
    """All quantities in units of h.  u: small steps, decreasing.  Ydist/Xdist: lists (value, weight);
    Xdist is the sum without the largest step.  Returns (c0 weight, SumT weight, total weight)."""
    half = Fr(1, 2)
    v = sum((x * x for x in u), 0 * c)
    w = u[0] if u else 0 * c
    ell = c - 1
    d = a - b
    U = c * c + v
    need(c > 1 and a >= b and b >= c and all(x <= 1 and x > 0 for x in u), "order " + tag)
    t2 = 1 + 2 * b
    t3 = 1 + 2 * a
    t4 = t3 + 2 * b
    need(t2 == U + (d - 1) * (d - 1) * half and t3 == U + (d + 1) * (d + 1) * half and t4 == 2 * U + d * d, "thresholds " + tag)
    thr = [t2 - c - ell, t3 - c - ell, t4 - c - ell, t2 + c - ell, t3 + c - ell, t4 + c - ell]
    Av = mx(2 + 0 * c, v)
    Bv = mx(2 + 0 * c, v + half)
    Cv = mx(Bv + 2, 2 * v + 1)
    T = [Av, Bv, Cv, Av + 2, Bv + 2, Cv + 2]
    need(all(thr[i] >= T[i] for i in range(6)), "domination A,B,C " + tag)
    zat = [(Y - ell, wt) for Y, wt in Ydist]
    tot = sum(wt for _, wt in zat)
    c0n = sum(wt for z, wt in zat if z >= 0 and z <= 2)
    STn = sum(wt for z, wt in zat for t in thr if z > t)

    def H(z):
        return int(z >= 0 and z <= 2) - sum(1 for t in T if z > t)

    Hsum = sum(wt * H(z) for z, wt in zat)
    need(c0n - STn >= Hsum, "Htrue>=H " + tag)
    zmax = mx(*[z for z, _ in zat])
    if not (v <= 10):
        bump("n1 v>10 (table not applicable)")
        return c0n, STn, tot
    hit = 0
    for k, ro in enumerate(ROWS1):
        N, r, R = ro["N"], ro["r"], ro["R"]
        if not (ro["a0"] <= N * v and N * v <= ro["b0"] and r <= N * w and N * w <= R):
            continue
        hit += 1
        bump("n1 row %02d" % k)
        need(all(N * T[i] >= ro["T0"][i] for i in range(6)), "T0 " + tag)
        i0 = ro["i0"]
        if r == 0:
            lam = ell
            EJ = 0
            Ef = 0 * c
            for z, wt in zat:
                Jv = int(N * z >= 0 and N * z <= 2 * N) - sum(1 for q in ro["T0"] if N * z > q)
                need(Jv <= H(z), "J<=H " + tag)
                EJ += wt * Jv
                Ef = Ef + wt * f_eval(ro, z)
            need(Hsum >= EJ, "EH>=EJ " + tag)
            need(ro["S"] * EJ >= lam * Ef and Ef >= 0, "certificate r=0 " + tag)
            if STn > 0:
                need(N * zmax > i0 and Ef > 0 and c0n - STn > 0, "strict r=0 " + tag)
                bump("n1 r=0 strict via lambda*Ef>0")
            else:
                bump("n1 r=0 SumT=0")
                if Ef == 0:
                    need(N * zmax <= i0, "f0 " + tag)
        else:
            lam = ell + Fr(R, N) - w
            need(lam > 0, "lambda>0 " + tag)
            need(sum(wt for _, wt in Xdist) * 2 == tot, "X weights " + tag)
            EJ = 0
            Ef = 0 * c
            H2 = 0
            ymax = None
            for X, wt in Xdist:
                y = X - lam
                z1 = y + Fr(R, N)
                z2 = z1 - 2 * w
                need(z1 == X + w - ell, "z1 " + tag)
                Jv = (int(N * y >= -R and N * y <= 2 * N + 2 * r - R) + int(N * y >= R and N * y <= 2 * N - R)
                      - sum(1 for q in ro["Tc"] if N * y > q))
                hv = H(z1) + H(z2)
                need(hv >= Jv, "2E[H|X]>=J " + tag)
                EJ += wt * Jv
                H2 += wt * hv
                Ef = Ef + wt * f_eval(ro, y)
                ymax = y if ymax is None else mx(ymax, y)
            need(H2 == Hsum, "H2==Hsum " + tag)
            need(ro["S"] * EJ >= lam * Ef and Ef >= 0, "certificate r>0 " + tag)
            if STn > 0:
                need(N * ymax > i0 and Ef > 0 and c0n - STn > 0, "SumT>0 => Ef>0 => strict (r>0) " + tag)
                bump("n1 r>0 SumT>0: strict via lambda*Ef>0")
            if Ef > 0:
                need(c0n - STn > 0, "strict r>0 " + tag)
                bump("n1 r>0 Ef>0")
            else:
                need(N * ymax <= i0, "f0 r>0 " + tag)
                need(zmax == ymax + Fr(R, N), "zmax " + tag)
                if STn > 0:
                    need(zmax < 2 + 2 * w and zmax < thr[0] + 2 * w and thr[0] >= 2
                         and all(zmax < t for t in thr[1:]), "Lemma P hypotheses " + tag)
                    need(STn == sum(wt for z, wt in zat if z > thr[0]), "only first tail " + tag)
                    need(c0n > STn, "Lemma P conclusion " + tag)
                    bump("n1 r>0 f=0 a.s., SumT>0: Lemma P")
                else:
                    bump("n1 r>0 f=0 a.s., SumT=0")
    need(hit >= 1, "no row contains (v,w) " + tag)
    return c0n, STn, tot


# ---------------------------------------------------------------- n = 2
def n2_check(a, b, c1, c2, u, Ydist, tag):
    half = Fr(1, 2)
    zero = 0 * c1
    v = sum((x * x for x in u), zero)
    x = c1 - c2
    L = c1 + c2
    Dl = c1 * c1 + c2 * c2 - L
    U = v + Dl
    d = a - b
    need(c2 > 1 and c1 >= c2 and b >= c1 and a >= b and all(s <= 1 and s > 0 for s in u), "order " + tag)
    t2 = 1 + 2 * b
    t3 = 1 + 2 * a
    t4 = t3 + 2 * b
    need(t2 == L + U + (d - 1) * (d - 1) * half and t3 == L + U + (d + 1) * (d + 1) * half
         and t4 == 2 * L + 2 * U + d * d, "thresholds " + tag)
    cut = [t - zz for t in (t2, t3, t4) for zz in (L, x, -x, -L)]
    tot = sum(wt for _, wt in Ydist)
    Px = sum(wt for Y, wt in Ydist if Y - x <= 1 and Y - x >= -1)
    PL = sum(wt for Y, wt in Ydist if Y - L <= 1 and Y - L >= -1)
    SQ = sum(wt for Y, wt in Ydist for t in cut if Y > t)
    Dn = Px + PL - SQ
    branch = []
    if v == 0:
        need(all(t > 0 for t in cut) and SQ == 0, "v=0 " + tag)
        bump("n2 v=0")
        return Px, PL, SQ, tot
    vx = v + x * x
    if vx <= 1:
        branch.append(1)
        s = sorted(cut, key=XKEY)
        need(all(s[j] <= s[j + 1] for j in range(11)), "sort " + tag)
        need(all(s[j - 1] >= 0 and s[j - 1] * s[j - 1] >= j * v for j in range(1, 13)), "s_j>=sqrt(jv) " + tag)
        need(2 * Px >= tot, "Px>=1/2 " + tag)
        for Y, wt in Ydist:
            cnt = sum(1 for t in cut if Y > t)
            if cnt:
                need(Y > 0 and Y * Y > cnt * v, "strict Chebyshev count " + tag)
        need(2 * SQ <= tot, "E count<=1/2 " + tag)
        if SQ > 0:
            need(2 * SQ < tot and Dn > 0, "branch1 strict " + tag)
            bump("n2 branch1 SumT>0 strict")
        else:
            bump("n2 branch1 SumT=0")
    if vx >= 1:
        branch.append(2)
        w = mx(1 + zero, v)
        r = c2 - 1
        need(Dl == x + x * x + 2 * r * (1 + x + r), "Delta " + tag)
        need(U > x + w and t2 - L >= L - 1, "U>x+w " + tag)
        m1 = mx(t2 - L, L + 1)
        need(all(t >= t2 - L for t in cut), "least cutoff " + tag)
        q1 = sum(wt for Y, wt in Ydist if Y > t2 - L)
        qm = sum(wt for Y, wt in Ydist if Y > m1)
        need(q1 - PL <= qm, "absorption " + tag)
        mod = [m1 - x] + [t - x for t in cut[1:]]
        key = XKEY
        mod.sort(key=key)
        need(all(mod[j] <= mod[j + 1] for j in range(11)), "sort2 " + tag)
        Sw = sorted(S_tuple(w), key=key)
        need(all(Sw[j] <= Sw[j + 1] for j in range(11)), "sort3 " + tag)
        need(all(mod[j] >= Sw[j] for j in range(12)), "S(w) domination " + tag)
        if SQ > 0:
            need(Px > 0, "SumT>0 => Px>0 " + tag)
        if v < 10:
            hit = 0
            strict_rows = 0
            for k, ro in enumerate(ROWS2):
                if not (ro["l"] <= 8 * w and 8 * w <= ro["u"]):
                    continue
                hit += 1
                bump("n2 row %02d" % k)
                Sl = S_tuple(Fr(ro["l"], 8))
                EH = 0
                Eg = zero
                BK = zero
                Nmax = 0
                for Y, wt in Ydist:
                    t = Y - x
                    Nl = sum(1 for s in Sl if s < t)
                    Nmax = max(Nmax, Nl)
                    hl = int(t >= -1 and t <= 1) - Nl
                    EH += wt * hl
                    gv = g_eval(ro, t)
                    Eg = Eg + wt * gv
                    kv = t * gv + ro["B"] * hl
                    need(kv >= 0, "k(t)>=0 " + tag)
                    if t >= -1 and t <= 1:
                        need(kv >= ro["B"] - ro["g"][0], "k>=1-g(0) on window " + tag)
                    BK = BK + wt * kv
                need(Dn >= EH, "D>=EH_l " + tag)
                need(ro["B"] * EH >= x * Eg and Eg >= 0, "certificate n2 " + tag)
                # sharpened certificate: E H_l >= (1 - 8v/u) K + x E g,  K >= (1 - g(0)) P_x
                need(ro["u"] * ro["B"] * EH >= (ro["u"] - 8 * v) * BK + ro["u"] * x * Eg, "sharpened certificate " + tag)
                need(BK >= (ro["B"] - ro["g"][0]) * Px, "K>=(1-g(0))Px " + tag)
                if 8 * w < ro["u"]:
                    strict_rows += 1
                    need(ro["u"] - 8 * v > 0, "8v<u " + tag)
                    if SQ > 0:
                        need(Px > 0 and BK > 0 and EH > 0 and Dn > 0, "branch2 strict via (1-8v/u)(1-g(0))Px " + tag)
                        bump("n2 branch2 SumT>0: strict via (1-8v/u)K>0")
                        if x == 0:
                            bump("n2 branch2 SumT>0 and x=0: strict via (1-8v/u)K>0")
                if Eg == 0:
                    need(Nmax == 0 and Dn >= Px, "g=0 a.s. => no counted cutoff " + tag)
                    bump("n2 branch2 g=0 a.s.")
                    if SQ > 0:
                        need(Dn > 0, "branch2 g=0 strict " + tag)
                        bump("n2 branch2 g=0 a.s., SumT>0, strict via Px>0")
                elif x > 0:
                    need(Dn > 0, "branch2 x>0 strict " + tag)
                    bump("n2 branch2 x>0 strict via x*Eg>0")
                else:
                    bump("n2 branch2 x=0, Eg>0")
                    if Px + PL > 0:
                        need(Dn > 0, "branch2 x=0 final " + tag)
            need(hit >= 1 and strict_rows >= 1, "no n2 row with 8w<u " + tag)
        else:
            bump("n2 branch2 v>=10 (not in scope)")
    return Px, PL, SQ, tot


# ---------------------------------------------------------------- drivers
def run_vector(a):
    """a: sorted positive integer vector, N>=4.  Returns n or None."""
    a = sorted(a, reverse=True)
    c0d, STd, n, Q2, p0 = direct(a)
    N = len(a)
    if n not in (1, 2):
        return None
    E, s = field(Q2)
    h = s - p0
    need(h > 0, "h>0")
    hi = 1 / h
    big = [x for x in a[2:] if (x + p0) ** 2 > Q2]
    small = [x for x in a[2:] if (x + p0) ** 2 <= Q2]
    need(len(big) == n and big == a[2:2 + n], "big are the first residual entries")
    A = a[0] * hi
    B = a[1] * hi
    u = [x * hi for x in small]
    Yd = [(k * hi, c) for k, c in conv(small).items()]
    tag = str(a)
    W = sum(x * x for x in small)
    # v < 10  <=>  W < 10 h^2
    vlt10 = (E(W) - 10 * h * h).sign() < 0
    if n == 1:
        Xd = [(k * hi, c) for k, c in conv(small[1:]).items()] if small else [(E(0), 1)]
        if not small:
            Xd = []
        c0n, STn, tot = n1_check(A, B, big[0] * hi, u, Yd, Xd, tag)
        need(tot * 2 == 2 ** (N - 2) and c0d == 2 * c0n and STd == 2 * STn, "n1 identities c0, SumT " + tag)
    else:
        Px, PL, SQ, tot = n2_check(A, B, big[0] * hi, big[1] * hi, u, Yd, tag)
        need(tot * 4 == 2 ** (N - 2) and c0d == 2 * (Px + PL) and STd == 2 * SQ, "n2 identities c0=(Px+PL)/2 " + tag)
    need(c0d >= STd, "theorem " + tag)
    if vlt10:
        bump("n%d instances v<10" % n)
        if c0d > 0:
            bump("n%d instances v<10 c0>0" % n)
            if c0d == 2:
                bump("n%d instances v<10 with minimal centre c0=2^(3-N)" % n)
            if c0d == STd:
                print("COUNTEREXAMPLE", a)
                raise SystemExit(1)
            if STd > 0:
                bump("n%d instances v<10 c0>0 SumT>0" % n)
    else:
        bump("n%d instances v>=10" % n)
    return n


def report():
    for k in sorted(STAT):
        print("  %-60s %d" % (k, STAT[k]))


def gen_vec(rng):
    N = rng.choice([4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 10])
    M = rng.choice([6, 10, 20, 40, 100, 1000])
    mode = rng.random()
    if mode < 0.3:
        return [rng.randint(1, M) for _ in range(N)]
    top = [rng.randint(M // 2 + 1, M), rng.randint(M // 2 + 1, M)]
    nb = rng.choice([1, 1, 2, 2, 3])
    bigs = [rng.randint(max(1, M // 4), M) for _ in range(nb)]
    k = N - 2 - nb
    if k < 0:
        return [rng.randint(1, M) for _ in range(N)]
    cap = max(1, rng.choice([M // 10, M // 5, M // 3, M // 2]))
    return top + bigs + [rng.randint(1, cap) for _ in range(k)]


def cmd_rand(seed, count):
    rng = random.Random(seed)
    got = {1: 0, 2: 0}
    tried = 0
    while got[1] < count or got[2] < count:
        tried += 1
        a = sorted(gen_vec(rng), reverse=True)
        c0d, STd, n, Q2, p0 = direct(a)
        if n not in (1, 2) or got[n] >= count:
            continue
        W = sum(x * x for x in a[2 + n:])
        # keep only v < 10:  W < 10 (sqrt(Q2) - p0)^2
        E, s = field(Q2)
        if not (E(W) - 10 * (s - p0) * (s - p0)).sign() < 0:
            continue
        run_vector(a)
        got[n] += 1
    print("rand seed=%d: vectors tried %d; checked n=1: %d, n=2: %d" % (seed, tried, got[1], got[2]))
    report()
    print("RAND OK")


FIXED = [[11, 11, 11, 10, 8, 4], [91, 55, 55, 55, 41, 9], [11988, 11016, 10996, 10984, 6987, 4011],
         [15, 15, 5, 2], [1, 1, 1, 1], [20, 20, 20, 19, 13, 8], [30, 30, 30, 25, 25], [12, 11, 11, 11, 7, 4],
         [7, 7, 3, 3, 3, 1], [11, 11, 11, 3, 1, 1, 1, 1], [1994, 1020, 1012, 1010, 986, 36]]
BASES = [[1, 1, 1], [15, 15, 5, 2], [41, 36, 9], [8, 4, 1, 1, 1], [7, 7, 3, 3, 3, 1], [4, 1, 1], [3, 2, 2],
         [12, 11, 11, 11, 7, 4], [11, 11, 11, 10, 8, 4], [91, 55, 55, 55, 41, 9], [5, 5, 3, 2], [2, 2, 1, 1, 1]]


def cmd_fixed(seed, count):
    rng = random.Random(seed)
    for a in FIXED:
        n = run_vector(a)
        c0d, STd, nn, _, _ = direct(sorted(a, reverse=True))
        print("fixed", a, "n=%s c0=%d/2^%d SumT=%d/2^%d" % (n, c0d, len(a) - 2, STd, len(a) - 2))
    done = 0
    tried = 0
    while done < count:
        tried += 1
        base = rng.choice(BASES)
        a = [1000 * x + rng.choice([-20, -5, -2, -1, 0, 0, 1, 2, 5, 20]) for x in base]
        for _ in range(rng.choice([0, 1, 1, 2, 3])):
            a.append(rng.choice([1, 2, 5, 10, 20, 50, 100, 300, 1000]))
        if len(a) < 4:
            continue
        if run_vector(a) is not None:
            done += 1
    print("fixed/perturbed seed=%d: tried %d, checked %d (n in {1,2})" % (seed, tried, done))
    report()
    print("FIXED OK")


def binom_dist(pairs):
    """pairs: list of (step, multiplicity) -> list of (value, weight) with Fraction values"""
    d = {Fr(0): 1}
    for s, m in pairs:
        e = {}
        for k, c in d.items():
            for j in range(m + 1):
                val = k + s * (m - 2 * j)
                e[val] = e.get(val, 0) + c * comb(m, j)
        d = e
    return list(d.items())


def small_design(rng, vlo, vhi, wlo, whi):
    """rational small steps with largest step w in [wlo,whi] and variance in [vlo,vhi]; None if impossible"""
    for _ in range(200):
        w = wlo + (whi - wlo) * Fr(rng.randint(0, 8), 8)
        if w == 0:
            if vlo == 0:
                return []
            continue
        vt = vlo + (vhi - vlo) * Fr(rng.randint(1, 7), 8)
        rest = vt - w * w
        if rest < 0:
            continue
        uu = w * Fr(rng.choice([1, 1, 2, 3, 4]), 4)
        m = int(rest / (uu * uu))
        m = min(m, 400)
        pairs = [(w, 1)] + ([(uu, m)] if m else [])
        v = w * w + m * uu * uu
        if vlo <= v <= vhi:
            return pairs
        # add one more smaller step to land in range
        gap = vt - v
        if gap > 0:
            t = Fr(isqrt(int(gap * 10 ** 6)), 1000)
            if 0 < t <= uu and vlo <= v + t * t <= vhi:
                return pairs + [(t, 1)]
    return None


def cmd_rows(seed, per):
    rng = random.Random(seed)
    global STAT
    miss1 = []
    for k, ro in enumerate(ROWS1):
        N = ro["N"]
        done = 0
        for _ in range(per * 40):
            if done >= per:
                break
            pairs = small_design(rng, Fr(ro["a0"], N), Fr(ro["b0"], N), Fr(ro["r"], N), Fr(ro["R"], N))
            if pairs is None:
                break
            u = [s for s, m in pairs for _ in range(m)]
            v = sum(s * s for s in u)
            sig = sum(u)
            # choose ell so that the top of z is in an interesting place
            target = rng.choice([Fr(1), Fr(2), Fr(5, 2), Fr(3), Fr(7, 2), Fr(4), max(Fr(2), v), max(Fr(2), v) + Fr(1, 3), 2 * v + 1])
            ell = sig - target + Fr(rng.randint(-3, 3), 16)
            if ell <= 0:
                ell = Fr(rng.randint(1, 16), 16)
            c = 1 + ell
            ok = [dd for dd in (Fr(0), Fr(1, 2), Fr(1), Fr(2), Fr(3), Fr(5)) if ell * ell + v + (dd - 1) ** 2 / 2 >= 2]
            if not ok:
                continue
            dd = rng.choice(ok)
            U = c * c + v
            b = (U - 1 + (dd - 1) ** 2 / 2) / 2
            a = b + dd
            Yd = binom_dist(pairs)
            Xd = binom_dist([(s, m - (1 if j == 0 else 0)) for j, (s, m) in enumerate(pairs)]) if pairs else []
            key = "n1 row %02d" % k
            before = STAT.get(key, 0)
            c0n, STn, tot = n1_check(a, b, c, u, Yd, Xd, "row%d" % k)
            need(c0n >= STn, "theorem rows")
            if c0n > 0:
                need(c0n > STn, "COUNTEREXAMPLE rational n1 row %d %s" % (k, (a, b, c, pairs)))
                bump("rows n1: c0>0")
            if STAT.get(key, 0) > before:
                done += 1
        if done == 0:
            miss1.append(k)
    print("n1 rows never hit by a designed instance:", miss1)
    miss2 = []
    for k, ro in enumerate(ROWS2):
        done = 0
        for _ in range(per * 40):
            if done >= per:
                break
            lo, hi = Fr(ro["l"], 8), Fr(ro["u"], 8)
            pairs = small_design(rng, lo if lo > 1 else Fr(rng.choice([0, 1, 1]), 4) * 0 + Fr(1, 8), hi, Fr(1, 8), Fr(1))
            if pairs is None:
                break
            u = [s for s, m in pairs for _ in range(m)]
            v = sum(s * s for s in u)
            x = rng.choice([Fr(0), Fr(0), Fr(1, 3), Fr(1, 2), Fr(1), Fr(2), Fr(3)])
            rr = Fr(rng.randint(1, 24), 16)
            c2 = 1 + rr
            c1 = c2 + x
            L = c1 + c2
            U = v + c1 * c1 + c2 * c2 - L
            ok = [dd for dd in (Fr(0), Fr(1, 2), Fr(1), Fr(2), Fr(3), Fr(5)) if U + (dd - 1) ** 2 / 2 - 1 >= x]
            if not ok:
                continue
            dd = rng.choice(ok)
            b = (L + U + (dd - 1) ** 2 / 2 - 1) / 2
            a = b + dd
            Yd = binom_dist(pairs)
            key = "n2 row %02d" % k
            before = STAT.get(key, 0)
            Px, PL, SQ, tot = n2_check(a, b, c1, c2, u, Yd, "row2_%d" % k)
            need(Px + PL >= SQ, "theorem rows2")
            if Px + PL > 0:
                need(Px + PL > SQ, "COUNTEREXAMPLE rational n2 row %d %s" % (k, (a, b, c1, c2, pairs)))
                bump("rows n2: c0>0")
            if STAT.get(key, 0) > before:
                done += 1
        if done == 0:
            miss2.append(k)
    print("n2 rows never hit by a designed instance:", miss2)
    report()
    print("ROWS OK")


def cmd_lemmaP(seed, count):
    """Lemma P: steps w=u1>=u2>=...>0, w<=1, ell>=0, tau>=2, zmax<2+2w, zmax<tau+2w.
    Then #window >= #{z>tau}, strictly if the window is nonempty."""
    rng = random.Random(seed)
    done = nonempty = tails = 0
    while done < count:
        k = rng.randint(1, 9)
        den = rng.choice([4, 8, 16, 60])
        u = sorted((Fr(rng.randint(1, den), den) for _ in range(k)), reverse=True)
        w = u[0]
        sig = sum(u)
        zmax = Fr(rng.randint(0, int((2 + 2 * w) * 64) - 1), 64)
        ell = sig - zmax
        if ell < 0:
            continue
        tau = max(Fr(2), zmax - 2 * w + Fr(rng.randint(1, 128), 64)) if rng.random() < 0.5 else Fr(2) + Fr(rng.randint(0, 64), 64)
        if not (tau >= 2 and zmax < tau + 2 * w):
            continue
        win = tl = 0
        for sg in itertools.product((1, -1), repeat=k):
            z = sum(s * x for s, x in zip(sg, u)) - ell
            if 0 <= z <= 2:
                win += 1
            if z > tau:
                tl += 1
                need(sg[0] == 1 and 0 <= z - 2 * w < 2, "flip lands in window")
        need(win >= tl, "Lemma P weak")
        if win > 0:
            nonempty += 1
            need(win > tl, "Lemma P strict: %s ell=%s tau=%s" % (u, ell, tau))
        if tl > 0:
            tails += 1
        done += 1
    print("lemmaP seed=%d: %d instances, %d with nonempty window, %d with nonempty tail; all strict" % (seed, done, nonempty, tails))
    print("LEMMAP OK")


def cmd_scan(N, M):
    cnt = {1: 0, 2: 0}
    pos = {1: 0, 2: 0}
    both = {1: 0, 2: 0}
    mingap = {1: None, 2: None}
    worst = {1: None, 2: None}
    for a in itertools.combinations_with_replacement(range(M, 0, -1), N):
        c0d, STd, n, Q2, p0 = direct(a)
        if n not in (1, 2):
            continue
        cnt[n] += 1
        if c0d < STd:
            print("THEOREM VIOLATION", a)
            raise SystemExit(1)
        if c0d > 0:
            pos[n] += 1
            if c0d == STd:
                print("COUNTEREXAMPLE c0>0 and c0==SumT:", a)
                raise SystemExit(1)
            if STd > 0:
                both[n] += 1
            g = c0d - STd
            if mingap[n] is None or g < mingap[n]:
                mingap[n] = g
                worst[n] = a
        else:
            need(STd == 0, "c0=0 => SumT=0")
    for n in (1, 2):
        print("scan N=%d M=%d n=%d: vectors %d, c0>0: %d, of which SumT>0: %d, min (c0-SumT) in units 2^-(N-2): %s at %s"
              % (N, M, n, cnt[n], pos[n], both[n], mingap[n], worst[n]))
    print("SCAN OK: no vector with c0>0 and c0==SumT")


def main():
    global ROWS1, ROWS2
    cmd = sys.argv[1]
    ROWS1 = one_rows()
    ROWS2 = two_rows()
    if cmd == "tables":
        cmd_tables()
    elif cmd == "lemmaP":
        cmd_lemmaP(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "rand":
        cmd_rand(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "fixed":
        cmd_fixed(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "rows":
        cmd_rows(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "scan":
        cmd_scan(int(sys.argv[2]), int(sys.argv[3]))
    else:
        raise SystemExit("unknown command")


if __name__ == "__main__":
    main()
