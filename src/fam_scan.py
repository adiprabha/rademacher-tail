"""Exact falsification scan of the family (K1, K2, 1^k).

python3 -m src.fam_scan quad K1MAX       : all 1<=K2<=K1<=K1MAX, 0<=k<=4*K1^2
python3 -m src.fam_scan lin  K1MAX A B   : all 1<=K2<=K1<=K1MAX, 0<=k<=A*K1+B
Decisions exact (integers).  Floats only to print maxima (exact fraction also printed).
Categories: P4 (k <= t-d), P6 (h >= 32/5, not P4), U (neither).
"""
import sys
from fractions import Fraction as F
from src.fam_core import next_rows, S_value, eq_formula, in_P4, in_P6


def main():
    mode = sys.argv[1]
    K1MAX = int(sys.argv[2])
    if mode == "quad":
        cap = lambda K1: 4 * K1 * K1
    else:
        A, B = int(sys.argv[3]), int(sys.argv[4])
        cap = lambda K1: A * K1 + B
    kmax = cap(K1MAX)
    G = [1, 0]
    n = viol = neq = mism = 0
    best = {"P4ne": None, "P6": None, "U": None}   # (S/2^k as Fraction, triple)
    top = []
    for k in range(kmax + 1):
        if k:
            G = next_rows(G)
        half = (1 << (k - 1)) if k else 0
        bk = {}
        K1lo = 1
        while cap(K1lo) < k:
            K1lo += 1
        for K1 in range(K1lo, K1MAX + 1):
            for K2 in range(1, K1 + 1):
                n += 1
                S = S_value(G, k, K1, K2)
                if k == 0:
                    if S:
                        viol += 1
                    continue
                if S > half:
                    viol += 1
                    print("VIOLATION", K1, K2, k, S, flush=True)
                e = (S == half)
                if e:
                    neq += 1
                if e != eq_formula(K1, K2, k):
                    mism += 1
                    print("EQ-MISMATCH", K1, K2, k, flush=True)
                if e:
                    continue
                if in_P4(K1, K2, k):
                    cat = "P4ne"
                elif in_P6(K1, K2, k):
                    cat = "P6"
                else:
                    cat = "U"
                if cat not in bk or S > bk[cat][0]:
                    bk[cat] = (S, (K1, K2, k))
        for cat, (S, tr) in bk.items():
            r = F(S, 1 << k)
            if best[cat] is None or r > best[cat][0]:
                best[cat] = (r, tr)
            top.append((r, tr, cat))
        if k % 500 == 0:
            print(f"progress k={k} triples={n}", flush=True)
    top.sort(reverse=True)
    print(f"mode={mode} K1MAX={K1MAX} kmax={kmax} triples={n} violations={viol} "
          f"equalities={neq} equality-formula mismatches={mism}")
    for cat, v in best.items():
        if v:
            r, tr = v
            print(f"max non-equality Pr in {cat}: {tr} Pr={float(r/4):.6f} "
                  f"1/8-Pr={float(F(1,8)-r/4):.3e}")
    print("top non-equality (per-k maxima):")
    for r, tr, cat in top[:10]:
        print(f"  {tr} {cat} Pr={float(r/4):.6f}")


if __name__ == "__main__":
    main()
