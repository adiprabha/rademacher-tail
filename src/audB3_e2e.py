"""Auditor B3: exact end-to-end test of T3's intermediate inequalities on integer vectors
with n >= 3 (or v >= 10). Integer scale: h_w = sqrt(2 S2) - (w1+w2) (irrational in general);
every comparison with h_w is done by squaring integers.
Checks, with Z = large residual weights (> h_w), Y = the rest:
  (i)  2^n Pr(|Y+Z| <= h) >= B_n * p,  p = min over balanced Z-assignments of Pr(|Y - |z|| <= h)
  (ii) 2^n * sum_{i=2..4} Pr(|R| > t_i) <= Bound_n * p, Bound_n = 6 (n=3,4), G_n (n>=5),
       and for v>=10 with n<=2: (1+e^-2)^n p <= B_n p (we check against B_n p).
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, product
from math import comb
from src.audB3_fals import classify


def law(ws):
    d = {0: 1}
    for w in ws:
        nd = {}
        for y, c in d.items():
            nd[y + w] = nd.get(y + w, 0) + c
            nd[y - w] = nd.get(y - w, 0) + c
        d = nd
    return d


def le_h(u, c, S2):   # |u| <= sqrt(2S2) - c
    return (c + abs(u)) ** 2 <= 2 * S2


def gt_thr(r, c, S2, k):  # r > sqrt(2S2) - c + k   (k integer >= 0)
    # r - k + c > sqrt(2S2)
    s = r - k + c
    return s > 0 and s * s > 2 * S2


def G(n):
    b = Fr(21, 20)
    return 4 + Fr(122, 5) * (Fr(3, 2) * (b ** n - 1) + b ** n / 1000)


def run(w, stats):
    hpos, n, vbig = classify(w)
    if not hpos or not (n >= 3 or vbig):
        return
    S2 = sum(x * x for x in w)
    c = w[0] + w[1]
    res = w[2:]
    big = [x for x in res if (x + c) ** 2 > 2 * S2]
    small = [x for x in res if (x + c) ** 2 <= 2 * S2]
    assert len(big) == n
    LY = law(small)
    totY = 2 ** len(small)
    pz = lambda z: Fr(sum(cnt for y, cnt in LY.items() if le_h(y - z, c, S2)), totY)
    p = None
    for signs in product((1, -1), repeat=n):
        if abs(sum(signs)) <= 1:
            z = abs(sum(s * b for s, b in zip(signs, big)))
            val = pz(z)
            p = val if p is None else min(p, val)
    LR = law(res)
    totR = 2 ** len(res)
    center = Fr(sum(cnt for r, cnt in LR.items() if le_h(r, c, S2)), totR)
    Bn = comb(2 * ((n + 1) // 2), (n + 1) // 2)
    ok1 = 2 ** n * center >= Bn * p
    tails = Fr(0)
    for k in (2 * w[1], 2 * w[0], 2 * w[0] + 2 * w[1]):
        tails += Fr(sum(cnt for r, cnt in LR.items() if gt_thr(abs(r), c, S2, k)), totR)
    bound = Fr(6) if n in (3, 4) else (G(n) if n >= 5 else Fr(Bn))
    ok2 = 2 ** n * tails <= bound * p
    stats["n"] += 1
    if not (ok1 and ok2):
        stats["bad"].append((tuple(w), ok1, ok2))
        print("FAIL", w, ok1, ok2, center, tails, p)
    if p > 0:
        r = 2 ** n * tails / (bound * p)
        if r > stats["worst"][0]:
            stats["worst"] = (r, tuple(w))


def main():
    W, L = int(sys.argv[1]), int(sys.argv[2])
    stats = {"n": 0, "bad": [], "worst": (Fr(0), None)}
    for m in range(3, L + 1):
        for comb_ in combinations_with_replacement(range(W, 0, -1), m):
            run(list(comb_), stats)
    for a in range(2, 25):
        for cc in range(1, a + 1):
            for k in range(0, 14):
                run([a, a] + [cc] * 3 + [1] * k, stats)
    print("tested", stats["n"], "failures", len(stats["bad"]),
          "max tails/(bound*p)", float(stats["worst"][0]), stats["worst"][1])


if __name__ == "__main__":
    main()
