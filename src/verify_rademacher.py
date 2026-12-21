"""Exact checks for the three-weight and lattice-unimodality proofs.
Run with Python 3.8 or newer. Only standard library modules are needed.
The code uses explicit exceptions so it also works with python -O.
"""

from fractions import Fraction as F
from itertools import accumulate
from math import comb


def check_tables():
    # Each group gives (r, beta, U, eta^2, loss, lower bound on sqrt(K),
    # lower bound on K/L^2, first j, sequence of (a_j,b_j)).
    pos = [(F(7, 4), 1), (2, 2), (F(13, 4), 3), (4, 4)]
    groups = [
        (2, 2, 2, F(8, 9), 1, 21, F(1200, 1201), 3,
         pos + [(F(95, 24), 6), (4, 8)]),
        (2, 2, 1, F(8, 9), 1, 21, F(1200, 1201), 3,
         pos + [(F(9, 2), 6), (F(27, 5), 8)]),
        (1, 4, 1, F(49, 64), 3, 21, F(1200, 1201), 2,
         [(2, 1), (2, 2), (4, 3), (6, 4), (8, 5), (12, 6)]),
        (1, 1, 1, F(8, 9), 1, 20, F(1200, 1201), 2,
         [(1, 1), (2, 2), (2, 4)]),
    ]
    rows = 0
    for r, beta, cap, eta2, loss, root, ratio, start, pairs in groups:
        for j, (a, b) in enumerate(pairs, start):
            # f^2 = (loss*j/(2*root*sqrt(a*b)))^2.
            # Check (1-f)*ratio > eta via 1+f^2-eta^2/ratio^2 > 2f.
            f2 = F((loss*j)**2, 4*root**2) / (a*b)
            y = 1 + f2 - eta2/ratio**2
            if not (f2 < 1 and y > 0 and y*y > 4*f2):
                raise ArithmeticError(("rounding", r, beta, cap, j))
            if 9*eta2*beta*b*b < 4*(j-r)**3:
                raise ArithmeticError(("left endpoint", r, beta, cap, j))
            if 9*eta2*cap*a*b < (j-r+cap)**3:
                raise ArithmeticError(("right endpoint", r, beta, cap, j))
            rows += 1
    return rows


def check_three_weights():
    count = 0
    for k in range(1, 441):
        P = [0]
        for i in range(k+1):
            P.append(P[-1] + comb(k, i))

        def T(t):
            return P[max(0, (k-t+1)//2)]

        limit = 1 << k
        for c in range(1, k):
            V = k+c*c
            for q in range(1, k-c):
                z = q+1
                u = max(q+c, V//z-c)
                v = max(u, (2*V+z*z)//(2*z)-c)
                w = max(v, 2*V//z-c)
                total = (T(q-c)+T(q+c)+T(u)+T(u+2*c)
                         +T(v)+T(v+2*c)+T(w)+T(w+2*c))
                if total >= limit:
                    raise ArithmeticError(("three weights", k, c, q))
                count += 1
    return count


def cuts(K, m, M):
    # Four lower bounds for thresholds in the common lattice units.
    z = m+2
    u = max(max(m, 0)+2*M, K//z)
    v = max(u, (2*K+z*z)//(2*z))
    return m, u, v, max(v, 2*K//z)


def check_lattice_envelopes():
    count = 0
    for K in range(1, 400):
        C = 3*K+1
        for m in range(K%2, K, 2):
            L = [t+1-(t-K)%2 for t in cuts(K, m, 3)]
            low, high = 0, 24
            for R in range(1+K%2, K+2, 2):
                total = sum(max(0, R-e) for e in L)
                A, B = 24*C*(total-R), R*(R*R-C)
                # Intersect the integer interval with A <= slope*B.
                if B > 0:
                    low = max(low, -((-A)//B))
                elif B < 0:
                    high = min(high, A//B)
                elif A > 0:
                    raise ArithmeticError(("zero denominator", K, m, R))
            if low > high:
                raise ArithmeticError(("empty interval", K, m))
            count += 1
    return count


def add_sign(P, w):
    return [x+y for x, y in zip(P+[0]*w, [0]*w+P)]


def check_ones_and_twos():
    count = 0
    base = [1]
    for j in range(100):
        P = base
        for i in range(400-4*j):
            K = i+4*j
            M = 2 if j else 1
            W = i+2*j
            C = [0]+list(accumulate(P))
            for m in range(K%2, K, 2):
                total = sum(C[max(0, (W-t+1)//2)] for t in cuts(K, m, M))
                if 2*total > C[-1]:
                    raise ArithmeticError(("ones and twos", i, j, m))
                count += 1
            P = add_sign(P, 1)
        base = add_sign(base, 2)
    return count


def check_weak_inequality():
    # Optional result for the one-sided left side and lattice half-mesh <= b.
    count = 0
    for n in range(400):
        C = 3*n+4
        for m in range(-1, 40):
            p = m%2
            L = [t+1-(t-p)%2 for t in cuts(n, m, 1)[1:]]

            def valid(R, u):
                total = max(0, R-m-1)+2*sum(max(0, R-e) for e in L)
                return 3*C*total <= R*(6*C+u*(R*R-C))

            if not any(all(valid(R, u) for R in range(p+1, 100, 2))
                       for u in (3, 5, 6)):
                raise ArithmeticError(("weak inequality", n, m))
            count += 1
    return count


if __name__ == "__main__":
    for function, expected in [
        (check_tables, 21),
        (check_three_weights, 14100680),
        (check_lattice_envelopes, 39800),
        (check_ones_and_twos, 2676500),
        (check_weak_inequality, 16400),
    ]:
        actual = function()
        if actual != expected:
            raise ArithmeticError((function.__name__, actual, expected))
        print(function.__name__, actual, "passed", flush=True)

