"""Auditor R4-G3a: direct exact enumeration for the worst example found, the integer vector (2,2,1^10) (threshold sqrt(2*18) = 6).

    python3 -m src.r4G3a_worst
"""
from fractions import Fraction as F
from itertools import product


def main():
    w = [2, 2] + [1] * 10
    assert 2 * sum(x * x for x in w) == 36          # threshold^2 = 2 * |w|^2 = 36, threshold = 6 exactly
    ge = gt = 0
    for e in product((1, -1), repeat=len(w)):
        S = sum(a * b for a, b in zip(w, e))
        ge += S >= 6
        gt += S > 6
    n = 2 ** len(w)
    print("vector (2,2,1^10)/sqrt18: h = 2/sqrt18, n = 0, v = 10/4, c_* = 1/sqrt10, s = 2/sqrt10, r = 0")
    print("Pr(S >= sqrt2) =", F(ge, n), " Pr(S > sqrt2) =", F(gt, n), " 8*Pr(S >= sqrt2) =", F(8 * ge, n))
    assert F(gt, n) <= F(1, 8) and F(ge, n) <= F(1, 8)


if __name__ == "__main__":
    main()
