"""Auditor R4-G3a: unit test of the Sturm positivity routine used in src.r4G3a_verify (seed 7).

    python3 -m src.r4G3a_sturmtest
"""
from fractions import Fraction as F
import random

from src.r4G3a_verify import positive_on, peval


def main():
    # 1. tiny double dip
    e = F(1, 10 ** 6)
    q = [F(9, 100) - e, F(-6, 10), F(1)]          # (x-0.3)^2 - 1e-6
    print("dip below zero detected:", positive_on(q, F(0), F(1))[0] == False)
    q = [F(9, 100) + e, F(-6, 10), F(1)]
    print("positive accepted:", positive_on(q, F(0), F(1))[0] == True)
    # 2. exact double root (touching zero) must NOT be accepted as > 0
    q = [F(9, 100), F(-6, 10), F(1)]
    print("touching zero rejected:", positive_on(q, F(0), F(1))[0] == False)
    # 3. random degree-15 products with a known root inside / outside
    rng = random.Random(7)
    ok = True
    for _ in range(200):
        roots = [F(rng.randrange(-3000, 3000), 1000) for _ in range(15)]
        p = [F(1)]
        for r in roots:
            p = [(p[i - 1] if i > 0 else 0) - r * (p[i] if i < len(p) else 0) for i in range(len(p) + 1)]
        a = F(rng.randrange(-1000, 900), 1000)
        b = a + F(rng.randrange(1, 100), 1000)
        inside = any(a <= r <= b for r in roots)
        va = peval(p, a)
        sgn = 1 if va > 0 else -1
        pp = [sgn * x for x in p]
        res = positive_on(pp, a, b)[0]
        if res != (not inside):
            ok = False
            print("MISMATCH", roots, a, b, res)
    print("random degree-15 root tests consistent:", ok)


if __name__ == "__main__":
    main()
