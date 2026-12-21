"""Auditor B3: exact-rational recomputation of every constant in T3's proof
(memos/external_round3.md lines 2249-2431). Exponentials enclosed rigorously by
src.audB3_exact.exp_enc (Taylor + remainder, outward rounding). Every assert is
a rigorous rational inequality. Prints PASS/FAIL per item.
"""
from fractions import Fraction as Fr
from math import comb
from src.audB3_exact import exp_enc, integral_upper, integral_lower

up = lambda q: exp_enc(Fr(q))[1]
lo = lambda q: exp_enc(Fr(q))[0]
results = []


def rep(name, ok, info=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name, info)


# ---- case v >= 10 ----
rep("e^{2/v} <= 5/4 at v=10 (so ve^{2/v} <= 5v/4 for v>=10)", up(Fr(1, 5)) <= Fr(5, 4))
rep("e^5 > 141", lo(5) > 141)
rep("e^{-5}(1+9*10/4) < 1/6", up(-5) * (1 + Fr(90, 4)) < Fr(1, 6))
# decreasing: d/dv [e^{-v/2}(1+9v/4)] = e^{-v/2}(9/4 - 1/2 - 9v/8) < 0 for v > 14/9
rep("monotone: 9/4 - 1/2 - 9*10/8 < 0", Fr(9, 4) - Fr(1, 2) - Fr(90, 8) < 0)
c = Fr(1, 6)
rep("2*C*(1+e^{-1/2}+e^{-n}) <= 1 at worst n=0", 2 * c * (1 + up(Fr(-1, 2)) + 1) <= 1)
rep("1+e^{-2} < sqrt2  (square)", (1 + up(-2)) ** 2 < 2)
okB = all(comb(2 * r, r) >= 2 ** r for r in range(0, 200))
rep("B_{2r}=C(2r,r) >= 2^r (r<200; also by induction ratio 2(2r+1)/(r+1)>=2)", okB)

# ---- row 2: v >= 7/2, D = 3/2 ----
rep("e^{4/7} < 9/5", up(Fr(4, 7)) < Fr(9, 5))
rep("e^{1/7} < 7/6", up(Fr(1, 7)) < Fr(7, 6))
v = Fr(7, 2)
for eta, bound in ((0, Fr(3)), (1, Fr(31, 8))):
    K = up(Fr((1 + eta) ** 2) / (2 * v))
    val = up(-Fr(3, 8) * v) * (1 + v + v * Fr(3, 2) * K)
    rep(f"row2 C_{eta}(3/2,7/2) <= {bound}", val <= bound, f"value<= {float(val):.6f}")
    # monotone for v >= 7/2: K(v) decreasing; with K frozen, derivative sign
    # (1+3K/2)(1-3v/8) - 3/8 < 0 for v >= 7/2
    rep(f"row2 monotone eta={eta}", (1 + Fr(3, 2) * K) * (1 - Fr(3, 8) * v) - Fr(3, 8) < 0)

# ---- row 1: I table ----
M = {0: [Fr(13, 2), Fr(41, 10), Fr(29, 10), Fr(11, 5), Fr(9, 5), Fr(3, 2), Fr(13, 10), Fr(6, 5)],
     1: [Fr(28), Fr(151, 10), Fr(9), Fr(59, 10), Fr(21, 5), Fr(16, 5), Fr(13, 5), Fr(11, 5)]}
for eta in (0, 1):
    for i in range(8):
        v = Fr(i, 2)
        fj = [up(Fr((1 + eta) * j, 3) - v * j * j / 18) for j in range(7)]
        quad = up(v / 72) / 6 * (fj[0] + 2 * sum(fj[1:6]) + fj[6])
        tru_hi = integral_upper(eta, 2, v, 600)
        tru_lo = integral_lower(eta, 2, v, 600)
        rep(f"I_{eta}({i}/2) quad bound <= {M[eta][i]}", quad <= M[eta][i],
            f"quad<= {float(quad):.5f}, true in [{float(tru_lo):.5f},{float(tru_hi):.5f}]")
# chord deviation: max over interval of length h of (concave quadratic - chord) = (v/2) h^2/4
rep("chord deviation v/72 for h=1/3", Fr(1, 2) * Fr(1, 9) / 4 == Fr(1, 72))
# Bernstein maxima
for eta, cap in ((0, Fr(9)), (1, Fr(61, 5))):
    mx = Fr(0)
    for i in range(7):
        Mi, Mj = M[eta][i], M[eta][i + 1]
        b0 = 1 + Fr(i) * (1 + Mi) / 2
        b1 = 1 + (Fr(i + 1) * (1 + Mi) + Fr(i) * (1 + Mj)) / 4
        b2 = 1 + Fr(i + 1) * (1 + Mj) / 2
        # independent derivation: v(1+l(v)) with v=(i+s)/2, l linear M_i->M_j
        c0 = Fr(i, 2) * (1 + Mi)
        c1 = (Fr(i, 2) * (1 + Mj) + Fr(i + 1, 2) * (1 + Mi)) / 2
        c2 = Fr(i + 1, 2) * (1 + Mj)
        assert (b0, b1, b2) == (1 + c0, 1 + c1, 1 + c2)
        mx = max(mx, b0, b1, b2)
    rep(f"row1 Bernstein max for eta={eta} <= {cap}", mx <= cap, f"max={mx}={float(mx):.4f}")

# ---- (28) brackets ----
rep("e^{-4} <= 1/54", up(-4) <= Fr(1, 54))
rep("e^{-3} <= 1/20", up(-3) <= Fr(1, 20))
rep("1+e^{-1} <= 11/8", 1 + up(-1) <= Fr(11, 8))
rep("1+e^{-3/4} <= 3/2", 1 + up(Fr(-3, 4)) <= Fr(3, 2))
rep("e^{-6} <= 1/400", up(-6) <= Fr(1, 400))
rep("e^{-9/2} <= 1/80", up(Fr(-9, 2)) <= Fr(1, 80))
rep("e^{-8} <= 1/2000", up(-8) <= Fr(1, 2000))
rep("e^{-15/2} <= 1/1000", up(Fr(-15, 2)) <= Fr(1, 1000))
a, b = Fr(55, 54), Fr(21, 20)
br = {
    "n=3,D=2": 4 + Fr(122, 5) * (Fr(11, 8) * (a ** 3 - 1) + a ** 3 / 400),
    "n=3,D=3/2": 4 + Fr(31, 4) * (Fr(3, 2) * (b ** 3 - 1) + b ** 3 / 80),
    "n=4,D=2": 4 + 18 * (Fr(11, 8) * (a ** 4 - 1) + a ** 4 / 2000),
    "n=4,D=3/2": 4 + 6 * (Fr(3, 2) * (b ** 4 - 1) + b ** 4 / 400),
}
for k, val in br.items():
    rep(f"bracket {k} < 6", val < 6, f"{float(val):.5f}")
# direct (unrounded) bracket with rigorous exps, as an independent cross-check
for n, D, C2 in ((3, Fr(2), Fr(122, 5)), (3, Fr(3, 2), Fr(31, 4)), (4, Fr(2), Fr(18)), (4, Fr(3, 2), Fr(6))):
    q = up(-2 * D)
    val = 4 + C2 * (((1 + q) ** n - 1) * (1 + up(-D / 2)) + (1 + q) ** n * up(-n * D))
    rep(f"direct bracket n={n},D={D} < B_n=6", val < 6, f"{float(val):.5f}")
G = lambda n: 4 + Fr(122, 5) * (Fr(3, 2) * (b ** n - 1) + b ** n / 1000)
rep("G_5 < G_6 < 20", G(5) < G(6) < 20, f"G5={float(G(5)):.4f} G6={float(G(6)):.4f}")
rep("B_5 = B_6 = 20, B_3 = B_4 = 6",
    2 * comb(5, 3) == 20 == comb(6, 3) and 2 * comb(3, 2) == 6 == comb(4, 2))
# G_{n+2} < 2 G_n  <=>  4 + A[k b^n (2 - b^2) - 3/2] > 0, A=122/5, k=3/2+1/1000; increasing in n
A, kk = Fr(122, 5), Fr(3, 2) + Fr(1, 1000)
rep("G_{n+2} < 2G_n for n>=5 (n=5 suffices, expression increasing)",
    4 + A * (kk * b ** 5 * (2 - b * b) - Fr(3, 2)) > 0 and 2 - b * b > 0)
rep("G_{n+2}<2G_n direct n=5..60", all(G(n + 2) < 2 * G(n) for n in range(5, 61)))
rep("G_n < B_n direct n=5..200",
    all(G(n) < comb(2 * ((n + 1) // 2), (n + 1) // 2) for n in range(5, 201)))
# 2C caps used in G_n cover both rows and both parities
rep("2C caps: max(122/5,18,31/4,6) = 122/5", max(Fr(122, 5), Fr(18), Fr(31, 4), Fr(6)) == Fr(122, 5))
# Taylor enclosure in the document: remainder bound for 0<=t<=8
t = Fr(8)
s20 = sum(t ** i / Fr(__import__("math").factorial(i)) for i in range(21))
rem = t ** 21 / (Fr(__import__("math").factorial(21)) * (1 - t / 22))
rep("doc Taylor enclosure at t=8 brackets e^8", s20 <= lo(8) and up(8) <= s20 + rem)
print("ALL PASS" if all(results) else "SOME FAIL", len(results))
