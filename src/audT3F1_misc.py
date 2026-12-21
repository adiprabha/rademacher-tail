"""Auditor T3-F1: three small exact side checks, so that each is in logs/runs.jsonl.

(a) Stage-1 blind exploration: #signings of n positive integers with |sum| <= max weight,
    compared with C(n, n//2).  (Not used by the document's proof; recorded as exploration.)
(b) The accounting behind (28) and behind the v >= 10 total, as exact identities in free
    rational parameters q, e^{-D/2}, e^{-nD}, C: sum over assignments and thresholds of the
    per-term bounds equals the closed forms.
(c) By-product equality vector found by the convention attack: (313,217,104,32,32) has
    H = 562, h = 32 exactly, n = 1, two weights == h, v = 2, and Pr = 1/8 exactly.

    python3 -m src.audT3F1_misc
"""
import random
import sys
from fractions import Fraction as Fr
from itertools import product
from math import comb

from src import enum as sign_enum
from src.audT3F1_fals import analyse


def part_a():
    rng = random.Random(5)
    ok = True
    for n in range(1, 13):
        best = None
        for _ in range(400 if n <= 10 else 60):
            style = rng.randint(0, 3)
            if style == 0:
                c = [rng.randint(1, 1000) for _ in range(n)]
            elif style == 1:
                c = [rng.choice([1000, 999, 1]) for _ in range(n)]
            elif style == 2:
                c = [1000] * rng.randint(1, n)
                c += [rng.randint(1, 3) for _ in range(n - len(c))]
            else:
                c = [rng.choice([1000, 500, 250, 125, 1]) for _ in range(n)]
            m = max(c)
            sums = {0: 1}
            for x in c:
                new = {}
                for s, k in sums.items():
                    new[s + x] = new.get(s + x, 0) + k
                    new[s - x] = new.get(s - x, 0) + k
                sums = new
            cnt = sum(k for s, k in sums.items() if abs(s) <= m)
            if best is None or cnt < best[0]:
                best = (cnt, c)
        good = best[0] >= comb(n, n // 2)
        ok = ok and good
        print("(a) n=%d min #signings with |sum|<=max: %d  C(n,n//2)=%d  %s" % (n, best[0], comb(n, n // 2), "ok" if good else "BELOW"))
    return ok


def part_b():
    rng = random.Random(3)
    ok = True
    for n in range(0, 10):
        for _ in range(5):
            q = Fr(rng.randint(1, 50), rng.randint(51, 400))
            e1 = Fr(rng.randint(1, 9), 10)
            en = Fr(1, rng.randint(50, 5000))
            C = Fr(rng.randint(1, 200), 10)
            tot = Fr(0)
            tot2 = Fr(0)
            for signs in product((1, -1), repeat=n):
                j = signs.count(-1)
                if j >= 1:
                    tot += C * q ** j * (1 + e1)       # thresholds 2,3: z = 2j, 2j+1/2
                tot += C * q ** j * en                 # threshold 4:   z = 2j+n
                tot2 += C * q ** j * (1 + e1 + en)     # v >= 10 case: all three thresholds, all j
            ok = ok and tot == C * (((1 + q) ** n - 1) * (1 + e1) + (1 + q) ** n * en)
            ok = ok and tot2 == C * (1 + q) ** n * (1 + e1 + en)
    print("(b) accounting identities behind (28) and the v>=10 total, n=0..9, exact: %s" % ok)
    return ok


def part_c():
    w = [313, 217, 104, 32, 32]
    strict, incl, tot = sign_enum.hit_counts(w)
    info = analyse(w)
    twoS = 2 * sum(x * x for x in w)
    ok = (8 * strict == tot and twoS == 562 * 562 and info["n"] == 1 and info["eq_h"] == 2
          and info["centre"] == 0 and info["t2"] + info["t3"] + info["t4"] == 0 and not info["v_ge10"])
    print("(c) %s: strict hits %d/%d, H^2=%d (562^2=%d), n=%d, #weights==h: %d, centre=%d, tails=%d -> equality vector with n=1: %s"
          % (w, strict, tot, twoS, 562 * 562, info["n"], info["eq_h"], info["centre"],
             info["t2"] + info["t3"] + info["t4"], ok))
    return ok


def main():
    ok = part_a() & part_b() & part_c()
    print("RESULT all side checks ok: %s" % ok)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
