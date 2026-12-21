"""Auditor A4b, Stage 1: second, Sturm-free proof of the polynomial inequalities for my own
minorant, by adaptive Bernstein subdivision (exact rationals).

    python3 -m src.audA4b_own2
"""
from fractions import Fraction as F
from src.audA4b_lib import cheb_to_mono, bern_certify, bernstein_coeffs, dec
from src.audA4b_own import C, SCALE


def main():
    P = [c / SCALE for c in cheb_to_mono(C)]
    n1 = bern_certify(P, F(-1), F(0), F(0))
    print("P < 0 on [-1, 0]: proved with", n1, "Bernstein pieces")
    n2 = bern_certify(P, F(0), F(1), F(1))
    print("P < 1 on [0, 1]:  proved with", n2, "Bernstein pieces")
    for (a, b) in ((F(-1), F(0)), (F(0), F(1))):
        print("  single-piece Bernstein max on [%s,%s] = %s" % (a, b, dec(max(bernstein_coeffs(P, a, b)))))
    print("CERTIFIED (exact rationals, no Sturm): P <= 1[z>0] on [-1,1] with strict margins")


if __name__ == "__main__":
    main()
