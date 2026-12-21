"""Auditor S: independent exact check of fake law PT-ENT at (x, mu) = (2, 13/16).

    python3 -m src.audS_ptent
"""
import itertools
from fractions import Fraction as F

from src.audS_blind import check_A, peel, var, log_bounds, CONST, dfact
from src.audS_entcert import exp_neg_hi


def exp_neg_lo(z, K=80):
    """rational lower bound of e^{-z}, z>=0: 1/(T_K(z) + remainder bound)."""
    s, t = F(0), F(1)
    for k in range(K + 1):
        s += t
        t = t * z / (k + 1)
    # remainder sum_{k>K} z^k/k! <= t * 1/(1 - z/(K+2)) when z < K+2
    assert z < K + 2
    return 1 / (s + t / (1 - z / (K + 2)))


x, mu = F(2), F(13, 16)
q = x - mu * mu
S = {F(377, 2000): F(24279, 9444424644655000), F(627, 2000): F(226343, 500185),
     F(47, 125): F(145559, 906875), F(3627, 2000): F(3654759042878689, 9444424644655000)}


def main():
    assert sum(S.values()) == 1 and all(p > 0 for p in S.values())
    print("sum = 1; Var R' =", var(S), "= q:", var(S) == q)
    A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + F(1, 2)); C = max(1 + 4 * mu, 2 * x)
    g = lambda r: (r > A) + (r > B) + (r > C) - (r <= 1)
    Eg = sum(p * F(g(s + mu) + g(abs(s - mu)), 2) for s, p in S.items())
    print(f"A,B,C = {A},{B},{C};  E g(|R|) = {Eg}  (= claimed: {Eg == F(1519852483981067, 18888849289310000)})")
    R = peel(S, mu)
    assert var(R) == x
    m = lambda L, k: sum(p * v ** (2 * k) for v, p in L.items())
    E4 = m(S, 2)
    print(f"F-: {3*q*q - 2*mu*mu*q <= E4}; F+: {E4 <= 3*q*q}  (E s^4 = {float(E4):.6f}, bounds {float(3*q*q-2*mu*mu*q):.6f}, {float(3*q*q):.6f})")
    for k in (3, 4, 5, 6):
        print(f"M{2*k} R': {m(S,k) <= dfact(k)*q**k} ratio {float(m(S,k)/(dfact(k)*q**k)):.4f};  R: {m(R,k) <= dfact(k)*x**k}")
    for nm, L, v2 in (("R'", S, q), ("R", R, x)):
        ehi = sum(p * s * s * log_bounds(s * s)[1] for s, p in L.items() if s > 0)
        rlo = v2 * log_bounds(v2)[0] + CONST[0] * v2
        print(f"ENT {nm}: E[s^2 log s^2] <= {float(ehi):.8f} < {float(rlo):.8f} = q log q + c q (lower): {ehi < rlo}")
        # Hoeffding at every atom (inclusive): P(|.| >= v) <= 2 exp(-v^2/(2 var))
        worst = None
        for v in L:
            if v == 0:
                continue
            P = sum(p for w, p in L.items() if w >= v)
            rhs = 2 * exp_neg_lo(v * v / (2 * v2))
            assert P <= rhs, (nm, v)
            r = rhs / P
            worst = r if worst is None or r < worst else worst
        print(f"Hoeffding {nm}: all atoms SAT, min ratio rhs/P >= {float(worst):.4f}")
        T = sum(p for w, p in L.items() if w * w <= v2)
        print(f"Tomaszewski {nm}: P(|.| <= sigma) = {float(T):.6f} >= 1/2: {T >= F(1,2)}")
    # Lemma R' with step bound mu, finite family (see memo for what is/isn't reduced)
    for nm, L in (("R'", S), ("R", R)):
        sg = {}
        for v, p in L.items():
            if v == 0:
                sg[F(0)] = sg.get(F(0), 0) + p
            else:
                sg[v] = sg.get(v, 0) + p / 2; sg[-v] = sg.get(-v, 0) + p / 2
        at = sorted(sg)
        mass = lambda lo, hi, closed: sum(p for a, p in sg.items() if lo <= a and (a <= hi if closed else a < hi))
        diffs = sorted({b - a for a in at for b in at if b >= a})
        worst, cnt = None, 0
        for Lw in diffs:                       # LHS window length L = ell - 2m
            ell = Lw + 2 * mu
            for u in at:                       # left end at an atom
                lhs = mass(u, u + Lw, True)
                lo, hi = -u - ell, u - ell + 2 * mu
                if hi <= lo:
                    continue
                cands = [a for a in at if lo < a <= hi] + [a - ell for a in at if lo < a - ell <= hi] + [hi]
                rhs = min(mass(al, al + ell, False) for al in cands)
                cnt += 1
                d = lhs - rhs
                worst = d if worst is None or d > worst else worst
        print(f"Lemma R' {nm} (m = mu): {cnt} (L,u) windows, max LHS-RHS = {worst} ({'SAT' if worst <= 0 else 'VIOLATES'})")
    check_A("PT-ENT R'", S)
    check_A("PT-ENT R", R)


if __name__ == "__main__":
    main()
