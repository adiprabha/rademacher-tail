"""Auditor R4-G1b: exact check of the reduction G1.8 (d -> 2-d on [1,2]) on real rational configurations.

For random n = 0 configurations with 1 <= d <= 2 (scaled units; residual steps s_i <= 1, b = (v + (d-1)^2/2 - 1)/2 >= s_1):
  * the original vector (a, b, s) and the transformed one (a' = b + 2 - d, b, s) both satisfy (1+a+b)^2 = 2(a^2+b^2+v);
  * transformed ordering a' >= b >= s_1 and d' = 2-d in [0,1];
  * thresholds: t_1, t_2 equal; t_3' <= t_3; t_4' <= t_4;
  * exact tail probabilities by enumeration: Pr_orig <= Pr_transformed, and both <= 1/8 (the second is what zero.cpp certifies).

    python3 -m src.r4G1b_d12 <seed> <n> [kmax]
"""
import random
import sys
from fractions import Fraction as Fr


def tail_prob(a, b, s):
    """exact Pr(a e1 + b e2 + sum s_i e_i > 1 + a + b) as a Fraction."""
    T = 1 + a + b
    vals = [Fr(0)]
    for w in [a, b] + [x for x in s if x > 0]:
        vals = [x + w for x in vals] + [x - w for x in vals]
    return Fr(sum(1 for x in vals if x > T), len(vals))


def main():
    seed, n = int(sys.argv[1]), int(sys.argv[2])
    kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    rng = random.Random(seed)
    done = 0
    fails = []
    worst = Fr(0)
    worst_cfg = None
    strict_gain = 0
    tries = 0
    while done < n and tries < 1000 * n:
        tries += 1
        den = rng.choice([1, 2, 4, 8, 16, 7, 12, 256])
        K = rng.randint(1, kmax)
        style = rng.randrange(4)
        if style == 0:
            s = [Fr(rng.randint(1, den), den)] * K
        elif style == 1:
            s = [Fr(1)] * rng.randint(1, K)
            s += sorted([Fr(rng.randint(0, den), den) for _ in range(K - len(s))], reverse=True)
        else:
            s = sorted([Fr(rng.randint(0, den), den) for _ in range(K)], reverse=True)
        v = sum(x * x for x in s)
        if not (Fr(1, 4) <= v <= 10) or s[0] <= 0:
            continue
        d = rng.choice([Fr(1), Fr(2), Fr(3, 2), 1 + Fr(rng.randint(0, 64), 64), 1 + Fr(rng.randint(0, 1000), 1000)])
        b = (v + (d - 1) ** 2 / 2 - 1) / 2
        if b < s[0]:
            continue
        done += 1
        a = b + d
        a2 = b + 2 - d
        ok = True
        ok &= (1 + a + b) ** 2 == 2 * (a * a + b * b + v)
        ok &= (1 + a2 + b) ** 2 == 2 * (a2 * a2 + b * b + v)
        ok &= a2 >= b >= s[0] and 0 <= 2 - d <= 1
        t = (Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b)
        t2 = (Fr(1), 1 + 2 * b, 1 + 2 * a2, 1 + 2 * a2 + 2 * b)
        ok &= t[0] == t2[0] and t[1] == t2[1] and t2[2] <= t[2] and t2[3] <= t[3]
        p1 = tail_prob(a, b, s)
        p2 = tail_prob(a2, b, s)
        ok &= p1 <= p2 <= Fr(1, 8)
        if p1 < p2:
            strict_gain += 1
        if p2 > worst:
            worst, worst_cfg = p2, ([str(x) for x in s], str(d))
        if not ok:
            fails.append(([str(x) for x in s], str(d), str(p1), str(p2)))
    print("seed", seed, "configurations with 1<=d<=2:", done, "failures:", len(fails))
    print("largest transformed tail probability:", worst, "=", float(worst), "at", worst_cfg)
    print("cases with Pr_orig < Pr_transformed:", strict_gain)
    for f in fails[:10]:
        print("  FAIL", f)
    print("D12 CHECK", "PASSED" if not fails else "FAILED")


if __name__ == '__main__':
    main()
