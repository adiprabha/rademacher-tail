"""Auditor C2: exact checks of the analytic constants in external Theorem 2 (sections 6.2, 6.4, 6.5).
Irrational square roots handled by squaring (all quantities positive) -> pure Fraction arithmetic."""
from fractions import Fraction as F
import math
ok = []
def chk(name, cond): ok.append((name, bool(cond))); print(("PASS " if cond else "FAIL ") + name)

def first_cond(rho, lam, N, j, a, b, eta2):
    # corrected form (auditor): rho - lam*j/(2N sqrt(ab)) >= eta  <=>  x := lam j/(2N) ; need rho - x/sqrt(ab) >= sqrt(eta2)
    # sufficient exact test: with r = rho - sqrt(eta2) > 0 required: r^2 * a b >= x^2  and rho^2 >= eta2
    x = F(lam * j, 2 * N)
    # need rho - x/sqrt(ab) >= sqrt(eta2): equivalently (rho - x/sqrt(ab))^2 >= eta2 with rho > x/sqrt(ab)
    # lower bound sqrt(ab) from below by rational s0 with s0^2 <= ab
    s0 = F(math.isqrt(int(a * b * 10**12)), 10**6)
    assert s0 * s0 <= a * b
    lhs = rho - x / s0
    return lhs > 0 and lhs * lhs >= eta2
def stated_first(rho, lam, N, j, a, b, eta2):
    x = F(lam * j, 2 * N); s0 = F(math.isqrt(int(a * b * 10**12)), 10**6)
    lhs = (1 - x / s0) * rho
    return lhs > 0 and lhs * lhs >= eta2

# 6.2: lambda=1, N=20, rho=1200/1201, eta^2=8/9, beta=1; (a_j,b_j) for j=2,3,4
for j, a, b in [(2, 1, 1), (3, 2, 2), (4, 2, 4)]:
    chk("6.2 j=%d corrected first cond" % j, first_cond(F(1200, 1201), 1, 20, j, a, b, F(8, 9)))
    chk("6.2 j=%d stated first cond" % j, stated_first(F(1200, 1201), 1, 20, j, a, b, F(8, 9)))
    chk("6.2 j=%d 9eta^2 beta b^2 >= 4(j-1)^3" % j, 9 * F(8, 9) * 1 * b * b >= 4 * (j - 1) ** 3)
    chk("6.2 j=%d 9eta^2 a b >= j^3" % j, 9 * F(8, 9) * a * b >= j ** 3)
chk("6.2 (1140/1201)^2 > 8/9", F(1140, 1201) ** 2 > F(8, 9))
chk("6.2 rho: 400/(400+1/3) = 1200/1201", F(400) / (400 + F(1, 3)) == F(1200, 1201))
# j=1, 1<=s<3, L>=20: 2 s^2/(3L) < 1
chk("6.2 j=1: 2*9/(3*20) < 1", F(18, 60) < 1)
# 6.5: lambda=3, N=21, rho=1200/1201, eta=7/8, beta=4
for j, (a, b) in zip(range(2, 8), [(2, 1), (2, 2), (4, 3), (6, 4), (8, 5), (12, 6)]):
    e2 = F(49, 64)
    chk("6.5 j=%d corrected first" % j, first_cond(F(1200, 1201), 3, 21, j, a, b, e2))
    chk("6.5 j=%d second" % j, 9 * e2 * 4 * b * b >= 4 * (j - 1) ** 3)
    chk("6.5 j=%d third" % j, 9 * e2 * a * b >= j ** 3)
chk("6.5 rho at k=441: 441/(441+1/3) >= 1200/1201", F(441) / (441 + F(1, 3)) >= F(1200, 1201))
chk("6.5 j=1 1<=h<=2: 8*4/63 < 1", F(32, 63) < 1)
# 2h-3 > 8h^2/63 on [2,5]: concave difference, check endpoints
chk("6.5 j=1 2h-3>8h^2/63 at h=2,5", (1 > F(32, 63)) and (7 > F(200, 63)))
# 6.4 constants
r7 = F(1, 7)
chk("6.4 B3(rho=1/7) < 16/15", (2 + r7) * (1 + r7) ** 3 / 3 < F(16, 15))
chk("6.4 B4(rho=1/7) < 5/4", (2 + r7) * (1 + r7) ** 4 / 3 < F(5, 4))
chk("6.4 e^-2 < 1/7  <=> e^2 > 7 (series to deg 6 > 7)", sum(F(2 ** n, math.factorial(n)) for n in range(7)) > 7)
chk("6.4 m=2: (1+1/7)^2 (8/7) = 64*8/343 and (1+1/7)^2 = 64*7/343",
    (1 + r7) ** 2 * (1 + r7) == F(64 * 8, 343) and (1 + r7) ** 2 == F(64 * 7, 343))
chk("6.4 (4/9)(1201/1200)(20/17)^2 < 5/8", F(4, 9) * F(1201, 1200) * F(20, 17) ** 2 < F(5, 8))
chk("6.4 (16/15)(5/8) = 2/3", F(16, 15) * F(5, 8) == F(2, 3))
chk("6.4 (5/4)(5/16) = 25/64", F(5, 4) * F(5, 16) == F(25, 64))
k = 400; L2 = k + F(1, 3)
chk("6.4 1/(sqrt3 L) >= 32/(3k) at k=400 (squared: 9k^2 >= 3072 L^2)", 9 * k * k >= 3 * 1024 * L2)
g2 = F(400, 1201)
chk("6.4 (5/4)gamma > 2/3", F(25, 16) * g2 > F(4, 9))
chk("6.4 (3/4)gamma > 25/64", F(9, 16) * g2 > F(625, 4096))
chk("6.4 e^3.9 > 40 via series deg 6", sum(F(39, 10) ** n / math.factorial(n) for n in range(7)) > 40)
r40 = F(1, 40)
chk("6.4 B3(1/40) < 3/4", (2 + r40) * (1 + r40) ** 3 / 3 < F(3, 4))
chk("6.4 B4(1/40) < 4/5", (2 + r40) * (1 + r40) ** 4 / 3 < F(4, 5))
chk("6.4 1-(4/9)(1201/1200)(20/37)^2 > 3/4", 1 - F(4, 9) * F(1201, 1200) * F(20, 37) ** 2 > F(3, 4))
chk("6.4 (19/20)gamma > 2/5", F(361, 400) * g2 > F(4, 25))
chk("6.4 (2/9)(1201/1200)(20/19)^2 < 1/4", F(2, 9) * F(1201, 1200) * F(20, 19) ** 2 < F(1, 4))
c = F(19, 20)
# 2 c^{3/2} > (16/9)(1201/1200)  <=> 4 c^3 > ((16/9)(1201/1200))^2
chk("6.4 2c^(3/2) > (16/9)(1201/1200)", 4 * c ** 3 > (F(16, 9) * F(1201, 1200)) ** 2)
# min_y (c+y^2/2)^2/y = (16/9) c^2 / sqrt(2c/3) >= 2 c^{3/2}  <=>  (16/9)^2 c^4 /(2c/3) >= 4 c^3
chk("6.4 min (c+y^2/2)^2/y >= 2c^(3/2)", (F(16, 9)) ** 2 * c ** 4 / (2 * c / 3) >= 4 * c ** 3)
# y>=1 case: Q(Z') <= (2/9)(L^2)/(sqrt(2k)-1)^2 < 1/8 at k=400 (sqrt(800) > 28.28)
s800 = F(2828, 100); assert s800 ** 2 <= 800
chk("6.4 y>=1: (2/9)(400+1/3)/(28.28-1)^2 < 1/8", F(2, 9) * L2 / (s800 - 1) ** 2 < F(1, 8))
for name, req, cen2 in [("1<h<8", F(96, 343), g2 / 4), ("8<=h<15", F(152, 343), F(49, 64) * g2), ("h>=15", F(184, 343), F(196, 225) * g2)]:
    chk("6.4 m=2 table %s: central^2 > required^2" % name, cen2 > req * req)
chk("6.4 table rows: 240*(8/20)/343=96/343; (64/343)(2*3/4+7/8)=152/343; (64/343)(2+7/8)=184/343",
    F(240, 343) * F(8, 20) == F(96, 343) and F(64, 343) * (2 * F(3, 4) + F(7, 8)) == F(152, 343) and F(64, 343) * (2 + F(7, 8)) == F(184, 343))
print("ALL PASS" if all(v for _, v in ok) else "SOME FAIL", len(ok))
