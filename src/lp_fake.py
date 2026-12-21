"""Exact check of the peeled-LP fake law at (x, mu) = (3/2, 1/2), scale h = 1.
R = (1/2) eps + R',  |R'| = 11/20 w.p. 461/840, 31/20 w.p. 379/840 (symmetric signs).
Run: python3 -m src.lp_fake"""
from fractions import Fraction as F
x, mu = F(3, 2), F(1, 2)
lawS = {F(11, 20): F(461, 840), F(31, 20): F(379, 840)}
q = x - mu * mu
lawR = {}
for s, p in lawS.items():
    for r in (s + mu, abs(s - mu)):
        lawR[r] = lawR.get(r, 0) + p / 2
A, B, C = max(1 + 2 * mu, x), max(1 + 2 * mu, x + F(1, 2)), max(1 + 4 * mu, 2 * x)
E2 = sum(p * s * s for s, p in lawS.items()); E4 = sum(p * s ** 4 for s, p in lawS.items())
T2 = sum(p for s, p in lawS.items() if s * s <= q)
T1 = sum(p for r, p in lawR.items() if r * r <= x)
val = sum(p * ((r > A) + (r > B) + (r > C) - (r <= 1)) for r, p in lawR.items())
print("law |R|:", {str(k): str(v) for k, v in sorted(lawR.items())})
print("cutoffs A,B,C =", A, B, C)
print("E s^2 =", E2, "== q =", q, E2 == q)
print("E s^4 =", E4, "<= 3q^2 =", 3 * q * q, E4 <= 3 * q * q)
print("T2: Pr(s <= sqrt q) =", T2, T2 >= F(1, 2))
print("T1: Pr(|R| <= sqrt x) =", T1, T1 >= F(1, 2))
print("value H(A)+H(B)+H(C)-p =", val)
print("violates E s^4 >= 3q^2 - 2 mu^2 q =", 3 * q * q - 2 * mu * mu * q, E4 < 3 * q * q - 2 * mu * mu * q)
