"""Theorem MU / MP support runs (exact).

  python3 -m src.mix_thm Pcells          # mode P: every cell x in [0,20] (1/32), mu in [5/32, 31/32] (1/256), nu0 = 1/32
  python3 -m src.mix_thm family          # members of (K1,K2,c^r,1^k), k >= r(c^2-3), h >= 32, outside P1..P9;
                                         # exact Pr via src.poly, per-vector cert, theorem hypotheses asserted
"""
import sys
from fractions import Fraction as F
from src.mix_region import certify_cell
from src import poly, mix_cert


def pcells():
    nu0 = F(1, 32)
    bad = []
    n = 0
    x0 = F(0)
    while x0 < 20:
        m0 = F(5, 32)
        while m0 < F(31, 32):
            n += 1
            if certify_cell("P", x0, x0 + F(1, 32), m0, m0 + F(1, 256), nu0) is None:
                bad.append((x0, m0))
            m0 += F(1, 256)
        x0 += F(1, 32)
    print("mode P, nu0=1/32: %d cells, %d not certified; first: %s" % (n, len(bad), [(str(a), str(b)) for a, b in bad[:10]]))


def family():
    found = 0
    tested = 0
    for c in (3, 4, 5, 6, 8):
        for r in (2, 3, 4, 6, 8, 12, 16):
            kmin = r * (c * c - 3)
            for k in (kmin, kmin + 1, kmin + 7):
                res = [c] * r + [1] * k
                Q = sum(w * w for w in res)
                for K2 in range(c, 200, 7):
                    for K1 in range(K2, K2 + 60, 13):
                        N2 = K1 * K1 + K2 * K2 + Q
                        if 2 * N2 < (K1 + K2 + 32) ** 2:
                            continue  # need h >= 32
                        v = [K1, K2] + res
                        pp = mix_cert.in_Ppp(v)
                        if pp:
                            continue
                        tested += 1
                        assert mix_cert.lattice_unimodal_law(res)
                        u = mix_cert.mixture_U(v)
                        s, i, tot = poly.hit_counts(v)
                        pr = F(s, tot)
                        assert pr <= F(1, 8), v
                        if found < 25:
                            print("NEW (outside P1..P9 incl. P8): K1=%d K2=%d c=%d r=%d k=%d n=%d  1-8Pr=%.6f  per-vector u=%s"
                                  % (K1, K2, c, r, k, len(v), float(1 - 8 * pr), u))
                        found += 1
                        break
    print("family: %d members outside P1..P9 tested exactly, 0 violations" % tested)


if __name__ == "__main__":
    {"Pcells": pcells, "family": family}[sys.argv[1]]()
