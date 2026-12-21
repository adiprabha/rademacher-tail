"""Auditor U, Task 4c(A), Steps B/C: own re-implementations and exact tests.

modes:
  tables      -- own check of the 18 in-scope rows (+ the 3 out-of-scope rows of group 4)
                 with an independent rational form of test 1, and rederivation of the
                 row-7/8 constants by exact minimisation.
  finite      -- own re-implementation of the k<=440 finite reduction; reports count and
                 the minimum margin 2^k - total.
  cutoffs A   -- for every 1<=c<=b<=a<=A, k<=440 satisfying (5), check exactly that
                 q-c<=d, u0<=H-e-c, v0<=H+e-c, w0<=H+p0-c (cutoffs valid on real tuples).
  dom KMAX    -- exact test of the domination inequality (7) and of the stochastic
                 dominance itself, k<=KMAX, x on a 1/4 grid in (0,k), v on a 1/4 grid in [2,k+4].
  chain A K0  -- for real tuples a<=A, k>=K0, d<0, (5): check with exact rational lower
                 bounds that sum_i Q(v_i-2+p) < 1/2 (the inequality the d<0 proof reduces to).
"""
import sys
from fractions import Fraction as F
from math import comb, isqrt


def binom_prefix(k):
    """C[i] = #{patterns with S = k-2i}, cumulative G[m]=#{S>=m} via dict-free function."""
    row = [comb(k, i) for i in range(k + 1)]
    # cnt_ge[t] for integer t in [-k-1, k+1]
    ge = {}
    acc = 0
    for i in range(k + 1):          # S = k-2i descending
        acc += row[i]
        ge[k - 2 * i] = acc
    def count_gt(t):                  # #{S > t}, t integer
        if t >= k:
            return 0
        if t < -k:
            return 1 << k
        m = t + 1                     # S >= m
        # smallest support point >= m
        if (m - k) % 2:
            m += 1
        return ge[m] if m <= k else 0
    return count_gt


# ---------------------------------------------------------------- tables
def sqrt_lt_rational_test(f2, g2):
    """f + g < 1 for f=sqrt(f2), g=sqrt(g2) >= 0, exact."""
    h = 1 - f2 - g2
    return h > 0 and 4 * f2 * g2 < h * h


def tables():
    rho = F(1200, 1201)
    # in-scope groups: (label, r, beta, U, eta2, lam, n0, j0, rows)
    pos = [(F(7, 4), 1), (F(2), 2), (F(13, 4), 3), (F(4), 4)]
    groups = [
        ("d>=0 U=2", 2, 2, 2, F(8, 9), 1, 21, 3, pos + [(F(95, 24), 6), (F(4), 8)]),
        ("d>=0 U=1", 2, 2, 1, F(8, 9), 1, 21, 3, pos + [(F(9, 2), 6), (F(27, 5), 8)]),
        ("d<0", 1, 4, 1, F(49, 64), 3, 21, 2,
         [(F(2), 1), (F(2), 2), (F(4), 3), (F(6), 4), (F(8), 5), (F(12), 6)]),
        ("group4 (Section 2, out of scope)", 1, 1, 1, F(8, 9), 1, 20, 2,
         [(F(1), 1), (F(2), 2), (F(2), 4)]),
    ]
    ok = 0
    for lab, r, beta, U, eta2, lam, n0, j0, rows in groups:
        for j, (A, B) in enumerate(rows, j0):
            f2 = F(lam * lam * j * j, 4 * n0 * n0) / (A * B)
            g2 = eta2 / (rho * rho)
            t1 = sqrt_lt_rational_test(f2, g2)
            t2 = 9 * eta2 * beta * B * B >= 4 * (j - r) ** 3
            t3 = 9 * eta2 * U * A * B >= (j - r + U) ** 3
            print("%-34s j=%d A=%s B=%s test1=%s test2=%s (slack %s) test3=%s (slack %s)"
                  % (lab, j, A, B, t1, t2, 9 * eta2 * beta * B * B - 4 * (j - r) ** 3,
                     t3, 9 * eta2 * U * A * B - (j - r + U) ** 3))
            ok += t1 and t2 and t3
    # rho validity: k/(k+1/3) >= 1200/1201 for k >= 400
    print("rho valid at k=400:", F(400) / (400 + F(1, 3)) >= rho, " k=441:", F(441) / (441 + F(1, 3)) >= rho)
    # row constants: min of 4+6v^2-v and 4+8v^2 on [0,inf), and values at v=3/7
    v = F(1, 12)
    print("row7 min at v=1/12:", 4 + 6 * v * v - v, "== 95/24:", 4 + 6 * v * v - v == F(95, 24))
    v = F(3, 7)
    print("row7 at 3/7:", 4 + 6 * v * v - v, ">= 9/2:", 4 + 6 * v * v - v >= F(9, 2),
          " row8 at 3/7:", 4 + 8 * v * v, ">= 27/5:", 4 + 8 * v * v >= F(27, 5))
    print("row5 consts: 2+3/2-1/6-1/12 =", F(2) + F(3, 2) - F(1, 6) - F(1, 12))
    # j=1 d<0 middle range: 2s-3-8s^2/63 > 0 on [2,5] (concave): endpoints
    print("j=1 d<0 endpoints:", [2 * s - 3 - F(8 * s * s, 63) for s in (2, 5)])
    print("rows passing all three tests:", ok, "of", sum(len(g[8]) for g in groups))


# ---------------------------------------------------------------- finite
def finite():
    count = 0
    best = None
    for k in range(1, 441):
        cg = binom_prefix(k)
        full = 1 << k
        for c in range(1, k):
            V = k + c * c
            for q in range(1, k - c):
                z = q + 1
                u0 = max(q + c, V // z - c)
                v0 = max(u0, (2 * V + z * z) // (2 * z) - c)
                w0 = max(v0, (2 * V) // z - c)
                tot = 0
                for x in (q - c, u0, v0, w0):
                    tot += cg(x) + cg(x + 2 * c)
                if tot >= full:
                    print("FAIL", k, c, q, tot, full, flush=True)
                count += 1
                m = F(full - tot, full)
                if best is None or m < best[0]:
                    best = (m, k, c, q)
        if k % 110 == 0:
            print("k", k, "count", count, flush=True)
    print("finite: count", count, "min margin (1 - sum of 8 bounds) = %.6e at (k,c,q)=%s"
          % (float(best[0]), best[1:]))


# ---------------------------------------------------------------- cutoffs
def ge_sqrt(Y, m):
    """sqrt(Y) >= m exactly."""
    return m <= 0 or Y >= m * m


def cutoffs(A):
    n = bad = 0
    for k in range(1, 441):
        for a in range(1, A + 1):
            for b in range(1, a + 1):
                for c in range(1, b + 1):
                    p0, e = a + b, a - b
                    V = k + c * c
                    Y = p0 * p0 + e * e + 2 * V          # H^2
                    # (5): s>=1 <=> H >= p0+1 ; s+c<k <=> H < p0+k-c
                    if not ge_sqrt(Y, p0 + 1):
                        continue
                    if ge_sqrt(Y, p0 + k - c):
                        continue
                    q = isqrt(Y) - p0                    # floor(s), since p0 integer
                    z = q + 1
                    u0 = max(q + c, V // z - c)
                    v0 = max(u0, (2 * V + z * z) // (2 * z) - c)
                    w0 = max(v0, (2 * V) // z - c)
                    n += 1
                    # t >= bound  <=>  H >= bound + shift
                    checks = [ge_sqrt(Y, (q - c) + p0 + c),      # d = H-p0-c >= q-c
                              ge_sqrt(Y, u0 + e + c),           # H-e-c >= u0
                              ge_sqrt(Y, v0 - e + c),           # H+e-c >= v0
                              ge_sqrt(Y, w0 - p0 + c),          # H+p0-c >= w0
                              1 <= q < k - c]
                    if not all(checks):
                        bad += 1
                        print("CUTOFF FAIL", a, b, c, k, checks, flush=True)
    print("cutoffs: tuples a<=%d k<=440 under (5): %d, failures %d" % (A, n, bad))


# ---------------------------------------------------------------- dom
def dom(KMAX):
    n = bad = bad_sd = 0
    for k in range(1, KMAX + 1):
        p = k % 2
        cnt = [comb(k, i) for i in range(k + 1)]        # S = k-2i
        mass = {k - 2 * i: cnt[i] for i in range(k + 1)}
        cg = binom_prefix(k)
        ge_p = cg(p - 1)                                 # #{S >= p}
        # stochastic dominance: for every support y>=p, every integer w:
        # #{S-y > w}/#{S>=y} <= #{S-p > w}/#{S>=p}
        for y in range(p, k + 1, 2):
            ge_y = cg(y - 1)
            for w in range(-1, k - p + 1):
                if cg(y + w) * ge_p > cg(p + w) * ge_y:
                    bad_sd += 1
        # (7) on a 1/4 grid
        for x4 in range(1, 4 * k):
            x = F(x4, 4)
            ge_x = cg(-((-x.numerator) // x.denominator) - 1)          # #{S >= x}
            assert ge_x == sum(m for z, m in mass.items() if z >= x) or k > 30
            for v4 in range(8, 4 * k + 17):
                v = F(v4, 4)
                t = x + v
                lhs = cg(t.numerator // t.denominator)                 # #{S > t}
                t2 = v - 2 + p
                rhs = cg(t2.numerator // t2.denominator)
                n += 1
                if lhs * ge_p > rhs * ge_x:
                    bad += 1
                    print("(7) FAIL", k, x, v, flush=True)
    print("dom: k<=%d, (7) instances %d, failures %d; dominance failures %d" % (KMAX, n, bad, bad_sd))


# ---------------------------------------------------------------- chain
def chain(A, K0):
    SC = 1 << 30
    n = ok = 0
    worst = None
    kmax = 3 * A * A + 50
    for k in range(K0, kmax + 1):
        p = k % 2
        cg = binom_prefix(k)
        full = 1 << k
        def Qup(wlo):           # upper bound on #{S > w} for real w >= wlo (wlo Fraction)
            return cg(wlo.numerator // wlo.denominator)
        for a in range(1, A + 1):
            if 3 * a * a + 50 < k:
                continue
            for b in range(1, a + 1):
                for c in range(1, b + 1):
                    p0 = a + b
                    Y = 2 * (a * a + b * b + c * c + k)
                    if not ge_sqrt(Y, p0 + 1) or ge_sqrt(Y, p0 + k - c):
                        continue                         # not (5)
                    if ge_sqrt(Y, p0 + c):
                        continue                         # d >= 0
                    r = isqrt(Y * SC * SC)               # floor(H*SC)
                    slo = r - p0 * SC                    # <= s*SC
                    shi = slo + 1                        # >  s*SC
                    Mlo = max(2 * slo, (k * SC * SC) // shi)   # <= M*SC
                    vs = [2 * slo, Mlo, Mlo, Mlo + 2 * slo, Mlo + 2 * slo, Mlo + 2 * slo, Mlo + 4 * slo]
                    # Q(v-2+p) <= #{S > floor(vlo) - 2 + p}, vlo = v*SC lower bound
                    tot = sum(cg(vv // SC - 2 + p) for vv in vs)
                    n += 1
                    if 2 * tot < full:
                        ok += 1
                    else:
                        print("chain inconclusive/fail", a, b, c, k, flush=True)
                    if worst is None or (full - 2 * tot) * worst[1] < worst[0] * full:
                        worst = (full - 2 * tot, full, a, b, c, k)
        if k % 500 == 0:
            print("k", k, "n", n, flush=True)
    print("chain: d<0 tuples a<=%d, %d<=k<=3a^2+50: %d, sum Q(v_i-2+p) < 1/2 certified in %d; "
          "min margin (1/2 - sum) %.4e at (a,b,c,k)=%s" % (A, K0, n, ok, worst[0] / worst[1] / 2 if worst else 0, worst[2:] if worst else None))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "tables":
        tables()
    elif mode == "finite":
        finite()
    elif mode == "cutoffs":
        cutoffs(int(sys.argv[2]))
    elif mode == "dom":
        dom(int(sys.argv[2]))
    elif mode == "chain":
        chain(int(sys.argv[2]), int(sys.argv[3]))
