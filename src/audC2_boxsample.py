"""Auditor C2: seeded random exact falsification in the domain of the external box certificate
(A >= 7 with K < 16, and 2 <= A with 16 <= K < 400), integer leaders a >= b >= A, all four sign
patterns exact (integer arithmetic).  Falsification only - not a certificate."""
import random, math, sys
import numpy as np
from fractions import Fraction
from src.audC2_falsify import rdist, isqrt_np

def main(seed, nres, npairs):
    rng = random.Random(seed); worst = Fraction(0); worst_at = None; viol = 0; tested = 0
    for _ in range(nres):
        if rng.random() < 0.5:
            A = rng.randint(7, 16); m = rng.randint(1, 15); k = rng.randrange(0, min(800, A * A * (16 - m)))
        else:
            A = rng.randint(2, 12); m = rng.randint(1, 60); Kt = rng.uniform(max(16, m), min(400, m + 60))
            k = max(0, int((Kt - m) * A * A))
            if m + k / (A * A) >= 400 or k > 800: continue
        Rmax, T = rdist(A, m, k); V = m * A * A + k
        bmax = Rmax // 2
        if bmax < A: continue
        P2 = np.array([rng.randint(A, bmax) for _ in range(npairs)], dtype=np.int64)
        amax = (2.4143 * (Rmax - P2) + 2).astype(np.int64)
        P1 = np.array([rng.randint(int(b), max(int(b), int(am))) for b, am in zip(P2, amax)], dtype=np.int64)
        D = 2 * (P1 * P1 + P2 * P2 + V); s = isqrt_np(D)
        Tn = np.array(T, dtype=object)
        tot = np.zeros(npairs, dtype=object)
        for c in (P1 + P2, P1 - P2, P2 - P1, -P1 - P2):
            idx = np.clip(s + 1 - c + Rmax, 0, 2 * Rmax + 1)
            tot = tot + Tn[idx]
        tested += npairs
        for i in range(npairs):
            p = Fraction(int(tot[i]), 4 * 2 ** (m + k))
            if p > worst: worst, worst_at = p, (A, m, k, int(P1[i]), int(P2[i]))
            if p > Fraction(1, 8): viol += 1
    print("tested", tested, "violations", viol, "max Pr", worst, float(worst), "at (A,m,k,a,b)", worst_at)

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
