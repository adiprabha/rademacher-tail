"""Reviewer EA, round 6: exact tests of A1-A9 (integer vectors; every sqrt(2) comparison by squaring).

python3 -m src.r6EA_check SEED COUNT
"""
import random
import sys
from fractions import Fraction as F
from itertools import product


def le_x(L, K, q2):
    """Decide L <= K*x where x = sqrt(q2), K >= 0, exactly."""
    if L <= 0:
        return True
    return L * L <= K * K * q2


def dist(ws):
    d = {0: 1}
    for w in ws:
        nd = {}
        for s, c in d.items():
            nd[s + w] = nd.get(s + w, 0) + c
            nd[s - w] = nd.get(s - w, 0) + c
        d = nd
    return d


def analyse(vec):
    a = sorted((abs(t) for t in vec if t != 0), reverse=True)
    N = len(a)
    q = sum(t * t for t in a)
    q2 = 2 * q                      # x = sqrt(2q) = sqrt2 * ||a||
    full = dist(a)
    tailc = sum(c for s, c in full.items() if s > 0 and s * s > q2)   # count over 2^N
    if N <= 2:
        return dict(N=N, a=a, q2=q2, tailc=tailc, c0=1, T=0, n=0, R=None)
    a1, a2 = a[0], a[1]
    p, d = a1 + a2, a1 - a2
    res = a[2:]
    R = dist(res)
    M = 2 ** (N - 2)
    c0 = sum(c for s, c in R.items() if (abs(s) + p) ** 2 <= q2)
    T2 = sum(c for s, c in R.items() if (abs(s) + d) ** 2 > q2)
    T3 = sum(c for s, c in R.items() if abs(s) - d > 0 and (abs(s) - d) ** 2 > q2)
    T4 = sum(c for s, c in R.items() if abs(s) - p > 0 and (abs(s) - p) ** 2 > q2)
    big = [t for t in res if (t + p) ** 2 > q2]           # t > h*r
    small = [t for t in res if (t + p) ** 2 <= q2]
    return dict(N=N, a=a, q2=q2, p=p, d=d, res=res, R=R, M=M, tailc=tailc, c0=c0,
                T2=T2, T3=T3, T4=T4, T=T2 + T3 + T4, big=big, small=small, n=len(big),
                sigma=sum(small), W=sum(t * t for t in small), Q=sum(t * t for t in res),
                s=sum(res))


def v_ge(info, c):
    """v >= c  <=>  W >= c*(x-p)^2 = c*(q2 + p^2 - 2 p x)  <=>  c(q2+p^2) - W <= 2cp x."""
    c = F(c)
    return le_x(c * (info['q2'] + info['p'] ** 2) - info['W'], 2 * c * info['p'], info['q2'])


def v_le(info, c):
    """v <= c  <=>  W <= c(q2+p^2) - 2cp x  <=>  2cp x <= c(q2+p^2) - W."""
    c = F(c)
    rhs = c * (info['q2'] + info['p'] ** 2) - info['W']
    if rhs < 0:
        return False
    return (2 * c * info['p']) ** 2 * info['q2'] <= rhs * rhs


def check(vec, stats):
    I = analyse(vec)
    N = I['N']
    if N <= 2:                                    # A4
        assert I['tailc'] == 0
        stats['A4'] += 1
        return
    q2, p, d, M = I['q2'], I['p'], I['d'], I['M']
    # identity: 8 tail = 1 - c0 + T   (tail over 2^N, c0,T over 2^(N-2))
    assert 8 * I['tailc'] * M == (M - I['c0'] + I['T']) * 2 ** N, ('identity', vec)
    # A5 granularity
    for k in ('c0', 'T2', 'T3', 'T4'):
        assert I[k] % 2 == 0, ('A5', vec)
    stats['A5'] += 1
    # A4 for N = 3
    if N == 3:
        lhs = sum(I['a'])
        strict = lhs * lhs > q2
        assert I['tailc'] in (0, 1)
        assert (I['tailc'] == 1) == (I['c0'] == 0) == strict, ('A4', vec)
        stats['A4'] += 1
    big, small, sigma = I['big'], I['small'], I['sigma']
    n = I['n']
    # A1 + A2 over every signing of big entries (n small enough)
    if n <= 10:
        m = n - n % 2
        best = None
        for sg in product((1, -1), repeat=n):
            Z = sum(s * b for s, b in zip(sg, big))
            # A1: |Z| <= sigma + h  <=>  |Z| + p - sigma <= x
            if le_x(abs(Z) + p - sigma, 1, q2):
                S = Z
                for w in sorted(small, reverse=True):
                    S = S - w if S > 0 else S + w
                assert (abs(S) + p) ** 2 <= q2, ('A1', vec, sg)
                stats['A1'] += 1
            best = abs(Z) if best is None else min(best, abs(Z))
        # A2: best <= sum b - m(x - p)  <=>  m x <= sum b + m p - best
        rhs = sum(big) + m * p - best
        assert rhs >= 0 and m * m * q2 <= rhs * rhs, ('A2', vec)
        stats['A2'] += 1
    # A3
    if I['c0'] == 0:
        s, Q = I['s'], I['Q']
        # s < Q/h <=> s(x-p) < Q <=> s x < Q + s p
        assert s * s * q2 < (Q + s * p) ** 2, ('A3a', vec)
        # Q/h <= sqrt2 - d  <=> Q <= (x-p)(x-d) = q2 + p d - (p+d) x <=> (p+d) x <= q2 + pd - Q
        r = q2 + p * d - Q
        assert r >= 0 and (p + d) ** 2 * q2 <= r * r, ('A3b', vec)
        assert I['T'] == 0 and 8 * I['tailc'] == 2 ** N, ('A3c', vec)
        stats['A3'] += 1
    vge10 = v_ge(I, 10)
    # A6
    if n >= 3 or vge10:
        if I['c0'] > 0:
            assert I['T'] < I['c0'], ('A6', vec)
        else:
            assert I['T'] == 0
        if vge10:
            assert 1000 * I['T'] <= 869 * I['c0'], ('A6v', vec)
            stats['A6v'] += 1
        stats['A6'] += 1
    # A7, A8
    if n == 0:
        c0 = F(I['c0'], M)
        assert c0 > 0, ('A7a', vec)
        # c0(1+2v) >= 1 <=> 2 c0 W >= (1-c0)(q2 + p^2 - 2 p x) <=> (1-c0)(q2+p^2) - 2c0 W <= 2(1-c0) p x
        assert le_x((1 - c0) * (q2 + p * p) - 2 * c0 * I['W'], 2 * (1 - c0) * p, q2), ('A7b', vec)
        stats['A7'] += 1
        if v_le(I, F(1, 4)):
            assert 8 * I['tailc'] < 2 ** N, ('A8', vec)
            stats['A8'] += 1
    if (I['res'][0] + p) ** 2 == q2:
        stats['a3=h'] += 1


def family_A9(stats):
    from math import comb
    for A in range(1, 13):
        vec = [A, A] + [1] * (2 * A + 1)
        I = analyse(vec)
        m = 2 * A + 1
        assert I['n'] == 0 and I['T'] == 0, ('A9', A)
        pr1 = F(2 * comb(m, A), 2 ** m)
        assert F(8 * I['tailc'], 2 ** I['N']) == 1 - pr1, ('A9val', A)
        check(vec, stats)
        stats['A9'] += 1
        print('A9', A, '8*tail =', 1 - pr1, float(1 - pr1))


def special():
    out = []
    for K1 in range(1, 40):
        for K2 in range(1, K1 + 1):
            for k in range(1, 13, 2):
                if (K1 - K2) ** 2 + 2 * k <= 2 * (K1 + K2):
                    out.append([K1, K2] + [1] * k)
    for x in range(1, 30):
        for y in range(1, x + 1):
            out.append([x, y, y])
    out += [[15, 15, 5, 2], [7, 7, 3, 3, 3, 1], [160, 158, 18] + [1] * 15]
    return out


def main():
    seed, count = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    from collections import Counter
    stats = Counter()
    sp = special()
    for v in sp:
        check(v, stats)
        stats['special'] += 1
    for v in ([15, 15, 5, 2], [7, 7, 3, 3, 3, 1], [160, 158, 18] + [1] * 15):
        I = analyse(v)
        print('eq-case', v, 'c0', I['c0'], 'T', I['T'], '8tail*2^N', 8 * I['tailc'], '2^N', 2 ** I['N'])
    family_A9(stats)
    for _ in range(count):
        L = rng.randint(3, 14)
        mode = rng.randrange(4)
        if mode == 0:
            v = [rng.randint(1, rng.choice([3, 10, 40, 200])) for _ in range(L)]
        elif mode == 1:                       # two large + small tail (n = 0 / few big)
            K = rng.randint(2, 60)
            v = [K, rng.randint(max(1, K - 6), K)] + [rng.randint(1, max(1, K // rng.randint(2, 12))) for _ in range(L - 2)]
        elif mode == 2:                       # (K1,K2,1^k)
            K1 = rng.randint(1, 50)
            v = [K1, rng.randint(1, K1)] + [1] * (L - 2)
        else:                                 # aim at a3 = h: pick a1,a2,a3 then fix rest
            v = None
            for _t in range(50):
                a1 = rng.randint(1, 40); a2 = rng.randint(1, a1); a3 = rng.randint(1, a2)
                S = a1 + a2 + a3
                if S % 2:
                    continue
                r = S * S // 2 - a1 * a1 - a2 * a2 - a3 * a3
                if r < 0:
                    continue
                rest = []
                while r > 0 and len(rest) < 11:
                    t = min(a3, int(r ** 0.5))
                    t = rng.randint(max(1, t // 2), t) if t > 1 else t
                    rest.append(t); r -= t * t
                if r == 0:
                    v = [a1, a2, a3] + rest
                    break
            if v is None:
                v = [rng.randint(1, 30) for _ in range(L)]
        check(v, stats)
        stats['random'] += 1
    print(dict(sorted(stats.items())))
    print('ALL ASSERTIONS PASSED')


if __name__ == '__main__':
    main()
