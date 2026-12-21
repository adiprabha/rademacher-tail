"""Classify Rademacher sums of integer weights on their own grid (spacing 2*gcd): LC / UNI / NON.

    python3 -m src.peel_classify WMAX LMAX

All multisets of weights in 1..WMAX with length 1..LMAX. LC = log-concave with no internal
zeros on the grid; UNI = unimodal (masses nonincreasing away from 0, zeros included) but not LC;
NON = not unimodal. Prints counts per (length, class), the smallest examples, and the
classification of the families 1^k, (2^j,1^i), (c,1^k).
"""
import sys
from itertools import combinations_with_replacement
from src import peel_core as P


def main():
    WMAX, LMAX = int(sys.argv[1]), int(sys.argv[2])
    first = {}
    tot = {}
    for L in range(1, LMAX + 1):
        cnt = {'LC': 0, 'UNI': 0, 'NON': 0}
        for ws in combinations_with_replacement(range(WMAX, 0, -1), L):
            c = P.lattice_class(ws)
            cnt[c] += 1
            first.setdefault(c, ws)
        tot[L] = cnt
        print("length", L, cnt, flush=True)
    print("first examples (by length, then lexicographic from large weights):", first)
    # families
    print("1^k LC for k<=40:", all(P.lattice_class((1,) * k) == 'LC' for k in range(1, 41)))
    fam = {}
    for j in range(0, 8):
        for i in range(0, 16):
            if i + j:
                fam[(j, i)] = P.lattice_class((2,) * j + (1,) * i)
    print("(2^j,1^i) classes, j=0..7 rows, i=0..15 cols:")
    for j in range(8):
        print(" j=%d:" % j, " ".join(fam.get((j, i), '-')[0] for i in range(16)))
    print("(c,1^k) classes, c=2..8 rows, k=0..20 cols:")
    for c in range(2, 9):
        print(" c=%d:" % c, " ".join(P.lattice_class((c,) + (1,) * k)[0] for k in range(0, 21)))
    print("(c1,c2,1^k) with c1>=c2>=2, k=0..20: first k from which LC / UNI-or-better:")
    for c1 in range(2, 7):
        for c2 in range(2, c1 + 1):
            cl = [P.lattice_class((c1, c2) + (1,) * k) for k in range(0, 41)]
            fu = next((k for k in range(41) if all(x != 'NON' for x in cl[k:])), None)
            fl = next((k for k in range(41) if all(x == 'LC' for x in cl[k:])), None)
            print(f"  ({c1},{c2},1^k): unimodal for all k>={fu} (k<=40), LC for all k>={fl} (k<=40)")


if __name__ == "__main__":
    main()
