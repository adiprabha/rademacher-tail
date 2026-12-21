"""NUMERICAL (floats, random search): sup of the peeled objective over symmetric lattice
LOG-CONCAVE laws V on p+2Z, |V| <= M, E V^2 = K. Lower bound only (no certificate).

    python3 -m src.peel_lcsearch SEED NSAMP "[(K1,K2,(c..),k), ...]"

Parametrisation: masses q_z = exp(-phi(z)) on z = p, p+2, ..., M (mirrored), phi convex with
nondecreasing increments d_1 <= d_2 <= ...; d_i = lam * cumsum(e)_i, e >= 0 random; lam set by
bisection so that E V^2 = K. Hill-climb on e. Compares with the unimodal LP value.
"""
import sys
import math
import random
from math import isqrt
from itertools import product
from src import peel_lp as L


def objective_levels(K1, K2, cs, k):
    return [l for _, _, ls in L.levels(K1, K2, list(cs), [1] * k) for l in ls], 2 ** len(cs)


def law_from(e, lam, p, M):
    zs = list(range(p, M + 1, 2))
    phi, d, acc = [0.0], 0.0, 0.0
    for i in range(1, len(zs)):
        acc += e[i - 1]
        d = lam * acc
        phi.append(phi[-1] + d)
    w = [math.exp(-x) for x in phi]
    mass = {}
    for z, q in zip(zs, w):
        mass[z] = mass.get(z, 0) + q
        if z != 0:
            mass[-z] = mass.get(-z, 0) + q
    t = sum(mass.values())
    return {z: q / t for z, q in mass.items()}


def fit(e, p, M, K):
    lo, hi = 1e-9, 1e3
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        v = sum(q * z * z for z, q in law_from(e, mid, p, M).items())
        if v > K:
            lo = mid
        else:
            hi = mid
    return law_from(e, hi, p, M)


def obj(mass, levs, den):
    zs = sorted(mass)
    return sum(sum(q for z, q in mass.items() if z >= l) for l in levs) / den


def main():
    seed, nsamp = int(sys.argv[1]), int(sys.argv[2])
    cases = eval(sys.argv[3])
    rng = random.Random(seed)
    for (K1, K2, cs, k) in cases:
        levs, den = objective_levels(K1, K2, cs, k)
        p, M, K = k % 2, k, k
        n = len(range(p, M + 1, 2)) - 1
        best, be = -1, None
        for it in range(nsamp):
            if be is None or rng.random() < 0.3:
                e = [rng.expovariate(1.0) * (rng.random() < 0.5) for _ in range(n)]
            else:
                e = [max(0.0, x + rng.gauss(0, 0.3)) for x in be]
            if sum(e) == 0:
                continue
            law = fit(e, p, M, K)
            if abs(sum(q * z * z for z, q in law.items()) - K) > 1e-7:
                continue          # variance K not attainable with this shape
            v = obj(law, levs, den)
            if v > best:
                best, be = v, e
        lpv = L.direct_lp(K1, K2, list(cs), [1] * k)[0]
        binom = L.true_A(K1, K2, list(cs), [1] * k)
        print((K1, K2, cs, k), "LC search best %.6f" % best, " unimodal LP %s = %.6f" % (lpv, float(lpv)),
              " true B_k %.6f" % float(binom), flush=True)


if __name__ == "__main__":
    main()
