"""mu*(x-cell): least mu0 on a grid such that the mode-U (or P) cell [x0,x1] x [mu0, mu0+ms] certifies,
uniformly in nu in [0, nu0].  In mode U a certified (x-cell, mu0) is certified for every mu >= mu0
(levels nondecreasing in mu, s2 = x independent of mu).  Exact (src.mix_region.certify_cell).

usage: python3 -m src.mix_mustar MODE nu0 xstep mustep xmax
"""
import sys
from fractions import Fraction as F
from src.mix_region import certify_cell


def main():
    mode, nu0, xs, ms, xmax = sys.argv[1], F(sys.argv[2]), F(sys.argv[3]), F(sys.argv[4]), F(sys.argv[5])
    worst = (F(0), None)
    x0 = F(0)
    rows = []
    while x0 < xmax:
        x1 = x0 + xs
        m0 = F(0)
        found = None
        while m0 < 1:
            if certify_cell(mode, x0, x1, m0, m0 + ms, nu0) is not None:
                found = m0
                break
            m0 += ms
        rows.append((x0, x1, found))
        if found is None or found > worst[0]:
            worst = (found if found is not None else F(1), (x0, x1))
        x0 = x1
    # print compressed: consecutive x-cells with same mu*
    cur = None
    for (a, b, f) in rows:
        if cur and cur[2] == f and cur[1] == a:
            cur[1] = b
        else:
            if cur:
                print("x in [%s,%s]: mu* = %s" % (cur[0], cur[1], cur[2]))
            cur = [a, b, f]
    print("x in [%s,%s]: mu* = %s" % (cur[0], cur[1], cur[2]))
    print("mode %s nu0 %s: max mu* = %s at x-cell %s (None = not certified for mu < 1)" % (mode, nu0, worst[0], worst[1]))


if __name__ == "__main__":
    main()
