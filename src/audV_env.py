"""Auditor V, Step C: independent re-implementation of the external checks
check_lattice_envelopes, check_ones_and_twos, check_weak_inequality (own code,
not importing src.verify_rademacher), plus the (2)-tests of the 4th table group.

python3 -m src.runlog --range "..." -- python3 -m src.audV_env [env|ones|weak|tables]
Exact Fractions / integers only.
"""
import sys
from fractions import Fraction as F
from math import floor


def ell(t, p):
    """rounded length: (largest grid point <= t of parity p... ) i.e.
    ell = g - 1 with g = smallest point of p+2Z strictly greater than t (t rational)."""
    t = F(t)
    k = floor((t - p) / 2)          # largest k with p+2k <= t
    g = p + 2 * (k + 1)             # smallest grid point > t
    return g - 1


def lower_bounds(K, m, B, exact):
    """Lower bounds for the 4 scaled thresholds when s in [m, m+2), b/delta >= B.
    exact=True uses rational K/z etc. (all strict lower bounds); exact=False uses
    the document's floors."""
    z = m + 2
    if exact:
        l2 = max(F(m + 2 * B), F(K, z))
        l3 = max(l2, F(2 * K + z * z, 2 * z)) if z * z <= 2 * K else l2
        l4 = max(l3, F(2 * K, z))
    else:
        l2 = max(m + 2 * B, K // z)
        l3 = max(l2, (2 * K + z * z) // (2 * z))
        l4 = max(l3, (2 * K) // z)
    return [F(m), l2, l3, l4]


def feasible_v(K, m, B, exact, integer_box=True):
    """Set of real v with  sum_i (1 - E_i/W)_+ - 1 <= v (W^2 - C)/(24 C)  for all
    W in {1+p, 3+p, ..., K+1}; returns (lo, hi) for the slope c = v/(24C) scaled back to v."""
    p = K % 2
    C = 3 * K + 1
    E = [ell(t, p) for t in lower_bounds(K, m, B, exact)]
    lo, hi = F(-10 ** 9), F(10 ** 9)
    for W in range(1 + p, K + 2, 2):
        g = sum(max(F(0), 1 - F(e, W)) for e in E) - 1     # need g <= c*(W^2 - C)
        d = W * W - C
        if d > 0:
            lo = max(lo, g / d)
        elif d < 0:
            hi = min(hi, g / d)
        elif g > 0:
            return None
    lo, hi = lo * 24 * C, hi * 24 * C
    if integer_box:
        import math
        ilo = max(0, math.ceil(lo))
        ihi = min(24, math.floor(hi))
        return (lo, hi, ilo <= ihi)
    return (lo, hi, lo <= hi)


def run_env():
    n = n_real = n_int = n_exact = 0
    worst_gap = None
    for K in range(1, 400):
        for m in range(K % 2, K - 1, 2):    # m <= K-2, parity K
            n += 1
            lo, hi, ok_int = feasible_v(K, m, 3, exact=False)
            if lo <= hi:
                n_real += 1
            if ok_int:
                n_int += 1
            lo2, hi2, ok2 = feasible_v(K, m, 3, exact=True, integer_box=False)
            if ok2:
                n_exact += 1
            gap = hi - lo
            if worst_gap is None or gap < worst_gap[0]:
                worst_gap = (gap, K, m, lo, hi)
    print(f"[env] pairs (K,m)={n}; real-v feasible (floor cutoffs)={n_real}; "
          f"integer v in [0,24] feasible={n_int}; real-v feasible (exact rational cutoffs)={n_exact}")
    g, K, m, lo, hi = worst_gap
    print(f"[env] narrowest real interval: K={K} m={m} v in [{float(lo):.4f},{float(hi):.4f}]")


def run_ones():
    """Weights: i ones, j twos (delta units). K=i+4j<400. For each m (parity K,
    0<=m<=K-2) check 2 * sum_t #(R > t) <= 2^(i+j) at the document's cutoffs with B=M.
    Own counting: law as dict value->count by incremental convolution, suffix sums."""
    count = fails = 0
    worst = None
    for j in range(0, 100):
        # law of j twos
        law = {0: 1}
        for _ in range(j):
            nl = {}
            for v, c in law.items():
                nl[v + 2] = nl.get(v + 2, 0) + c
                nl[v - 2] = nl.get(v - 2, 0) + c
            law = nl
        i = 0
        while i + 4 * j < 400:
            K = i + 4 * j
            M = 2 if j else 1
            if K > 0:
                tot = 2 ** (i + j)
                W0 = i + 2 * j
                arr = [0] * (2 * W0 + 2)          # arr[v+W0] = count at value v
                for v, c in law.items():
                    arr[v + W0] += c
                suf = [0] * (2 * W0 + 3)          # suf[x] = sum arr[x:]
                for x in range(2 * W0 + 1, -1, -1):
                    suf[x] = suf[x + 1] + arr[x]

                def gt(t):                        # #(R > t), integer t >= -W0
                    x = t + 1 + W0
                    return suf[x] if x <= 2 * W0 + 1 else 0
                for m in range(K % 2, K - 1, 2):
                    lbs = lower_bounds(K, m, M, exact=False)
                    s = sum(gt(int(t)) for t in lbs)
                    count += 1
                    if 2 * s > tot:
                        fails += 1
                    sl = F(1, 2) - F(s, tot)
                    if worst is None or sl < worst[0]:
                        worst = (sl, i, j, m)
            # add one more 1
            nl = {}
            for v, c in law.items():
                nl[v + 1] = nl.get(v + 1, 0) + c
                nl[v - 1] = nl.get(v - 1, 0) + c
            law = nl
            i += 1
    print(f"[ones] comparisons={count} failures={fails} min slack (1/2 - sum q at cutoffs)={worst[0]} "
          f"at i={worst[1]} j={worst[2]} m={worst[3]}")


def run_weak():
    count = fails = 0
    for n in range(400):
        C = 3 * n + 4
        for m in range(-1, 40):
            p = m % 2
            z = m + 2
            l2 = max(max(m, 0) + 2, n // z)
            l3 = max(l2, (2 * n + z * z) // (2 * z))
            l4 = max(l3, (2 * n) // z)
            E = [ell(t, p) for t in (l2, l3, l4)]
            ok_any = False
            for v in (3, 5, 6):
                ok = True
                for W in range(p + 1, 100, 2):
                    lhs = F(max(0, W - m - 1), 2 * W) + sum(max(F(0), 1 - F(e, W)) for e in E)
                    rhs = 1 + F(v * (W * W - C), 6 * C)
                    if lhs > rhs:
                        ok = False
                        break
                if ok:
                    ok_any = True
                    break
            count += 1
            if not ok_any:
                fails += 1
    print(f"[weak] pairs={count} failures={fails}")


def run_tables():
    import math
    rho = F(1200, 1201)
    eta2 = F(8, 9)
    r, beta, U, lam, n0 = 1, 1, 1, 1, 20
    for j, (A, B) in zip((2, 3, 4), [(1, 1), (2, 2), (2, 4)]):
        # test 1: (1 - f) rho > eta, f = lam j /(2 n0 sqrt(AB)); exact: f^2 = (lam j)^2/(4 n0^2 A B)
        f2 = F((lam * j) ** 2, 4 * n0 * n0 * A * B)
        # (1-f) rho > eta  <=>  1 - f > eta/rho  <=> f < 1 - eta/rho ; eta/rho = sqrt(eta2)/rho
        # with x = 1 - eta/rho > 0 check f^2 < x^2 via:  eta/rho < 1 - f  <=> eta2/rho^2 < (1-f)^2
        # (1-f)^2 = 1 - 2f + f^2 ; need 2f < 1 + f2 - eta2/rho^2 = y  <=> 4 f2 < y^2 (y>0)
        y = 1 + f2 - eta2 / rho ** 2
        t1 = f2 < 1 and y > 0 and 4 * f2 < y * y
        t2 = 9 * eta2 * beta * B * B >= 4 * (j - r) ** 3
        t3 = 9 * eta2 * U * A * B >= (j - r + U) ** 3
        print(f"[tables] j={j} (A,B)=({A},{B}) test1={t1} (f={math.sqrt(f2):.4f}, eta/rho="
              f"{math.sqrt(eta2)/float(rho):.4f}) test2={t2} ({9*eta2*beta*B*B} vs {4*(j-r)**3}) "
              f"test3={t3} ({9*eta2*U*A*B} vs {(j-r+U)**3})")


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part in ("tables", "all"):
        run_tables()
    if part in ("env", "all"):
        run_env()
    if part in ("weak", "all"):
        run_weak()
    if part in ("ones", "all"):
        run_ones()
