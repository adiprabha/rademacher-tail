"""Direct sign enumeration (independent of src/poly.py; shares no code with it).

NOTE: this file shadows the stdlib ``enum`` if src/ is put on sys.path.
Import it only as ``from src import enum as sign_enum`` from the repo root.

For integer weights w and signs e in {+1,-1}^n, y = sum w_i e_i.
strict hit    : y > 0 and y*y >  2*sum(w_i^2)   (i.e. y/|w| >  sqrt 2)
inclusive hit : y > 0 and y*y >= 2*sum(w_i^2)   (i.e. y/|w| >= sqrt 2)
All arithmetic is exact (Python ints / Fractions).
"""
from fractions import Fraction
from itertools import product


def signed_sums(weights):
    """All 2^n signed sums, one per sign pattern (generator)."""
    ws = [int(w) for w in weights]
    for signs in product((1, -1), repeat=len(ws)):
        yield sum(s * w for s, w in zip(signs, ws))


def hit_counts(weights):
    """(strict_count, inclusive_count, 2^n)."""
    ws = [int(w) for w in weights]
    twice_norm_sq = 2 * sum(w * w for w in ws)
    strict = inclusive = 0
    for y in signed_sums(ws):
        if y > 0:
            sq = y * y
            if sq > twice_norm_sq:
                strict += 1
            if sq >= twice_norm_sq:
                inclusive += 1
    return strict, inclusive, 2 ** len(ws)


def fractions(weights):
    """(strict, inclusive) fractions of the cube as exact Fractions."""
    s, i, total = hit_counts(weights)
    return Fraction(s, total), Fraction(i, total)


def kth_largest_sum(weights, k):
    """k-th largest signed sum (k = 1 is the maximum), with multiplicity."""
    return sorted(signed_sums(weights), reverse=True)[k - 1]
