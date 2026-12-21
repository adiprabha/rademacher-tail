"""Reviewer XA: test (ii) -- every intermediate quantity and inequality of the Stage-1 strictness proof,
exactly, in Q(sqrt(D)).

  python3 -m src.r6XA_chain n1 <count> <seed>
  python3 -m src.r6XA_chain n2 <count> <seed>
"""
import random
import sys
from fractions import Fraction as Fr

from src.ext_round4 import one, two
from src.r6XA_lib import QF, analyse, dist, gen, qmax, qmin

SC = 10 ** 9


def req(c, *msg):
    if not c:
        raise AssertionError(msg)


def expect(dY, fn):
    tot = sum(dY.values())
    s = 0
    for val, c in dY.items():
        s = s + fn(val) * c
    return s / tot if isinstance(s, QF) else Fr(s, tot)


# ------------------------------------------------------------------ n = 1
class Row1:
    def __init__(self, idx, hdr, F):
        self.idx = idx
        N, a, b, r, R, E = hdr
        self.N, self.a, self.b, self.r, self.R, self.E = hdr
        self.L = L = R if r else 0
        self.M = M = E * N
        self.V = b * N - r * r
        self.F = dict(enumerate(F, -L))
        t = max(2 * N, a)
        u = max(2 * N, a + N // 2)
        w = max(u + 2 * N, 2 * a + N)
        th = [t, u, w, t + 2 * N, u + 2 * N, w + 2 * N]
        self.A0 = t
        if r > 0:
            th = [x + z for x in th for z in (-R, 2 * r - R)]
        self.th = th
        G = {-L - 1: 0}
        for i in range(-L, M):
            central = int(i < 2 * N + 2 * r - L) + int(r > 0 and R <= i < 2 * N - R)
            tails = sum(x <= i for x in th)
            G[i] = min(i * self.F[i], i * self.F[i + 1]) + N * SC * (central - tails)
        G[M] = M * self.F[M] - N * SC * len(th)
        self.G = G

    def f(self, y):                       # y in QF
        t = y * self.N
        if t <= -self.L:
            return Fr(0)
        if t >= self.M:
            return Fr(self.F[self.M], SC)
        i = t.floor()
        return (self.F[i] + (t - i) * (self.F[i + 1] - self.F[i])) / SC

    def g(self, y):
        t = y * self.N
        i = max(-self.L - 1, min(self.M, t.floor()))
        return Fr(self.N * self.G[i], self.V * SC)

    def J(self, y):
        t = y * self.N
        N, r, R, L = self.N, self.r, self.R, self.L
        c = int(-L <= t and t <= 2 * N + 2 * r - L) + int(r > 0 and R <= t and t <= 2 * N - R)
        return c - sum(1 for q in self.th if t > q)


ROWS1 = [Row1(i, h, F) for i, (h, F) in enumerate(one.n1_rows)]


def chain1(vec, A, hit, stats):
    D, p = A["D"], A["p"]
    h = QF(-p, 1, D)
    req(h > 0)
    a, b, c = vec[0] / h, vec[1] / h, A["big"][0] / h
    small = sorted(A["small"], reverse=True)
    v = A["W"] / (h * h)
    ell = c - 1
    d = a - b
    U = c * c + v
    req(c > 1 and ell > 0 and b >= c)
    t2, t3 = 1 + 2 * b, 1 + 2 * a
    t4 = t3 + 2 * b
    req(t2 == U + (d - 1) * (d - 1) / 2 and t3 == U + (d + 1) * (d + 1) / 2 and t4 == 2 * U + d * d, "normalisation")
    Aa = qmax(v, 2)
    Bb = qmax(v + Fr(1, 2), 2)
    Cc = qmax(Bb + 2, 2 * v + 1)
    req(t2 - c - ell >= Aa and t3 - c - ell >= Bb and t4 - c - ell >= Cc, "threshold domination")
    Tl = [Aa, Bb, Cc, Aa + 2, Bb + 2, Cc + 2]
    dY = dist(small)
    tot = 2 ** len(small)
    zs = {Y: Y / h - ell for Y in dY}
    c0 = Fr(sum(cn for Y, cn in dY.items() if 0 <= zs[Y] and zs[Y] <= 2), tot)
    req(c0 == Fr(A["c0"], A["tot"]), "c0 identity")
    true_th = [t - c - ell for t in (t2, t3, t4)] + [t + c - ell for t in (t2, t3, t4)]
    ST = Fr(sum(cn * sum(1 for t in true_th if zs[Y] > t) for Y, cn in dY.items()), tot)
    req(ST == Fr(A["T"], A["tot"]), "SigmaT identity")
    EH = c0 - Fr(sum(cn * sum(1 for t in Tl if zs[Y] > t) for Y, cn in dY.items()), tot)
    req(c0 - ST >= EH, "link 1")                                    # link 1
    w = (small[0] / h) if small else QF(0, 0, D)
    req(v <= 10 and w <= 1)
    sig = sum(small)
    zmax = sig / h - ell
    pos = A["T"] > 0
    if pos:
        req(zmax > true_th[0] and true_th[0] >= Aa, "top atom above first threshold")
    else:
        req(zmax <= true_th[0])
    rows = [R for R in ROWS1 if Fr(R.a, R.N) <= v and v <= Fr(R.b, R.N) and Fr(R.r, R.N) <= w and w <= Fr(R.R, R.N)]
    req(rows, "coverage")
    for R in rows:
        hit.add(R.idx)
        N = R.N
        if R.r == 0:
            dX, lam, kap = dY, ell, 1
            req(R.L == 0)
        else:
            req(small and w > 0)
            dX = dist(small[1:])
            lam = ell + Fr(R.R, N) - w
            kap = Fr(1, 2)
        req(lam >= ell, "lambda >= ell")
        varX = (A["W"] - (small[0] ** 2 if R.r else 0)) / (h * h)
        req(varX <= Fr(R.V, N * N), "Var X <= V/N^2")
        Ef = EJ = Eg = EXf = 0
        for X, cn in dX.items():
            y = X / h - lam
            fy, gy, Jy = R.f(y), R.g(y), R.J(y)
            req(fy >= 0 and gy >= 0)
            req(y * fy + Jy >= Fr(R.V, N * N) * gy, "pointwise certificate", R.idx)
            if R.r:                                                  # J <= 2E[H(z)|X]
                z1, z2 = y + Fr(R.R, N), y + Fr(R.R, N) - 2 * w
                H2 = sum(int(0 <= z and z <= 2) - sum(1 for t in Tl if z > t) for z in (z1, z2))
                req(Jy <= H2, "J <= 2E[H|X]")
            else:
                z = y
                req(Jy <= int(0 <= z and z <= 2) - sum(1 for t in Tl if z > t), "J <= H")
            Ef = Ef + fy * cn
            EJ = EJ + Jy * cn
            Eg = Eg + gy * cn
            EXf = EXf + (X / h) * fy * cn
        tx = sum(dX.values())
        Ef, EJ, Eg, EXf = Ef / tx, Fr(EJ, tx), Eg / tx, EXf / tx
        req(EXf <= varX * Eg and varX * Eg <= Fr(R.V, N * N) * Eg, "E[Xf] <= Var(X) E g")
        req(EJ >= lam * Ef, "link 3: EJ >= lambda E f")           # link 3
        req(EH >= kap * EJ, "link 2: EH >= kappa EJ")             # link 2
        req(c0 - ST >= kap * lam * Ef, "combined")
        ymax = (sum(small) - (small[0] if R.r else 0)) / h - lam
        req(ymax == zmax - Fr(R.L, N), "y_max")
        if pos:
            req(ymax * N > R.A0 - R.L, "N y_max > A0 - L")
            req(R.f(ymax) > 0 and Ef > 0 and c0 - ST > 0, "strict")
            stats["strict_rows"] += 1
        stats["kind_r0" if R.r == 0 else "kind_rpos"] += 1


# ------------------------------------------------------------------ n = 2
class Row2:
    def __init__(self, idx, l, u, J, B, G):
        self.idx, self.l, self.u, self.J, self.B = idx, l, u, J, B
        self.M = 10 * J
        self.G = G
        self.S = [max(Fr(3), Fr(l, 8))] + [Fr(l, 8) + t for t in (Fr(1, 2), 2, 2, Fr(5, 2), Fr(5, 2))] + \
                 [Fr(l, 4) + 2, Fr(l, 8) + 4, Fr(l, 8) + Fr(9, 2), Fr(l, 4) + 4, Fr(l, 4) + 4, Fr(l, 4) + 6]

    def gi(self, i):
        return self.G[max(0, min(i + self.J, len(self.G) - 1))]

    def g(self, t):
        if t <= -1:
            return Fr(0)
        if t >= 10:
            return Fr(self.gi(self.M), self.B)
        s = t * self.J
        i = s.floor()
        return (self.gi(i) + (s - i) * (self.gi(i + 1) - self.gi(i))) / self.B

    def Hl(self, t):
        return int(-1 <= t and t <= 1) - sum(1 for s in self.S if t > s)


ROWS2 = [Row2(i, *r) for i, r in enumerate(two.ROWS_N2)]


def Sw(w):
    return [qmax(w, 3), w + Fr(1, 2), w + 2, w + 2, w + Fr(5, 2), w + Fr(5, 2), 2 * w + 2,
            w + 4, w + Fr(9, 2), 2 * w + 4, 2 * w + 4, 2 * w + 6]


def qsorted(xs):
    xs = list(xs)
    for i in range(1, len(xs)):
        j = i
        while j > 0 and xs[j] < xs[j - 1]:
            xs[j], xs[j - 1] = xs[j - 1], xs[j]
            j -= 1
    return xs


def chain2(vec, A, hit, stats):
    D, p = A["D"], A["p"]
    h = QF(-p, 1, D)
    a, b = vec[0] / h, vec[1] / h
    c1, c2 = A["big"][0] / h, A["big"][1] / h
    small = sorted(A["small"], reverse=True)
    v = A["W"] / (h * h)
    x, L = c1 - c2, c1 + c2
    Dl = c1 * c1 + c2 * c2 - L
    U = v + Dl
    d = a - b
    req(b >= c1 and c1 >= c2 and c2 > 1 and x >= 0)
    t2, t3 = 1 + 2 * b, 1 + 2 * a
    t4 = t3 + 2 * b
    req(t2 == L + U + (d - 1) * (d - 1) / 2 and t3 == L + U + (d + 1) * (d + 1) / 2 and t4 == 2 * L + 2 * U + d * d, "normalisation")
    dY = dist(small)
    tot = 2 ** len(small)
    ys = {Y: Y / h for Y in dY}

    def P(z):
        return Fr(sum(cn for Y, cn in dY.items() if z - 1 <= ys[Y] and ys[Y] <= z + 1), tot)

    def Q(t):
        return Fr(sum(cn for Y, cn in dY.items() if ys[Y] > t), tot)

    cuts = [t - z for t in (t2, t3, t4) for z in (L, x, -x, -L)]
    Px, PL = P(x), P(L)
    D2 = Px + PL - sum(Q(t) for t in cuts)
    req(D2 == 2 * Fr(A["c0"] - A["T"], A["tot"]), "identity D2 = 2(c0 - SigmaT)")
    req(Px + PL == 2 * Fr(A["c0"], A["tot"]))
    pos = A["T"] > 0
    sig = sum(small) / h if small else QF(0, 0, D)
    req(pos == (sig > t2 - L), "SigmaT>0 iff sigma > t2 - L")
    req(t2 - L >= 1 + x, "t2 - L >= 1 + x")
    if not small:
        req(not pos, "no small entries => SigmaT = 0")
        stats["v0"] += 1
        return
    s2 = v + x * x
    if s2 <= 1:                                            # small shifted variance
        stats["small_shift"] += 1
        req(Px >= Fr(1, 2), "P_x >= 1/2")
        sc = qsorted(cuts)
        for j, s in enumerate(sc, 1):
            req(s > 0 and s * s >= j * v, "s_j >= sqrt(j v)", j)
        EN = 0
        for Y, cn in dY.items():
            y = ys[Y]
            NY = sum(1 for s in cuts if y > s)
            if Y > 0:
                req(NY < y * y / v, "strict counting")
            else:
                req(NY == 0)
            EN += NY * cn
        EN = Fr(EN, tot)
        req(EN < Fr(1, 2) and D2 >= PL + (Px - Fr(1, 2)) + (Fr(1, 2) - EN) and D2 > 0, "strict in small-shift branch")
        if pos:
            stats["small_shift_pos"] += 1
    if s2 >= 1:                                            # absorbing one tail
        stats["absorb"] += 1
        w = qmax(v, 1)
        req(v < 10)
        req(U - (L - 1) >= 0 and t2 - L >= L - 1 and U >= x + w and L >= x + 2, "prelims")
        first = qmax(t2 - L, L + 1)
        req(Q(t2 - L) - PL <= Q(first), "absorb")
        slack_a = P(L) - (Q(t2 - L) - Q(first))
        req(slack_a >= 0)
        new = [first - x] + [t - x for t in cuts[1:]]
        S = Sw(w)
        for s, t in zip(qsorted(new), qsorted(S)):
            req(s >= t, "matching with S(w)")
        ENw = Fr(sum(cn * sum(1 for s in S if ys[Y] - x > s) for Y, cn in dY.items()), tot)
        req(D2 >= Px - ENw, "D2 >= P_x - E N_w")
        req(ENw <= Px, "E N_w <= P_x")
        rows = [R for R in ROWS2 if Fr(R.l, 8) <= w and w < Fr(R.u, 8)]
        req(len(rows) == 1, "row with l <= 8w < u")
        R = rows[0]
        hit.add(R.idx)
        req(8 * v < R.u)
        for s, t in zip(S, R.S):
            req(s >= t)
        Eg = Ek = EYg = EH = 0
        gv = {}
        for Y, cn in dY.items():
            t = ys[Y] - x
            g = R.g(t)
            Hl = R.Hl(t)
            gv[Y] = (g, t * g + Hl)
            req(g >= 0)
            Eg = Eg + g * cn
            Ek = Ek + (t * g + Hl) * cn
            EYg = EYg + ys[Y] * g * cn
            EH += Hl * cn
        Eg, Ek, EYg, EH = Eg / tot, Ek / tot, EYg / tot, Fr(EH, tot)
        req(Px - ENw >= EH, "N_w <= N_{l/8}")
        # (S2) on every pair actually used
        for i, bi in enumerate(small):
            if i and small[i] == small[i - 1]:
                continue
            di = dist(small[:i] + small[i + 1:])
            for Yi in di:
                gz, kz = gv[Yi + bi]
                gy, ky = gv[Yi - bi]
                req(gz >= gy and Fr(R.u, 8) * (gz - gy) <= (bi / h) * (kz + ky), "(S2) pair")
        req(EYg >= 0 and EYg <= (8 * v / R.u) * Ek, "E[Y g] <= (8v/u) E k")
        req(Ek == EYg - x * Eg + EH)
        rhs = x * Eg + (R.u / (8 * v) - 1) * EYg
        req(EH >= rhs, "E H_l >= x E g + (u/8v - 1) E[Y g]")
        req(D2 >= rhs)
        if pos:
            stats["absorb_pos"] += 1
            req(R.g(sig - x) > 0 and R.g(-sig - x) == 0 and sig - x > 1, "top atom")
            req(Eg > 0 and EYg > 0 and rhs > 0 and D2 > 0, "strict in absorbing branch")
            if x == 0:
                stats["absorb_pos_x0"] += 1


def run(n, count, seed, only=None, mmax1=13):
    rng = random.Random(seed)
    hit = set()
    stats = dict(strict_rows=0, kind_r0=0, kind_rpos=0, v0=0, small_shift=0, small_shift_pos=0, absorb=0,
                 absorb_pos=0, absorb_pos_x0=0)
    done = pos = 0
    rows = one.n1_rows
    while done < count:
        if n == 1:
            (N, a, b, r, R, E), _ = rows[rng.choice(only) if only else rng.randrange(len(rows))]
            vt = (a + (b - a) * rng.random()) / N
            wt = (r + (R - r) * rng.random()) / N
            if only:
                wt = max(wt, (vt / (mmax1 - 1)) ** 0.5)
            mest = max(1, min(mmax1, int(vt / max(wt, 0.02) ** 2) + 1))
            Hc = max(16, min(rng.choice([24, 40, 64, 96, 128]), int(500 / (mest * max(wt, 0.05)))))
            vec = gen(rng, 1, vt=vt, wt=wt, mmax=mmax1, H=Hc)
        else:
            l, u = two.ROWS_N2[rng.randrange(16)][:2]
            vt = rng.choice([(l + (u - l) * rng.random()) / 8, rng.random() * 1.3, rng.random() * 0.5])
            wt = min(1.0, max((vt / 11.5) ** 0.5, rng.random()))
            vec = gen(rng, 2, vt=vt, wt=wt, mmax=12, H=rng.choice([12, 24, 40, 64]))
        if min(vec) <= 0:
            continue
        A = analyse(vec)
        if A is None or A["n"] != n or not A["v_lt10"]:
            continue
        (chain1 if n == 1 else chain2)(A["vec"], A, hit, stats)
        done += 1
        pos += A["T"] > 0
    print("chain n=%d seed=%d instances=%d all inequalities held; SigmaT>0 in %d; table rows hit: %d of %d"
          % (n, seed, done, pos, len(hit), 84 if n == 1 else 16))
    print("stats:", {k: v for k, v in stats.items() if v})
    print("rows not hit:", sorted(set(range(84 if n == 1 else 16)) - hit))


if __name__ == "__main__":
    if sys.argv[1] == "n1rows":          # n1rows <count> <seed> <mmax> <row indices...>
        run(1, int(sys.argv[2]), int(sys.argv[3]), only=[int(t) for t in sys.argv[5:]], mmax1=int(sys.argv[4]))
    elif sys.argv[1] == "control":       # negative control: corrupt one table and expect a failure
        ROWS1[-1].V //= 2
        for R in ROWS1:
            R.F = {i: 2 * t for i, t in R.F.items()}
        try:
            run(1, 200, 5)
            print("CONTROL DID NOT FAIL")
        except AssertionError as e:
            print("control failed as expected:", e.args[0][:1])
    else:
        run({"n1": 1, "n2": 2}[sys.argv[1]], int(sys.argv[2]), int(sys.argv[3]))
