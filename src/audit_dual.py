"""Auditor C exact cross-checks of duality claims D1-D4.  Run: python3 -m src.audit_dual"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from src import poly


def r_law(rest):
    """dict value -> count for R = sum rest_i eps_i (nonneg ints)."""
    c = poly.subset_counts(rest)
    W = len(c) - 1
    return {W - 2 * j: cj for j, cj in enumerate(c) if cj}, sum(c)


def onestep(w):
    """(1/4)[Pr(|R|>sqrt2 N - a) + Pr(|R|>sqrt2 N + a)], N^2 = sum w^2, exact."""
    a, rest = w[0], w[1:]
    two_n2 = 2 * sum(x * x for x in w)
    law, tot = r_law(rest)
    t1 = sum(c for r, c in law.items() if (abs(r) + a) ** 2 > two_n2)
    t2 = sum(c for r, c in law.items() if abs(r) - a > 0 and (abs(r) - a) ** 2 > two_n2)
    return F(t1, tot) / 4 + F(t2, tot) / 4


def d1():
    cnt = 0
    for n in range(1, 6):
        for w in combinations_with_replacement(range(0, 7), n):
            w = sorted(w, reverse=True)
            if w[0] == 0:
                continue
            s, _ = poly.fractions(w)
            assert s == onestep(w), w
            # also with a non-maximal coordinate split off
            if n > 1:
                w2 = w[1:] + w[:1]
                assert s == onestep(w2), w2
            cnt += 1
    print("D1 ok on", cnt, "integer lists (n<=5, w<=6), split at max and at a non-max coord")


def gen_rest(budget, maxw, k):
    """nonincreasing tuples of length <=k, entries 1..maxw, sum sq <= budget."""
    yield ()
    if k == 0:
        return
    for v in range(1, maxw + 1):
        if v * v > budget:
            break
        for t in gen_rest(budget - v * v, v, k - 1):
            yield (v,) + t


def d2():
    cnt, worst = 0, F(0)
    for w1 in range(1, 41):
        budget = w1 * w1 // 8  # 9w1^2 >= 8(w1^2+rest) <=> rest <= w1^2/8
        for rest in gen_rest(budget, w1, 7):
            w = [w1, *rest]
            assert 9 * w1 * w1 >= 8 * sum(x * x for x in w)
            s, _ = poly.fractions(w)
            assert s <= F(1, 8), w
            worst = max(worst, s)
            cnt += 1
    print("D2 ok on", cnt, "lists (w1<=40, <=7 others, 9w1^2>=8*sum); max strict prob", worst)


def d3():
    law = {F(0): F(1, 4), F(7, 10): F(1, 4), F(9, 10): F(15, 32), F(21, 10): F(1, 32)}
    a, s2 = F(3, 5), F(16, 25)
    assert sum(law.values()) == 1
    assert sum(p * r ** 2 for r, p in law.items()) == s2
    m4 = sum(p * r ** 4 for r, p in law.items())
    assert m4 == F(39013, 40000) and m4 <= 3 * s2 ** 2
    assert sum(p for r, p in law.items() if r * r > s2) == F(1, 2)
    assert sum(p for r, p in law.items() if r * r > 2 * s2) == F(1, 32)
    sup = sorted(set(law) | {-r for r in law})
    assert max(b - c for b, c in zip(sup[1:], sup)) == 2 * a
    t1 = sum(p for r, p in law.items() if r + a > 0 and (r + a) ** 2 > 2)        # r > sqrt2 - a
    t2 = sum(p for r, p in law.items() if r - a > 0 and (r - a) ** 2 > 2)        # r > sqrt2 + a
    val = (t1 + t2) / 4
    assert (t1, t2, val) == (F(1, 2), F(1, 32), F(17, 128))
    M, m = F(21, 10), 6  # Pr(max)=1/64=2^-6
    assert M * M > m * s2
    print("D3 ok: mass 1, ER2=16/25, ER4=", m4, ", tails", t1, t2, ", value", val,
          "; not Rademacher: M^2=", M * M, "> 6*sigma^2=", m * s2)


def d4():
    for x in range(0, 61):
        for y in range(1, 61):
            s, i = poly.fractions([x, y, y])
            exp = F(1, 8) if 1 <= x < 4 * y else F(0)
            assert s == exp, (x, y, s)
    print("D4 ok: (x,y,y), 0<=x<=60, 1<=y<=60: strict prob = 1/8 iff 1<=x<4y, else 0")


if __name__ == "__main__":
    d1(); d2(); d3(); d4()
