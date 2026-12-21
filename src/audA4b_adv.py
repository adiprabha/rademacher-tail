"""Auditor A4b, Stage 1: NUMERICAL adversarial test of Lemma B at the frequencies used.

For each j = 1..9 try to push phi(j*lambda) outside its box by direct optimisation over real
vectors with max|a_i| <= 1/4, sum a_i^2 = 1 (projected random search, several n).

    python3 -m src.audA4b_adv SEED
"""
import sys
import numpy as np

LAM = np.pi / (2 * np.sqrt(2.0))


def proj(b):
    a = np.abs(b)
    a = a / np.sqrt((a * a).sum())
    for _ in range(80):
        if a.max() <= 0.25 + 1e-15:
            break
        big = a >= 0.25
        rest = np.sqrt(max(1e-300, (a[~big] ** 2).sum()))
        target = np.sqrt(max(0.0, 1 - big.sum() / 16.0))
        a = np.where(big, 0.25, a * target / rest)
    return a


def main():
    seed = int(sys.argv[1])
    rng = np.random.default_rng(seed)
    print(f"NUMERICAL adversarial search against Lemma B, seed {seed}")
    worst_ok = True
    for j in range(1, 10):
        t = j * LAM
        if t < 2 * np.pi:
            lo, hi = np.cos(t / 4) ** 16, np.exp(-t * t / 2)
        else:
            hi = np.exp(-(4 * np.pi - t) ** 2 / 2)
            lo = -hi
        ext = {}
        for sign, name in ((1.0, "min"), (-1.0, "max")):
            best = np.inf
            for n in (16, 17, 18, 19, 20, 24, 32, 48):
                for rs in range(12):
                    k = int(rng.integers(0, 16))
                    b = np.concatenate([np.full(min(k, n), 1.0), rng.uniform(0.05, 1.0, max(0, n - k))])
                    a = proj(b)
                    if a.max() > 0.25 + 1e-12:
                        continue
                    f = sign * np.prod(np.cos(a * t))
                    sc = 0.2
                    for it in range(250):
                        a2 = proj(a * (1 + sc * rng.standard_normal(n)))
                        if a2.max() > 0.25 + 1e-12:
                            continue
                        f2 = sign * np.prod(np.cos(a2 * t))
                        if f2 < f:
                            a, f = a2, f2
                        else:
                            sc = max(1e-3, sc * 0.97)
                    best = min(best, f)
            ext[name] = sign * best
        ok = (ext["min"] >= lo - 1e-12) and (ext["max"] <= hi + 1e-12)
        worst_ok &= ok
        print(f"  j={j}: box [{lo: .6e}, {hi: .6e}]   found min {ext['min']: .6e}  max {ext['max']: .6e}   inside={ok}")
    assert worst_ok
    print("no violation of Lemma B found")


if __name__ == "__main__":
    main()
