"""Auditor A4b, Stage 1: NUMERICAL adversarial minimisation of the whole functional
a -> sum_j c_j phi(j lambda) (a given Chebyshev minorant) over real vectors with max|a_i| <= 1/4.
The minimum found must stay above the certified box bound.

    python3 -m src.audA4b_adv2 own|doc SEED
"""
import sys
import numpy as np
from src.audA4b_adv import proj, LAM


def main():
    which, seed = sys.argv[1], int(sys.argv[2])
    if which == "own":
        from src.audA4b_own import C, SCALE
        bound = 0.75645769
    else:
        from src.audA4b_doc import DOC_C as C, DOC_SCALE as SCALE
        bound = 0.75288587
    c = np.array(C, dtype=float) / SCALE
    js = np.arange(len(C))
    rng = np.random.default_rng(seed)

    def f(a):
        return float(np.sum(c * np.prod(np.cos(np.outer(a, js * LAM)), axis=0)))

    best = (np.inf, None)
    for n in (16, 17, 18, 19, 20, 22, 24, 28, 32, 40, 64):
        for rs in range(25):
            k = int(rng.integers(0, 16))
            b = np.concatenate([np.full(min(k, n), 1.0), rng.uniform(0.05, 1.0, max(0, n - k))])
            if rs % 5 == 0:
                b = np.ones(n) * (1 + 0.01 * rng.standard_normal(n))
            a = proj(b)
            if a.max() > 0.25 + 1e-12:
                continue
            v = f(a)
            sc = 0.2
            for it in range(300):
                a2 = proj(a * (1 + sc * rng.standard_normal(n)))
                if a2.max() > 0.25 + 1e-12:
                    continue
                v2 = f(a2)
                if v2 < v:
                    a, v = a2, v2
                else:
                    sc = max(1e-3, sc * 0.97)
            if v < best[0]:
                best = (v, np.sort(a)[::-1].copy())
    np.set_printoptions(precision=5, linewidth=160)
    print(f"NUMERICAL adversarial minimum of E P(cos lambda Y) ['{which}', seed {seed}]: {best[0]:.8f}")
    print("  at", best[1])
    print(f"  certified box bound: {bound}   (must be <= minimum): {bound <= best[0]}")
    assert bound <= best[0]


if __name__ == "__main__":
    main()
