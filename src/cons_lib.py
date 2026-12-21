"""Constructions-role helpers (exact integer arithmetic only).

strict count of w: #{e in {+-1}^n : y = w.e > 0 and y^2 > 2*sum w^2}.
Disproof iff 8*count > 2^n; equality case iff 8*count == 2^n.

Three independent counters:
  count_np    : subset-sum coefficients with numpy int64 (n <= 60) / object.
  count_dist  : dict DP over the distribution of the signed sum y itself.
  count_blocks: product of binomial laws for block lists a_1^m_1 ... (Python ints).
"""
from math import comb, isqrt

import numpy as np


def ythr(S2):
    """smallest positive integer y with y^2 > S2 (S2 = 2*sum w^2)."""
    return isqrt(S2) + 1


def count_from_coeffs(c, W, S2):
    # subset of weight j negated -> y = W - 2j ; need y >= T
    T = ythr(S2)
    if W < T:
        return 0
    jmax = (W - T) // 2
    return int(sum(int(x) for x in c[: jmax + 1])) if c.dtype == object else int(c[: jmax + 1].sum())


def coeffs_np(w):
    n = len(w)
    dt = np.int64 if n <= 60 else object
    c = np.zeros(1, dtype=dt)
    c[0] = 1
    for a in w:
        nc = np.zeros(len(c) + a, dtype=dt)
        nc[: len(c)] += c
        nc[a:] += c
        c = nc
    return c


def count_np(w):
    w = [abs(int(x)) for x in w]
    c = coeffs_np(w)
    return count_from_coeffs(c, sum(w), 2 * sum(x * x for x in w))


def count_dist(w):
    """Independent: distribution of y directly (dict), pure Python ints."""
    d = {0: 1}
    for a in w:
        a = int(a)
        nd = {}
        for y, m in d.items():
            nd[y + a] = nd.get(y + a, 0) + m
            nd[y - a] = nd.get(y - a, 0) + m
        d = nd
    S2 = 2 * sum(int(a) ** 2 for a in w)
    return sum(m for y, m in d.items() if y > 0 and y * y > S2)


def count_blocks(blocks):
    """blocks = [(a, m), ...] meaning weight a repeated m times. Python ints.
    Signed sum of a block with k minus signs: a*(m-2k), multiplicity C(m,k)."""
    d = {0: 1}
    for a, m in blocks:
        nd = {}
        for y, cnt in d.items():
            for k in range(m + 1):
                z = y + a * (m - 2 * k)
                nd[z] = nd.get(z, 0) + cnt * comb(m, k)
        d = nd
    S2 = 2 * sum(a * a * m for a, m in blocks)
    n = sum(m for _, m in blocks)
    return sum(c for y, c in d.items() if y > 0 and y * y > S2), n


def expand(blocks):
    out = []
    for a, m in blocks:
        out += [a] * m
    return out


def excess(count, n):
    """8*count - 2^n : >0 disproof, ==0 equality."""
    return 8 * count - (1 << n)
