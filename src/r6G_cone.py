"""Round 6, geometry worker (pass 2 on E3): exact tests of the cone lemmas.

    python3 -m src.r6G_cone SEED COUNT

Exact integer arithmetic: pattern eps is in the strict tail of x iff
s = x.eps > 0 and s*s > 2*|x|^2 ; boundary iff s >= 0 and s*s == 2*|x|^2.
Checks (memos/equality_E3_pass2.md):
  O1  equality vector (|tail| = 2^(N-3)) has no boundary pattern
  PS  for equality vectors: c0 == 0  <=>  P subset {e1=e2=+}  <=>  P pair-split for (1,2)
  R   ray x + t(e1+e2), t>=0: (+,+) patterns never leave the tail, other patterns never enter
  F   P invariant under flipping coordinate k  =>  x with x_k = 0 has tail set P
  S   P invariant under swapping i,j  =>  x with x_i = x_j = mean has tail set P
  C   x, y equality with same P  =>  p x + q y has tail set P
"""
import itertools
import random
import sys


def pats(N):
    return list(itertools.product((1, -1), repeat=N))


def status(x, e):
    s = sum(a * b for a, b in zip(x, e))
    n2 = 2 * sum(a * a for a in x)
    if s > 0 and s * s > n2:
        return 1
    if s >= 0 and s * s == n2:
        return 0
    return -1


def tailset(x, PP):
    return frozenset(e for e in PP if status(x, e) == 1)


def c0_zero(a):
    """a sorted positive integers. c0 = Pr(|R| <= h), h = sqrt(2)|a| - a1 - a2.
    |R| <= h  <=>  |R| + a1 + a2 <= sqrt(2 |a|^2)."""
    n2 = 2 * sum(v * v for v in a)
    for rho in itertools.product((1, -1), repeat=len(a) - 2):
        r = abs(sum(p * q for p, q in zip(a[2:], rho)))
        t = r + a[0] + a[1]
        if t * t <= n2:
            return False
    return True


def pair_split(P, N):
    """P = {e1=e2=+} x H with H containing exactly one of each antipodal pair."""
    if any(e[0] != 1 or e[1] != 1 for e in P):
        return False
    H = {e[2:] for e in P}
    for rho in itertools.product((1, -1), repeat=N - 2):
        neg = tuple(-v for v in rho)
        if (rho in H) == (neg in H):
            return False
    return True


def rand_vec(rng):
    N = rng.randint(4, 9)
    mode = rng.random()
    M = rng.choice([6, 12, 30, 60])
    if mode < 0.3:   # three comparable leaders + small tail (equality-rich)
        K = rng.randint(M // 2 + 1, M)
        a = [K + rng.randint(-2, 2) for _ in range(3)] + [rng.randint(1, max(1, M // 6)) for _ in range(N - 3)]
    elif mode < 0.5:  # two leaders + residual (K1,K2,1^k-like)
        a = [rng.randint(M // 2, M), rng.randint(M // 3, M)] + [rng.randint(1, M // 3 + 1) for _ in range(N - 2)]
    elif mode < 0.7:  # G-like: a2 ~ a3 ~ a4, rest sums to ~ a4
        K = rng.randint(10, M + 10)
        a = [K + rng.randint(0, K)] + [K + rng.randint(-1, 1) for _ in range(3)]
        rest = N - 4
        a += [max(1, K // max(1, rest) + rng.randint(-1, 1)) for _ in range(rest)]
    else:
        a = [rng.randint(1, M) for _ in range(N)]
    return sorted(a, reverse=True)


FIXED = [[1, 1, 1, 0 + 1], [46, 27, 26, 5], [7, 7, 3, 3, 3, 1], [2, 2, 1, 1, 1], [91, 55, 55, 55, 41, 9],
         [11, 11, 11, 10, 8, 4], [20, 20, 20, 19, 13, 8], [30, 30, 30, 25, 25], [11, 11, 11, 3, 1, 1, 1, 1],
         [4, 1, 1, 1], [10, 10, 10, 1], [10, 10, 10, 1, 1], [8, 4, 1, 1, 1]]


def main():
    seed, count = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    viol = {k: 0 for k in "O1 PS R F S C".split()}
    cnt = {k: 0 for k in "inst eq eq_c0pos R_steps F S C".split()}
    byP = {}
    vecs = [sorted(v, reverse=True) for v in FIXED] + [rand_vec(rng) for _ in range(count)]
    for a in vecs:
        N = len(a)
        PP = pats(N)
        cnt["inst"] += 1
        P = tailset(a, PP)
        z = c0_zero(a)
        eq = len(P) == 2 ** (N - 3)
        if len(P) > 2 ** (N - 3):
            print("C-FINAL VIOLATION", a)
        # R: ray
        prev = {e: status(a, e) for e in PP}
        for t in (1, 2, 5, 20, 100, 1000, 10 ** 6):
            x = [a[0] + t, a[1] + t] + a[2:]
            for e in PP:
                st = status(x, e)
                cnt["R_steps"] += 1
                if e[0] == 1 and e[1] == 1:
                    if prev[e] == 1 and st != 1:
                        viol["R"] += 1
                else:
                    if prev[e] != 1 and st == 1:
                        viol["R"] += 1
                prev[e] = st
        if not eq:
            continue
        cnt["eq"] += 1
        if any(status(a, e) == 0 for e in PP):
            viol["O1"] += 1
            print("O1 violation", a)
        sub12 = all(e[0] == 1 and e[1] == 1 for e in P)
        ps = pair_split(P, N)
        if not (z == sub12 == ps):
            viol["PS"] += 1
            print("PS violation", a, z, sub12, ps)
        if not z:
            cnt["eq_c0pos"] += 1
            print("COUNTEREXAMPLE CANDIDATE (tail=1/8, c0>0)", a)
        # F: flip invariance
        for k in range(N):
            if all(tuple(-v if i == k else v for i, v in enumerate(e)) in P for e in P):
                cnt["F"] += 1
                x = [0 if i == k else v for i, v in enumerate(a)]
                if tailset(x, PP) != P:
                    viol["F"] += 1
                    print("F violation", a, k)
        # S: swap invariance
        for i in range(N):
            for j in range(i + 1, N):
                def sw(e):
                    e = list(e)
                    e[i], e[j] = e[j], e[i]
                    return tuple(e)
                if all(sw(e) in P for e in P):
                    cnt["S"] += 1
                    x = [2 * v for v in a]
                    x[i] = x[j] = a[i] + a[j]
                    if tailset(x, PP) != P:
                        viol["S"] += 1
                        print("S violation", a, i, j)
        byP.setdefault((N, P), []).append(a)
    # C: convex combinations of equality vectors with the same tail set
    for (N, P), L in byP.items():
        PP = pats(N)
        for x, y in zip(L, L[1:]):
            for p, q in ((1, 1), (3, 1), (1, 5)):
                z = [p * u + q * w for u, w in zip(x, y)]
                cnt["C"] += 1
                if tailset(z, PP) != P:
                    viol["C"] += 1
                    print("C violation", x, y, p, q)
    print("counts", cnt)
    print("distinct equality tail sets", len(byP))
    print("violations", viol)


if __name__ == "__main__":
    main()
