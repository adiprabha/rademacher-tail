"""Auditor B3 (Task 4d, T3) blind exact falsifier.

For integer weight vectors (sorted descending) decide exactly:
  h > 0, n = #{i>=3: a_i > h}, [v >= 10], and Pr(S > sqrt2) via src.poly.
All comparisons are integer comparisons of squares (no floats).
Reports any vector with (n>=3 or v>=10) and Pr > 1/8 (counterexample to T3),
and all equality cases Pr == 1/8 under the hypothesis.
"""
import sys
from fractions import Fraction
from itertools import combinations_with_replacement
from src import poly

EIGHTH = Fraction(1, 8)


def classify(w):
    """w sorted descending positive ints, len>=3. Returns (hpos, n, vbig)."""
    S2 = sum(x * x for x in w)
    c = w[0] + w[1]
    if c * c >= 2 * S2:
        return False, 0, False
    n = 0
    s = 0
    for x in w[2:]:
        # a_i > h  <=>  (x + c)^2 > 2 S2
        if (x + c) ** 2 > 2 * S2:
            n += 1
        else:
            s += x * x
    # v >= 10 <=> s/10 >= (sqrt(2S2)-c)^2 <=> c + sqrt(s/10) >= sqrt(2S2)
    # <=> 2c sqrt(s/10) >= 2S2 - c^2 - s/10 ; multiply by 10: 2c sqrt(10 s) >= 20S2 - 10c^2 - s
    rhs = 20 * S2 - 10 * c * c - s
    if rhs <= 0:
        vbig = True
    else:
        vbig = 4 * c * c * 10 * s >= rhs * rhs
    return True, n, vbig


def check(w, out):
    hpos, n, vbig = classify(w)
    if not hpos or not (n >= 3 or vbig):
        return None
    p, _ = poly.fractions(w)
    out["tested"] += 1
    if n >= 3:
        out["n3"] += 1
    if vbig:
        out["v10"] += 1
    if p > out["max"][0]:
        out["max"] = (p, tuple(w), n, vbig)
    if p > EIGHTH:
        out["cex"].append((tuple(w), p, n, vbig))
        print("COUNTEREXAMPLE", w, p, n, vbig, flush=True)
    elif p == EIGHTH:
        out["eq"].append((tuple(w), n, vbig))
    return p


def exhaustive(W, L, out):
    for m in range(3, L + 1):
        for comb in combinations_with_replacement(range(W, 0, -1), m):
            check(list(comb), out)


def structured(out):
    # (a,a; c,c,c,1^k), (a,b; c,c,c,1^k), (K,K,K,1^k), (a,a;c,d,e,1^k), (a,b; c^m, 1^k)
    for a in range(1, 31):
        for b in range(1, a + 1):
            for c in range(1, b + 1):
                for m in range(3, 7):
                    for k in range(0, 41):
                        check([a, b] + [c] * m + [1] * k, out)
    for a in range(1, 16):
        for c in range(1, a + 1):
            for d in range(1, c + 1):
                for e in range(1, d + 1):
                    for k in range(0, 25):
                        check([a, a, c, d, e] + [1] * k, out)
    # v >= 10 regime: large leaders, many ones
    for a in range(1, 41):
        for b in range(1, a + 1):
            for k in range(1, 121):
                check([a, b] + [1] * k, out)
                if b >= 2:
                    check([a, b, 2] + [1] * k, out)
                    check([a, b, 2, 2] + [1] * k, out)


def main():
    out = {"tested": 0, "n3": 0, "v10": 0, "max": (Fraction(0), None, 0, False),
           "cex": [], "eq": []}
    mode = sys.argv[1]
    if mode == "rand":
        import random
        rnd = random.Random(int(sys.argv[2]))
        for _ in range(int(sys.argv[3])):
            L = rnd.randint(5, 14)
            top = rnd.choice([10, 30, 100])
            w = sorted((rnd.randint(1, top) for _ in range(L)), reverse=True)
            if rnd.random() < 0.5:
                w = sorted(w[:2] + [rnd.randint(1, 3) for _ in range(rnd.randint(0, 60))] + w[2:], reverse=True)
            check(w, out)
    elif mode == "exh":
        exhaustive(int(sys.argv[2]), int(sys.argv[3]), out)
    else:
        structured(out)
    print("tested(hyp holds)", out["tested"], "n>=3:", out["n3"], "v>=10:", out["v10"])
    print("max Pr", out["max"])
    print("counterexamples", len(out["cex"]), out["cex"][:20])
    eq = sorted(set(out["eq"]))
    print("eq with v>=10:", sum(1 for e in eq if e[2]), "eq with n>=3:", sum(1 for e in eq if e[1] >= 3),
          "eq with n>=3 and h-mass zero-or-not breakdown skipped")
    print("eq with v>=10 list:", [e for e in eq if e[2]][:50])
    print("equality cases (Pr == 1/8) under hypothesis:", len(eq))
    for e in eq[:200]:
        print("  EQ", e)


if __name__ == "__main__":
    main()
