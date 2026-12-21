"""Reviewer L2 (round 5, blind): rigorous rational bounds for T7 and T10.

All decisions use exact Fractions.  exp(x) is enclosed by a Taylor sum with an
explicit geometric remainder bound (proved in memos/blind_L2.md, section T10).

    python3 -m src.r5L2_t10
"""
from fractions import Fraction as Fr
import math
import sys

PI_HI = Fr(355, 113)          # 355/113 > pi  (355/113 = 3.14159292..., pi = 3.14159265...)
ROUND = 2 ** 64


def _down(x):
    return Fr(math.floor(x * ROUND), ROUND)


def _up(x):
    return Fr(math.ceil(x * ROUND), ROUND)


def _exp_nonneg(x):
    """(lo, hi) with lo <= e^x <= hi for rational x >= 0.
    lo = S_N(x) (all terms positive); hi = S_N(x) + x^(N+1)/(N+1)! * 1/(1 - x/(N+2)),
    valid since sum_{k>N} x^k/k! <= x^(N+1)/(N+1)! * sum_j (x/(N+2))^j when x < N+2."""
    assert x >= 0
    N = max(25, int(3 * x) + 25)
    s = Fr(0)
    term = Fr(1)
    for k in range(N + 1):
        if k > 0:
            term = term * x / k
        s += term
    term_next = term * x / (N + 1)
    rem = term_next / (1 - x / (N + 2))
    return _down(s), _up(s + rem)


def exp_bounds(x):
    """(lo, hi) rational with lo <= e^x <= hi; x rational."""
    x = Fr(x)
    xl, xh = _down(x), _up(x)           # e^ monotone: enclose using rounded args
    if xl >= 0:
        lo = _exp_nonneg(xl)[0]
    else:
        lo = _down(1 / _exp_nonneg(-xl)[1])
    if xh >= 0:
        hi = _exp_nonneg(xh)[1]
    else:
        hi = _up(1 / _exp_nonneg(-xh)[0])
    return lo, hi


def exp_hi(x):
    return exp_bounds(x)[1]


def exp_lo(x):
    return exp_bounds(x)[0]


def integral_bounds(eta, v, D, M):
    """Rigorous (lo, hi) for int_0^D exp(h(t)) dt, h(t) = (1+eta) t - v t^2/2 (concave for v>=0).
    On [a,b]: min h at an endpoint (concavity); max h at endpoint or at vertex (1+eta)/v."""
    eta, v, D = Fr(eta), Fr(v), Fr(D)
    h = lambda t: (1 + eta) * t - v * t * t / 2
    tstar = (1 + eta) / v if v > 0 else None
    lo = hi = Fr(0)
    for i in range(M):
        a, b = D * i / M, D * (i + 1) / M
        ha, hb = h(a), h(b)
        hmax = max(ha, hb)
        if tstar is not None and a <= tstar <= b:
            hmax = max(hmax, h(tstar))
        hi += (b - a) * exp_hi(hmax)
        lo += (b - a) * exp_lo(min(ha, hb))
    return lo, hi


def C_hi_on(eta, D, va, vb, M):
    """Upper bound of C_eta(D, v) for all v in [va, vb] (0 <= va <= vb).
    C = e^{(D^2/2-D)v} (1 + v + v*I(v)); I(v) is decreasing in v; v <= vb.
    The prefactor exponent (D^2/2-D) v is maximised at va if D^2/2-D <= 0."""
    D = Fr(D)
    k = D * D / 2 - D
    assert k <= 0
    pref = exp_hi(k * va)
    I = integral_bounds(eta, va, D, M)[1]
    return pref * (1 + vb + vb * I)


def sqrt_hi(y):
    """rational r >= sqrt(y), y >= 0 rational."""
    r = Fr(math.isqrt(math.ceil(y * 10 ** 12)) + 1, 10 ** 6)
    assert r * r >= y
    return r


def tail_bound(eta, D, V0):
    """Upper bound of C_eta(D,v) for v >= V0, using int_0^D <= int_R = e^{(1+eta)^2/(2v)} sqrt(2 pi / v)
    and monotonicity (proved in memo) of e^{kv}(1+v) and e^{kv + (1+eta)^2/(2v)} sqrt(v)."""
    D, V0 = Fr(D), Fr(V0)
    k = D * D / 2 - D
    return exp_hi(k * V0) * (1 + V0) + exp_hi(k * V0 + Fr((1 + eta) ** 2) / (2 * V0)) * sqrt_hi(2 * PI_HI * V0)


def main():
    ok = True
    print("exp sanity: e in", [float(z) for z in exp_bounds(1)])
    # ---- T7: C_eta(1, v) < 1/6 for v >= 10 (eta = 1 dominates eta = 0) ----
    t7 = tail_bound(1, 1, 10)
    print("T7: sup_{v>=10} C_1(1,v) <=", t7, "=", float(t7), " < 1/6:", t7 < Fr(1, 6))
    ok &= t7 < Fr(1, 6)
    a = 1 + exp_hi(-2)
    print("T7: (1+e^-2)^2 <=", float(a * a), " <= 2:", a * a <= 2)
    ok &= a * a <= 2
    # ---- T10(a), row 1: v in [0, 7/2], D = 2 ----
    targets = {(0, 2): Fr(9), (1, 2): Fr(61, 5), (0, Fr(3, 2)): Fr(3), (1, Fr(3, 2)): Fr(31, 8)}
    found = {}
    G = 140
    for eta in (0, 1):
        D = 2
        worst = Fr(0)
        for i in range(G):
            va, vb = Fr(7, 2) * i / G, Fr(7, 2) * (i + 1) / G
            c = C_hi_on(eta, D, va, vb, 60)
            worst = max(worst, c)
        found[(eta, D)] = worst
        print(f"T10a row1 eta={eta} D=2: sup_[0,7/2] C <= {float(worst):.6f} target {targets[(eta, 2)]}:",
              worst <= targets[(eta, 2)])
        ok &= worst <= targets[(eta, 2)]
    # ---- T10(a), row 2: v >= 7/2, D = 3/2 ; grid on [7/2, V0], tail beyond ----
    V0 = Fr(8)
    for eta in (0, 1):
        D = Fr(3, 2)
        worst = Fr(0)
        G2 = 90
        for i in range(G2):
            va, vb = Fr(7, 2) + (V0 - Fr(7, 2)) * i / G2, Fr(7, 2) + (V0 - Fr(7, 2)) * (i + 1) / G2
            worst = max(worst, C_hi_on(eta, D, va, vb, 60))
        tb = tail_bound(eta, D, V0)
        print(f"T10a row2 eta={eta} D=3/2: sup_[7/2,8] C <= {float(worst):.6f}; sup_[8,inf) <= {float(tb):.6f};"
              f" target {targets[(eta, D)]}:", max(worst, tb) <= targets[(eta, D)])
        ok &= max(worst, tb) <= targets[(eta, D)]
        found[(eta, D)] = max(worst, tb)
    # ---- T10(b) ----
    def bracket_hi(n, D, C):
        D = Fr(D)
        Q = exp_hi(-2 * D)
        E = exp_hi(-D / 2)
        En = exp_hi(-D) ** n
        return 4 + 2 * C * (((1 + Q) ** n - 1) * (1 + E) + (1 + Q) ** n * En)

    def B(n):
        r = (n + 1) // 2
        return math.comb(2 * r, r)

    NMAX = 60
    for (eta, D), C in targets.items():
        minmargin = None
        for n in range(3, NMAX + 1):
            if n % 2 != eta:
                continue
            bh = bracket_hi(n, D, C)
            good = bh < B(n)
            ok &= good
            if not good:
                print("T10b FAIL", eta, D, n, float(bh), B(n))
            m = Fr(B(n)) - bh
            if minmargin is None or m < minmargin[0]:
                minmargin = (m, n, bh)
        print(f"T10b eta={eta} D={D} C={C}: n=3..{NMAX} (parity {eta}) all bracket<B_n; min margin "
              f"{float(minmargin[0]):.5f} at n={minmargin[1]} (bracket<={float(minmargin[2]):.5f})")
        # tail n > NMAX: bracket <= 4 + K a^m, B_n >= 2*3^(m-1), m = ceil(n/2) >= M0
        Dq = Fr(D)
        K = 2 * C * (1 + exp_hi(-Dq / 2) + exp_hi(-3 * Dq))
        aa = (1 + exp_hi(-2 * Dq)) ** 2
        M0 = (NMAX + 1 + 1) // 2
        H = 2 * Fr(3) ** (M0 - 1) - K * aa ** M0 - 4
        print(f"   tail: K={float(K):.4f}, a=(1+q)^2<={float(aa):.6f}<3, H(M0={M0})={float(H):.4e} > 0:", H > 0 and aa < 3)
        ok &= H > 0 and aa < 3
    # B_n >= 2*3^(m-1) sanity for m<=40
    ok &= all(math.comb(2 * m, m) >= 2 * 3 ** (m - 1) for m in range(1, 41))
    print("ALL OK" if ok else "SOMETHING FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
