"""Auditor A4, Task 4d: independent exact-rational verifier for external claim T4.

Written BLIND (before reading memos/external_round3.md or src/ext_poly_cert.py),
from the statement + ingredient list only.  Every certifying step uses Fraction/int.

Run: python3 -m src.audA4_cert
"""
from fractions import Fraction as F
from math import comb

C = [3805, 6855, 1113, -1649, -1352, 1067, 669, -288, -677, 452]
B = [10000, 5350, 730, 40, 1, 0, -1, 1, 12, -380]
OK = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    OK.append(bool(cond))


# ---------------------------------------------------------------- polynomials
def cheb(n):
    """T_0..T_n as integer coefficient lists (index = power)."""
    T = [[1], [0, 1]]
    for k in range(2, n + 1):
        a = [0] + [2 * x for x in T[k - 1]]
        b = T[k - 2] + [0] * (len(a) - len(T[k - 2]))
        T.append([x - y for x, y in zip(a, b)])
    return T


def peval(p, x):
    s = F(0)
    for c in reversed(p):
        s = s * x + c
    return s


def shift_scale(p, l, w):
    """coefficients of q(u) = p(l + w u)."""
    n = len(p) - 1
    q = [F(0)] * (n + 1)
    for i, a in enumerate(p):  # a (l + w u)^i
        for k in range(i + 1):
            q[k] += a * comb(i, k) * F(l) ** (i - k) * F(w) ** k
    return q


def bern_max(p, l, r):
    """max Bernstein coefficient of p on [l,r] (upper bound for max p there)."""
    q = shift_scale(p, F(l), F(r) - F(l))
    n = len(q) - 1
    return max(sum(F(comb(k, i), comb(n, i)) * q[i] for i in range(k + 1)) for k in range(n + 1))


def bern_cert(p, l, r, bound, depth=0, log=None):
    """prove p <= bound on [l,r] (closed) by adaptive Bernstein subdivision; strict if < used."""
    m = bern_max(p, l, r)
    if m <= bound:
        log.append((l, r, m))
        return True
    if depth > 30:
        return False
    mid = (F(l) + F(r)) / 2
    return bern_cert(p, l, mid, bound, depth + 1, log) and bern_cert(p, mid, r, bound, depth + 1, log)


def pdiv_rem(a, b):
    a = [F(x) for x in a]
    while a and a[-1] == 0:
        a.pop()
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        d = len(a) - len(b)
        for i, x in enumerate(b):
            a[d + i] -= f * x
        a.pop()
        while a and a[-1] == 0:
            a.pop()
    return a


def deriv(p):
    return [i * p[i] for i in range(1, len(p))]


def sturm_count(p, l, r):
    """number of distinct real roots of p in (l, r]."""
    seq = [[F(x) for x in p], [F(x) for x in deriv(p)]]
    while True:
        rr = pdiv_rem(seq[-2], seq[-1])
        if not rr:
            break
        seq.append([-x for x in rr])

    def var(x):
        vals = [peval(s, F(x)) for s in seq]
        vals = [v for v in vals if v != 0]
        return sum(1 for u, v in zip(vals, vals[1:]) if (u > 0) != (v > 0))
    return var(l) - var(r)


# ---------------------------------------------------------------- constants
def arctan_inv(k, terms):
    """lower, upper bounds for arctan(1/k) from alternating series partial sums."""
    s = F(0)
    parts = []
    for i in range(terms):
        s += F((-1) ** i, (2 * i + 1) * k ** (2 * i + 1))
        parts.append(s)
    a, b = parts[-1], parts[-2]
    return min(a, b), max(a, b)


def pi_bounds():
    a5 = arctan_inv(5, 14)
    a239 = arctan_inv(239, 6)
    return 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]


PI_LO, PI_HI = pi_bounds()
S_LO, S_HI = F(14142135623730, 10 ** 13), F(14142135623731, 10 ** 13)
LAM_LO, LAM_HI = PI_LO / (2 * S_HI), PI_HI / (2 * S_LO)


def cos_lo(x):
    """lower bound for cos x, any real x: 1 - x^2/2 + x^4/24 - x^6/720 + x^8/8! - x^10/10!."""
    x = F(x)
    s, t = F(0), F(1)
    for k in range(6):
        s += t
        t = -t * x * x / ((2 * k + 1) * (2 * k + 2))
    return s


def exp_lo(u, terms=60):
    """lower bound for e^u, u >= 0 (positive Taylor partial sum)."""
    u = F(u)
    s, t = F(0), F(1)
    for k in range(terms):
        s += t
        t = t * u / (k + 1)
    return s


def main():
    # --- constants
    check("pi enclosure: 3.14159265358979 < PI_LO <= pi <= PI_HI < 3.14159265358980",
          F(314159265358979, 10 ** 14) < PI_LO < PI_HI < F(314159265358980, 10 ** 14))
    check("sqrt2 enclosure by squares", S_LO ** 2 < 2 < S_HI ** 2)
    print("lambda in [%.15f, %.15f]" % (float(LAM_LO), float(LAM_HI)))

    # --- 1. polynomial P = 1e-4 sum c_j T_j
    T = cheb(9)
    P = [F(0)] * 10
    for j, c in enumerate(C):
        for i, t in enumerate(T[j]):
            P[i] += F(c * t, 10000)
    print("P monomial coeffs:", [str(x) for x in P])
    print("P(-1)=%s P(0)=%s P(1)=%s" % (peval(P, F(-1)), peval(P, F(0)), peval(P, F(1))))
    check("P(0) = -6/10000 < 0", peval(P, F(0)) == F(-6, 10000))
    logA, logB = [], []
    cA = bern_cert(P, F(-1), F(0), F(0), log=logA)
    Pm1 = P[:]
    Pm1[0] -= 1
    cB = bern_cert(Pm1, F(0), F(1), F(0), log=logB)
    check("Bernstein: P <= 0 on [-1,0] (closed) [%d boxes]" % len(logA), cA)
    check("Bernstein: P <= 1 on [0,1] (closed) [%d boxes]" % len(logB), cB)
    for l, r, m in logA + logB:
        print("   box [%s,%s] max-bern %.6f" % (l, r, float(m)))
    # strict version via Sturm: no roots of P in [-1,0], none of P-1 in [0,1]
    nA = sturm_count(P, F(-1), F(0)) + (1 if peval(P, F(-1)) == 0 else 0)
    nB = sturm_count(Pm1, F(0), F(1)) + (1 if peval(Pm1, F(0)) == 0 else 0)
    print("Sturm: roots of P in [-1,0]: %d; roots of P-1 in [0,1]: %d" % (nA, nB))
    check("Sturm: P < 0 strictly on [-1,0] and P < 1 strictly on [0,1]",
          nA == 0 and nB == 0 and peval(P, F(-1)) < 0 and peval(Pm1, F(1)) < 0)
    # sanity T_j(cos t) = cos(jt) numerically at a point (identity is classical)
    import math
    tt = 0.7
    check("NUMERICAL sanity T_j(cos t)=cos(jt)",
          all(abs(sum(float(a) * math.cos(tt) ** i for i, a in enumerate(T[j])) - math.cos(j * tt)) < 1e-12
              for j in range(10)))

    # --- range facts
    check("9*lambda <= 4*pi  (9 <= 8 sqrt2: 81 <= 128)", 81 <= 128)
    check("5*lambda/4 < pi/2 (5 < 4 sqrt2: 25 < 32)", 25 < 32)
    check("2*lambda/4 < pi/2 (trivial from previous)", True)

    # --- 4. lower bounds j=1,2 : phi(j lam) >= cos(j lam/4)^16 >= cos_lo(j LAM_HI/4)^16
    # cos decreasing on [0, pi]; j LAM_HI/4 < pi/2 so cos_lo>0 there.
    lo = {}
    for j in (1, 2):
        x = j * LAM_HI / 4
        assert x < PI_LO / 2
        cl = cos_lo(x)
        assert cl > 0
        lo[j] = cl ** 16
        print("j=%d: phi(j lam) >= %.8f ; need >= %s" % (j, float(lo[j]), F(B[j], 10000)))
        check("phi(%d lam) >= b_%d/1e4" % (j, j), lo[j] >= F(B[j], 10000))

    # --- 3. upper bounds |phi(j lam)| <= exp(-m^2/2), m = min(t, 4pi - t)
    up = {}
    for j in (3, 4, 6, 7, 8, 9):
        mlo = min(j * LAM_LO, 4 * PI_LO - j * LAM_HI)
        assert mlo > 0
        up[j] = 1 / exp_lo(mlo * mlo / 2)
        need = F(abs(B[j]), 10000)
        print("j=%d: m >= %.6f, |phi| <= %.8f ; need |phi| <= %s" % (j, float(mlo), float(up[j]), need))
        # c_j<0 needs phi <= b_j/1e4 (b_j>=0); c_j>0 needs phi >= b_j/1e4 (b_j<=0)
        if C[j] < 0:
            check("c_%d<0: phi(%d lam) <= b/1e4" % (j, j), B[j] >= 0 and up[j] <= need)
        else:
            check("c_%d>0: phi(%d lam) >= b/1e4" % (j, j), B[j] <= 0 and up[j] <= need)
    check("c_5>0, b_5=0: phi(5 lam)>=0 since each |a_i| 5 lam <= 5lam/4 < pi/2", C[5] > 0 and B[5] == 0)
    check("j=0: phi(0)=1=b_0/1e4", B[0] == 10000)

    # --- 7. arithmetic
    S = sum(c * b for c, b in zip(C, B))
    print("sum c_j b_j =", S)
    check("sum c_j b_j / 1e8 = 75288587/1e8", S == 75288587)
    # --- 6. Hoeffding tail: 2 e^-9 < 1/4000  <=>  e^9 > 8000
    e9 = exp_lo(9, 40)
    check("e^9 >= %.4f > 8000" % float(e9), e9 > 8000)
    bound = F(S, 10 ** 8) - F(1, 4000)
    check("final bound = 75263587/1e8 > 3/4", bound == F(75263587, 10 ** 8) and bound > F(3, 4))
    print("ALL PASS" if all(OK) else "SOME FAIL")


if __name__ == "__main__":
    main()
