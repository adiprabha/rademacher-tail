"""Director spot checks of Phase 1 headline claims (exact arithmetic).
Run: python3 -m src.dir_spot
"""
from fractions import Fraction as F

from src import poly, search

# constructions claim 4: (a, a, 1^m) has strict fraction exactly 1/8 for odd m <= 2a
bad = [(a, m) for a in range(1, 41) for m in range(1, 2 * a + 1, 2)
       if poly.fractions([a, a] + [1] * m)[0] != F(1, 8)]
print("(a,a,1^m), a<=40, odd m<=2a: failures", bad)
print("(a,a,1^(2a+1)) fraction, a=1..6:", [str(poly.fractions([a, a] + [1] * (2 * a + 1))[0]) for a in range(1, 7)])

# constructions near misses
for w in [(12, 12, 12) + (1,) * 8, (361, 299, 32, 32, 32, 31, 31, 30, 30, 29, 29, 29, 28),
          (132, 110) + (11,) * 5 + (10,) * 6, (8, 8, 8) + (1,) * 6]:
    s, _, tot = poly.hit_counts(w)
    print("near miss", w, "8c/2^n =", F(8 * s, tot), "disproof", search.margin(w)[2])

# duality: (x, y, y) gives 1/8 iff x < 4y (x, y in 1..40)
mism = [(x, y) for x in range(1, 41) for y in range(1, 41)
        if (poly.fractions([x, y, y])[0] == F(1, 8)) != (x < 4 * y)]
print("(x,y,y) == 1/8 iff x < 4y: mismatches", mism)

# duality fake law: a = 3/5, |R| in {0, 7/10, 9/10, 21/10} w.p. 1/4, 1/4, 15/32, 1/32
atoms = [(F(0), F(1, 4)), (F(7, 10), F(1, 4)), (F(9, 10), F(15, 32)), (F(21, 10), F(1, 32))]
a = F(3, 5)
print("fake law: total mass", sum(p for _, p in atoms), "E R^2", sum(p * r * r for r, p in atoms),
      "target variance", 1 - a * a)


def tail_gt_sqrt2_minus(r_abs, sign_a):
    # is  sign_a*a + r > sqrt2  for r = +r_abs ?  i.e. r_abs > sqrt2 - sign_a*a  (exact via squares)
    c = r_abs + sign_a * a            # need c > sqrt 2
    return c > 0 and c * c > 2


prob = F(0)
for r, p in atoms:
    for sr in ((1, -1) if r else (1,)):
        pr = p / 2 if r else p
        for sa in (1, -1):
            c = sa * a + sr * r
            if c > 0 and c * c > 2:
                prob += pr / 2
print("fake law: P(a*e + R > sqrt2) =", prob, "> 1/8:", prob > F(1, 8))
