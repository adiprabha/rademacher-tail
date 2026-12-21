"""Analysis memo (diffuse regime): exact-rational certification of thresholds.

Run from repo root:  python3 -m src.ana_diffuse [NMAX]

Part A  rigorous rational enclosures of Phibar(sqrt2), M4=sup|He3 phi|, M6=sup|He5 phi|.
Part B  conditional BE threshold: L3 <= (1/8 - Phibar(sqrt2))/C, C = 0.5606 (Tyurin) etc.
Part C  unconditional Lindeberg threshold (6th-order, Gaussian-cdf smoothing), checked
        with exact Fractions: [Phibar(c/sqrt(1+h^2)) + M4 d^2/(12h^4) + M6 d^4/(45h^6)]
        <= Phi(k)/8,  c = sqrt2 - k h.
Part D  equal weights a=(1..1)/sqrt n: exact strict-tail counts, n=1..NMAX.
All decisions use Fractions; floats are printed for display only.
"""
import math
import sys
from fractions import Fraction as F

SCALE = 10 ** 40


# ---------- interval helpers (Fraction endpoints, outward rounding) ----------
def sqrt_iv(lo, hi=None):
    """[l,u] with l <= sqrt(lo), sqrt(hi) <= u, for Fractions lo<=hi >= 0."""
    hi = lo if hi is None else hi
    l = F(math.isqrt(int(lo * SCALE * SCALE)), SCALE)
    hs = hi * SCALE * SCALE
    r = math.isqrt(int(math.ceil(hs)))
    if r * r < hs:
        r += 1
    return l, F(r, SCALE)


def exp_pos_bounds(x, terms=80):
    """[l,u] containing e^x for Fraction 0 <= x <= 10 (Taylor + Lagrange remainder)."""
    s, t = F(0), F(1)
    for k in range(terms):
        s += t
        t = t * x / (k + 1)
    # remainder <= x^{N}/N! * e^x <= t * 3^ceil(x)
    return s, s + t * 3 ** math.ceil(x)


def expneg_iv(xlo, xhi):
    """interval for e^{-x}, x in [xlo,xhi], 0<=xlo."""
    _, u = exp_pos_bounds(xlo)
    l, _ = exp_pos_bounds(xhi)
    return 1 / exp_pos_bounds(xhi)[1], 1 / exp_pos_bounds(xlo)[0]


def arctan_inv(m, terms=60):
    """bounds on arctan(1/m) via alternating series (terms decreasing)."""
    s = F(0)
    for k in range(terms):
        s += F((-1) ** k, (2 * k + 1) * m ** (2 * k + 1))
    nxt = F(1, (2 * terms + 1) * m ** (2 * terms + 1))
    return (s, s + nxt) if terms % 2 == 0 else (s - nxt, s)


def pi_iv():
    a = arctan_inv(5)
    b = arctan_inv(239)
    return 16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0]


PI = pi_iv()
SQRT_PI = (sqrt_iv(PI[0])[0], sqrt_iv(PI[1])[1])
SQRT_2PI = (sqrt_iv(2 * PI[0])[0], sqrt_iv(2 * PI[1])[1])


def erf_series_iv(x, terms=120):
    """interval for sum_k (-1)^k x^{2k+1}/(k!(2k+1)); x Fraction, 0<=x<=3.
    Alternating with decreasing terms once x^2 < k+1, so bracket after `terms`."""
    assert 0 <= x and x * x < terms
    s, p = F(0), x  # p = x^{2k+1}/k!
    for k in range(terms):
        s += (-1) ** k * p / (2 * k + 1)
        p = p * x * x / (k + 1)
    nxt = p / (2 * terms + 1)
    return (s, s + nxt) if terms % 2 == 0 else (s - nxt, s)


def phibar_hi(t_lo):
    """upper bound for P(Z > t), t >= t_lo >= 0 (monotone)."""
    x = sqrt_iv(t_lo * t_lo / 2)[0]          # x <= t/sqrt2
    e = erf_series_iv(x)[0] * 2 / SQRT_PI[1]  # erf(x) lower
    return (1 - e) / 2


def phibar_lo(t_hi):
    x = sqrt_iv(t_hi * t_hi / 2)[1]
    e = erf_series_iv(x)[1] * 2 / SQRT_PI[0]
    return (1 - e) / 2


# ---------- sup |He_n(x) phi(x)| via critical points (roots of He_{n+1}) ----------
def He_coeffs_in_y(n):
    """He_n(x) = x^{n mod 2} * q(x^2); return q coefficients (low->high), ints."""
    a, b = [1], [0, 1]          # He0, He1 as x-polys
    if n == 0:
        P = a
    else:
        for k in range(1, n):
            nb = [0] + b
            for i, c in enumerate(a):
                nb[i] -= k * c
            a, b = b, nb
        P = b
    par = n % 2
    return [P[i] for i in range(par, len(P), 2)]


def poly_iv(q, ylo, yhi):
    """naive interval evaluation of sum q_i y^i on [ylo,yhi], y>=0."""
    lo = hi = F(0)
    for i, c in enumerate(q):
        plo, phi_ = ylo ** i, yhi ** i
        if c >= 0:
            lo += c * plo; hi += c * phi_
        else:
            lo += c * phi_; hi += c * plo
    return lo, hi


def sup_He_phi_hi(n, ymax=60, steps=60000):
    """rigorous upper bound on sup_x |He_n(x)| phi(x).
    g=He_n phi is smooth, g'=-He_{n+1} phi, g->0 at infinity, so sup|g| is attained at a
    root of He_{n+1} (or is 0). Roots y=x^2 of the even part of He_{n+1} are bracketed by
    sign changes on a grid in [0,ymax] (He_{n+1} has all real roots, |x| < sqrt(4n+6)),
    each bracket refined by bisection, then |g| bounded by interval arithmetic."""
    q1 = He_coeffs_in_y(n + 1)
    q = He_coeffs_in_y(n)
    par = n % 2  # He_n = x^par q(y)
    val = lambda y: sum(c * y ** i for i, c in enumerate(q1))
    brackets, prev = [], (F(0), val(F(0)))
    grid = [F(ymax * i, steps) for i in range(1, steps + 1)]
    for y in grid:
        v = val(y)
        if v == 0:
            brackets.append((y, y))
        elif prev[1] != 0 and (v > 0) != (prev[1] > 0):
            brackets.append((prev[0], y))
        prev = (y, v)
    want = (n + 2) // 2 if (n + 1) % 2 == 0 else (n + 1) // 2
    best = F(0)
    for lo, hi in brackets:
        for _ in range(60):
            if lo == hi:
                break
            mid = (lo + hi) / 2
            if (val(mid) > 0) == (val(lo) > 0) and val(mid) != 0:
                lo = mid
            else:
                hi = mid
        plo, phi_ = poly_iv(q, lo, hi)
        absq = max(abs(plo), abs(phi_))
        xpow = sqrt_iv(hi)[1] if par else F(1)
        ex = expneg_iv(lo / 2, hi / 2)[1]
        best = max(best, absq * xpow * ex / SQRT_2PI[0])
    return best, len(brackets)


def fl(x):
    return float(x)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    print("pi in [%r, %r]" % (fl(PI[0]), fl(PI[1])))
    PB_hi = phibar_hi(F(sqrt_iv(F(2))[0]))
    PB_lo = phibar_lo(F(sqrt_iv(F(2))[1]))
    print("Phibar(sqrt2) in [%.12f, %.12f]" % (fl(PB_lo), fl(PB_hi)))
    slack_lo = F(1, 8) - PB_hi
    print("slack 1/8-Phibar(sqrt2) >= %.12f" % fl(slack_lo))
    M4, nb4 = sup_He_phi_hi(3)
    M6, nb6 = sup_He_phi_hi(5)
    print("M4=sup|He3 phi| <= %.9f (%d positive critical brackets)" % (fl(M4), nb4))
    print("M6=sup|He5 phi| <= %.9f (%d positive critical brackets)" % (fl(M6), nb6))

    print("\n[B] BE route: P(S>sqrt2) <= Phibar(sqrt2) + C*L3, L3=sum|a_i|^3 <= a_1")
    for name, C in [("Tyurin2009 Thm7 non-iid", F(5606, 10000)),
                    ("Shevtsova2010 non-iid (not read)", F(56, 100)),
                    ("Shevtsova2011 Cor1 iid", F(4748, 10000))]:
        L = slack_lo / C
        d = F(math.floor(L * 10000), 10000)
        assert PB_hi + C * d <= F(1, 8)
        print("  C=%s %-34s L3* >= %.6f ; certified delta = %s (exact check PB_hi + C*delta <= 1/8 ok)"
              % (fl(C), name, fl(L), d))
    n_iid = math.ceil(fl((F(4748, 10000) / slack_lo) ** 2))
    while F(4748, 10000) ** 2 > slack_lo ** 2 * n_iid:
        n_iid += 1
    while F(4748, 10000) ** 2 <= slack_lo ** 2 * (n_iid - 1):
        n_iid -= 1
    print("  equal weights: 0.4748/sqrt(n) <= slack  iff n >= %d (exact)" % n_iid)

    print("\n[C] Lindeberg 6th-order route, f(x)=Phi((x-c)/h), c=sqrt2-k h")
    h, k = F(3, 25), F(13, 10)
    s2 = sqrt_iv(F(2))
    c_lo = s2[0] - k * h
    arg_lo = c_lo / sqrt_iv(1 + h * h)[1]
    G = phibar_hi(arg_lo)
    den = 1 - phibar_hi(k)
    print("  h=%s k=%s : Phibar(c/sqrt(1+h^2)) <= %.9f ; Phi(k) >= %.9f ; smoothing loss used %.6f of slack"
          % (h, k, fl(G), fl(den), fl(G / den - PB_lo)))

    def ok(d):
        err = M4 * d * d / (12 * h ** 4) + M6 * d ** 4 / (45 * h ** 6)
        return (G + err) * 8 <= den, err

    lo, hi = F(0), F(1, 10)
    for _ in range(40):
        mid = (lo + hi) / 2
        if ok(mid)[0]:
            lo = mid
        else:
            hi = mid
    d = F(math.floor(lo * 100000), 100000)
    good, err = ok(d)
    assert good
    print("  certified unconditional delta = %s : error term at delta = %.6f ; total bound %.9f <= 1/8"
          % (d, fl(err), fl((G + err) / den)))

    print("\n[D] equal weights, exact strict tail P_n = #{j: n-2j>0,(n-2j)^2>2n} C(n,j)/2^n")
    worst_over = {}
    viol = []
    rows = []
    rec = []
    for n in range(1, nmax + 1):
        cnt, j, b = 0, 0, 1
        while n - 2 * j > 0:
            y = n - 2 * j
            if y * y > 2 * n:
                cnt += b
            else:
                break
            b = b * (n - j) // (j + 1)
            j += 1
        p = F(cnt, 2 ** n)
        if 8 * cnt > 2 ** n:
            viol.append(n)
        rec.append((n, p))
    print("  violations (P_n > 1/8) for n<=%d: %s" % (nmax, viol))
    print("  n with P_n == 1/8:", [n for n, p in rec if p == F(1, 8)])
    for N in (4, 10, 30, 100, 146, 300, 1000):
        if N <= nmax:
            n_, p_ = max(((n, p) for n, p in rec if n >= N), key=lambda t: t[1])
            print("  max_{%d<=n<=%d} P_n = %.6f at n=%d ; min slack 1/8-P = %.6f"
                  % (N, nmax, fl(p_), n_, fl(F(1, 8) - p_)))
    for n in (3, 4, 5, 6, 7, 8, 10, 12, 14, 18, 25, 50, 100, 146, 147, 200, 500, 1000, 2000, nmax):
        if n <= nmax:
            p = rec[n - 1][1]
            print("  n=%5d a1=%.4f P_n=%.6f  P_n-Phibar(sqrt2)=%+.6f  vs 0.5606*a1=%.6f"
                  % (n, 1 / math.sqrt(n), fl(p), fl(p - PB_lo), 0.5606 / math.sqrt(n)))
    for N in (4, 20, 100, 500):
        if N <= nmax:
            n_, v = max(((n, fl(p - PB_lo) * math.sqrt(n)) for n, p in rec if n >= N),
                        key=lambda t: t[1])
            print("  [display] max_{n>=%d} sqrt(n)*(P_n-Phibar(sqrt2)) = %.5f at n=%d"
                  " (effective one-sided BE constant needed at x=sqrt2)" % (N, v, n_))

    print("\n[E] NUMERICAL (floats): one-atom Gaussian mixture m1(a)=E Phibar((sqrt2-a eps)/sqrt(1-a^2))")
    pb = lambda x: 0.5 * math.erfc(x / math.sqrt(2))
    best = max(((a / 1000, 0.5 * (pb((math.sqrt(2) - a / 1000) / math.sqrt(1 - (a / 1000) ** 2))
                                  + pb((math.sqrt(2) + a / 1000) / math.sqrt(1 - (a / 1000) ** 2))))
                for a in range(0, 1000)), key=lambda t: t[1])
    print("  max_a m1(a) = %.6f at a=%.3f" % (best[1], best[0]))
    for a in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
        s = math.sqrt(1 - a * a)
        m = 0.5 * (pb((math.sqrt(2) - a) / s) + pb((math.sqrt(2) + a) / s))
        print("  a=%.1f m1=%.6f slack=%.6f  BE-on-rest allows a_2 <= %.4f (C=0.5606, rest sd %.3f)"
              % (a, m, 0.125 - m, (0.125 - m) * s ** 3 / 0.5606 / s ** 2 if m < 0.125 else 0, s))


if __name__ == "__main__":
    main()
