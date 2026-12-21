"""Route (i): explicit newly covered family (s, s, r^n), exact checks.

For integer weights (s, s, r^n) (norm N, t = sqrt2 N, h = t - 2s, residual r^n):
  * regime test (exact, by squaring): m = r <= c h and Q = n r^2 >= z0^2 h^2,
    with (c, z0) = (9/10, 313/100) [certified pair] and (1/2, 3) [hand pair];
  * target value Pr(S > t) exactly via src.poly.hit_counts;
  * S at the actual h (irrational) exactly: |R| integer, so p = #{|R| <= floor(h)} and
    tails use floors of A, B, C computed by exact comparisons in Q(sqrt2).
Run: python3 -m src.refl_family
"""
from fractions import Fraction as F
from math import isqrt

from src import poly
from src.s_test import Residual


def floor_lin(a, b, N2):
    """floor(a + b*sqrt(2*N2)) for rationals a, b; exact."""
    # x = a + b*sqrt(D), D = 2*N2 (integer)
    D = 2 * N2
    k = int(a + b * F(isqrt(D)))  # rough start
    k -= 3

    def ge(kk):  # a + b sqrt(D) >= kk ?
        lhs = kk - a
        if b == 0:
            return lhs <= 0
        if b > 0:
            return lhs <= 0 or lhs * lhs <= b * b * D
        return lhs <= 0 and lhs * lhs >= b * b * D
    while ge(k + 1):
        k += 1
    while not ge(k):
        k -= 1
    return k


def in_regime(s, r, n, c, z0):
    N2 = 2 * s * s + n * r * r
    Q = n * r * r
    # h = sqrt(2 N2) - 2s > 0
    # m <= c h  <=>  r + 2 s c <= c sqrt(2 N2)
    lhs = F(r) + 2 * s * c
    cond_m = lhs * lhs <= c * c * 2 * N2
    # sqrt(Q) >= z0 h  <=>  sqrt(Q)/z0 + 2s >= sqrt(2 N2)  <=> (sqrt(Q)/z0 + 2s)^2 >= 2N2
    # (sqrt(Q)/z0)^2 + 4s sqrt(Q)/z0 + 4s^2 >= 2N2  <=> 4s sqrt(Q)/z0 >= 2N2 - 4s^2 - Q/z0^2
    rhs = 2 * N2 - 4 * s * s - F(Q) / (z0 * z0)
    cond_z = rhs <= 0 or (4 * s / z0) ** 2 * Q >= rhs * rhs
    return cond_m and cond_z


def s_slack(s, r, n):
    N2 = 2 * s * s + n * r * r
    w = (r,) * n
    R = Residual(w)
    Q, m = R.Q, R.m
    # h = sqrt(2N2) - 2s;  Q/h = Q (sqrt(2N2) + 2s) / (2N2 - 4s^2)
    den = 2 * N2 - 4 * s * s
    fh = floor_lin(F(-2 * s), F(1), N2)
    fA = max(floor_lin(F(-2 * s + 2 * m), F(1), N2), floor_lin(F(Q * 2 * s, den), F(Q, den), N2))
    fB = max(floor_lin(F(-2 * s + 2 * m), F(1), N2),
             floor_lin(F(Q * 2 * s, den) - s, F(Q, den) + F(1, 2), N2))
    fC = max(floor_lin(F(-2 * s + 4 * m), F(1), N2), floor_lin(F(4 * Q * s, den), F(2 * Q, den), N2))
    p = R.total - R.tail(fh)
    return F(p - R.tail(fA) - R.tail(fB) - R.tail(fC), R.total), F(p, R.total)


def main():
    pairs = [(F(9, 10), F(313, 100)), (F(1, 2), F(3))]
    examples = [(65, 12, 13), (64, 11, 13), (70, 13, 14), (100, 10, 40), (200, 8, 300), (60, 13, 13)]
    for (s, r, n) in examples:
        flags = [in_regime(s, r, n, c, z0) for c, z0 in pairs]
        st, inc, tot = poly.hit_counts((s, s) + (r,) * n)
        sl, p = s_slack(s, r, n)
        N = (2 * s * s + n * r * r) ** 0.5
        print("(%d,%d,%d^%d) a_max=%.4f in (9/10,3.13): %s in (1/2,3): %s  Pr(S>sqrt2)=%s (%.5f)  S slack=%s (p=%s)"
              % (s, s, r, n, s / N, flags[0], flags[1], F(st, tot), st / tot, sl, p))
        assert st * 8 <= tot


if __name__ == "__main__":
    main()
