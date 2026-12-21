"""Auditor X Stage 2: my own exact evaluation of the external tests (2) for section 1 rows
(external memo lines 159-176 and 211-215), and of the finite check of lines 126-145 (my transcription,
not verify_rademacher.py).  usage: python3 -m src.rdA_s2tests rows | finite KMAX"""
import sys
from fractions import Fraction as F
from math import comb, isqrt

RHO = F(1200, 1201)


def t1(A, B, j, lam, n0, eta2):
    # (1 - f) rho > eta, f = lam j /(2 n0 sqrt(AB)); exact: f<1 and (1-f) > eta/rho
    f2 = F(lam * j) ** 2 / (4 * n0 * n0 * A * B)
    if f2 >= 1:
        return False
    y = 1 + f2 - eta2 / RHO ** 2
    return y > 0 and y * y > 4 * f2


def rows():
    allok = True
    P2 = {3: (F(7, 4), 1), 4: (2, 2), 5: (F(13, 4), 3), 6: (4, 4)}
    tab = []
    for j in range(3, 9):
        for U in (2, 1):
            if j <= 6:
                A, B = P2[j]
            elif j == 7:
                A, B = (F(95, 24), 6) if U == 2 else (F(9, 2), 6)
            else:
                A, B = (F(4), 8) if U == 2 else (F(27, 5), 8)
            tab.append(("d>=0", j, U, F(A), F(B), 2, 2, F(8, 9), 1, 21))
    for j, (A, B) in zip(range(2, 8), [(2, 1), (2, 2), (4, 3), (6, 4), (8, 5), (12, 6)]):
        tab.append(("d<0", j, 1, F(A), F(B), 1, 4, F(49, 64), 3, 21))
    for name, j, U, A, B, r, beta, eta2, lam, n0 in tab:
        a = t1(A, B, j, lam, n0, eta2)
        b = 9 * eta2 * beta * B * B >= 4 * (j - r) ** 3
        c = 9 * eta2 * U * A * B >= (j - r + U) ** 3
        print(name, "j", j, "U", U, "A", A, "B", B, "tests", a, b, c)
        allok &= a and b and c
    # also the rows' coefficient claims
    print("95/24 = 4 - 1/24:", F(4) - F(1, 24) == F(95, 24), " 4+6(3/7)^2-3/7 =", 4 + 6 * F(9, 49) - F(3, 7), ">= 9/2:",
          4 + 6 * F(9, 49) - F(3, 7) >= F(9, 2), " 4+8(3/7)^2 =", 4 + 8 * F(9, 49), ">= 27/5:", 4 + 8 * F(9, 49) >= F(27, 5))
    print("ALL ROWS OK" if allok else "SOME ROW FAILS", len(tab), "rows")


def finite(kmax):
    count = 0
    for k in range(1, kmax + 1):
        P = [0]
        for i in range(k + 1):
            P.append(P[-1] + comb(k, i))

        def T(t):
            return P[max(0, (k - t + 1) // 2)]
        for c in range(1, k):
            V = k + c * c
            for q in range(1, k - c):
                z = q + 1
                u = max(q + c, V // z - c)
                v = max(u, (2 * V + z * z) // (2 * z) - c)
                w = max(v, 2 * V // z - c)
                if sum(T(x) + T(x + 2 * c) for x in (q - c, u, v, w)) >= 2 ** k:
                    print("FAIL", k, c, q)
                count += 1
    print("DONE finite kmax", kmax, "count", count)


if __name__ == "__main__":
    if sys.argv[1] == "rows":
        rows()
    else:
        finite(int(sys.argv[2]))
