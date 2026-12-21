"""Auditor A4b, Stage 1 exploration.  NUMERICAL (floats, scipy LP) -- certifies nothing.

Designs my own minorant P(z) = sum_j c_j T_j(z) <= 1[z > 0] on [-1, 1] maximising the
worst-case value of sum_j c_j phi(j*lambda) over the boxes lo_j <= phi(j lambda) <= hi_j
that follow from max|a_i| <= amax (default 1/4), sum a_i^2 = 1.  Prints candidate integer
coefficients (scale 10^6); the exact certificate is src/audA4b_own.py.

    python3 -m src.audA4b_design [amax_den=4]
"""
import sys
import numpy as np
from scipy.optimize import linprog

LAM = np.pi / (2 * np.sqrt(2.0))


def boxes(d, K):
    """K = 1/amax.  t = j*lam.  For t < K*pi/2: cos(t/K)^(K^2) <= phi <= exp(-t^2/2).
    For K*pi/2 <= t <= K*pi: |phi| <= exp(-(K*pi - t)^2/2).  Beyond: |phi| <= 1."""
    lo = np.zeros(d + 1)
    hi = np.zeros(d + 1)
    lo[0] = hi[0] = 1.0
    for j in range(1, d + 1):
        t = j * LAM
        if t < K * np.pi / 2:
            lo[j] = np.cos(t / K) ** (K * K)
            hi[j] = np.exp(-t * t / 2)
        elif t <= K * np.pi:
            hi[j] = np.exp(-(K * np.pi - t) ** 2 / 2)
            lo[j] = -hi[j]
        else:
            lo[j], hi[j] = -1.0, 1.0
    return lo, hi


def design(d, K, delta=2e-6, ngrid=6001):
    lo, hi = boxes(d, K)
    zneg = -np.cos(np.linspace(0, np.pi, ngrid)) * 0.5 - 0.5      # [-1, 0]
    zpos = -np.cos(np.linspace(0, np.pi, ngrid)) * 0.5 + 0.5      # [0, 1]
    def cheb(z):
        return np.cos(np.outer(np.arccos(np.clip(z, -1, 1)), np.arange(d + 1)))
    # variables: c0, p_1..p_d, m_1..m_d   (c_j = p_j - m_j)
    def rows(z):
        T = cheb(z)
        return np.hstack([T[:, :1], T[:, 1:], -T[:, 1:]])
    A = np.vstack([rows(zneg), rows(zpos)])
    b = np.concatenate([np.full(ngrid, -delta), np.full(ngrid, 1 - delta)])
    cost = -np.concatenate([[1.0], lo[1:], -hi[1:]])
    bounds = [(None, None)] + [(0, None)] * (2 * d)
    res = linprog(cost, A_ub=A, b_ub=b, bounds=bounds, method="highs")
    c = np.concatenate([[res.x[0]], res.x[1:d + 1] - res.x[d + 1:]])
    return -res.fun, c, lo, hi


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    print(f"NUMERICAL exploration; amax = 1/{K}; lambda = pi/(2 sqrt2) = {LAM:.12f}")
    print(f"need worst-case value > 3/4 + 2e^-9 = {0.75 + 2 * np.exp(-9):.8f}")
    lo, hi = boxes(11, K)
    for j in range(12):
        print(f"  j={j:2d} t={j * LAM:8.5f}  lo={lo[j]: .6e}  hi={hi[j]: .6e}")
    for d in range(3, 12):
        val, c, lo, hi = design(d, K)
        print(f"degree {d:2d}: LP worst-case value {val:.8f}")
        print("   c*1e6 =", [int(np.floor(x * 1e6 + 0.5)) for x in c])


if __name__ == "__main__":
    main()
