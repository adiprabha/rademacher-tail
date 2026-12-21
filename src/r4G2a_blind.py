"""R4-G2a Stage-1 (blind) exact attacks on the packet statements G2.2, G2.4, G2.5 (cell bounds),
G2.7 (cutoffs), G2.8 (absorption), G2.9 (tuple) and an end-to-end exact check of (9) for n = 1, 2.

Written from memos/packet_round4.md sections 0 and G2 only.  Exact Fraction arithmetic for every decision.

    python3 -m src.r4G2a_blind <test> <seed> <trials>
"""
import itertools
import random
import sys
from fractions import Fraction as Fr


def rnd(rng, lo, hi, den=None):
    """random rational in [lo, hi] (inclusive endpoints possible)."""
    den = den or rng.choice([1, 2, 3, 4, 5, 7, 8, 16, 64, 100, 1000, 10 ** 6])
    lo, hi = Fr(lo), Fr(hi)
    k = rng.randint(0, den)
    return lo + (hi - lo) * Fr(k, den)


# ---------------------------------------------------------------- n = 1 parameters
def n1_params(rng):
    """admissible (a,b,c,v): a>=b>=c>1, v>=0, (1+a+b)^2 = 2(a^2+b^2+c^2+v).  Parametrised by (c,d,v)."""
    mode = rng.randint(0, 9)
    c = 1 + (Fr(1, 10 ** rng.randint(1, 12)) if mode in (0, 1) else rnd(rng, Fr(1, 1000), rng.choice([1, 2, 5])))
    d = Fr(0) if mode in (1, 2, 3) else rnd(rng, 0, rng.choice([1, 2, 4, 8]))
    v = Fr(0) if mode in (3, 4) else rnd(rng, 0, rng.choice([1, 3, 10]))
    if mode == 5:   # force b = c exactly: v + (c-1)^2 + (d-1)^2/2 = 2
        v = 2 - (c - 1) ** 2 - (d - 1) ** 2 / 2
        if v < 0:
            return None
    b = (2 * (c * c + v) - 1 - 2 * d + d * d) / 4
    a = b + d
    if not (a >= b >= c > 1 and v >= 0):
        return None
    assert (1 + a + b) ** 2 == 2 * (a * a + b * b + c * c + v)
    return a, b, c, v


def test_dom(rng, trials):
    ok = 0
    minslack = [None] * 6
    for _ in range(trials):
        p = n1_params(rng)
        if p is None:
            continue
        a, b, c, v = p
        l = c - 1
        d = a - b
        U = c * c + v
        t2, t3, t4 = 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b
        assert t2 == U + (d - 1) ** 2 / 2 and t3 == U + (d + 1) ** 2 / 2 and t4 == 2 * U + d * d == t3 + 2 * b
        A = max(Fr(2), v)
        B = max(Fr(2), v + Fr(1, 2))
        C = max(B + 2, 2 * v + 1)
        true = [t2 - c - l, t3 - c - l, t4 - c - l, t2 + c - l, t3 + c - l, t4 + c - l]
        bound = [A, B, C, A + 2, B + 2, C + 2]
        for k in range(6):
            s = true[k] - bound[k]
            if s < 0:
                print("COUNTEREXAMPLE dom", k, a, b, c, v)
                return False
            if minslack[k] is None or s < minslack[k]:
                minslack[k] = s
        for k in range(3):
            assert true[k + 3] - true[k] == 2 * c >= 2
        ok += 1
    print("dom: admissible samples", ok, "violations 0; min slack per entry",
          [float(s) for s in minslack])
    return True


# ---------------------------------------------------------------- n = 2 parameters
def n2_params(rng, small):
    mode = rng.randint(0, 9)
    c2 = 1 + (Fr(1, 10 ** rng.randint(1, 12)) if mode in (0, 1) else rnd(rng, Fr(1, 1000), rng.choice([Fr(1, 4), 1, 3])))
    x = Fr(0) if mode in (1, 2) else rnd(rng, 0, rng.choice([Fr(1, 4), 1, 2, 4]) if not small else 1)
    c1 = c2 + x
    d = Fr(0) if mode in (2, 3) else rnd(rng, 0, rng.choice([1, 2, 4]))
    if small:
        hi = 1 - x * x
        if hi < 0:
            return None
        v = hi if mode == 4 else rnd(rng, 0, hi)
    else:
        lo = max(Fr(0), 1 - x * x)
        v = lo if mode in (4, 5) else rnd(rng, lo, lo + rng.choice([Fr(1, 100), 1, 10]))
    U0 = c1 * c1 + c2 * c2 + v
    b = (2 * U0 - 1 - 2 * d + d * d) / 4
    a = b + d
    if not (a >= b >= c1 >= c2 > 1 and v >= 0):
        return None
    assert (1 + a + b) ** 2 == 2 * (a * a + b * b + U0)
    return a, b, c1, c2, v


def test_tuple(rng, trials):
    ok = 0
    minslack = [None] * 12
    for _ in range(trials):
        p = n2_params(rng, small=False)
        if p is None:
            continue
        a, b, c1, c2, v = p
        x, L = c1 - c2, c1 + c2
        if v + x * x < 1:
            continue
        d = a - b
        Delta = c1 * c1 + c2 * c2 - L
        U = v + Delta
        r = c2 - 1
        assert Delta == x + x * x + 2 * r * (1 + x + r)
        assert U - (L - 1) == v - 1 + (c1 - 1) ** 2 + (c2 - 1) ** 2 >= 0
        t2, t3, t4 = 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b
        assert t2 == L + U + (d - 1) ** 2 / 2 and t3 == L + U + (d + 1) ** 2 / 2 and t4 == 2 * L + 2 * U + d * d
        assert t2 - L >= L - 1
        w = max(Fr(1), v)
        assert U >= x + w
        S = [max(Fr(3), w), w + Fr(1, 2), w + 2, w + 2, w + Fr(5, 2), w + Fr(5, 2), 2 * w + 2, w + 4,
             w + Fr(9, 2), 2 * w + 4, 2 * w + 4, 2 * w + 6]
        true = [max(t2 - L, L + 1) - x, t3 - L - x, t2 - 2 * x, t2, t3 - 2 * x, t3, t4 - L - x,
                t2 + L - x, t3 + L - x, t4 - 2 * x, t4, t4 + L - x]
        for k in range(12):
            s = true[k] - S[k]
            if s < 0:
                print("COUNTEREXAMPLE tuple entry", k + 1, a, b, c1, c2, v)
                return False
            if minslack[k] is None or s < minslack[k]:
                minslack[k] = s
        # sorted domination as well (weaker, implied)
        for s_true, s_b in zip(sorted(true), sorted(S)):
            assert s_true >= s_b
        ok += 1
    print("tuple: admissible samples (v+x^2>=1)", ok, "violations 0; min slack per entry",
          [float(s) for s in minslack])
    return True


def test_small(rng, trials):
    """G2.7: 0 < v + x^2 <= 1 => sorted cutoffs s_j satisfy s_j^2 >= j v (s_j > 0)."""
    ok = 0
    minratio = [None] * 12
    for _ in range(trials):
        p = n2_params(rng, small=True)
        if p is None:
            continue
        a, b, c1, c2, v = p
        x, L = c1 - c2, c1 + c2
        if not (0 < v + x * x <= 1):
            continue
        t = [1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b]
        cut = sorted(ti - z for ti in t for z in (L, x, -x, -L))
        for j, s in enumerate(cut, 1):
            if not (s > 0 and s * s >= j * v):
                print("COUNTEREXAMPLE small", j, a, b, c1, c2, v)
                return False
            q = s * s - j * v
            if minratio[j - 1] is None or q < minratio[j - 1]:
                minratio[j - 1] = q
        ok += 1
    print("small: admissible samples (0<v+x^2<=1)", ok, "violations 0; min (s_j^2 - j v)",
          [round(float(s), 6) for s in minratio])
    return True


# ---------------------------------------------------------------- G2.4  J <= H(z) / J <= H(z+) + H(z-)
def test_window(rng, trials):
    ok = 0
    for _ in range(trials):
        N = rng.choice([2, 4, 8, 16, 64])
        a0 = rng.randint(0, 10 * N)
        b0 = rng.randint(a0, min(10 * N, a0 + rng.choice([0, 1, 2, N])))
        R = rng.randint(0, N)
        r = rng.randint(0, R) if rng.random() < 0.7 else 0
        v = rnd(rng, Fr(a0, N), Fr(b0, N))
        w = rnd(rng, Fr(r, N), Fr(R, N))
        if w * w > v:
            continue
        # true thresholds: anything >= T(v) = (A,B,C,A+2,B+2,C+2); take T(v) plus random nonneg slack (often 0)
        A = max(Fr(2), v)
        B = max(Fr(2), v + Fr(1, 2))
        C = max(B + 2, 2 * v + 1)
        T = [A, B, C, A + 2, B + 2, C + 2]
        T = [t + (0 if rng.random() < 0.6 else rnd(rng, 0, 1)) for t in T]

        def H(z):
            return (1 if 0 <= z <= 2 else 0) - sum(1 for t in T if z > t)
        A0 = max(2 * N, a0)
        B0 = max(Fr(2 * N), a0 + Fr(N, 2))
        C0 = max(B0 + 2 * N, 2 * a0 + N)
        T0 = [A0, B0, C0, A0 + 2 * N, B0 + 2 * N, C0 + 2 * N]
        if r == 0:
            L = 0
            thr = list(T0)
        else:
            L = R
            thr = [q - R for q in T0] + [q + 2 * r - R for q in T0]

        def J(y):
            Ny = N * y
            s = 1 if -L <= Ny <= 2 * N + 2 * r - L else 0
            if r > 0 and R <= Ny <= 2 * N - R:
                s += 1
            return s - sum(1 for q in thr if Ny > q)
        # test points: all breakpoints of both sides and neighbours, plus random
        bps = set()
        for q in thr:
            bps.add(Fr(q, 1) / N)
        for t in T:
            for sh in ([0] if r == 0 else [Fr(R, N), Fr(R, N) - 2 * w]):
                bps.add(t - sh)
        for e in [Fr(-L, N), Fr(2 * N + 2 * r - L, N), Fr(R, N), Fr(2 * N - R, N), -Fr(R, N), 2 - Fr(R, N),
                  2 * w - Fr(R, N), 2 + 2 * w - Fr(R, N), Fr(0), Fr(2)]:
            bps.add(e)
        pts = set()
        eps = Fr(1, 10 ** 9)
        for p in bps:
            pts.update([p - eps, p, p + eps])
        for _ in range(20):
            pts.add(rnd(rng, -3, 30))
        for y in pts:
            if r == 0:
                rhs = H(y)
            else:
                rhs = H(y + Fr(R, N)) + H(y + Fr(R, N) - 2 * w)
            if J(y) > rhs:
                print("COUNTEREXAMPLE window", N, a0, b0, r, R, v, w, y, J(y), rhs)
                return False
        ok += 1
    print("window: rectangles/points sampled", ok, "violations 0")
    return True


# ---------------------------------------------------------------- G2.8 absorption on random symmetric discrete laws
def test_absorb(rng, trials):
    ok = 0
    for _ in range(trials):
        L = 2 + rnd(rng, Fr(1, 1000), 3)
        tau = L - 1 + (Fr(0) if rng.random() < 0.3 else rnd(rng, 0, rng.choice([Fr(1, 2), 2, 3])))
        atoms = {L - 1, L + 1, tau, Fr(0)}
        for _ in range(rng.randint(0, 6)):
            atoms.add(rnd(rng, 0, L + 3))
        atoms = sorted(atoms)
        wts = [rng.randint(0, 5) for _ in atoms]
        if sum(wts) == 0:
            continue
        law = {}
        tot = 0
        for at, wt in zip(atoms, wts):
            for sgn in (1, -1):
                law[sgn * at] = law.get(sgn * at, 0) + wt
                tot += wt

        def Q(t):
            return Fr(sum(p for at, p in law.items() if at > t), tot)
        PL = Fr(sum(p for at, p in law.items() if abs(at - L) <= 1), tot)
        if Q(tau) - PL > Q(max(tau, L + 1)):
            print("COUNTEREXAMPLE absorb", L, tau, law)
            return False
        ok += 1
    print("absorb: laws sampled", ok, "violations 0")
    return True


# ---------------------------------------------------------------- G2.5 cell bounds (D_i <= J, min(iF_i,iF_{i+1}) <= N S y f(y))
def test_cells(rng, trials):
    ok = 0
    for _ in range(trials):
        N = rng.choice([2, 4, 8])
        E = 4
        M = E * N
        a0 = rng.randint(0, 3 * N)
        R = rng.randint(1, N)
        r = rng.randint(0, R) if rng.random() < 0.7 else 0
        L = R if r > 0 else 0
        A0 = max(2 * N, a0)
        B0 = max(2 * N, a0 + N // 2)
        C0 = max(B0 + 2 * N, 2 * a0 + N)
        T0 = [A0, B0, C0, A0 + 2 * N, B0 + 2 * N, C0 + 2 * N]
        thr = list(T0) if r == 0 else [q - R for q in T0] + [q + 2 * r - R for q in T0]
        F = {-L: 0}
        for i in range(-L + 1, M + 1):
            F[i] = F[i - 1] + rng.randint(0, 5)

        def f(y):  # times S (S irrelevant)
            Ny = N * y
            if Ny <= -L:
                return Fr(0)
            if Ny >= M:
                return Fr(F[M])
            i = Ny.numerator // Ny.denominator
            return F[i] + (Ny - i) * (F[i + 1] - F[i])

        def J(y):
            Ny = N * y
            s = 1 if -L <= Ny <= 2 * N + 2 * r - L else 0
            if r > 0 and R <= Ny <= 2 * N - R:
                s += 1
            return s - sum(1 for q in thr if Ny > q)
        for i in range(-L, M):
            D = (1 if i < 2 * N + 2 * r - L else 0) + (1 if (r > 0 and R <= i < 2 * N - R) else 0) - sum(1 for q in thr if q <= i)
            for fr in (Fr(0), Fr(1, 10 ** 6), Fr(1, 2), 1 - Fr(1, 10 ** 6), rnd(rng, 0, Fr(999, 1000))):
                y = (i + fr) / N
                if J(y) < D:
                    print("COUNTEREXAMPLE cells D", N, a0, r, R, i, y)
                    return False
                if N * y * f(y) < min(i * F[i], i * F[i + 1]):
                    print("COUNTEREXAMPLE cells yf", N, i, y)
                    return False
        for y in (Fr(-L, N) - Fr(1, 10 ** 6), Fr(-L, N) - 5):
            assert J(y) == 0 and f(y) == 0
        for y in (Fr(M, N), Fr(M, N) + 7):
            assert J(y) >= -len(thr) and N * y * f(y) >= M * F[M]
        ok += 1
    print("cells: random rows sampled", ok, "violations 0")
    return True


# ---------------------------------------------------------------- end-to-end exact check of (9) for n = 1, 2
def dist(steps):
    law = {Fr(0): 1}
    for u in steps:
        new = {}
        for s, p in law.items():
            new[s + u] = new.get(s + u, 0) + p
            new[s - u] = new.get(s - u, 0) + p
        law = new
    return law, 2 ** len(steps)


def test_e2e(rng, trials, n):
    ok = 0
    worst = None
    for _ in range(trials):
        m = rng.randint(0, 9)
        mode = rng.randint(0, 5)
        if mode == 0 and m:
            u0 = rnd(rng, Fr(1, 8), 1, den=8)
            steps = [u0] * m
        elif mode == 1:
            steps = [Fr(1)] * m
        else:
            steps = [rnd(rng, Fr(1, 16), 1, den=16) for _ in range(m)]
        v = sum(u * u for u in steps)
        if n == 1:
            cs = [1 + rnd(rng, Fr(1, 64), rng.choice([Fr(1, 4), 1, 2]), den=64)]
        else:
            c2 = 1 + rnd(rng, Fr(1, 64), rng.choice([Fr(1, 4), 1]), den=64)
            cs = [c2 + rnd(rng, 0, rng.choice([Fr(1, 4), 1, 2]), den=64), c2]
        d = rnd(rng, 0, rng.choice([Fr(1, 2), 1, 2, 3]), den=64) if rng.random() < 0.8 else Fr(0)
        U0 = v + sum(c * c for c in cs)
        b = (2 * U0 - 1 - 2 * d + d * d) / 4
        a = b + d
        if not b >= cs[0]:
            continue
        assert (1 + a + b) ** 2 == 2 * (a * a + b * b + U0)
        law, tot = dist(steps + cs)
        ts = [Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b]
        total = sum(Fr(sum(p for s, p in law.items() if abs(s) > t), tot) for t in ts)
        if total > 1:
            print("COUNTEREXAMPLE e2e n=%d" % n, steps, cs, d, total)
            return False
        if worst is None or total > worst[0]:
            worst = (total, steps, cs, d)
        ok += 1
    print("e2e n=%d: admissible vectors" % n, ok, "violations 0; max four-tail sum", worst[0], "=", float(worst[0]),
          "at steps", [str(s) for s in worst[1]], "c", [str(c) for c in worst[2]], "d", str(worst[3]))
    return True


def main():
    test, seed, trials = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    print("r4G2a_blind", test, "seed", seed, "trials", trials)
    fn = {"dom": test_dom, "tuple": test_tuple, "small": test_small, "window": test_window,
          "absorb": test_absorb, "cells": test_cells,
          "e2e1": lambda g, t: test_e2e(g, t, 1), "e2e2": lambda g, t: test_e2e(g, t, 2)}[test]
    res = fn(rng, trials)
    print("RESULT", "PASS" if res else "FAIL")
    sys.exit(0 if res else 1)


if __name__ == "__main__":
    main()
