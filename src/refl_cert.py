"""Route (i): exact-rational certificate of the final numeric comparison.

For a residual with Q > 0, m <= c h (0 <= c < 1) and z = sqrt(Q)/h:
  Lemma 3 (covering + Chebyshev):  p > 3(1-c) / (4(2z + 2 - 3c))         (all z > 0)
  Lemma 4 (bathtub):               z^2 >= g_c(p),  g_c as in src/refl_check.py
  Lemma 5 (Hoeffding):             H(A)+H(B)+H(C) <= T(z) := 2e^{-z^2/2} + 2e^{-(z+1/(2z))^2/2} + 2e^{-2z^2}
                                   <= T0(z) := 2e^{-z^2/2}(1+e^{-1/2}) + 2e^{-2z^2}.
Tail regime (Lemma 6): (2z+2-3c) T0(z) is decreasing on z >= 3/2, so if Z >= 3/2 and
  4 (2Z+2-3c) T0(Z) <= 3(1-c)   then S holds for every z >= Z.
Grid regime (Lemma 7): T is decreasing on z >= 1/sqrt2 and the bathtub bound p_*(z) is
  decreasing in z; for consecutive grid points z_i < z_{i+1} it suffices that
  g_c(Tbar(z_i)) >= z_{i+1}^2 with Tbar(z_i) >= T(z_i).
Exponentials: e^{-x} <= 1 / sum_{k<=N} x^k/k!  (x >= 0), rounded UP to denominator 10^40.

Run:  python3 -m src.refl_cert
"""
import hashlib
import sys
from fractions import Fraction as F

from src.refl_check import g_c

DEN = 10 ** 40


def expneg_up(x, N=60):
    """rational upper bound for e^{-x}, x >= 0 rational."""
    s, t = F(0), F(1)
    for k in range(N + 1):
        s += t
        t = t * x / (k + 1)
    u = 1 / s
    return F(-((-u.numerator * DEN) // u.denominator), DEN)  # ceil to DEN


E_HALF = expneg_up(F(1, 2))


def Tbar(z):
    b = z + 1 / (2 * z)
    return 2 * (expneg_up(z * z / 2) + expneg_up(b * b / 2) + expneg_up(2 * z * z))


def T0bar(z):
    return 2 * expneg_up(z * z / 2) * (1 + E_HALF) + 2 * expneg_up(2 * z * z)


def tail_ok(c, Z):
    return Z >= F(3, 2) and 4 * (2 * Z + 2 - 3 * c) * T0bar(Z) <= 3 * (1 - c)


def smallest_tail_Z(c, step=F(1, 100)):
    Z = F(3, 2)
    while not tail_ok(c, Z):
        Z += step
    return Z


def grid_ok(c, z0, Z, dz):
    z = z0
    worst = None
    while z < Z:
        z1 = min(z + dz, Z)
        g = g_c(c, Tbar(z))
        if g < z1 * z1:
            return False, z, worst
        r = g / (z1 * z1)
        worst = r if worst is None else min(worst, r)
        z = z1
    return True, None, worst


def main():
    H = hashlib.sha256()
    print("hand check (c, z0) = (1/2, 3): 4(2z0+2-3c)T0bar(z0) =", float(4 * F(13, 2) * T0bar(F(3))),
          "<= 3(1-c) = 1.5 :", tail_ok(F(1, 2), F(3)))
    cs = [F(1, 100), F(1, 10), F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4), F(9, 10), F(99, 100)]
    dz = F(1, 1000)
    print("c | Z (tail lemma, grid 1/100) | z0 certified (grid 1/100 search, mesh 1/1000) | min g/z^2")
    for c in cs:
        Z = smallest_tail_Z(c)
        # search smallest z0 (multiple of 1/100) such that grid passes on [z0, Z]
        z0 = Z
        best = (Z, None)
        wmin = None
        while z0 - F(1, 100) >= 1:
            cand = z0 - F(1, 100)
            ok, _, worst = grid_ok(c, cand, z0, dz)     # segment [cand, z0]
            if not ok:
                break
            wmin = worst if wmin is None else min(wmin, worst)
            z0 = cand
            best = (z0, wmin)
        line = "%s | %s (%.2f) | %s (%.2f) | %s" % (c, Z, float(Z), best[0], float(best[0]),
                                                   None if best[1] is None else "%.6f" % float(best[1]))
        print(line)
        H.update((line + "\n").encode())
    print("digest", H.hexdigest())


if __name__ == "__main__":
    sys.exit(main())
