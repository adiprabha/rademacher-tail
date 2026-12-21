"""Director spot-check of three vectors reported by the round-4 constructions worker.
Exact: counts sign patterns with S > 0 and S^2 > 2*sum(w^2) by meet-in-the-middle on integers."""
from bisect import bisect_right
from fractions import Fraction
from math import isqrt


def half_sums(ws):
    s = [0]
    for w in ws:
        s = [x + w for x in s] + [x - w for x in s]
    return sorted(s)


def tail(ws):
    n2 = sum(w * w for w in ws)
    thr = isqrt(2 * n2)  # S > sqrt(2 n2)  <=>  S >= thr + 1 for integer S
    a, b = half_sums(ws[: len(ws) // 2]), half_sums(ws[len(ws) // 2:])
    cnt = 0
    for x in a:
        cnt += len(b) - bisect_right(b, thr - x)
    return Fraction(cnt, 2 ** len(ws)), cnt


def n_class(ws):
    s = sorted(ws, reverse=True)
    n2 = sum(w * w for w in s)
    assert (s[0] + s[1]) ** 2 < 2 * n2
    return sum(1 for w in s[2:] if (w + s[0] + s[1]) ** 2 > 2 * n2)


VECS = [
    [28, 24, 22, 9, 1],
    [3, 3, 2, 1],
    [160, 158, 18] + [1] * 15,
    [3543344163, 3497076218, 2053034139, 693806063, 274387924, 185325441, 85717123, 29458244,
     29029554, 23143158, 15892724, 12281685, 9815733, 7836397, 6945083, 5673019, 5094635,
     4995489, 4779095, 4202484, 2862033, 2564698],
]

if __name__ == "__main__":
    for v in VECS:
        p, c = tail(v)
        print(len(v), "n =", n_class(v), "count", c, "P =", p, "1/8 - P =", Fraction(1, 8) - p)
