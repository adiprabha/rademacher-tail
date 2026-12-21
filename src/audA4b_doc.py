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


if __name__ == "__main__":
    raise SystemExit("Stage 2 driver not yet filled in")
