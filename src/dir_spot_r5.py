"""Director spot-check of vectors reported by the round-5 constructions worker (memos/constructions_r5.md).
Exact integer counts: tail by meet-in-the-middle; central mass Pr(|R| <= h) of the residual, h = sqrt(2N) - A1 - A2."""
from bisect import bisect_right, bisect_left
from fractions import Fraction
from math import isqrt


def half_sums(ws):
    s = [0]
    for w in ws:
        s = [x + w for x in s] + [x - w for x in s]
    return sorted(s)


def tail(ws):
    n2 = sum(w * w for w in ws)
    thr = isqrt(2 * n2)  # integer S > sqrt(2 n2)  <=>  S >= thr + 1
    a, b = half_sums(ws[: len(ws) // 2]), half_sums(ws[len(ws) // 2:])
    cnt = sum(len(b) - bisect_right(b, thr - x) for x in a)
    return cnt


def centre_count(ws):
    s = sorted(ws, reverse=True)
    n2 = sum(w * w for w in s)
    lead = s[0] + s[1]
    res = s[2:]
    # |R| <= sqrt(2 n2) - lead  <=>  (|R| + lead)^2 <= 2 n2  <=>  |R| + lead <= isqrt(2 n2)
    hmax = isqrt(2 * n2) - lead  # largest integer |R| allowed (may be negative)
    if hmax < 0:
        return 0
    a, b = half_sums(res[: len(res) // 2]), half_sums(res[len(res) // 2:])
    return sum(bisect_right(b, hmax - x) - bisect_left(b, -hmax - x) for x in a)


VECS = {
    "eleven equal": [1] * 11,
    "(3,2,1^10)": [3, 2] + [1] * 10,
    "(2,1,1,1,1)": [2, 1, 1, 1, 1],
    "L=30 witness": [3692709946, 3558653427, 2130940806, 693999149, 263552572, 186261319, 104785459,
                     85639980, 23488789, 22106862, 14688173, 8965249, 8784680, 7588459, 7515715, 6186345,
                     4626312, 3817463, 3524173, 3010092, 1625938, 917278, 676435, 146, 80, 59, 20, 18, 13, 11],
}

if __name__ == "__main__":
    for name, v in VECS.items():
        L = len(v)
        cnt = tail(v)
        c0 = centre_count(v)
        fr = Fraction(cnt, 2 ** L)
        gap = Fraction(1, 8) - fr
        print(f"{name}: L={L} tail={cnt}/2^{L}={fr} 1/8-tail={gap} (= {gap * 2 ** L}*2^-L) centre_patterns={c0}")
