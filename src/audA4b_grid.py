"""Auditor A4b: third, integer-only proof of the polynomial inequalities (no Sturm, no Bernstein).

For P = (1/scale) sum_j c_j T_j:  |P'(z)| <= L := (1/scale) sum_j |c_j| j^2 on [-1,1]
(T_j' = j U_{j-1}, U_{j-1}(cos x) = sin(jx)/sin(x), |sin jx| <= j |sin x|).  Hence on a grid of
spacing h = 1/N:   max_{[a,b]} P <= max_{grid} P + (h/2) L.   All grid values are exact integers
(Chebyshev recurrence scaled by powers of N).

    python3 -m src.audA4b_grid own N        |     python3 -m src.audA4b_grid doc N
"""
import sys
from fractions import Fraction as F


def grid_max(C, N, k_lo, k_hi):
    """exact max over k in [k_lo, k_hi] of sum_j C[j] T_j(k/N), returned as (numerator over N^d, k)."""
    d = len(C) - 1
    Npow = [N ** (d - j) for j in range(d + 1)]
    N2 = N * N
    best = None
    bk = None
    for k in range(k_lo, k_hi + 1):
        t0, t1 = 1, k
        s = C[0] * Npow[0] + C[1] * t1 * Npow[1]
        for j in range(2, d + 1):
            t0, t1 = t1, 2 * k * t1 - N2 * t0
            s += C[j] * t1 * Npow[j]
        if best is None or s > best:
            best, bk = s, k
    return F(best, N ** d), bk


def prove(C, scale, N, label):
    L = F(sum(abs(c) * j * j for j, c in enumerate(C)), scale)
    slackterm = L / (2 * N)
    m1, k1 = grid_max(C, N, -N, 0)
    m2, k2 = grid_max(C, N, 0, N)
    u1 = m1 / scale + slackterm
    u2 = m2 / scale + slackterm
    print(f"[{label}] N = {N}, Lipschitz L = {float(L):.4f}, (h/2)L = {float(slackterm):.3e}")
    print(f"  grid max on [-1,0] = {float(m1 / scale):.10f} at z = {k1}/{N};  rigorous upper bound {float(u1):.10f}  (< 0: {u1 < 0})")
    print(f"  grid max on [0,1]  = {float(m2 / scale):.10f} at z = {k2}/{N};  rigorous upper bound {float(u2):.10f}  (< 1: {u2 < 1})")
    return u1 < 0, u2 < 1


if __name__ == "__main__":
    which, N = sys.argv[1], int(sys.argv[2])
    if which == "own":
        from src.audA4b_own import C, SCALE
        ok = prove(C, SCALE, N, "own")
    else:
        from src.audA4b_doc import DOC_C, DOC_SCALE
        ok = prove(DOC_C, DOC_SCALE, N, "doc")
    print("  comparisons are exact (Fractions); floats are printed for display only")
    assert all(ok)
    print("PROVED (integer grid + Lipschitz): P < 0 on [-1,0] and P < 1 on [0,1]")
