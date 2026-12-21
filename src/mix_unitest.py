"""Test: is R + c*m*V symmetric unimodal for Rademacher sums R with max step m?
Exhaustive over nonincreasing integer lists (entries <= E, length <= n). Exact integer counts.
usage: python3 -m src.mix_unitest E n c_num c_den [maxprint]
"""
import sys
import itertools
from src import mix_core


def lists(E, n):
    for L in range(1, n + 1):
        for comb in itertools.combinations_with_replacement(range(E, 0, -1), L):
            yield comb


def main():
    E, n, cn, cd = (int(a) for a in sys.argv[1:5])
    maxprint = int(sys.argv[5]) if len(sys.argv) > 5 else 10
    tot = bad = 0
    shown = 0
    for w in lists(E, n):
        tot += 1
        v = mix_core.smoothed_unimodal(w, cn, cd)
        if v is not None:
            bad += 1
            if shown < maxprint:
                print("NOT unimodal:", w, "x_lo,cnt_lo,x_hi,cnt_hi =", v, "of 2^%d" % len(w))
                shown += 1
    print("c = %d/%d entries<=%d len<=%d: %d lists, %d not unimodal" % (cn, cd, E, n, tot, bad))


if __name__ == "__main__":
    main()
