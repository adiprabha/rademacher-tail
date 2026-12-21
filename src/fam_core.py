"""Exact core for the family w = (K1, K2, 1^k), K1 >= K2 >= 1, k >= 0.

B = sum of k signs, j = number of plus signs, B = 2j - k.  N = K1^2+K2^2+k, t = sqrt(2N).
Pr(K1 e1 + K2 e2 + B > t) = S / 2^(k+2), where S = sum over c in {-s,-d,+d,+s}
(s = K1+K2, d = K1-K2) of #{sign vectors of length k : B > t + c}.
B > t + c  <=>  B - c >= isqrt(2N) + 1   (B - c an integer; exact, no floats).
Target (strict event) <=> S <= 2^(k-1).
"""
from math import isqrt


def next_rows(G):
    """G[j] = #{length-k sign vectors with >= j plus signs}, j = 0..k+1 (G[k+1] = 0).
    Return the same table for length k+1: G'[j] = G[j-1] + G[j]."""
    k = len(G) - 2
    out = [2 * G[0]]
    out.extend(G[j - 1] + G[j] for j in range(1, k + 2))
    out.append(0)
    return out


def tail_count(G, k, v):
    """#{B >= v} for B = 2j-k, v integer."""
    # 2j - k >= v  <=>  j >= ceil((v+k)/2)
    j = -((-(v + k)) // 2)
    if j <= 0:
        return G[0]
    if j > k:
        return 0
    return G[j]


def S_value(G, k, K1, K2):
    N = K1 * K1 + K2 * K2 + k
    y0 = isqrt(2 * N) + 1          # least integer > t
    s, d = K1 + K2, K1 - K2
    return (tail_count(G, k, y0 - s) + tail_count(G, k, y0 - d)
            + tail_count(G, k, y0 + d) + tail_count(G, k, y0 + s))


def row(k):
    G = [1, 0]
    for _ in range(k):
        G = next_rows(G)
    return G


# exact region predicates (integers only)
def in_P4(K1, K2, k):
    """k <= t - d  <=>  (k+d)^2 <= 2N (all three upper tails vanish)."""
    N = K1 * K1 + K2 * K2 + k
    return (k + K1 - K2) ** 2 <= 2 * N


def in_P6(K1, K2, k):
    """a3 <= (5/32) h with a3 = 1 (k >= 1):  h >= 32/5  <=>  50N >= (5s+32)^2."""
    N = K1 * K1 + K2 * K2 + k
    return 50 * N >= (5 * (K1 + K2) + 32) ** 2


def h_ge_1(K1, K2, k):
    N = K1 * K1 + K2 * K2 + k
    return 2 * N >= (K1 + K2 + 1) ** 2


def eq_formula(K1, K2, k):
    """Predicted equality set: k odd and d^2 + 2k <= 2s (<=> h < 1)."""
    d, s = K1 - K2, K1 + K2
    return k % 2 == 1 and d * d + 2 * k <= 2 * s
