"""Reviewer L2 stage 2: check the author's I_eta(i/2) table (round3 lines 2361-2370) against
rigorous upper bounds of int_0^2 e^{(1+eta)t - v t^2/2} dt, and the Bernstein maxima.
    python3 -m src.r5L2_table
"""
from fractions import Fraction as Fr
from src.r5L2_t10 import integral_bounds
M = {0: [Fr(13,2),Fr(41,10),Fr(29,10),Fr(11,5),Fr(9,5),Fr(3,2),Fr(13,10),Fr(6,5)],
     1: [Fr(28),Fr(151,10),Fr(9),Fr(59,10),Fr(21,5),Fr(16,5),Fr(13,5),Fr(11,5)]}
ok = True
for eta in (0, 1):
    for i in range(8):
        lo, hi = integral_bounds(eta, Fr(i, 2), 2, 400)
        good = hi <= M[eta][i]
        ok &= good
        print(f"eta={eta} v={i}/2: I in [{float(lo):.5f},{float(hi):.5f}] table {M[eta][i]} ok={good}")
    bmax = Fr(0)
    for i in range(7):
        A, B = 1 + M[eta][i], 1 + M[eta][i+1]
        bmax = max(bmax, 1 + i*A/2, 1 + ((i+1)*A + i*B)/4, 1 + (i+1)*B/2)
    print(f"eta={eta}: max Bernstein coefficient = {bmax} = {float(bmax)}")
print("ALL TABLE ENTRIES VALID" if ok else "SOME ENTRY NOT CONFIRMED")
