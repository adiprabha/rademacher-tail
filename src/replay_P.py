"""Fresh replay of Theorem P (claim C-0024) -- exact membership + exact hit counts.

Run from the repo root:  python3 -m src.replay_P
All decisions are exact integer arithmetic (no floats in any decision).
Normalisation: a_i = w_i / sqrt(W), W = sum w_i^2, weights nonneg nonincreasing.
  h*sqrt(W) = sqrt(2W) - (w1+w2),  Q*W = W - w1^2 - w2^2,  m*sqrt(W) = w3.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import isqrt

from src import poly
from src import enum as sign_enum


def ge_sqrt_diff(A, B, u):
    """Exact decision of  sqrt(A) - sqrt(B) >= u  for integers A, B >= 0, u."""
    # equivalently sqrt(A) >= sqrt(B) + u =: rhs
    if u < 0 and B < u * u:          # rhs < 0 <= sqrt(A)
        return True
    # rhs >= 0: compare squares  A >= B + u^2 + 2u sqrt(B)
    K = A - B - u * u                # need K >= 2u sqrt(B)
    if u >= 0:
        return K >= 0 and K * K >= 4 * u * u * B
    # u < 0: 2u sqrt(B) <= 0
    if K >= 0:
        return True
    return K * K <= 4 * u * u * B


def regions(w):
    w = sorted((abs(int(x)) for x in w), reverse=True) + [0, 0, 0]
    w1, w2, w3 = w[0], w[1], w[2]
    W = sum(x * x for x in w)
    Wq = W - w1 * w1 - w2 * w2
    s = w1 + w2
    p1 = 9 * w1 * w1 >= 8 * W
    # P2: for (k, b) in ((1,0),(2,w2),(3,w1),(4,w1+w2)):  sqrt(k Q) <= h + 2b
    #   <=> sqrt(2W) - sqrt(k Wq) >= s - 2b
    p2 = all(ge_sqrt_diff(2 * W, k * Wq, s - 2 * b)
             for k, b in ((1, 0), (2, w2), (3, w1), (4, w1 + w2)))
    # P3: Q > 0, m <= h/2 <=> sqrt(2W) >= 2 w3 + s,  sqrt(Q) >= 3h <=> sqrt(Wq) - sqrt(18W) >= -3s
    p3 = (Wq > 0 and ge_sqrt_diff(2 * W, 0, 2 * w3 + s)
          and ge_sqrt_diff(Wq, 18 * W, -3 * s))
    return p1, p2, p3


def selftest_comparator():
    # brute check of ge_sqrt_diff against a scaled-integer rule on a small grid
    bad = 0
    for A in range(0, 60):
        for B in range(0, 60):
            for u in range(-9, 10):
                exact = ge_sqrt_diff(A, B, u)
                # independent exact check: sqrt(A)-sqrt(B)-u >= 0 via isqrt bracketing at scale 10^30
                S = 10 ** 30
                lo = isqrt(A * S * S) - isqrt(B * S * S) - 1 - u * S
                hi = isqrt(A * S * S) + 1 - isqrt(B * S * S) - u * S
                if lo > 0 and not exact:
                    bad += 1
                if hi < 0 and exact:
                    bad += 1
                # lo <= 0 <= hi only at (near-)ties; exact ties must return True
                if isqrt(A) ** 2 == A and isqrt(B) ** 2 == B and isqrt(A) - isqrt(B) == u and not exact:
                    bad += 1
    return bad


def exp_lower(x, terms):
    """Lower bound sum_{k<terms} x^k/k! for e^x, x >= 0 rational."""
    tot, t = Fraction(0), Fraction(1)
    for k in range(terms):
        if k:
            t = t * x / k
        tot += t
    return tot


def numeric_lemma():
    # (3/4) e^{9/2} / 13 >= 4 + 2 e^{-23/2};  use e^{-x} <= 1/(1+x)
    lhs = Fraction(3, 4) * exp_lower(Fraction(9, 2), 8) / 13
    rhs = 4 + 2 / (1 + Fraction(23, 2))
    return lhs, rhs, lhs >= rhs


def check(w, use_enum):
    s, i, tot = poly.hit_counts(w)
    if use_enum:
        s2, i2, tot2 = sign_enum.hit_counts(w)
        assert (s, i, tot) == (s2, i2, tot2), w
    return s, tot


def main():
    print("comparator selftest bad =", selftest_comparator())
    lhs, rhs, ok = numeric_lemma()
    print("numeric lemma: lhs >= %s, rhs <= %s, ok=%s" % (float(lhs), float(rhs), ok))

    # 1. small lists
    cnt = {"P1": 0, "P2": 0, "P3": 0, "any": 0}
    viol = []
    worst = (Fraction(0), None)
    total_lists = 0
    for n in range(1, 10):
        for c in combinations_with_replacement(range(6, 0, -1), n):
            total_lists += 1
            r = regions(c)
            if not any(r):
                continue
            for name, flag in zip(("P1", "P2", "P3"), r):
                cnt[name] += flag
            cnt["any"] += 1
            s, tot = check(c, True)
            if 8 * s > tot:
                viol.append(c)
            if Fraction(s, tot) > worst[0]:
                worst = (Fraction(s, tot), c)
    print("small lists total", total_lists, "in regions", cnt, "violations", viol,
          "worst", worst)

    # 2. the named vector
    v = [200, 200] + [8] * 300
    r = regions(v)
    s, tot = check(v, False)
    print("(200,200,8^300) regions", r, "strict*8<=2^n", 8 * s <= tot,
          "fraction~%.6f" % (s / tot))

    # 3. constructed P3 members: (A, B, k^M) and (A, B, k^M, j^L)
    members = 0
    p3viol = []
    worst3 = (Fraction(0), None)
    cand = []
    for k in (1, 2, 3):
        for M in range(20, 161, 10):
            for A in range(k, 400):
                for B in (A, A - 1, A - 2, A - 5):
                    if B < k:
                        continue
                    cand.append([A, B] + [k] * M)
    for M in (30, 60):
        for A in range(4, 120, 3):
            cand.append([A, A] + [2] * M + [1] * M)
    seen = set()
    for c in cand:
        key = tuple(c)
        if key in seen:
            continue
        seen.add(key)
        r = regions(c)
        if not r[2]:
            continue
        members += 1
        s, tot = check(c, len(c) <= 18)
        if 8 * s > tot:
            p3viol.append(c)
        f = Fraction(s, tot)
        if f > worst3[0]:
            worst3 = (f, (c[0], c[1], len(c)))
    print("constructed P3 members checked", members, "violations", len(p3viol),
          "worst strict fraction ~%.6f at (w1,w2,n)=%s" % (float(worst3[0]), worst3[1]))


if __name__ == "__main__":
    main()
