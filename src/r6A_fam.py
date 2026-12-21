"""Round 6, analysis worker A: n = 0 family (A, A, 1^(2A+1)) and n = 0, v < 10 maxima.

    python3 -m src.r6A_fam AMAX

For A = 1..AMAX prints the exact tail of (A, A, 1^(2A+1)), its n, whether v >= 10, C0 and T's
(exact, via src.r6A_eq.analyse; Python-int counts when the residual is long).
"""
import sys
from fractions import Fraction

from src.r6A_eq import analyse


def main():
    amax = int(sys.argv[1])
    for A in range(1, amax + 1):
        r = analyse((A, A) + (1,) * (2 * A + 1))
        tail = Fraction(r["tail"], 2 ** r["N"])
        print("A=%d N=%d n=%d v>=10:%s C0/2^(N-2)=%s T=(%d,%d,%d) tail=%s 1/8-tail=%s (%.6f)" % (
            A, r["N"], r["n"], r["v_ge10"], Fraction(r["C0"], 2 ** (r["N"] - 2)),
            r["T2"], r["T3"], r["T4"], tail, Fraction(1, 8) - tail, float(Fraction(1, 8) - tail)))


if __name__ == "__main__":
    main()
