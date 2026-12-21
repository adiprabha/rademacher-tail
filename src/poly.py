"""Subset polynomial method (independent of src/enum.py; shares no code with it).

prod_i (1 + x^{w_i}) = sum_j c_j x^j, where c_j = number of index subsets of
total weight j.  Giving the subset sign -1 and the rest +1, a subset of weight
j yields the signed sum y = W - 2j with W = sum w_i.
strict hit iff y > 0 and y^2 > 2*sum(w_i^2); inclusive uses >=.
Requires nonnegative integer weights (apply |.| first; the law is symmetric).
"""
from fractions import Fraction


def subset_counts(weights):
    """Coefficient list c with c[j] = #subsets of weight j."""
    coeffs = [1]
    for w in weights:
        w = int(w)
        if w < 0:
            raise ValueError("poly needs nonnegative integer weights")
        new = coeffs + [0] * w
        for j, c in enumerate(coeffs):
            if w:
                new[j + w] += c
            else:
                new[j] += c
        coeffs = new
    return coeffs


def hit_counts(weights):
    """(strict_count, inclusive_count, 2^n)."""
    coeffs = subset_counts(weights)
    big_w = len(coeffs) - 1
    bound = 2 * sum(int(w) ** 2 for w in weights)
    strict = inclusive = 0
    j = 0
    while big_w - 2 * j > 0:
        y = big_w - 2 * j
        if y * y > bound:
            strict += coeffs[j]
        if y * y >= bound:
            inclusive += coeffs[j]
        j += 1
    return strict, inclusive, sum(coeffs)


def fractions(weights):
    s, i, total = hit_counts(weights)
    return Fraction(s, total), Fraction(i, total)


def kth_largest_sum(weights, k):
    """k-th largest signed sum with multiplicity (k = 1 is the maximum)."""
    coeffs = subset_counts(weights)
    big_w = len(coeffs) - 1
    seen = 0
    for j, c in enumerate(coeffs):  # j increasing <=> y decreasing
        seen += c
        if seen >= k:
            return big_w - 2 * j
    raise ValueError("k exceeds 2^n")
