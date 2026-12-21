"""Auditor A4, Task 4d, Step C: falsification for T4.

(i)  EXACT-FINITE: Pr(|Y| <= sqrt2) for integer vectors w with max w^2 * 16 <= sum w^2
     (i.e. a_max <= 1/4 after normalisation); event (sum w e)^2 <= 2 * sum w^2, exact ints.
(ii) NUMERICAL: per-term slack of the certified chain (floats, labelled).
(iii) NUMERICAL: the same polynomial/bounds as a function of alpha = a_max > 1/4.

Run: python3 -m src.audA4_fals
"""
import math
import random
from fractions import Fraction as F

C = [3805, 6855, 1113, -1649, -1352, 1067, 669, -288, -677, 452]
B = [10000, 5350, 730, 40, 1, 0, -1, 1, 12, -380]
CLAIM = F(75263587, 10 ** 8)


def central(w):
    """exact Fraction Pr((w.e)^2 <= 2 sum w^2)."""
    W = sum(x * x for x in w)
    S = sum(w)
    cnt = [0] * (2 * S + 1)
    cnt[S] = 1
    for x in w:
        new = [0] * (2 * S + 1)
        for s, c in enumerate(cnt):
            if c:
                new[s - x] += c
                new[s + x] += c
        cnt = new
    good = sum(c for s, c in enumerate(cnt) if (s - S) ** 2 <= 2 * W)
    return F(good, 2 ** len(w))


def admissible(w):
    return 16 * max(w) ** 2 <= sum(x * x for x in w)


def part_i():
    res = []
    for n in range(16, 121):
        res.append(((1,) * n, central([1] * n)))
    for m in range(1, 17):
        for k in range(max(0, 64 - 4 * m), 64 - 4 * m + 41):
            w = [2] * m + [1] * k
            if admissible(w):
                res.append(((2,) * m + (1,) * k, central(w)))
    for p in range(1, 17):
        for m in range(0, 8):
            k0 = max(0, 144 - 9 * p - 4 * m)
            for k in range(k0, k0 + 6):
                w = [3] * p + [2] * m + [1] * k
                if admissible(w):
                    res.append((tuple(w), central(w)))
    rng = random.Random(20261221)
    for _ in range(400):
        top = rng.randint(2, 6)
        w = [rng.randint(1, top) for _ in range(rng.randint(16, 60))]
        w[0] = top
        while not admissible(w):
            w.append(rng.randint(1, top))
        res.append((tuple(sorted(w, reverse=True)), central(w)))
    res.sort(key=lambda t: t[1])
    bad = [r for r in res if r[1] <= CLAIM]
    print("(i) EXACT-FINITE: %d admissible vectors tested; violations of >= 75263587/1e8: %d" % (len(res), len(bad)))
    print("    any with Pr<=3/4: %d" % sum(1 for r in res if r[1] <= F(3, 4)))
    for w, p in res[:8]:
        desc = {}
        for x in w:
            desc[x] = desc.get(x, 0) + 1
        print("    min: %s  Pr=%s = %.6f" % (" ".join("%d^%d" % (a, b) for a, b in sorted(desc.items(), reverse=True)), p, float(p)))


def bounds_alpha(al):
    """NUMERICAL: best rigorous-type bound on c_j phi(j lam) with a_max <= al (generalised ingredients)."""
    lam = math.pi / (2 * math.sqrt(2))
    tot = 0.0
    per = []
    for j, c in enumerate(C):
        t = j * lam
        if j == 0:
            v = 1.0
            per.append((j, c * v, c * B[j] / 1e4))
            tot += c * v
            continue
        if t <= math.pi / al:
            m = min(t, math.pi / al - t)
            up = math.exp(-m * m / 2)
        else:
            up = 1.0
        if c > 0:
            if t * al < math.pi / 2:
                lo = math.cos(t * al) ** (1 / al ** 2) if j in (1, 2) else 0.0
                lo = max(lo, -up)
            else:
                lo = -up
            v = c * lo
        else:
            v = c * up
        per.append((j, v, c * B[j] / 1e4))
        tot += v
    return tot / 1e4, per


def part_ii_iii():
    tot, per = bounds_alpha(0.25)
    print("(ii) NUMERICAL per-term (c_j*bound vs c_j*b_j/1e4, units 1e-4):")
    for j, v, vb in per:
        print("    j=%d  bound %.4f  used %.4f  slack %.4f" % (j, v, vb, v - vb))
    print("    best chain E P >= %.6f ; minus 2e^-9 = %.6f ; claimed 0.75263587" % (tot, tot - 2 * math.exp(-9)))
    print("(iii) NUMERICAL: same P, generalised bounds, alpha = a_max:")
    for al in (0.25, 0.251, 0.252, 0.253, 0.255, 0.26, 0.27, 0.28):
        t, _ = bounds_alpha(al)
        print("    alpha=%.3f  bound=%.6f  %s" % (al, t - 2 * math.exp(-9), ">3/4" if t - 2 * math.exp(-9) > 0.75 else "FAILS"))


if __name__ == "__main__":
    part_i()
    part_ii_iii()
