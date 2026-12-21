"""Duality memo checks (k=1 conditioning).  Run: python3 -m src.dual_k1

A. Identity: for integer w with top weight w0, strict hits H satisfy
   2H = c1 + c2, c1 = #{residual patterns r : |r| > sqrt2*N - w0},
   c2 = #{r : |r| > sqrt2*N + w0}, N^2 = sum w^2 (exact integer tests).
B. Certificate region 9*w0^2 >= 8*N^2  =>  H/2^n <= 1/8 (checked on range).
C. Tight family (x,y,y): H/8 == 1/8 iff x < 4y, else 0  (x,y in 1..40).
D. Fake law for a=3/5 verified exactly.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

from src import enum as sign_enum


def gt_sqrt2N_minus(v, w0, n2):      # v > sqrt(2 n2) - w0 ; v >= 0, w0 > 0
    return (v + w0) ** 2 > 2 * n2


def gt_sqrt2N_plus(v, w0, n2):       # v > sqrt(2 n2) + w0
    return v > w0 and (v - w0) ** 2 > 2 * n2


def part_a_b():
    checked = cert = 0
    for n in range(1, 9):
        for w in combinations_with_replacement(range(6, 0, -1), n):
            w0, rest = w[0], w[1:]
            n2 = sum(x * x for x in w)
            h, _, tot = sign_enum.hit_counts(w)
            c1 = c2 = 0
            for s in product((1, -1), repeat=len(rest)):
                r = abs(sum(a * b for a, b in zip(s, rest)))
                c1 += gt_sqrt2N_minus(r, w0, n2)
                c2 += gt_sqrt2N_plus(r, w0, n2)
            assert 2 * h == c1 + c2, (w, h, c1, c2)
            checked += 1
            if 9 * w0 * w0 >= 8 * n2:
                cert += 1
                assert 8 * h <= tot, w
    print("A identity 2H=c1+c2 holds on", checked, "lists (entries 1..6, n 1..8)")
    print("B region 9w0^2>=8N^2: H/2^n<=1/8 on", cert, "lists")


def part_c():
    bad = 0
    for x in range(1, 41):
        for y in range(1, 41):
            h, _, tot = sign_enum.hit_counts((x, y, y))
            expect = 1 if x < 4 * y else 0
            bad += (h != expect)
    print("C tight family (x,y,y), x,y in 1..40: mismatches =", bad)


def part_d():
    a = F(3, 5)
    s2 = 1 - a * a                       # 16/25
    sig = F(4, 5)
    assert sig * sig == s2
    law = {F(0): F(1, 4), F(7, 10): F(1, 4), F(9, 10): F(15, 32), F(21, 10): F(1, 32)}  # law of |R|
    assert sum(law.values()) == 1
    m2 = sum(p * r * r for r, p in law.items())
    m4 = sum(p * r ** 4 for r, p in law.items())
    # P(|R|>u) with u1 = sqrt2 - a, u2 = sqrt2 + a  (exact via squaring)
    p1 = sum(p for r, p in law.items() if (r + a) ** 2 > 2)
    p2 = sum(p for r, p in law.items() if r > a and (r - a) ** 2 > 2)
    tom = sum(p for r, p in law.items() if r > sig)          # P(|R| > sigma)
    tail = sum(p for r, p in law.items() if r * r > 2 * s2)  # P(|R| > sqrt2 sigma)
    atoms = sorted(set(law) | {-r for r in law})
    gap = max(b - c for c, b in zip(atoms, atoms[1:]))
    pS = (p1 + p2) / 4
    print("D fake law a=3/5: E R^2 =", m2, "(need", s2, ") E R^4 =", m4, "<= 3s^4 =", 3 * s2 * s2)
    print("  P(|R|>sigma) =", tom, "<= 1/2 ; P(|R|>sqrt2 sigma) =", tail, "<= 1/4 ; max atom gap =", gap, "<= 2a =", 2 * a)
    print("  P(|R|>u1) =", p1, " P(|R|>u2) =", p2, " => fake P(S>sqrt2) =", pS, "> 1/8 :", pS > F(1, 8))
    assert m2 == s2 and m4 <= 3 * s2 * s2 and tom <= F(1, 2) and tail <= F(1, 4) and gap <= 2 * a and pS > F(1, 8)


if __name__ == "__main__":
    part_a_b()
    part_c()
    part_d()
