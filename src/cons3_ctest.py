"""Cross-check the C counter src/c/cons3_enum.c against src.cons_lib.count_dist
(pure-Python dict DP) on full enumerations of small ranges: number of lists,
number of equality cases (8c = 2^n), disproofs, and the top near-miss ratio.
Usage: python3 -m src.cons3_ctest BIN"""
import subprocess
import sys
from fractions import Fraction
from itertools import combinations_with_replacement

from src.cons_lib import count_dist


def py_stats(V, lmin, lmax, prefix):
    nl = neq = nd = 0
    best = Fraction(0)
    for l in range(lmin, lmax + 1):
        for t in combinations_with_replacement(sorted(V, reverse=True), l):
            w = list(prefix) + list(t)
            n = len(w)
            nl += 1
            if n < 3:
                continue
            c = count_dist(w)
            r = Fraction(c, 2 ** (n - 3))
            if r > 1:
                nd += 1
            elif r == 1:
                neq += 1
            else:
                best = max(best, r)
    return nl, neq, nd, best


def c_stats(binp, V, lmin, lmax, prefix):
    proc = subprocess.run([binp, ",".join(map(str, V)), str(lmin), str(lmax), "0"],
                         input=" ".join(map(str, prefix)) + "\n", capture_output=True, text=True)
    assert proc.returncode == 0, proc.returncode
    out = proc.stdout
    summ = [l for l in out.splitlines() if l.startswith("SUMMARY")][0]
    f = dict(x.split("=") for x in summ.split()[1:])
    near = [l for l in out.splitlines() if l.startswith("NEAR")]
    best = Fraction(0)
    if near:
        p = dict(x.split("=") for x in near[0].split()[1:6])
        best = Fraction(int(p["c"]), int(p["2^(n-3)"]))
    return int(f["lists"]), int(f["equality"]), int(f["disproofs"]), best


if __name__ == "__main__":
    b = sys.argv[1]
    cases = [([1, 2, 3, 4, 5, 6, 7], 1, 9, []), ([1, 2, 3, 5, 8], 0, 8, [13, 12]),
             ([1, 2], 1, 12, [9, 9, 9]), ([3, 4, 6, 7, 10], 1, 6, [20, 17, 11]),
             ([1, 2, 3], 2, 11, [40, 40]), (list(range(1, 151)), 2, 2, [7, 5, 5, 3, 1]),
             (list(range(1, 81)), 3, 3, [2, 2, 1, 1])]
    allok = True
    for V, lo, hi, pre in cases:
        a, c = py_stats(V, lo, hi, pre), c_stats(b, V, lo, hi, pre)
        ok = a == c
        allok &= ok
        print("V=%s len %d..%d prefix=%s  python=%s  C=%s  %s" % (V, lo, hi, pre, a, c, "OK" if ok else "MISMATCH"))
    print("ALL_OK" if allok else "FAIL")
