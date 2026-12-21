"""Auditor V, Step A: NUMERICAL (floating point) exploration of (B1):
sup over mixtures of centered continuous uniforms U[-L,L] with E L^2 = 3 s,
s = 1-a^2-b^2, of F = sum_i Pr(R > t_i). By one-moment LP duality the sup is
attained by <=2-point mixing measures; we scan pairs (L1 <= sqrt(3s) <= L2) on a grid.
This is exploration only (floats), not a proof.
"""
import numpy as np
import sys


def f(L, t):
    L = np.maximum(L, 1e-300)
    return 0.5 * sum(np.clip(1 - ti / L, 0, None) for ti in t)


def sup_mix(a, b, nL=1500):
    s = 1 - a * a - b * b
    m = 3 * s
    h = np.sqrt(2) - a - b
    t = (h, h + 2 * b, h + 2 * a, h + 2 * a + 2 * b)
    r = np.sqrt(m)
    L1 = np.linspace(0, r, nL)
    L2 = r + np.geomspace(1e-6, 60, nL)
    F1, F2 = f(L1, t), f(L2, t)
    A1, A2 = L1 ** 2, L2 ** 2
    p = (A2[None, :] - m) / (A2[None, :] - A1[:, None])  # weight on L1
    val = p * F1[:, None] + (1 - p) * F2[None, :]
    i, j = np.unravel_index(np.argmax(val), val.shape)
    return val[i, j], L1[i], L2[j]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    worst = (-1, None)
    for a in np.linspace(0.0, 1 / np.sqrt(2), n):
        for b in np.linspace(0.0, a, max(2, int(n * a / (1 / np.sqrt(2))) + 1)):
            if a * a + b * b >= 1:
                continue
            v, l1, l2 = sup_mix(a, b)
            if v > worst[0]:
                worst = (v, (a, b, l1, l2))
    print("max over grid of sup_mixture sum q_i =", worst[0], "at a,b,L1,L2 =", worst[1])
    for (a, b) in [(1 / np.sqrt(3), 1 / np.sqrt(3)), (0.5, 0.5), (0.6, 0.3), (0.7, 0.1), (0.3, 0.3), (0.0, 0.0), (0.7, 0.7)]:
        print(" a,b=%.4f,%.4f sup=%.6f L1=%.4f L2=%.4f" % ((a, b) + sup_mix(a, b)))
