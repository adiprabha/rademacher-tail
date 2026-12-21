"""Independent re-check and classification of logs/cons6_eq_<label>.txt.gz.

    python3 -m src.cons6_check LABEL [LABEL ...]

For each equality line: recompute Pr on the FULL vector with src.poly.hit_counts
(no residual/leader split, no tail table) for a seeded random sample (300 per label)
and with src.enum (full sign enumeration) for sampled vectors with n <= 16 (100 per label).
For ALL lines: compute d0 = dist(0, supp R) of the residual R = vec[2:] and check
h < d0 exactly, i.e. (a+b+d0)^2 > 2N^2 (central interval empty), and h > 0.
Report the distribution of d0 and the max k (number of ones) per (shape-param, d0 class).
Also re-check near-miss / comp-near-miss vectors listed in logs/cons6_<label>.out.
"""
import ast
import gzip
import random
import sys
from fractions import Fraction

from src import poly
from src import enum as sign_enum


def d0_of(res):
    coeffs = poly.subset_counts(res)
    S = len(coeffs) - 1
    return min(abs(S - 2 * j) for j, c in enumerate(coeffs) if c)


def main():
    rng = random.Random(4242)
    for label in sys.argv[1:]:
        d0cache = {}
        d0hist = {}
        maxk = {}
        bad = 0
        n = 0
        sample = []
        with gzip.open("logs/cons6_eq_%s.txt.gz" % label, "rt") as f:
            for line in f:
                if not line.startswith("EQ"):
                    print("NON-EQ LINE", line.strip())
                    continue
                vec = ast.literal_eval(line.split("vec=")[1].split(" N2=")[0])
                n += 1
                a, b = vec[0], vec[1]
                res = list(vec[2:])
                key = tuple(res)
                if key not in d0cache:
                    d0cache[key] = d0_of(res)
                d0 = d0cache[key]
                N2 = sum(x * x for x in vec)
                hpos = (a + b) ** 2 < 2 * N2
                empty = (a + b + d0) ** 2 > 2 * N2
                if not (hpos and empty):
                    bad += 1
                    print("CRITERION FAILS", vec)
                cls = "d0=1" if d0 == 1 else ("d0>=2" if d0 >= 2 else "d0=0")
                d0hist[cls] = d0hist.get(cls, 0) + 1
                k = res.count(1)
                big = tuple(x for x in res if x != 1)
                mk = (cls, big)
                maxk[mk] = max(maxk.get(mk, -1), k)
                if len(sample) < 300:
                    sample.append(vec)
                else:
                    r = rng.randrange(n)
                    if r < 300:
                        sample[r] = vec
        ok_poly = ok_enum = 0
        for vec in sample:
            s, _, tot = poly.hit_counts(list(vec))
            assert Fraction(s, tot) == Fraction(1, 8), vec
            ok_poly += 1
        small = [v for v in sample if len(v) <= 16][:100]
        for vec in small:
            s, _, tot = sign_enum.hit_counts(list(vec))
            assert Fraction(s, tot) == Fraction(1, 8), vec
            ok_enum += 1
        print("[%s] eq lines=%d criterion(h>0 and h<dist(0,suppR)) failures=%d d0 classes=%s"
              % (label, n, bad, d0hist))
        print("[%s] sample re-verified =1/8: poly(full vector) %d, enum(full, n<=16) %d"
              % (label, ok_poly, ok_enum))
        # max k for d0>=2 class, summarised by largest non-one weight
        summ = {}
        for (cls, big), k in maxk.items():
            if cls == "d0>=2":
                c = max(big)
                summ[c] = max(summ.get(c, -1), k)
        print("[%s] max k (ones) among d0>=2 equalities, by largest residual weight c: %s"
              % (label, sorted(summ.items())))
        mk1 = max((k for (cls, big), k in maxk.items() if cls == "d0=1"), default=None)
        print("[%s] max k among d0=1 (parity) equalities: %s" % (label, mk1))
        # near misses
        try:
            outlines = open("logs/cons6_%s.out" % label).read().splitlines()
        except OSError:
            outlines = []
        for line in outlines:
            if "near-miss" not in line:
                continue
            parts = line.split()
            fr = Fraction(parts[1])
            vstart = line.index("(")
            vend = line.index(")", vstart) + 1
            vec = ast.literal_eval(line[vstart:vend])
            s, _, tot = poly.hit_counts(list(vec))
            assert Fraction(s, tot) == fr, (vec, fr)
            assert fr < Fraction(1, 8)
        print("[%s] near-miss lines re-verified by poly(full vector): %d"
              % (label, sum("near-miss" in l for l in outlines)))


if __name__ == "__main__":
    main()
