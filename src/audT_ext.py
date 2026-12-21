"""Auditor T, Task 4b: independent replay of external proof (K1, K2, 1^k) family.

Modes (run via python3 -m src.audT_ext <mode> ...):
  sec6            independent replay of (10) for 1 <= k < 400, all m; min margin.
  sweep KMAX      direct exact check of Pr(X>sqrt2) <= 1/8 on all 1<=K2<=K1<=KMAX,
                  0<=k<=4*K1^2, plus the equality characterisation both directions.
  mix KMAX        exact check of the mixture (Sec. 3) and formula (5) for k<=KMAX.
  slack K...      for K1=K2=K, k near 4K (k>=400): exact 2*sum Q, exact mixture
                  bound E max_j(j-L_j/R)_+, and the slack of (6) (high-precision).
All decisions use integers / Fractions; (6) slack is reported at 60 digits (NUMERICAL).
"""
import sys
from fractions import Fraction
from math import comb, isqrt
from decimal import Decimal, getcontext


def prefix_counts(k):
    """P[r] = sum_{i<r} C(k,i), r = 0..k+1."""
    P = [0]
    c = 1
    for i in range(k + 1):
        P.append(P[-1] + c)
        c = c * (k - i) // (i + 1)
    return P


def tail_count_ge(P, k, s):
    """#{sign patterns of k signs with S >= s}, s integer. S = k - 2i, i = #negatives."""
    if s > k:
        return 0
    imax = (k - s) // 2          # i <= imax  <=> k-2i >= s
    if imax >= k:
        return 1 << k
    return P[imax + 1]


def tail_count_gt_int(P, k, a):
    return tail_count_ge(P, k, a + 1)


def sec6():
    checks = 0
    worst = None
    for k in range(1, 400):
        P = prefix_counts(k)
        for m in range(k % 2, k, 2):
            b = m + 2
            c2 = max(b, k // b)
            c3 = max(c2, (2 * k + b * b) // (2 * b))
            c4 = max(c3, (2 * k) // b)
            tot = sum(tail_count_gt_int(P, k, a) for a in (m, c2, c3, c4))
            marg = Fraction((1 << (k - 1)) - tot, 1 << k)
            if marg <= 0:
                print("FAIL", k, m, tot)
            checks += 1
            if worst is None or marg < worst[0]:
                worst = (marg, k, m, c2, c3, c4)
    print("sec6 checks", checks)
    mg, k, m, c2, c3, c4 = worst
    print("min margin (2^(k-1)-total)/2^k =", mg, "~", float(mg), "at k,m =", k, m,
          "cutoffs", c2, c3, c4)


def pr_count(P, k, K1, K2):
    """#{(e1,e2,eps)} with K1e1+K2e2+S > sqrt(2(K1^2+K2^2+k)), out of 4*2^k."""
    c2 = 2 * (K1 * K1 + K2 * K2 + k)
    r = isqrt(c2)
    # y > sqrt(c2) <=> y >= r+1 (y integer; valid whether or not c2 is a square)
    tot = 0
    for off in (K1 + K2, K1 - K2, K2 - K1, -K1 - K2):
        tot += tail_count_ge(P, k, r + 1 - off)
    return tot


def sweep(KMAX):
    KMAX = int(KMAX)
    kmax = 4 * KMAX * KMAX
    n = 0
    n_eq = 0
    worst_strict = None
    bad = []
    row = [1]
    P = [0, 1]
    for k in range(0, kmax + 1):
        if k > 0:
            row = [x + y for x, y in zip([0] + row, row + [0])]
            P = [0]
            acc = 0
            for x in row:
                acc += x
                P.append(acc)
        tot2k = 1 << k
        K1min = max(1, isqrt(k) // 2 - 1)
        while 4 * K1min * K1min < k:
            K1min += 1
        for K1 in range(K1min, KMAX + 1):
            for K2 in range(1, K1 + 1):
                c = pr_count(P, k, K1, K2)
                n += 1
                # Pr = c/(4*2^k) <= 1/8 <=> 2c <= 2^k
                if 2 * c > tot2k:
                    bad.append(("VIOL", K1, K2, k))
                eq = (2 * c == tot2k)
                pred = (k % 2 == 1) and ((K1 - K2) ** 2 + 2 * k <= 2 * (K1 + K2))
                if eq:
                    n_eq += 1
                if eq != pred:
                    bad.append(("EQMISMATCH", K1, K2, k, eq, pred))
                if not eq:
                    mg = Fraction(tot2k - 2 * c, 8 * tot2k)   # 1/8 - Pr
                    if worst_strict is None or mg < worst_strict[0]:
                        worst_strict = (mg, K1, K2, k)
        if k % 2000 == 0:
            print("k", k, "triples so far", n, flush=True)
    print("sweep KMAX", KMAX, "triples", n, "equalities", n_eq, "failures", len(bad))
    for x in bad[:20]:
        print(x)
    mg, K1, K2, k = worst_strict
    print("smallest 1/8-Pr among non-equality triples:", mg, "~", float(mg), "at", (K1, K2, k))


def mix(KMAX):
    """Exact check: law of S = mixture of U_m with weights w_m; formula (5); E R^2."""
    KMAX = int(KMAX)
    nchk = 0
    for k in range(1, KMAX + 1):
        p = {}
        for i in range(k + 1):
            p[k - 2 * i] = Fraction(comb(k, i), 1 << k)
        g = lambda s: p.get(s, Fraction(0))
        ms = list(range(k % 2, k + 1, 2))
        w = {m: (m + 1) * (g(m) - g(m + 2)) for m in ms}
        assert all(v >= 0 for v in w.values())
        assert sum(w.values()) == 1
        for s in range(-k, k + 1):
            if (s - k) % 2:
                continue
            assert sum(w[m] / (m + 1) for m in ms if m >= abs(s)) == g(s)
        assert sum(w[m] * (m + 1) ** 2 for m in ms) == 3 * k + 1
        # formula (5) for t in a grid of rationals >= 1 incl. lattice points
        for m in ms:
            R = m + 1
            vals = list(range(-m, m + 1, 2))
            for tq in range(4, 4 * (k + 3) + 1):      # t = tq/4 in [1, k+3]
                t = Fraction(tq, 4)
                n_par = None
                fl = tq // 4
                for x in (fl, fl - 1):
                    if (x - k) % 2 == 0:
                        n_par = x
                        break
                ell = n_par + 1
                lhs = Fraction(2 * sum(1 for v in vals if v > t), m + 1)
                rhs = max(Fraction(0), 1 - Fraction(ell, R))
                assert lhs == rhs, (k, m, t)
                assert ell >= 1 and ell > t - 1
                nchk += 1
    print("mix ok for k<=", KMAX, "formula(5) checks", nchk)


def ell_of(t_floor_int, k):
    """l(t) given floor(t) (t>=1)."""
    x = t_floor_int
    if (x - k) % 2:
        x -= 1
    return x + 1


def slack(*Ks):
    getcontext().prec = 60
    for spec in Ks:
        if ":" in spec:
            K, k0, k1 = map(int, spec.split(":"))
        else:
            K = int(spec); k0, k1 = max(400, 4 * K - 6), 4 * K + 6
        for k in range(k0, k1 + 1):
            K1 = K2 = K
            P = prefix_counts(k)
            c = pr_count(P, k, K1, K2)
            twoSumQ = Fraction(2 * c, 1 << k)       # = 2*sum_i Q(t_i)
            A, B = K1 + K2, K1 - K2
            Hsq = A * A + B * B + 2 * k
            r = isqrt(Hsq)
            # floor of t_i = H + off: floor(H)+off since off integer
            offs = [-A, -B, B, A]
            ells = [ell_of(r + o, k) for o in offs]
            L = [0]
            for e in ells:
                L.append(L[-1] + e)
            # exact mixture expectation E max_j (j - L_j/R)
            p = {k - 2 * i: Fraction(comb(k, i), 1 << k) for i in range(k + 1)}
            mix_val = Fraction(0)
            for m in range(k % 2, k + 1, 2):
                wm = (m + 1) * (p.get(m, 0) - p.get(m + 2, 0))
                R = m + 1
                mix_val += wm * max(Fraction(j * R - L[j], R) for j in range(5))
            if d_ge1 := (B * B + 2 * k > 2 * A):
                assert mix_val == twoSumQ, (K, k)
            H = Decimal(Hsq).sqrt()
            d = H - A
            h = (Decimal(k) + Decimal(1) / 3).sqrt()
            D = d / h
            u = min(D * D, Decimal(1))
            ratios = []
            for j in range(1, 5):
                rhs = Decimal(2) / 3 * h * (Decimal(j - 1) + u) ** Decimal(1.5) / u.sqrt()
                ratios.append(Decimal(L[j]) / rhs)
            print("K", K, "k", k, "d=%.6f" % float(d), "2sumQ=%.6f" % float(twoSumQ),
                  "min_j L_j/RHS(6)=%.6f" % float(min(ratios)),
                  "argmin j", 1 + ratios.index(min(ratios)),
                  "eq-regime" if (B * B + 2 * k <= 2 * A) else "")


def brute():
    """Cross-check pr_count against full sign enumeration, K2<=K1<=5, k<=10."""
    from itertools import product
    bad = n = 0
    for K1 in range(1, 6):
        for K2 in range(1, K1 + 1):
            for k in range(0, 11):
                c = pr_count(prefix_counts(k), k, K1, K2)
                c2 = 2 * (K1 * K1 + K2 * K2 + k)
                m = 0
                for e in product((1, -1), repeat=k + 2):
                    y = K1 * e[0] + K2 * e[1] + sum(e[2:])
                    if y > 0 and y * y > c2:
                        m += 1
                bad += (m != c)
                n += 1
    print("brute triples", n, "mismatches", bad)


if __name__ == "__main__":
    mode = sys.argv[1]
    {"brute": brute, "sec6": sec6, "sweep": sweep, "mix": mix, "slack": slack}[mode](*sys.argv[2:])
