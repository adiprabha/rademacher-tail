"""Cross-checks for cons5: (1) exact family counters vs src.poly and cons_lib.count_dist
on small vectors; (2) the C float screen vs the exact counters on every vector of
small boxes (max |float - exact| reported; must be < 2e-10 for the screen to be sound).
Usage: python3 -m src.cons5_test BIN"""
import random
import subprocess
import sys
import os
from fractions import Fraction

from src import poly
from src import cons_lib
from src import cons5_exact as X


def main():
    binp = sys.argv[1]
    rng = random.Random(5)
    nA = nB = nG = 0
    bad = 0
    # (1a) family A exhaustive small box
    for K1 in range(1, 9):
        for K2 in range(1, K1 + 1):
            for K3 in range(1, K2 + 1):
                for k in range(0, 13):
                    w = [K1, K2, K3] + [1] * k
                    c, n = X.count_A(K1, K2, K3, k)
                    s, _, N = poly.hit_counts(w)
                    if c != s or N != 1 << n:
                        bad += 1; print("BAD A", w, c, s)
                    nA += 1
    # (1b) family B box
    for K1 in range(2, 9):
        for K2 in range(2, K1 + 1):
            for k in range(0, 9):
                for j in range(1, 8):
                    w = [K1, K2] + [1] * k + [2] * j
                    c, n = X.count_B(K1, K2, k, j)
                    s = cons_lib.count_dist(w)
                    if c != s:
                        bad += 1; print("BAD B", w, c, s)
                    nB += 1
    # (1c) random larger values, general counter, vs poly
    for _ in range(600):
        Hd = [rng.randint(1, 60) for _ in range(rng.randint(1, 3))]
        tb = [(v, rng.randint(0, 6)) for v in (1, 2, 3)]
        w = Hd + [v for v, m in tb for _ in range(m)]
        c, n, _ = X.count_heads_tail(Hd, tb)
        s, _, _ = poly.hit_counts(w)
        if c != s:
            bad += 1; print("BAD G", w, c, s)
        if len(Hd) == 3 and tb[1][1] == 0 and tb[2][1] == 0:
            pass
        nG += 1
    # random large-k A/B vs general counter
    for _ in range(300):
        K = sorted([rng.randint(1, 150) for _ in range(3)], reverse=True)
        k = rng.randint(0, 3000)
        c, n = X.count_A(*K, k)
        c2, n2, _ = X.count_heads_tail(K, [(1, k)])
        if c != c2:
            bad += 1; print("BAD AL", K, k)
        K = sorted([rng.randint(2, 120) for _ in range(2)], reverse=True)
        k = rng.randint(0, 800); j = rng.randint(1, 300)
        c, n = X.count_B(*K, k, j)
        c2, n2, _ = X.count_heads_tail(K, [(1, k), (2, j)])
        if c != c2:
            bad += 1; print("BAD BL", K, k, j)
        nG += 2
    print(f"exact-vs-independent: A {nA}, B {nB}, general {nG}, mismatches {bad}")
    # (2) float screen vs exact
    env = dict(os.environ, CONS5_DUMP="1")
    worst = 0.0
    cnt = 0
    for args in (["A", "1", "12", "400", "1000"], ["B", "14", "1", "12", "300", "1000"]):
        out = subprocess.run([binp] + args, env=env, capture_output=True, text=True).stdout
        for line in out.splitlines():
            if not line.startswith("D "):
                continue
            p = line.split()
            f = float(p[-1])
            if p[1] == "A":
                a, b, c3, k = map(int, p[2:6])
                if rng.random() > 0.05 and k > 30:
                    continue
                cc, n = X.count_A(a, b, c3, k)
                ex = Fraction(8 * cc, 1 << n)
            else:
                a, b, k, j = map(int, p[2:6])
                if rng.random() > 0.05 and k + j > 30:
                    continue
                cc, n = X.count_B(a, b, k, j)
                ex = Fraction(8 * cc, 1 << n)
            e = abs(Fraction(f) - ex)
            worst = max(worst, float(e))
            cnt += 1
    print(f"float-screen-vs-exact: {cnt} vectors, max abs err of 8Pr = {worst:.3e}")
    print("ALL_OK" if bad == 0 and worst < 2e-10 else "FAIL")


if __name__ == "__main__":
    main()
