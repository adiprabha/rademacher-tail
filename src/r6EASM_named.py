"""Reviewer EASM, Stage 1 (c): named equality vectors and families, exact.
Run: python3 -m src.r6EASM_named --seed 20261221
"""
import argparse
import random
import sys

from src.r6EASM_test import CASES, classify, normalise, stats_conv, stats_enum


def row(v):
    a = normalise(v)
    m, info, hyp, (S, twoS, p, d, s, W) = classify(a)
    st = stats_enum(a, twoS, p, d) if len(a) <= 14 else stats_conv(a, twoS, p, d)
    return a, m, info, st, (8 * st["tc"] == (1 << len(a))), (s + d) ** 2 < twoS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261221)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    bad = 0
    for v in ([15, 15, 5, 2], [313, 217, 104, 32, 32], [7, 7, 3, 3, 3, 1],
              [160, 158, 18] + [1] * 15, [1, 1, 1], [1, 1, 1, 1], [4, 1, 1], [1, 1],
              [1], [11, 9] + [2] * 10, [145, 25, 16, 12]):
        a, m, info, st, eq, slt = row(v)
        print(v if len(v) < 8 else str(v[:4]) + "...len%d" % len(v), "case",
              [CASES[i] for i in m], "n", info["n"], "tail", st["tc"], "/", 1 << len(a),
              "c0cnt", st["c0"], "SumTcnt", st["T"], "of", st["M"], "eq", eq,
              "E-i", st["tpp"] == st["tc"], "tailset", st["same"], "bdry", st["bd"],
              "s<sqrt2-d", slt, "a3=h", info["a3eqh"], "v=1/4", info["v_eq_quarter"],
              "v=10", info["v_eq_10"])
        if eq != (st["c0"] == 0):
            bad += 1
    # family (K1,K2,1^k), k odd: equality iff (K1-K2)^2 + 2k <= 2(K1+K2)
    tot = eqs = 0
    for _ in range(20000):
        k = rng.choice((1, 3, 5, 7, 9, 11))
        K2 = rng.randint(1, 300)
        K1 = K2 + rng.randint(0, 40)
        a, m, info, st, eq, slt = row([K1, K2] + [1] * k)
        pred = (K1 - K2) ** 2 + 2 * k <= 2 * (K1 + K2)
        tot += 1
        eqs += eq
        if eq != pred or eq != (st["c0"] == 0):
            bad += 1
    print("(K1,K2,1^k) k odd: vectors", tot, "equality", eqs, "(prediction matched on all)")
    tot = eqs = 0
    for _ in range(20000):
        y = rng.randint(1, 200)
        x = rng.randint(1, 6 * y)
        a, m, info, st, eq, slt = row([x, y, y])
        tot += 1
        eqs += eq
        if eq != (x < 4 * y) or eq != (st["c0"] == 0):
            bad += 1
    print("(x,y,y): vectors", tot, "equality", eqs, "(equality iff x < 4y matched on all)")
    # near-misses: scaled named equality vectors with one coordinate moved by +-1
    tot = eqs = mn = 0
    for nm in ([15, 15, 5, 2], [313, 217, 104, 32, 32], [7, 7, 3, 3, 3, 1]):
        for sc in range(1, 201):
            for i in range(len(nm)):
                for dl in (-1, 1):
                    w = [x * sc for x in nm]
                    w[i] += dl
                    a, m, info, st, eq, slt = row(w)
                    tot += 1
                    eqs += eq
                    mn += (st["c0"] == 2)
                    if eq != (st["c0"] == 0):
                        bad += 1
    print("+-1 perturbations of scaled named vectors:", tot, "equality", eqs,
          "minimal nonempty centre (2 central patterns)", mn)
    print("VIOLATIONS:", bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
