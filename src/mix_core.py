"""Mixture-of-uniforms method (Phase 5 Task 4b, analysis). Exact arithmetic.

Lemma M (memos/mixture_method.md): if R is symmetric unimodal (R = W*V, V ~ U[-1,1]
independent of W >= 0) with E R^2 = s2, and 0 <= t_1 <= ... <= t_J, then
    2 * sum_i P(R > t_i) = E g(W),  g(w) = sum_i (1 - t_i/w)_+ = max_j (j - L_j/w),
and E g(W) <= 1 is certified by u in (0,1] iff for all j:  9 u L_j^2 >= 4 s2 (j-1+u)^3.
This is the complete dual of  sup{E g(W): E W^2 = 3 s2}  (no duality gap).

Functions:
  certify(levels, s2, grid)  -> rational u certifying sum of strict tails <= 1/2, or None
  value(levels, s2)          -> float sup over unimodal laws of sum_i P(R > t_i)
  law(weights)               -> dict atom -> count (integer weights, exact)
  smoothed_unimodal(weights, c_num, c_den) -> first violation of unimodality of R + (c*m) V
"""
from fractions import Fraction as F
import math


def _ok(u, levels, s2):
    L = 0
    for j, t in enumerate(levels, start=1):
        L += t
        if L < 0:
            return False
        if 9 * u * L * L < 4 * s2 * (j - 1 + u) ** 3:
            return False
    return True


def certify(levels, s2, grid=400):
    """levels: Fractions sorted ascending, >= 0. s2 = E R^2 (Fraction). Returns u or None."""
    levels = sorted(levels)
    if levels[0] < 0:
        return None
    if s2 == 0:
        return F(1)
    for i in range(1, grid + 1):
        u = F(i, grid)
        if _ok(u, levels, s2):
            return u
    return None


def value(levels, s2):
    """Float: sup over symmetric unimodal R with E R^2 = s2 of sum P(R > t_i) (via dual)."""
    levels = sorted(float(t) for t in levels)
    Ls, L = [], 0.0
    for t in levels:
        L += t
        Ls.append(L)
    M = 3.0 * float(s2)

    def dual(beta):
        a = 0.0
        for j, Lj in enumerate(Ls, start=1):
            a = max(a, j - 3 * beta ** (1 / 3) * (Lj / 2) ** (2 / 3))
        return a + beta * M

    lo, hi = 1e-12, 1e3
    for _ in range(200):  # golden-section on convex function of log beta
        m1 = lo + (hi - lo) / 3
        m2 = hi - (hi - lo) / 3
        if dual(m1) < dual(m2):
            hi = m2
        else:
            lo = m1
    return min(dual(lo), float(len(Ls))) / 2


def law(weights):
    d = {0: 1}
    for w in weights:
        w = abs(int(w))
        nd = {}
        for s, c in d.items():
            nd[s + w] = nd.get(s + w, 0) + c
            nd[s - w] = nd.get(s - w, 0) + c
        d = nd
    return d


def smoothed_unimodal(weights, c_num=1, c_den=1):
    """Is R + c*m*V symmetric unimodal (V ~ U(-1,1), m = max weight, c = c_num/c_den)?
    Density at x is P(|R - x| < cm)/(2cm) a.e.; scale by 2 c_den so all breakpoints are integers.
    Returns None if unimodal, else (x_lo, mass_lo, x_hi, mass_hi) with mass increasing."""
    m = max(abs(int(w)) for w in weights)
    d = law(weights)
    # scale atoms by 2*c_den, window radius 2*c_num*m
    atoms = sorted((2 * c_den * s, c) for s, c in d.items())
    r = 2 * c_num * m
    top = atoms[-1][0] + r
    prev = None
    # evaluate at x = 2k+1 (odd, never a breakpoint since breakpoints are even)
    import bisect
    xs = [a for a, _ in atoms]
    cum = [0]
    for _, c in atoms:
        cum.append(cum[-1] + c)
    x = 1
    while x < top + 2:
        lo = bisect.bisect_right(xs, x - r)  # atoms > x - r
        hi = bisect.bisect_left(xs, x + r)   # atoms < x + r
        mass = cum[hi] - cum[lo]
        if prev is not None and mass > prev[1]:
            return (F(prev[0], 2 * c_den), prev[1], F(x, 2 * c_den), mass)
        prev = (x, mass)
        x += 2
    return None


def lattice_unimodal(dist):
    """dist: dict atom->count, symmetric, on a lattice of span 2 (one parity). Nonincreasing in |s|?"""
    pos = sorted(s for s in dist if s >= 0)
    if not pos:
        return True
    span = 2
    cur = pos[0]
    prev = dist.get(cur, 0)
    s = cur + span
    while s <= pos[-1]:
        c = dist.get(s, 0)
        if c > prev:
            return False
        prev = c
        s += span
    return True
