"""Falsification test of the packing lemma behind Theorem T2 (exact ints).

Lemma (claimed): R3 integer Rademacher sum, steps <= m3, L3 = sum of steps.
Thresholds T_sigma = t - x_sigma (six of them), active set A = {T_sigma < L3},
alpha_1 = c - h, Lambda = sum_A (L3 - T_sigma + kappa*m3).  If c - h + Lambda <= T_b then
    sum_A #{R3 > T_sigma}  <=  #{ c - h <= R3 < c - h + Lambda }.
kappa = 2 is the proved statement; kappa = 1 and 0 are control variants that should
FAIL somewhere (shows the test can bite).

Run: python3 -m src.three_pack
"""
import hashlib
from itertools import combinations_with_replacement

from src.three_e3 import block_dist, le_t, lt_t, gt_t


def check(a, b, c, blocks, kappa):
    m3 = max(w for w, _ in blocks)
    L3 = sum(w * k for w, k in blocks)
    Q3 = sum(w * w * k for w, k in blocks)
    T2 = 2 * (a * a + b * b + c * c + Q3)
    s = a + b + c
    xs = [a - b + c, -a + b + c, a - b - c, -a + b - c, -a - b + c, -a - b - c]
    act = [x for x in xs if gt_t(L3 + x, T2)]
    if not act:
        return None
    D = block_dist(blocks)
    tails = sum(cnt for x in act for v, cnt in D.items() if gt_t(v + x, T2))
    N = len(act)
    Kp = s + N * (L3 + kappa * m3) + sum(act)      # right end = Kp - (N+1) t
    # hypothesis: Kp - (N+1)t <= T_b = t - (a-b+c)  <=>  Kp + a - b + c <= (N+2) t
    y = Kp + a - b + c
    if not (y <= 0 or y * y <= (N + 2) ** 2 * T2):
        return None
    cnt = 0
    for v, cv in D.items():
        if le_t(s - v, T2):                         # v >= c - h
            z = Kp - v                              # v < Kp - (N+1)t <=> (N+1)t < Kp - v
            if z > 0 and (N + 1) ** 2 * T2 < z * z:
                cnt += cv
    return tails <= cnt, tails, cnt


def main():
    dig = hashlib.sha256()
    for kappa in (2, 1, 0):
        tested = fails = 0
        first = None
        for length in range(4, 12):
            for w in combinations_with_replacement(range(6, 0, -1), length):
                a, b, c = w[:3]
                bl = {}
                for x in w[3:]:
                    bl[x] = bl.get(x, 0) + 1
                r = check(a, b, c, sorted(bl.items(), reverse=True), kappa)
                if r is None:
                    continue
                tested += 1
                dig.update(repr((kappa, w, r)).encode())
                if not r[0]:
                    fails += 1
                    if first is None:
                        first = (w, r[1], r[2])
        for a in range(2, 13):
            for b in range(1, a + 1):
                for c in range(1, b + 1):
                    for j in range(1, c + 1):
                        for k in range(1, 31):
                            r = check(a, b, c, [(j, k)], kappa)
                            if r is None:
                                continue
                            tested += 1
                            dig.update(repr((kappa, a, b, c, j, k, r)).encode())
                            if not r[0]:
                                fails += 1
                                if first is None:
                                    first = ((a, b, c, f"{j}^{k}"), r[1], r[2])
        print(f"kappa={kappa}: instances with hypothesis={tested} failures={fails} first={first}")
    print("digest", dig.hexdigest())


if __name__ == "__main__":
    main()
