"""Reviewer N2 (Stage 2): exact tests of each inequality in the third party's stopping-lemma proof
(Strict-Tails-v2.2.tex lines 96-118), for T = sqrt(k), k in {2,3,4}, head length m = k+1.
Own code; nothing executed or copied from the third party's directory.

    python3 -m src.r5N2_author <k> <seed> <samples> <Nmax> <maxint>

Unnormalised rational a with Q = sum a_i^2; T = sqrt(kQ); d = S_m - T. Numbers al + be*sqrt(kQ) compared exactly.
"""
import itertools
import random
import sys
from fractions import Fraction as F

from src.r5N2_check import sgn, dist

CONST = {2: F(1, 8), 3: F(1, 16), 4: F(9, 256)}


def strict_tail(c, k):
    Q = sum(x * x for x in c)
    if Q == 0:
        return F(0)
    n = sum(cnt for s, cnt in dist(c).items() if s > 0 and s * s > k * Q)
    return F(n, 2 ** len(c))


def check(a, k, stats):
    m = k + 1
    N = len(a)
    Q = sum(x * x for x in a)
    D = k * Q
    S = sum(a[:m])
    head, tl = a[:m], a[m:]
    # d = S - T  ->  (S, -1)
    assert sgn(S, -1, D) >= 0
    for x in head:                                   # each head entry >= d
        assert sgn(x - S, 1, D) >= 0
    subs = [I for j in range(1, m + 1) for I in itertools.combinations(range(m), j)]
    for I in subs:                                   # t_I = 2a(I) - d >= d
        aI = sum(head[i] for i in I)
        assert sgn(2 * aI - 2 * S, 2, D) >= 0
    Ydist = dist(tl)
    # reflection: Pr(Y > -d) == Pr(-Y > -d)
    p1 = sum(c for v, c in Ydist.items() if sgn(v + S, -1, D) > 0)
    p2 = sum(c for v, c in Ydist.items() if sgn(-v + S, -1, D) > 0)
    assert p1 == p2
    # stopping events
    seen = set()
    nonstop_ok = True
    for eps in itertools.product((1, -1), repeat=len(tl)):
        y = 0
        stopped = False
        for j in range(len(tl)):
            y += eps[j] * tl[j]
            if sgn(y - S, 1, D) >= 0:                # y >= d
                stopped = True
                key = eps[:j + 1]
                if key in seen:
                    break
                seen.add(key)
                stats["events"] += 1
                b = tl[j]
                assert sgn(y - S, 1, D) >= 0 and sgn(b - y + S, -1, D) >= 0     # 0 <= y-d <= b
                s = sum(w * w for w in tl[:j + 1])
                assert s >= b * sum(tl[:j + 1]) >= b * y
                assert sgn(b * y - y * y + y * S, -y, D) >= 0                  # by >= y(y-d)
                assert sgn(-k * y, 1, D) > 0                                   # T - ky > 0
                Z = tl[j + 1:]
                aux = [h - y for h in head] + list(Z)
                assert len(aux) < N
                n2 = sum(x * x for x in aux)
                # norm formula: Q - s - 2y(T+d) + (k+1)y^2, with T+d = S
                assert n2 == Q - s - 2 * y * S + (k + 1) * y * y
                # <= (T-ky)^2/k = Q - 2Ty + k y^2
                assert sgn(Q + k * y * y - n2, -2 * y, D) >= 0
                Zd = dist(Z)
                # aux row thresholds: aux head sum with minus set I is (S - m y) - 2(a(I) - |I| y);
                # row needs Z > T - ky - that = y - d + 2a(I) - 2|I|y  (check identity on numbers)
                for I in [()] + subs:
                    aI = sum(head[i] for i in I)
                    hs = (S - m * y) - 2 * (aI - len(I) * y)
                    thr_al = -k * y - hs                    # T - ky - hs  -> (thr_al, 1)
                    claimed_al = y - S + 2 * aI - 2 * len(I) * y   # y - d + ... -> (claimed_al, 1)
                    assert thr_al == claimed_al
                    if I:
                        # implied by original conditional win  Z > 2a(I) - d - y
                        orig_al = 2 * aI - S - y
                        assert sgn(orig_al - claimed_al, 0, D) >= 0
                # empty row: Pr(Z > y-d) == Pr(-y-Z > -d)
                e1 = sum(c for v, c in Zd.items() if sgn(v - y + S, -1, D) > 0)
                e2 = sum(c for v, c in Zd.items() if sgn(-y - v + S, -1, D) > 0)
                assert e1 == e2
                # conditional sum of the (reflected) original indicators <= 2^m * Pr(aux > T - ky)
                cond = e2
                for I in subs:
                    aI = sum(head[i] for i in I)
                    cond += sum(c for v, c in Zd.items() if sgn(y + v - 2 * aI + S, -1, D) > 0)
                auxcnt = sum(c for v, c in dist(aux).items() if sgn(v + k * y, -1, D) > 0)  # aux > T - ky
                # cond / 2^|Z|  <=  2^m * auxcnt / 2^len(aux)
                assert F(cond, 2 ** len(Z)) <= 2 ** m * F(auxcnt, 2 ** len(aux))
                ta = strict_tail(aux, k)
                assert F(auxcnt, 2 ** len(aux)) <= ta                  # threshold T-ky >= sqrt(k)|aux|
                stats["max_aux_tail"] = max(stats["max_aux_tail"], ta)
                break
        if not stopped:
            Yv = sum(e * w for e, w in zip(eps, tl))
            for I in subs:   # nonempty rows miss
                aI = sum(head[i] for i in I)
                if sgn(Yv - 2 * aI + S, -1, D) > 0:
                    nonstop_ok = False
            assert sgn(-Yv + S, -1, D) > 0      # reflected empty row = 1 there (needs K >= 1)
    assert nonstop_ok
    stats["max_tail"] = max(stats["max_tail"], strict_tail(a, k))


def tv_identity(k, rng):
    """(1/T)(1/T-d) - 1 + (T+d)^2/(k+1) == 1/(k(k+1)) + (k-1)d/(T(k+1)) + d^2/(k+1), T = sqrt k.
    Multiply by k(k+1)T^0 and write in basis {1, T}: 1/T = T/k."""
    for _ in range(50):
        d = F(rng.randint(0, 1000), rng.randint(1, 1000))
        # lhs: (T/k)(T/k - d) = 1/k - dT/k ; (T+d)^2 = k + 2dT + d^2
        lhs = (F(1, k) - 1 + F(k, k + 1) + d * d / (k + 1), -d / k + 2 * d / (k + 1))
        rhs = (F(1, k * (k + 1)) + d * d / (k + 1), F(k - 1, k + 1) * d / k)   # 1/T = T/k
        assert lhs == rhs, (k, d)


def sample(rng, k, Nmax, M):
    m = k + 1
    while True:
        N = rng.randint(m + 1, Nmax)
        mode = rng.random()
        if mode < 0.4:
            h = rng.randint(M // 2, M)
            head = [h + rng.randint(-3, 3) for _ in range(m)]
            tail = [rng.randint(1, max(1, M // rng.randint(2, 6))) for _ in range(N - m)]
        else:
            head = [rng.randint(1, M) for _ in range(m)]
            tail = [rng.randint(1, M) for _ in range(N - m)]
        a = [F(x) if rng.random() < 0.6 else F(7 * x + rng.randint(0, 6), 7) for x in head + tail]
        a = sorted([x for x in a if x > 0], reverse=True)
        S = sum(a[:m])
        if len(a) > m and S * S >= k * sum(x * x for x in a):
            return a


if __name__ == "__main__":
    k, seed, n, Nmax, M = (int(x) for x in sys.argv[1:])
    rng = random.Random(seed)
    tv_identity(k, rng)
    stats = {"events": 0, "max_aux_tail": F(0), "max_tail": F(0)}
    for _ in range(n):
        check(sample(rng, k, Nmax, M), k, stats)
    # boundary: d = 0 exactly (equal head x, equal tail t): (m x)^2 = k (m x^2 + j t^2)
    if k == 2:
        for a in ([2, 2, 2, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 1]):
            check([F(x) for x in a], k, stats)
    print("k=%d all steps hold; events=%d; max strict tail of tested vectors=%s; "
          "max strict tail of auxiliary lists=%s (C=%s)"
          % (k, stats["events"], stats["max_tail"], stats["max_aux_tail"], CONST[k]))
