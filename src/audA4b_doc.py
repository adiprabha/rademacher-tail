"""Auditor A4b, Stage 2: exact audit of the external document's Theorem-4 certificate.

    python3 -m src.audA4b_doc

DOC_C, DOC_B are the integers printed in memos/external_round3.md (Theorem 4).  They were typed
in only after Stage 1 was closed.  Everything is recomputed with my own toolkit (audA4b_lib);
the document's script (src/ext_poly_cert.py) is not imported.
"""
from fractions import Fraction as F
from src.audA4b_lib import (pi_enclosure, sqrt2_enclosure, lambda_enclosure, cos_lower, cos_upper,
                            exp_lower, exp_upper, exp_neg_upper, exp_neg_lower, dec, up, down)
from src.audA4b_poly import verify

DOC_C = None      # filled in Stage 2
DOC_B = None      # filled in Stage 2
DOC_SCALE = 10 ** 4


def tight_boxes(nmax=9):
    """my 45-digit rigorous enclosures lo_j <= phi(j lambda) <= hi_j (Lemma B)."""
    from src.audA4b_own import boxes
    return boxes(nmax, verbose=False)


def doc_recipe(j):
    """the document's own recipe, recomputed exactly: returns (kind, exact rational value).
    j = 1,2: lower bound (1 - x^2/2 + x^4/24 - x^6/720)^16 at x = 1111 j/4000;
    j >= 3: upper bound 1/sum_{k<=24} (r^2/2)^k/k!, r = min(111j/100, (12564-1111j)/1000)."""
    if j in (1, 2):
        x = F(1111 * j, 4000)
        c = 1 - x ** 2 / 2 + x ** 4 / 24 - x ** 6 / 720
        return "cos16", c ** 16
    r = min(F(111 * j, 100), F(12564 - 1111 * j, 1000))
    assert r > 0
    u = r * r / 2
    s, t = F(0), F(1)
    for k in range(25):
        s += t
        t = t * u / (k + 1)
    return "expinv", 1 / s


def main():
    assert DOC_C is not None and DOC_B is not None, "fill in after opening the document"
    C, Bd = DOC_C, DOC_B
    print("=== step 1: polynomial inequalities (my methods M1-M3; document's method M4)")
    out = verify(C, DOC_SCALE, "doc")
    print("=== steps 3-5: boxes for phi(j lambda), direction and validity of each b_j")
    pl, ph = pi_enclosure()
    sl, sh = sqrt2_enclosure()
    ll, lh = lambda_enclosure()
    assert F(3141, 1000) < pl and ph < F(3142, 1000)
    assert F(111, 100) < ll and lh < F(1111, 1000)
    print("  3.141 < pi < 3.142 and 1.11 < lambda < 1.111: confirmed against 45-digit enclosures")
    # independent algebraic check of the lambda bracket: lambda^2 = pi^2/8
    assert 8 * F(111, 100) ** 2 < F(3141, 1000) ** 2 and F(3142, 1000) ** 2 < 8 * F(1111, 1000) ** 2
    print("  also 8*1.11^2 < 3.141^2 and 3.142^2 < 8*1.111^2 (so the lambda bracket follows from the pi bracket)")
    assert 25 < 32 and 81 < 128 and 36 > 32
    print("  5 lambda < 2 pi (25 < 32); 6 lambda > 2 pi (36 > 32); 9 lambda < 4 pi (81 < 128)")
    lo, hi, kind = tight_boxes(9)
    total = 0
    allok = True
    for j in range(10):
        c, b = C[j], Bd[j]
        bq = F(b, DOC_SCALE)
        if j == 0:
            ok = (b == DOC_SCALE)
            need = "exact"
            rec = "-"
        else:
            if c > 0:
                need = "lower"
                ok = bq <= lo[j]
                slack = lo[j] - bq
            elif c < 0:
                need = "upper"
                ok = bq >= hi[j]
                slack = bq - hi[j]
            else:
                need = "none"
                ok = True
                slack = F(0)
            rec = "slack %s" % dec(slack, 10)
        allok &= ok
        total += c * b
        print("  j=%d c=%7d need %-5s phi in [%s, %s]  b_j/1e4 = %s  valid=%s  %s" % (
            j, c, need, dec(lo[j], 10), dec(hi[j], 10), dec(bq, 4), ok, rec))
    print("  all b_j valid in the needed direction:", allok)
    print("=== step 5b: the document's own recipe recomputed exactly")
    for j in range(1, 10):
        k, v = doc_recipe(j)
        if k == "cos16":
            print("  j=%d  (deg-6 cos poly at 1111j/4000)^16 = %s ; floor*1e4 = %d ; doc b_j = %d" % (
                j, dec(v, 12), (v.numerator * DOC_SCALE) // v.denominator, Bd[j]))
        else:
            r = min(F(111 * j, 100), F(12564 - 1111 * j, 1000))
            print("  j=%d  r = %s ; 1/sum_24 = %s ; ceil*1e4 = %d ; doc |b_j| = %d" % (
                j, r, dec(v, 12), -((-v.numerator * DOC_SCALE) // v.denominator), abs(Bd[j])))
    print("=== step 6: tail")
    e9 = exp_lower(F(9))
    assert e9 > 8000
    print("  e^9 >= %s > 8000, so 2e^-9 < 1/4000" % dec(e9, 6))
    print("=== step 7: arithmetic")
    print("  sum_j c_j b_j =", total)
    final = F(total, DOC_SCALE ** 2) - F(1, 4000)
    print("  final = %s/10^8 - 1/4000 = %s = %s" % (total, final, dec(final, 8)))
    print("  final == 75263587/10^8:", final == F(75263587, 10 ** 8), "; final > 3/4:", final > F(3, 4))
    print("=== step 8: T4-inclusive")
    print("  P(0) =", out["P(0)"], "(<= 0 required):", out["P(0)"] <= 0)
    return out, allok, total


if __name__ == "__main__":
    main()
