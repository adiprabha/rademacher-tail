"""audASM_misc -- small exact side checks for memos/audit_assembly.md (auditor ASM).

 1  the hand-built boundary examples quoted in the memo, through the Stage-1 classifier:
    v = 10 exactly (11,9,2^10); v = 1/4 exactly (29,5,4); a_i = h (313,217,104,32,32); h = 0 (1,1), (3,-3,0);
    length 1; zeros; all-equal.
 2  K1 remark (i): identity (*) for an ARBITRARY split (any two coordinates as "leaders", not the two largest):
    8 * #{y > sqrt M} * 2^(r) ... checked as  2*strict == sum of the four two-sided strict tail counts of the rest,
    with thresholds sqrtM - p - q, sqrtM - |p-q|, sqrtM + |p-q|, sqrtM + p + q   (p, q the chosen coordinates).
 3  G1a's tightness example for cap 42 (hand arithmetic in the memo): p = (139,91,84^6)/144, T = 374/144, y = 0.

Run from the repo root:   python3 -m src.audASM_misc [seed]
"""
import itertools
import random
import sys
from fractions import Fraction

from src import audASM_split as SP


def split_identity(w, i, j):
    """exact check of (*) with coordinates i, j as the two leaders."""
    a = [abs(int(x)) for x in w]
    p, q = a[i], a[j]
    rest = [a[k] for k in range(len(a)) if k not in (i, j)]
    M = 2 * sum(x * x for x in a)
    S, d = p + q, abs(p - q)
    R = [abs(r) for r in SP.all_sums_py(rest)]
    # thresholds: h = sqrtM - S (>= 0 by Cauchy-Schwarz for ANY pair), sqrtM - d, sqrtM + d, sqrtM + S
    assert S * S <= M
    t0 = sum(1 for r in R if (r + S) ** 2 > M)                 # |R| > sqrtM - S
    t1 = sum(1 for r in R if (r + d) ** 2 > M)                 # |R| > sqrtM - d
    t2 = sum(1 for r in R if r > d and (r - d) ** 2 > M)       # |R| > sqrtM + d
    t3 = sum(1 for r in R if r > S and (r - S) ** 2 > M)       # |R| > sqrtM + S
    strict = sum(1 for y in SP.all_sums_py(a) if y > 0 and y * y > M)
    return 2 * strict == t0 + t1 + t2 + t3


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    ok = True
    print("== 1. boundary examples through the classifier ==")
    examples = [
        ("v=10 exactly", [11, 9] + [2] * 10, "K2", {"v=10", "a_i=h"}),
        ("v=1/4 exactly", [29, 5, 4], "K3a", {"v=1/4"}),
        ("a_i=h", [313, 217, 104, 32, 32], "K4", {"a_i=h"}),
        ("h=0", [1, 1], "K1z", {"h=0"}),
        ("h=0 with sign and zero", [3, -3, 0], "K1z", {"h=0"}),
        ("length 1", [5], "K1z", set()),
        ("length 1 negative with zeros", [0, -5, 0], "K1z", set()),
        ("length 2 unequal", [4, 3], "K1z", set()),
        ("all-equal x3", [1, 1, 1], "K4", None),
        ("all-equal x4", [1, 1, 1, 1], "K5", None),
        # first run (21:53Z, exit 1) had "K2" expected for the next two lines: MY expectation was wrong, not the
        # classifier.  (1^5): M = 10, S = 2, h = sqrt10 - 2 = 1.162 > 1, so no coefficient exceeds h: n = 0,
        # v = 3/h^2 = 2.22 -> K3b.  (1^16): h = sqrt32 - 2 = 3.657, n = 0, v = 14/h^2 = 1.047 -> K3b (and K6).
        ("all-equal x5", [1, 1, 1, 1, 1], "K3b", None),
        ("all-equal x16", [1] * 16, "K3b", None),
        ("sharp (2,2,1,1,1)", [2, 2, 1, 1, 1], "K2", None),
    ]
    for name, w, want, flags in examples:
        r = SP.analyse(w)
        good = r["primary"] == want and (flags is None or flags <= r["flags"]) and r["nine"] and 8 * r["strict"] <= r["ncube"]
        ok &= good
        print(f"  {name:28s} {str(w) if len(w) < 9 else str(w[:3]) + '...x' + str(len(w))}: case {r['primary']} n={r['n']} "
              f"flags={sorted(r['flags'])} applicable={sorted(r['applicable'])} tail={Fraction(r['strict'], r['ncube'])} "
              f"-> {'as expected' if good else 'UNEXPECTED'}")

    print("== 2. K1 identity (*) for arbitrary splits (leaders need not be the two largest) ==")
    rng = random.Random(seed)
    tested = bad = 0
    for _ in range(4000):
        L = rng.randint(2, 9)
        hi = rng.choice((2, 3, 5, 10, 50))
        w = [rng.randint(0, hi) for _ in range(L)]
        if not any(w):
            continue
        for i, j in itertools.combinations(range(L), 2):
            tested += 1
            if not split_identity(w, i, j):
                bad += 1
    print(f"  (vector, pair) cases tested: {tested}; failures: {bad}")
    ok &= bad == 0

    print("== 3. cap 42 attained (G1a's example) ==")
    p = [Fraction(139, 144), Fraction(91, 144)] + [Fraction(7, 12)] * 6
    T = 1 + p[0] + p[1]
    ident = T * T == 2 * sum(x * x for x in p)            # Var X = 0
    cnt = 0
    for i, j in itertools.combinations(range(8), 2):
        u = sum(p) - 2 * (p[i] + p[j]) - T
        cnt += 2 * (u > 0)                                 # y = 0: both shifts
    print(f"  normalisation identity T^2 = 2|p|^2: {ident}; b >= r_1: {p[1] >= p[2]}; r_1 <= 1: {p[2] <= 1}; joint count at y=0: {cnt}")
    ok &= ident and cnt == 42
    print("RESULT:", "all as expected" if ok else "MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
