"""Phase 5 Task 4d constructions: exact search for Pr = 1/8 (and > 1/8) in shapes
(a, b; residual) with integer residual, all exact integer arithmetic.

Usage (from repo root, via runlog):
    python3 -m src.cons6_search verify
    python3 -m src.cons6_search S1 AMAX DB AEQ CMAX KMAX
    python3 -m src.cons6_search S2 AMAX DB AEQ CMAX KMAX
    python3 -m src.cons6_search S3j J AMAX DB AEQ CMAX KMAX
    python3 -m src.cons6_search S3ccd AMAX DB AEQ CMAX KMAX
    python3 -m src.cons6_search S3cccd AMAX DB AEQ CMAX
    python3 -m src.cons6_search GEN JMAX AMAX DB AEQ CMAX KMAX

Evaluator: residual R (integer weights, m entries) has law given by subset counts
(src.poly.subset_counts).  T = sqrt(2) N with N^2 = a^2+b^2+sum R_i^2; 2N^2 is never
a perfect square (N > 0), so a leader sum s plus residual value r is a strict hit
iff s + r >= ymin := isqrt(2N^2)+1.  Hits = sum over s in {a+b, a-b, b-a, -a-b} of
#{residual patterns with r >= ymin - s}; Pr = hits / (4 * 2^m).
Equality (Pr = 1/8) iff 2*hits == 2^m; counterexample iff 2*hits > 2^m.
h = T - a - b > 0 iff (a+b)^2 < 2N^2; weight w > h iff (a+b+w)^2 > 2N^2.
"""
import sys
import gzip
import random
from fractions import Fraction
from math import isqrt

from src import poly
from src import enum as sign_enum


class Resid:
    def __init__(self, weights):
        self.w = list(weights)
        self.m = len(self.w)
        self.S = sum(self.w)
        self.Q = sum(x * x for x in self.w)
        coeffs = poly.subset_counts(self.w)  # value S - 2j has count coeffs[j]
        # tail_ge over values: build cumulative from top value S downward
        # cum[j] = sum_{i<=j} coeffs[i] = #r >= S - 2j
        cum = []
        acc = 0
        for c in coeffs:
            acc += c
            cum.append(acc)
        self.cum = cum
        self.total = acc  # 2^m

    def tail(self, t):
        """#patterns with r >= t (integer t)."""
        if t > self.S:
            return 0
        if t <= -self.S:
            return self.total
        # r = S - 2j >= t  <=>  j <= (S - t)/2
        j = (self.S - t) // 2
        return self.cum[j]


def evaluate(a, b, R):
    """Return (hits, total, t1..t4 counts, ymin, N2) exactly."""
    N2 = a * a + b * b + R.Q
    ymin = isqrt(2 * N2) + 1
    t = (R.tail(ymin - a - b), R.tail(ymin - a + b),
         R.tail(ymin + a - b), R.tail(ymin + a + b))
    return sum(t), 4 * R.total, t, ymin, N2


def brute(vec):
    s, _, tot = sign_enum.hit_counts(vec)
    return Fraction(s, tot)


def verify():
    R = Resid([3, 3, 3, 1])
    hits, tot, t, ymin, N2 = evaluate(7, 7, R)
    print("(7,7,3,3,3,1): N2=%d ymin=%d tails=%s hits/total=%s brute=%s"
          % (N2, ymin, t, Fraction(hits, tot), brute([7, 7, 3, 3, 3, 1])))
    assert Fraction(hits, tot) == Fraction(1, 8) == brute([7, 7, 3, 3, 3, 1])
    # known: (1,1,1)
    assert brute([1, 1, 1]) == Fraction(1, 8)
    hits, tot, *_ = evaluate(1, 1, Resid([1]))
    assert Fraction(hits, tot) == Fraction(1, 8)
    rng = random.Random(20261221)
    n_ok = 0
    for trial in range(600):
        m = rng.randint(0, 12)
        shape = rng.choice(["ccc1", "cd1", "cj1", "rand"])
        c = rng.randint(1, 12)
        d = rng.randint(1, c)
        if shape == "ccc1":
            res = [c, c, c] + [1] * rng.randint(0, 9)
        elif shape == "cd1":
            res = [c, d] + [1] * rng.randint(0, 10)
        elif shape == "cj1":
            res = [c] * rng.randint(1, 5) + [1] * rng.randint(0, 7)
        else:
            res = [rng.randint(0, 15) for _ in range(m)]
        a = rng.randint(0, 30)
        b = rng.randint(0, 30)
        if a == b == 0 and sum(res) == 0:
            continue
        R = Resid(res)
        hits, tot, *_ = evaluate(a, b, R)
        assert Fraction(hits, tot) == brute([a, b] + res), (a, b, res)
        n_ok += 1
    print("brute-force validation: %d random vectors (n<=14) agree with src.enum" % n_ok)
    print("passed")


def scan(label, residuals, amax, db, aeq, big_count_fn):
    """residuals: iterable of (residual list, tag tuple, list of 'big' weights to test > h).
    (a,b) range: b <= a, b >= a - db, a <= amax; plus b == a for a <= aeq.
    Also requires b >= max residual weight."""
    eqf = gzip.open("logs/cons6_eq_%s.txt.gz" % label, "wt")
    best_comp = []  # near misses with central > 0 AND t2+t3+t4 > 0
    n_comp = 0
    n_eval = n_eq = n_ce = 0
    n_eq_pos = n_eq_zero = 0
    n_eq_big = 0
    best = []  # near misses (Fraction, vec)
    maxk_eq = -1
    eq_by_type = {}
    for res, tag, bigs in residuals:
        R = Resid(res)
        cmax = max(res) if res else 0
        pairs = set()
        for a in range(max(cmax, 1), amax + 1):
            for b in range(max(cmax, a - db), a + 1):
                pairs.add((a, b))
        for a in range(max(cmax, 1), aeq + 1):
            pairs.add((a, a))
        for a, b in pairs:
            hits, tot, t, ymin, N2 = evaluate(a, b, R)
            n_eval += 1
            two = 2 * hits
            if two > R.total:
                n_ce += 1
                print("COUNTEREXAMPLE", (a, b) + tuple(res), Fraction(hits, tot), flush=True)
                eqf.write("CE %s %s\n" % ((a, b) + tuple(res), Fraction(hits, tot)))
            elif two == R.total:
                n_eq += 1
                hpos = (a + b) ** 2 < 2 * N2
                allbig = all((a + b + w) ** 2 > 2 * N2 for w in bigs)
                central = R.total - 2 * t[0] if hpos else None
                typ = ("zero" if central == 0 else "pos") if hpos else "hneg"
                if typ == "pos":
                    n_eq_pos += 1
                elif typ == "zero":
                    n_eq_zero += 1
                if allbig:
                    n_eq_big += 1
                key = (typ, allbig, t[1] > 0, t[2] > 0, t[3] > 0)
                eq_by_type[key] = eq_by_type.get(key, 0) + 1
                k = tag[-1]
                maxk_eq = max(maxk_eq, k)
                eqf.write("EQ vec=%s N2=%d 2N2=%d ymin=%d thr=%s tails=%s 2^m=%d central=%s "
                          "type=%s bigs>h=%s\n"
                          % ((a, b) + tuple(res), N2, 2 * N2, ymin,
                             (ymin - a - b, ymin - a + b, ymin + a - b, ymin + a + b),
                             t, R.total, central, typ, allbig))
            else:
                f = Fraction(hits, tot)
                if t[1] + t[2] + t[3] > 0 and (a + b) ** 2 < 2 * N2:
                    n_comp += 1
                    if len(best_comp) < 5 or f > best_comp[-1][0]:
                        best_comp.append((f, (a, b) + tuple(res), t, R.total - 2 * t[0]))
                        best_comp.sort(key=lambda x: -x[0])
                        del best_comp[5:]
                if len(best) < 8 or f > best[-1][0]:
                    best.append((f, (a, b) + tuple(res)))
                    best.sort(key=lambda x: -x[0])
                    del best[8:]
    eqf.close()
    print("[%s] evaluated=%d counterexamples=%d equalities=%d (central>0: %d, central=0: %d, "
          "h<0: %d) eq-with-all-bigs>h=%d max k at equality=%d"
          % (label, n_eval, n_ce, n_eq, n_eq_pos, n_eq_zero, n_eq - n_eq_pos - n_eq_zero,
             n_eq_big, maxk_eq))
    for key in sorted(eq_by_type):
        print("  eq type (central, bigs>h, t2>0, t3>0, t4>0) =", key, ":", eq_by_type[key])
    for f, v in best:
        print("  near-miss", f, float(f), v)
    print("  non-eq cases with h>0 and t2+t3+t4>0: %d; best of them:" % n_comp)
    for f, v, t, cen in best_comp:
        print("  comp-near-miss", f, float(f), v, "tails", t, "central", cen)


def main():
    mode = sys.argv[1]
    if mode == "verify":
        verify()
        return
    if mode == "S1":
        amax, db, aeq, cmax, kmax = map(int, sys.argv[2:7])
        res = (([c, c, c] + [1] * k, (c, k), [c]) for c in range(2, cmax + 1)
               for k in range(kmax + 1))
        scan("S1", res, amax, db, aeq, None)
    elif mode == "S2":
        amax, db, aeq, cmax, kmax = map(int, sys.argv[2:7])
        res = (([c, d] + [1] * k, (c, d, k), [c, d]) for c in range(2, cmax + 1)
               for d in range(2, c + 1) for k in range(kmax + 1))
        scan("S2", res, amax, db, aeq, None)
    elif mode == "S3j":
        j, amax, db, aeq, cmax, kmax = map(int, sys.argv[2:8])
        res = (([c] * j + [1] * k, (c, k), [c]) for c in range(2, cmax + 1)
               for k in range(kmax + 1))
        scan("S3j%d" % j, res, amax, db, aeq, None)
    elif mode == "S3ccd":
        amax, db, aeq, cmax, kmax = map(int, sys.argv[2:7])
        res = (([c, c, d] + [1] * k, (c, d, k), [c, d]) for c in range(2, cmax + 1)
               for d in range(2, cmax + 1) if d != c for k in range(kmax + 1))
        scan("S3ccd", res, amax, db, aeq, None)
    elif mode == "GEN":
        # all residuals: multiset of J weights from 2..CMAX (J = 1..JMAX) plus 1^k
        from itertools import combinations_with_replacement as cwr
        jmax, amax, db, aeq, cmax, kmax = map(int, sys.argv[2:8])
        res = ((list(big) + [1] * k, big + (k,), list(big))
               for j in range(1, jmax + 1)
               for big in cwr(range(cmax, 1, -1), j) for k in range(kmax + 1))
        scan("GEN", res, amax, db, aeq, None)
    elif mode == "S3cccd":
        amax, db, aeq, cmax = map(int, sys.argv[2:6])
        res = (([c, c, c, d], (c, d, 0), [c, d]) for c in range(2, cmax + 1)
               for d in range(1, cmax + 1) if d != c)
        scan("S3cccd", res, amax, db, aeq, None)


if __name__ == "__main__":
    main()
