"""Certify the finite box of the (K1,K2,1^k) family proof (memos/route_family.md).

Box: 1 <= K2 <= 39, K2 <= K1 <= K2+39, 0 <= k <= 540; every triple checked exactly.
Also: (i) corroborate the crossover (U-membership => in box when K2 <= 39) on a larger
grid, (ii) verify the transcendental constants of the K2 >= 40 inequality with exact
rationals (exp lower bounds by positive Taylor partial sums), (iii) spot values.
Usage: python3 -m src.fam_box
"""
from fractions import Fraction as F
from src.fam_core import next_rows, S_value, in_P4, in_P6, h_ge_1, eq_formula, row

K2MAX, DMAX, KMAX = 39, 39, 540


def box():
    G = [1, 0]
    n = viol = 0
    eqs, mism = [], []
    worst_U = None          # max S/2^k over U-points in the box
    for k in range(KMAX + 1):
        if k:
            G = next_rows(G)
        half = 1 << (k - 1) if k else F(1, 2)
        for K2 in range(1, K2MAX + 1):
            for K1 in range(K2, K2 + DMAX + 1):
                n += 1
                S = S_value(G, k, K1, K2)
                if S > half:
                    viol += 1
                isEq = (S == half)
                if isEq:
                    eqs.append((K1, K2, k))
                if isEq != eq_formula(K1, K2, k):
                    mism.append((K1, K2, k))
                if not in_P4(K1, K2, k) and not in_P6(K1, K2, k):
                    # lemma checks inside U
                    assert h_ge_1(K1, K2, k), (K1, K2, k)
                    r = F(S, 1 << k)
                    if worst_U is None or r > worst_U[0]:
                        worst_U = (r, K1, K2, k)
                if not h_ge_1(K1, K2, k):
                    assert in_P4(K1, K2, k), (K1, K2, k)
    print(f"box triples={n} violations={viol} equalities={len(eqs)} "
          f"equality-formula mismatches={len(mism)}")
    r, a, b, c = worst_U
    print(f"max Pr over U-points in box: ({a},{b},1^{c}) Pr = {float(r/4):.6f} "
          f"slack 1/8-Pr = {float(F(1,8)-r/4):.6f}")
    print("first equalities:", eqs[:12])
    return viol == 0 and not mism


def crossover():
    """U = not P4 and not P6.  Claim: K2 <= 39 and U  =>  d <= 39 and k <= 540.
    Hand proof in memo; here corroborated for d <= 120, k <= 1500."""
    bad = 0
    for K2 in range(1, K2MAX + 1):
        for d in range(0, 121):
            K1 = K2 + d
            for k in range(0, 1501):
                if not in_P4(K1, K2, k) and not in_P6(K1, K2, k):
                    if d > DMAX or k > KMAX:
                        bad += 1
    print(f"crossover corroboration (K2<=39, d<=120, k<=1500): U-points outside box = {bad}")
    # K2 >= 40 side: U implies k < 12.8 K2 + 40.96; corroborate the k bound exactly
    bad2 = 0
    for K2 in range(40, 401):
        for d in range(0, 200):
            K1 = K2 + d
            kcap = (128 * K2 + 410) // 10 + 1
            for k in range(max(0, kcap - 100), kcap + 100):
                if not in_P4(K1, K2, k) and not in_P6(K1, K2, k):
                    if 10 * k >= 128 * K2 + 410 or not h_ge_1(K1, K2, k):
                        bad2 += 1
    print(f"U => (k < 12.8K2+40.96 and h >= 1) corroboration, 40<=K2<=400, d<200, k within 100 of the bound: bad = {bad2}")
    return bad == 0 and bad2 == 0


def exp_lower(x, terms=60):
    x = F(x)
    s, term = F(0), F(1)
    for n in range(terms):
        s += term
        term = term * x / (n + 1)
    return s          # positive terms: partial sum <= exp(x) for x >= 0


def constants():
    """phi(K) = 4K - 27.648*c - 13.824 ln K, c = ln 6 + (1/2) ln 27.648.
    Upper bounds: ln 6 < 1.7918, ln 27.648 < 3.3196, ln 40 < 3.6889 (exp(x) > value)."""
    ok = (exp_lower(F("1.7918")) > 6 and exp_lower(F("3.3196")) > F("27.648")
          and exp_lower(F("3.6889")) > 40)
    c_up = F("1.7918") + F("3.3196") / 2
    phi40_lo = 160 - F("27.648") * c_up - F("13.824") * F("3.6889")
    print(f"log upper bounds verified: {ok}; phi(40) >= {float(phi40_lo):.4f} (exact rational "
          f"{phi40_lo}); phi'(K) = 4 - 13.824/K > 0 for K >= 4")
    return ok and phi40_lo > 0


def spot():
    for (K1, K2, k) in [(118, 116, 376), (1, 1, 1), (2, 1, 1), (3, 2, 3), (60, 50, 59),
                        (60, 50, 61), (40, 40, 81)]:
        G = row(k)
        S = S_value(G, k, K1, K2)
        pr = F(S, 1 << (k + 2))
        print(f"spot ({K1},{K2},1^{k}): Pr = {float(pr):.6f}  ==1/8: {pr == F(1, 8)}  "
              f"P4={in_P4(K1,K2,k)} P6={in_P6(K1,K2,k)}")


if __name__ == "__main__":
    a = box()
    b = crossover()
    c = constants()
    spot()
    print("ALL OK" if (a and b and c) else "FAILURE")
