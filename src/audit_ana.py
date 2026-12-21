"""Auditor D checks for the analysis worker's claims (A1-A3). Exact rationals only.

Run from repo root:  python3 -m src.audit_ana
All transcendental quantities are enclosed in rational intervals [lo, hi] with a proof:
  * pi via Machin's formula, arctan by alternating series with decreasing terms;
  * erf(x) = (2/sqrt(pi)) * sum_k (-1)^k x^(2k+1) / (k! (2k+1)); once the term ratio
    x^2 (2k+1)/((k+1)(2k+3)) is < 1 it stays < 1 (decreasing in k), so consecutive partial
    sums from that index on bracket the series sum (alternating series test);
  * square roots by integer sqrt on scaled rationals.
"""
from fractions import Fraction as F
from math import isqrt, comb

PREC = 10 ** 30


def arctan_inv(m, terms=60):
    """Enclosure of arctan(1/m), m >= 2 (terms strictly decrease)."""
    x = F(1, m)
    s = F(0)
    for k in range(terms):
        s += (-1) ** k * x ** (2 * k + 1) / (2 * k + 1)
    t_next = x ** (2 * terms + 1) / (2 * terms + 1)
    lo, hi = (s, s + t_next) if terms % 2 == 0 else (s - t_next, s)
    return lo, hi


def pi_enc():
    a_lo, a_hi = arctan_inv(5)
    b_lo, b_hi = arctan_inv(239)
    return 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo


def sqrt_enc(q):
    """[lo, hi] rationals with lo^2 <= q <= hi^2, q >= 0 rational."""
    q = F(q)
    num = q.numerator * PREC * PREC // q.denominator
    r = isqrt(num)
    lo = F(r, PREC)
    hi = F(r + 1, PREC)
    assert lo * lo <= q <= hi * hi
    return lo, hi


def erf_series_enc(x):
    """Enclosure of sum_k (-1)^k x^(2k+1)/(k!(2k+1)) for rational x >= 0."""
    x = F(x)
    x2 = x * x
    s = F(0)
    p = x  # x^(2k+1)/k!
    k = 0
    while True:
        term = p / (2 * k + 1)
        s_prev = s
        s += (-1) ** k * term
        ratio = x2 * (2 * k + 1) / ((k + 1) * (2 * k + 3))
        if ratio < 1 and term < F(1, 10 ** 40):
            # partial sums s_prev, s bracket the sum (terms decreasing from here on)
            return min(s_prev, s), max(s_prev, s)
        p = p * x2 / (k + 1)
        k += 1


PI = pi_enc()
INV_SQRT_PI = (1 / sqrt_enc(PI[1])[1], 1 / sqrt_enc(PI[0])[0])


def erf_enc(x):
    """Enclosure of erf(x), rational x >= 0."""
    s_lo, s_hi = erf_series_enc(x)
    return 2 * INV_SQRT_PI[0] * s_lo, 2 * INV_SQRT_PI[1] * s_hi


def Q_upper_at_least(xlo):
    """Upper bound on Q(x)=1-Phi(x) valid for every x >= xlo (Q decreasing), xlo >= 0 rational.
    Q(x) = (1 - erf(x/sqrt2))/2 and x/sqrt2 >= xlo / sqrt2_hi."""
    t = F(xlo) / sqrt_enc(2)[1]
    return (1 - erf_enc(t)[0]) / 2


def Q_lower_at_most(xhi):
    """Lower bound on Q(x) valid for every 0 <= x <= xhi."""
    t = F(xhi) / sqrt_enc(2)[0]
    return (1 - erf_enc(t)[1]) / 2


def fmt(q, d=12):
    return f"{float(q):.{d}f}"


def a1():
    print("== A1: Berry-Esseen threshold ==")
    print("pi in [", fmt(PI[0], 20), ",", fmt(PI[1], 20), "]  width", float(PI[1] - PI[0]))
    s2lo, s2hi = sqrt_enc(2)
    # Q(sqrt2): sqrt2/sqrt2 = 1 exactly, so Q(sqrt2) = (1 - erf(1))/2 with no sqrt loss.
    e_lo, e_hi = erf_enc(1)
    Qlo, Qhi = (1 - e_hi) / 2, (1 - e_lo) / 2
    print("1-Phi(sqrt2) = (1-erf(1))/2 in [", fmt(Qlo, 15), ",", fmt(Qhi, 15), "]")
    C = F(5606, 10000)
    thr_lo = (F(1, 8) - Qhi) / C  # any L <= thr_lo is certified
    print("certified threshold (1/8 - Qhi)/0.5606 >=", fmt(thr_lo, 10))
    L = F(413, 5000)
    tot = Qhi + C * L
    print("Qhi + 0.5606*413/5000 =", fmt(tot, 12), "<= 1/8 ?", tot <= F(1, 8), " margin", fmt(F(1, 8) - tot, 12))
    L2 = F(827, 10000)
    print("check 0.0827:", Qlo + C * L2 > F(1, 8), "(True means 0.0827 NOT certifiable even with Qlo)")
    return Qlo, Qhi


def phi3_sup_bound():
    """Rigorous crude bound sup|phi'''| <= 4/5; documented in memo. Here: numeric sanity only."""
    import math
    m = max(abs((3 * y - y ** 3) * math.exp(-y * y / 2) / math.sqrt(2 * math.pi))
            for y in [i / 10000 for i in range(-80000, 80001)])
    print("float sanity: sup|phi'''| ~", m, "(proof uses 4/5)")
    return F(4, 5)


def a2_own():
    """Own argument: P(S>s) <= E g(S)/Phi(c/h), g(x)=Phi((x-s+c)/h);
    E g(G) = Q((s-c)/sqrt(1+h^2)); |E g(S) - E g(G)| <= ||g''''|| sum a^4 (1+3)/24 <= (M3/h^4) a_max^2 / 6."""
    print("== A2: own Lindeberg (4th order) argument ==")
    M3 = phi3_sup_bound()
    s_lo = sqrt_enc(2)[0]
    best = None
    for h in [F(k, 1000) for k in range(60, 161, 5)]:
        for c in [F(k, 1000) for k in range(100, 401, 10)]:
            r_hi = sqrt_enc(1 + h * h)[1]
            arg_lo = (s_lo - c) / r_hi
            if arg_lo <= 0:
                continue
            QG = Q_upper_at_least(arg_lo)
            # Phi(c/h) = 1 - Q(c/h) >= 1 - Q_upper(c/h)
            Phi_lo = 1 - Q_upper_at_least(c / h)
            slack = F(1, 8) * Phi_lo - QG
            if slack <= 0:
                continue
            # need (M3/(6 h^4)) amax^2 <= slack
            amax2 = slack * 6 * h ** 4 / M3
            if best is None or amax2 > best[0]:
                best = (amax2, h, c, QG, Phi_lo, slack)
    amax2, h, c, QG, Phi_lo, slack = best
    a_lo = sqrt_enc(amax2)[0]
    print(f"best grid point h={h}, c={c}: Q-term<= {fmt(QG)}, Phi(c/h)>= {fmt(Phi_lo)}, slack {fmt(slack)}")
    print("certified: a_max^2 <=", fmt(amax2, 12), " i.e. a_max <=", fmt(a_lo, 8))
    # vouch a clean rational
    v = F(33, 10000)
    print("a_max <= 33/10000 certified:", v * v <= amax2)
    return amax2


def tail_count(n):
    """#{eps in {+-1}^n : sum eps > sqrt(2n)} = sum of C(n,k) over k with y=2k-n>0, y^2>2n."""
    k0 = next((k for k in range(n + 1) if 2 * k - n > 0 and (2 * k - n) ** 2 > 2 * n), None)
    if k0 is None:
        return 0
    c = comb(n, k0)
    tot = 0
    for k in range(k0, n + 1):
        tot += c
        c = c * (n - k) // (k + 1)
    return tot


def exp_neg_upper(u):
    """Upper bound on e^{-u}, u >= 0 rational: e^u >= sum_{j<=40} u^j/j!."""
    u = F(u)
    s, t = F(0), F(1)
    for j in range(41):
        s += t
        t = t * u / (j + 1)
    return 1 / s


def poly_eval(c, t):
    return sum(ci * t ** i for i, ci in enumerate(c))


def poly_abs_upper(c, tlo, thi):
    """crude rigorous upper bound on |p(t)| for t in [tlo, thi], tlo >= 0."""
    pos = sum(ci * (thi ** i if ci > 0 else tlo ** i) for i, ci in enumerate(c))
    neg = sum(ci * (tlo ** i if ci > 0 else thi ** i) for i, ci in enumerate(c))
    return max(abs(pos), abs(neg))


def roots_brackets(c, tmax=F(40), steps=4000, bis=80):
    br, prev_t, prev_v = [], F(0), poly_eval(c, F(0))
    assert prev_v != 0
    for i in range(1, steps + 1):
        t = tmax * i / steps
        v = poly_eval(c, t)
        assert v != 0
        if (v > 0) != (prev_v > 0):
            lo, hi = prev_t, t
            for _ in range(bis):
                mid = (lo + hi) / 2
                vm = poly_eval(c, mid)
                if (vm > 0) == (poly_eval(c, lo) > 0):
                    lo = mid
                else:
                    hi = mid
            br.append((lo, hi))
        prev_t, prev_v = t, v
    return br


def M_upper(m):
    """Upper bound on sup|He_m phi| for m in {3,5}. He_m phi has derivative -He_{m+1} phi and
    tends to 0 at infinity, so sup is attained at a critical point (root of He_{m+1})."""
    He = {3: ([-3, 1], 1), 5: ([15, -10, 1], 1)}   # He3 = x(t-3), He5 = x(t^2-10t+15)
    crit = {3: [3, -6, 1], 5: [-15, 45, -15, 1]}         # He4, He6 in t = x^2
    p, odd = He[m]
    br = roots_brackets(crit[m])
    assert len(br) == len(crit[m]) - 1, br              # all real roots found (degree in t)
    inv_sqrt_2pi_hi = 1 / sqrt_enc(2 * PI[0])[0]
    best = F(0)
    for lo, hi in br:
        xa = sqrt_enc(hi)[1]
        best = max(best, xa * poly_abs_upper(p, lo, hi) * exp_neg_upper(lo / 2) * inv_sqrt_2pi_hi)
    return best


def a2_theirs():
    print("== A2: recheck analysis worker's T2 constants with independent enclosures ==")
    M4, M6 = M_upper(3), M_upper(5)
    print("M4 <=", fmt(M4, 10), " M6 <=", fmt(M6, 10))
    h, k, d = F(3, 25), F(13, 10), F(283, 50000)
    s2lo = sqrt_enc(2)[0]
    arg_lo = (s2lo - k * h) / sqrt_enc(1 + h * h)[1]
    QG = Q_upper_at_least(arg_lo)
    Phik = 1 - Q_upper_at_least(k)
    err = M4 * d ** 2 / (12 * h ** 4) + M6 * d ** 4 / (45 * h ** 6)
    tot = (QG + err) / Phik
    print("Qbar(c/sqrt(1+h^2)) <=", fmt(QG), " Phi(k) >=", fmt(Phik), " err <=", fmt(err))
    print("bound at a_max=283/50000:", fmt(tot, 12), "<= 1/8 ?", tot <= F(1, 8))
    d2 = F(284, 50000)
    err2 = M4 * d2 ** 2 / (12 * h ** 4) + M6 * d2 ** 4 / (45 * h ** 6)
    print("bound at a_max=284/50000:", fmt((QG + err2) / Phik, 12))


def a3(N=3000):
    print("== A3: equal weights n <=", N, "==")
    eq, viol, worst = [], [], (F(0), 0)
    for n in range(1, N + 1):
        cnt = tail_count(n)
        p = F(cnt, 2 ** n)
        if p == F(1, 8):
            eq.append(n)
        elif p > F(1, 8):
            viol.append(n)
        if p > worst[0] and p != F(1, 8):
            worst = (p, n)
    print("equality n:", eq, " violations:", viol[:20], "count", len(viol))
    print("largest prob other than 1/8:", fmt(worst[0], 12), "at n =", worst[1])


def counts_digest(N=3000):
    import hashlib
    h = hashlib.sha256()
    for n in range(1, N + 1):
        cnt = tail_count(n)
        h.update(f"{n}:{cnt}\n".encode())
    print("sha256 of 'n:count' lines n=1..%d:" % N, h.hexdigest())


if __name__ == "__main__":
    a1()
    a2_own()
    a2_theirs()
    a3()
    counts_digest()
