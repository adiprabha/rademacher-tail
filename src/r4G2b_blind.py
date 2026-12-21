"""R4-G2b Stage 1 (blind) falsification attempts against packet statements G2.2, G2.4, G2.7, G2.8, G2.9.

Written from memos/packet_round4.md sections 0 and G2 only (before reading the external document or scripts).
Exact integer arithmetic throughout.  Run:  python3 -m src.r4G2b_blind <part> <samples> <seed>
parts: dom1 | dom2 | jwin | absorb | cheb
"""
import random
import sys
from itertools import product

DENS = [1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 30, 64, 100, 1000, 10 ** 6]


def small(rng, D, cap=4):
    """nonnegative integer in units 1/D, biased towards 0 and tiny values."""
    u = rng.random()
    if u < 0.25:
        return 0
    if u < 0.45:
        return rng.randint(0, 2)
    if u < 0.55:
        return D
    return rng.randint(0, cap * D)


# ---------------------------------------------------------------- n = 1 dominations (G2.2)
def dom1(samples, seed):
    rng = random.Random(seed)
    done = 0
    tries = 0
    minslack = [None] * 6
    eqhits = [0] * 6
    while done < samples:
        tries += 1
        D = rng.choice(DENS)
        W = 4 * D * D                       # everything is scaled by W = 4 D^2
        ci = D + (1 if rng.random() < 0.4 else rng.randint(1, 3 * D))
        di = small(rng, D)
        mode = rng.random()
        if mode < 0.2:
            # boundary b = c:  S - d = 2c  (scaled)  ->  solve for vi
            num = 8 * D * ci + 4 * D * di - 4 * ci * ci + 2 * D * D - 2 * di * di
            if num < 0 or num % 4:
                continue
            vi = num // 4
        elif mode < 0.35:
            vi = rng.randint(0, 3)
        else:
            vi = rng.randint(0, 12 * D * D)
        one = W
        c = 4 * D * ci
        d = 4 * D * di
        v = 4 * vi
        S = 2 * (2 * vi + 2 * ci * ci - D * D + di * di)      # (a+b) scaled
        if (S - d) % 2:
            raise AssertionError("parity")
        b = (S - d) // 2
        a = (S + d) // 2
        if b < c:
            continue
        # constraint (1+a+b)^2 = 2(a^2+b^2+c^2+v), scaled by W^2
        assert (one + a + b) ** 2 == 2 * (a * a + b * b + c * c + v * W)
        l = c - one
        t2 = one + 2 * b
        t3 = one + 2 * a
        t4 = t3 + 2 * b
        U = v + 4 * ci * ci
        assert 2 * t2 == 2 * U + 4 * (di - D) ** 2 and 2 * t3 == 2 * U + 4 * (di + D) ** 2 and t4 == 2 * U + 4 * di * di
        A = max(2 * W, v)
        B = max(2 * W, v + W // 2)
        C = max(B + 2 * W, 2 * v + W)
        true = [t2 - c - l, t3 - c - l, t4 - c - l, t2 + c - l, t3 + c - l, t4 + c - l]
        bound = [A, B, C, A + 2 * W, B + 2 * W, C + 2 * W]
        for k in range(6):
            sl = true[k] - bound[k]
            if sl < 0:
                print("VIOLATION dom1", k, dict(D=D, ci=ci, di=di, vi=vi))
                return 1
            if sl == 0:
                eqhits[k] += 1
            fs = sl / W
            if minslack[k] is None or fs < minslack[k]:
                minslack[k] = fs
        # the three "+c" cutoffs exceed the "-c" ones by exactly 2c >= 2
        for k in range(3):
            assert true[k + 3] - true[k] == 2 * c and 2 * c > 2 * W
        done += 1
    print(f"dom1: {done} admissible samples ({tries} tries), 6 comparisons each = {6 * done}; violations 0")
    print("  min slack per entry (A,B,C,A+2,B+2,C+2):", minslack)
    print("  exact-equality hits per entry:", eqhits)
    return 0


# ---------------------------------------------------------------- n = 2 cutoffs (G2.7, G2.8, G2.9)
def dom2(samples, seed):
    rng = random.Random(seed)
    done = 0
    tries = 0
    nbig = nsmall = nedge = 0
    minslack = [None] * 12
    eq = [0] * 12
    mincheb = [None] * 12
    while done < samples:
        tries += 1
        D = rng.choice(DENS)
        W = 4 * D * D
        c2i = D + (1 if rng.random() < 0.5 else rng.randint(1, 2 * D))
        xi = small(rng, D, cap=3)
        c1i = c2i + xi
        di = small(rng, D)
        mode = rng.random()
        if mode < 0.2:
            vi = D * D - xi * xi                # v + x^2 = 1 exactly
            if vi < 0:
                continue
        elif mode < 0.3:
            vi = D * D + rng.randint(-2, 2) - xi * xi * rng.randint(0, 1)
            if vi < 0:
                continue
        elif mode < 0.45:
            num = 8 * D * c1i + 4 * D * di - 4 * c1i * c1i - 4 * c2i * c2i + 2 * D * D - 2 * di * di   # b = c_1
            if num < 0 or num % 4:
                continue
            vi = num // 4
        elif mode < 0.55:
            vi = rng.randint(0, 3)
        else:
            vi = rng.randint(0, 12 * D * D)
        one = W
        half = W // 2
        c1 = 4 * D * c1i
        c2 = 4 * D * c2i
        x = 4 * D * xi
        d = 4 * D * di
        v = 4 * vi
        S = 2 * (2 * vi + 2 * c1i * c1i + 2 * c2i * c2i - D * D + di * di)
        b = (S - d) // 2
        a = (S + d) // 2
        if b < c1:
            continue
        assert (one + a + b) ** 2 == 2 * (a * a + b * b + c1 * c1 + c2 * c2 + v * W)
        L = c1 + c2
        Delta = 4 * (c1i * c1i + c2i * c2i) - L
        U = v + Delta
        t2 = one + 2 * b
        t3 = one + 2 * a
        t4 = t3 + 2 * b
        assert 2 * t2 == 2 * L + 2 * U + 4 * (di - D) ** 2
        assert 2 * t3 == 2 * L + 2 * U + 4 * (di + D) ** 2
        assert t4 == 2 * L + 2 * U + 4 * di * di
        r = c2 - one
        # Delta = x + x^2 + 2r(1+x+r): scaled check  (x^2 scaled = x*x/W)
        assert Delta * W == x * W + x * x + 2 * r * (one + x + r)
        cut = [t - z for t in (t2, t3, t4) for z in (L, x, -x, -L)]
        vx = 4 * vi + 4 * xi * xi            # (v + x^2) scaled by W
        if vx >= W:
            if vx == W:
                nedge += 1
            nbig += 1
            w = max(one, v)
            assert U - (L - one) >= 0 and t2 - L >= L - one and U >= x + w
            cuts = [max(t2 - L, L + one) - x,
                    t3 - L - x, t2 - 2 * x, t2, t3 - 2 * x, t3, t4 - L - x,
                    t2 + L - x, t3 + L - x, t4 - 2 * x, t4, t4 + L - x]
            # sanity: this is the multiset {cut - x} with the first replaced
            ms = sorted([max(t2 - L, L + one) - x] + [q - x for q in cut[1:]])
            assert ms == sorted(cuts)
            Sw = [max(3 * one, w), w + half, w + 2 * one, w + 2 * one, w + 5 * half, w + 5 * half, 2 * w + 2 * one,
                  w + 4 * one, w + 9 * half, 2 * w + 4 * one, 2 * w + 4 * one, 2 * w + 6 * one]
            for k in range(12):
                sl = cuts[k] - Sw[k]
                if sl < 0:
                    print("VIOLATION dom2 matched", k, dict(D=D, c2i=c2i, xi=xi, di=di, vi=vi))
                    return 1
                if sl == 0:
                    eq[k] += 1
                fs = sl / W
                if minslack[k] is None or fs < minslack[k]:
                    minslack[k] = fs
            # matching-free check: sorted domination
            for p, q in zip(sorted(cuts), sorted(Sw)):
                assert p >= q
        if 0 < vx <= W and vi > 0:
            nsmall += 1
            sc = sorted(cut)
            for j in range(1, 13):
                sj = sc[j - 1]
                assert sj > 0
                lhs = sj * sj
                rhs = j * v * W
                if lhs < rhs:
                    print("VIOLATION dom2 cheb cutoffs", j, dict(D=D, c2i=c2i, xi=xi, di=di, vi=vi))
                    return 1
                ratio = lhs / rhs
                if mincheb[j - 1] is None or ratio < mincheb[j - 1]:
                    mincheb[j - 1] = ratio
        done += 1
    print(f"dom2: {done} admissible samples ({tries} tries); regime v+x^2>=1: {nbig} (exactly 1: {nedge}); "
          f"regime 0<v+x^2<=1, v>0: {nsmall}; violations 0")
    print("  comparisons:", 12 * nbig * 2 + 12 * nsmall)
    print("  min slack per S(w) entry (order of the packet):", [None if m is None else round(m, 9) for m in minslack])
    print("  equality hits per entry:", eq)
    print("  min s_j^2/(j v), j=1..12:", [None if m is None else round(m, 6) for m in mincheb])
    return 0


# ---------------------------------------------------------------- J <= 2 E[H|X] pointwise (G2.4)
def jwin(samples, seed):
    rng = random.Random(seed)
    comps = 0
    for it in range(samples):
        N = 2 * rng.randint(1, 8)
        a0 = rng.randint(0, 10 * N)
        b0 = a0 + rng.randint(0, 3)
        R = rng.randint(0, N)
        r = rng.choice([0, 0, rng.randint(0, R), R])
        if R == 0:
            r = 0
        A0 = max(2 * N, a0)
        B0 = max(2 * N, a0 + N // 2)
        C0 = max(B0 + 2 * N, 2 * a0 + N)
        T0 = [A0, B0, C0, A0 + 2 * N, B0 + 2 * N, C0 + 2 * N]
        # true parameters, in units 1/(4N):  v4 in [4a0, 4b0], w4 in [4r, 4R]
        v4 = rng.choice([4 * a0, 4 * b0, rng.randint(4 * a0, 4 * b0)])
        w4 = rng.choice([4 * r, 4 * R, rng.randint(4 * r, 4 * R)])
        A4 = max(8 * N, v4)
        B4 = max(8 * N, v4 + 2 * N)
        C4 = max(B4 + 8 * N, 2 * v4 + 4 * N)
        T4 = [A4, B4, C4, A4 + 8 * N, B4 + 8 * N, C4 + 8 * N]

        def H(z4):
            return (1 if 0 <= z4 <= 8 * N else 0) - sum(1 for t in T4 if z4 > t)

        if r == 0:
            Lr = 0
            thr = [4 * q for q in T0]
        else:
            Lr = R
            thr = [4 * (q - R) for q in T0] + [4 * (q + 2 * r - R) for q in T0]
        lo = -4 * Lr - 8
        hi = max(thr) + 4 * R + 16
        for y4 in range(lo, hi + 1):
            J = (1 if -4 * Lr <= y4 <= 8 * N + 8 * r - 4 * Lr else 0) \
                + (1 if (r > 0 and 4 * R <= y4 <= 8 * N - 4 * R) else 0) \
                - sum(1 for q in thr if y4 > q)
            if r == 0:
                # J <= H at z = y; and with the optional peeling not used
                rhs = H(y4)
                ok = J <= rhs
            else:
                rhs = H(y4 + 4 * R) + H(y4 + 4 * R - 2 * w4)
                ok = J <= rhs
            comps += 1
            if not ok:
                print("VIOLATION jwin", dict(N=N, a0=a0, b0=b0, r=r, R=R, v4=v4, w4=w4, y4=y4, J=J, rhs=rhs))
                return 1
    print(f"jwin: {samples} random rows x (v,w) points, {comps} pointwise comparisons on the 1/(4N) grid; violations 0")
    return 0


# ---------------------------------------------------------------- absorption (G2.8) and Chebyshev count (G2.7)
def law(weights):
    """exact law of sum w_i e_i as dict value -> count (out of 2^n)."""
    dist = {0: 1}
    for wt in weights:
        nd = {}
        for s, c in dist.items():
            nd[s + wt] = nd.get(s + wt, 0) + c
            nd[s - wt] = nd.get(s - wt, 0) + c
        dist = nd
    return dist


def absorb(samples, seed):
    rng = random.Random(seed)
    comps = 0
    for it in range(samples):
        D = rng.choice([1, 2, 3, 4, 6])
        n = rng.randint(0, 9)
        ws = [rng.randint(1, D) for _ in range(n)]          # steps <= 1 in units 1/D
        dist = law(ws)
        tot = 2 ** n
        # L > 2, tau = t_2 - L >= L - 1, both on the lattice 1/(2D) so atoms are hit
        L2 = rng.randint(4 * D + 1, 4 * D + 6 * D)            # L in units 1/(2D)
        tau2 = L2 - 2 * D + rng.randint(0, 6 * D)
        PL = sum(c for s, c in dist.items() if L2 - 2 * D <= 2 * s <= L2 + 2 * D)
        Qtau = sum(c for s, c in dist.items() if 2 * s > tau2)
        m2 = max(tau2, L2 + 2 * D)
        Qm = sum(c for s, c in dist.items() if 2 * s > m2)
        comps += 1
        if Qtau - PL > Qm:
            print("VIOLATION absorb", ws, D, L2, tau2)
            return 1
    print(f"absorb: {samples} random (Y, L, t_2) with atoms on the endpoints; Q(t2-L) - P_L <= Q(max(t2-L, L+1)) always; comparisons {comps}")
    return 0


def cheb(samples, seed):
    rng = random.Random(seed)
    worstP = None
    worstS = None
    cnt = 0
    for it in range(samples):
        D = rng.choice([1, 2, 3, 4, 5, 6, 8, 12])
        n = rng.randint(1, 11)
        ws = [rng.randint(1, D) for _ in range(n)]
        vI = sum(wt * wt for wt in ws)                        # v = vI / D^2
        dist = law(ws)
        tot = 2 ** n
        # sum_{j=1..12} Pr(Y > sqrt(j v)) <= 1/2
        s = 0
        for j in range(1, 13):
            s += sum(c for y, c in dist.items() if y > 0 and y * y > j * vI)
        assert 2 * s <= tot, ("VIOLATION cheb-sum", ws)
        if worstS is None or s / tot > worstS:
            worstS = s / tot
        # P_x >= 1/2 when v + x^2 <= 1 (numerical instance check of Tomaszewski / Keller-Klein)
        if vI <= D * D:
            for xI2 in range(0, 2 * D + 1):                   # x = xI2/(2D)
                if 4 * vI + xI2 * xI2 <= 4 * D * D:
                    P = sum(c for y, c in dist.items() if -2 * D <= 2 * y - xI2 <= 2 * D)
                    cnt += 1
                    assert 2 * P >= tot, ("VIOLATION P_x < 1/2", ws, D, xI2)
                    if worstP is None or P / tot < worstP[0]:
                        worstP = (P / tot, ws, D, xI2)
    print(f"cheb: {samples} random Y; max sum_j Pr(Y>sqrt(jv)) = {worstS} (<= 1/2); "
          f"{cnt} (Y,x) pairs with v+x^2<=1, min P_x = {worstP}")
    return 0


def main():
    part = sys.argv[1]
    samples = int(sys.argv[2])
    seed = int(sys.argv[3])
    return {"dom1": dom1, "dom2": dom2, "jwin": jwin, "absorb": absorb, "cheb": cheb}[part](samples, seed)


if __name__ == "__main__":
    sys.exit(main())
