"""Auditor A4b, Stage 1 exploration 2.  NUMERICAL (floats, scipy LP) -- certifies nothing.

Same LP as audA4b_design but with a general frequency mu = r*lambda: minorant
Q(cos(mu y)) <= 1[cos(mu y) >= cos(mu sqrt2)], tail event |Y| >= 2pi/mu - sqrt2 (Hoeffding),
and a scan of the threshold amax = 1/K to see where the method stops working.

    python3 -m src.audA4b_design2
"""
import numpy as np
from scipy.optimize import linprog

LAM = np.pi / (2 * np.sqrt(2.0))


def boxes(d, K, mu):
    lo = np.zeros(d + 1)
    hi = np.zeros(d + 1)
    lo[0] = hi[0] = 1.0
    for j in range(1, d + 1):
        t = j * mu
        if t < K * np.pi / 2:
            lo[j] = np.cos(t / K) ** (K * K)
            hi[j] = np.exp(-t * t / 2)
        elif t <= K * np.pi:
            hi[j] = np.exp(-(K * np.pi - t) ** 2 / 2)
            lo[j] = -hi[j]
        else:
            lo[j], hi[j] = -1.0, 1.0
    return lo, hi


def design(d, K, r, delta=2e-6, ngrid=4001):
    mu = r * LAM
    z0 = np.cos(mu * np.sqrt(2.0))
    lo, hi = boxes(d, K, mu)
    u = -np.cos(np.linspace(0, np.pi, ngrid)) * 0.5 + 0.5       # [0,1]
    zneg = -1 + (z0 + 1) * u
    zpos = z0 + (1 - z0) * u
    def rows(z):
        T = np.cos(np.outer(np.arccos(np.clip(z, -1, 1)), np.arange(d + 1)))
        return np.hstack([T[:, :1], T[:, 1:], -T[:, 1:]])
    A = np.vstack([rows(zneg), rows(zpos)])
    b = np.concatenate([np.full(ngrid, -delta), np.full(ngrid, 1 - delta)])
    cost = -np.concatenate([[1.0], lo[1:], -hi[1:]])
    res = linprog(cost, A_ub=A, b_ub=b, bounds=[(None, None)] + [(0, None)] * (2 * d),
                  method="highs")
    tail = 2 * np.exp(-(2 * np.pi / mu - np.sqrt(2.0)) ** 2 / 2)
    return -res.fun - tail


def main():
    print("NUMERICAL exploration (floats).  value = LP worst case minus Hoeffding tail; need > 0.75")
    print("-- frequency scan at amax = 1/4, degree = min(24, floor(4pi/mu))")
    for r in (0.4, 0.5, 0.6, 2 / 3, 0.75, 0.9, 1.0, 1.1, 1.25):
        d = min(24, int(4 * np.pi / (r * LAM)))
        print(f"  r = mu/lambda = {r:.4f}  degree {d:2d}  value {design(d, 4, r):.6f}")
    print("-- threshold scan at r = 1 (degree 9..11 window) and r = 0.5 (degree 22)")
    for K in (4.0, 3.9, 3.8, 3.7, 3.6, 3.5, 3.4, 3.3, 3.2, 3.0):
        v1 = max(design(d, K, 1.0) for d in (9, 10))
        v2 = design(22, K, 0.5)
        print(f"  amax = 1/{K:.1f} = {1 / K:.4f}   r=1: {v1:.6f}   r=0.5: {v2:.6f}")


if __name__ == "__main__":
    main()
