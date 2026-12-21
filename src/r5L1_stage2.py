"""Reviewer L1 stage 2: independent rigorous checks of the author's T10 numerics
(external_round3 lines 2345-2431): the M_i table, Bernstein maxima, row-2 bound, n=3,4 table, G_5, G_6."""
from fractions import Fraction as Fr
from src.r5L1_iv import exp_hi, exp_lo
from src.r5L1_t10 import I_up

M = {0: [Fr(13, 2), Fr(41, 10), Fr(29, 10), Fr(11, 5), Fr(9, 5), Fr(3, 2), Fr(13, 10), Fr(6, 5)],
     1: [Fr(28), Fr(151, 10), Fr(9), Fr(59, 10), Fr(21, 5), Fr(16, 5), Fr(13, 5), Fr(11, 5)]}
ok = True
for eta in (0, 1):
    for i, Mi in enumerate(M[eta]):
        up = I_up(Fr(2), eta, Fr(i, 2), 800)
        good = up <= Mi
        ok &= good
        print(f"I_{eta}({i}/2) <= {float(up):.5f} (rigorous) vs author M={Mi}={float(Mi)} -> {'OK' if good else 'NOT CONFIRMED'}")
    bmax = Fr(0)
    for i in range(7):
        A, B = 1 + M[eta][i], 1 + M[eta][i + 1]
        co = [1 + i * A / 2, 1 + ((i + 1) * A + i * B) / 4, 1 + (i + 1) * B / 2]
        bmax = max(bmax, max(co))
    print(f"eta={eta}: author's Bernstein max over [0,7/2] = {bmax} = {float(bmax)}")
# row 2 at v=7/2
for eta, tgt in ((0, Fr(3)), (1, Fr(31, 8))):
    v = Fr(7, 2)
    b = exp_hi(-3 * v / 8) * (1 + v + v * Fr(3, 2) * exp_hi(Fr((1 + eta) ** 2) / (2 * v)))
    print(f"row2 eta={eta} at v=7/2: author-route bound {float(b):.5f} <= {tgt}: {b <= tgt}")
    ok &= b <= tgt
print("exp facts:", exp_hi(Fr(4, 7)) < Fr(9, 5), exp_hi(Fr(1, 7)) < Fr(7, 6), exp_lo(5) > 141,
      exp_hi(-4) < Fr(1, 54), exp_hi(-1) < Fr(3, 8), exp_hi(-6) < Fr(1, 400), exp_hi(-8) < Fr(1, 2000),
      exp_hi(-3) < Fr(1, 20), exp_hi(Fr(-3, 4)) < Fr(1, 2), exp_hi(Fr(-9, 2)) < Fr(1, 80), exp_hi(Fr(-15, 2)) < Fr(1, 1000),
      exp_hi(Fr(1, 5)) < Fr(5, 4))
r = Fr(55, 54); s = Fr(21, 20)
tab = [4 + Fr(122, 5) * (Fr(11, 8) * (r ** 3 - 1) + r ** 3 / 400),
       4 + Fr(31, 4) * (Fr(3, 2) * (s ** 3 - 1) + s ** 3 / 80),
       4 + 18 * (Fr(11, 8) * (r ** 4 - 1) + r ** 4 / 2000),
       4 + 6 * (Fr(3, 2) * (s ** 4 - 1) + s ** 4 / 400)]
print("author n=3,4 table:", [float(x) for x in tab], all(x < 6 for x in tab))
G = lambda n: 4 + Fr(122, 5) * (Fr(3, 2) * (s ** n - 1) + s ** n / 1000)
print("G5, G6:", float(G(5)), float(G(6)), G(5) < 20 and G(6) < 20)
print("ALL OK" if ok else "SOME AUTHOR ENTRY NOT CONFIRMED")
