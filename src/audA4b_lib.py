"""Auditor A4b (second reviewer of T4): exact rational toolkit.  No floats anywhere in this file.

Contents
  * dense polynomials over Fraction (lowest degree first), Chebyshev -> monomial conversion
  * Sturm sequences, distinct-real-root counting on (a, b], root isolation by bisection
  * rigorous rational enclosures: pi (Machin), sqrt2 (isqrt), lambda = pi/(2 sqrt2),
    lower bounds for cos on [0, pi/2], lower bounds for exp(u), u >= 0
Every rounding direction is stated in the docstring of the function that performs it.
"""
from fractions import Fraction as F
from math import isqrt

# ----------------------------------------------------------------------------- polynomials


def ptrim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return ptrim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pscale(p, c):
    return ptrim([c * x for x in p])


def pmul(p, q):
    if not p or not q:
        return []
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return ptrim(r)


def pder(p):
    return ptrim([i * p[i] for i in range(1, len(p))])


def peval(p, x):
    r = F(0)
    for c in reversed(p):
        r = r * x + c
    return r


def prem(p, q):
    """remainder of p modulo q (q != 0), exact."""
    p = ptrim(p)
    q = ptrim(q)
    assert q
    p = list(p)
    dq = len(q) - 1
    while len(p) - 1 >= dq and p:
        k = len(p) - 1 - dq
        c = p[-1] / q[-1]
        for i in range(len(q)):
            p[i + k] -= c * q[i]
        p = ptrim(p)
    return p


def cheb_monomials(d):
    """list T_0..T_d as monomial coefficient lists (integers as Fractions)."""
    T = [[F(1)], [F(0), F(1)]]
    for n in range(2, d + 1):
        T.append(padd(pmul([F(0), F(2)], T[n - 1]), pscale(T[n - 2], F(-1))))
    return T[: d + 1]


def cheb_to_mono(c):
    """sum_j c[j] T_j  ->  monomial coefficients."""
    T = cheb_monomials(len(c) - 1)
    p = []
    for j, cj in enumerate(c):
        p = padd(p, pscale(T[j], F(cj)))
    return p


def sturm_chain(p):
    p = ptrim(p)
    chain = [p, pder(p)]
    while chain[-1]:
        r = prem(chain[-2], chain[-1])
        if not r:
            break
        chain.append(pscale(r, F(-1)))
    return [c for c in chain if c]


def _sign_changes(vals):
    s = [v for v in vals if v != 0]
    return sum(1 for i in range(len(s) - 1) if (s[i] > 0) != (s[i + 1] > 0))


def sturm_count(chain, a, b):
    """number of DISTINCT real roots of chain[0] in the half-open interval (a, b].
    Valid for any (possibly non-squarefree) polynomial provided chain[0](a) != 0 and
    chain[0](b) != 0 (asserted) -- then it is the count in the open interval (a, b)."""
    va = [peval(c, a) for c in chain]
    vb = [peval(c, b) for c in chain]
    assert va[0] != 0 and vb[0] != 0, "endpoint is a root"
    return _sign_changes(va) - _sign_changes(vb)


def isolate_roots(p, a, b, width):
    """Isolating intervals (l, r) with r - l <= width, each containing exactly one distinct
    real root of p in (a, b); requires p(a), p(b) != 0.  Exact rational bisection; if a
    bisection point is a root it is returned as the degenerate interval (m, m)."""
    chain = sturm_chain(p)
    out = []

    def rec(l, r, n):
        if n == 0:
            return
        if n == 1 and r - l <= width:
            out.append((l, r))
            return
        m = (l + r) / 2
        if peval(chain[0], m) == 0:
            out.append((m, m))
            # split around m with a tiny exclusion zone free of other roots
            e = (r - l) / 4
            while True:
                lo, hi = m - e, m + e
                if (peval(chain[0], lo) != 0 and peval(chain[0], hi) != 0
                        and sturm_count(chain, lo, hi) == 1):
                    break
                e /= 2
            rec(l, lo, sturm_count(chain, l, lo))
            rec(hi, r, sturm_count(chain, hi, r))
            return
        nl = sturm_count(chain, l, m)
        rec(l, m, nl)
        rec(m, r, n - nl)

    rec(F(a), F(b), sturm_count(chain, F(a), F(b)))
    return sorted(out)


def ieval(p, lo, hi):
    """rigorous enclosure [L, U] of p on [lo, hi] via the mean-value form
    p(x) in p(m) +- (hi-lo)/2 * B,  B = sum_k k |p_k| max(|lo|,|hi|)^(k-1) >= max |p'|."""
    m = (lo + hi) / 2
    M = max(abs(lo), abs(hi))
    B = sum(k * abs(p[k]) * M ** (k - 1) for k in range(1, len(p)))
    v = peval(p, m)
    e = (hi - lo) / 2 * B
    return v - e, v + e


def max_on_interval(p, a, b, width=F(1, 10 ** 30)):
    """rigorous enclosure (L, U) with L <= max_{[a,b]} p <= U: the max is attained at a, b or
    at a root of p' in (a, b); each such root is isolated to `width` and p enclosed there.
    Requires p'(a) != 0 != p'(b) (asserted inside sturm_count)."""
    dp = pder(p)
    cands_lo = [peval(p, a), peval(p, b)]
    cands_hi = list(cands_lo)
    pts = [a, b]
    for (l, r) in isolate_roots(dp, a, b, width):
        L, U = ieval(p, l, r)
        cands_lo.append(L)
        cands_hi.append(U)
        pts.append((l + r) / 2)
    i = max(range(len(pts)), key=lambda k: cands_hi[k])
    return max(cands_lo), max(cands_hi), pts[i]


# ----------------------------------------------------------------------------- Bernstein

def bernstein_coeffs(p, a, b):
    """Bernstein coefficients of p on [a, b] (exact).  max_{[a,b]} p <= max of these."""
    from math import comb
    d = len(p) - 1
    # q(t) = p(a + (b-a) t)
    q = []
    lin = [F(a), F(b) - F(a)]
    pw = [F(1)]
    for k in range(d + 1):
        q = padd(q, pscale(pw, p[k]))
        pw = pmul(pw, lin)
    q = q + [F(0)] * (d + 1 - len(q))
    return [sum(F(comb(i, k), comb(d, k)) * q[k] for k in range(i + 1)) for i in range(d + 1)]


# ----------------------------------------------------------------------------- enclosures

def down(x, den):
    """largest multiple of 1/den that is <= x."""
    x = F(x)
    return F((x.numerator * den) // x.denominator, den)


def up(x, den):
    """smallest multiple of 1/den that is >= x."""
    x = F(x)
    return F(-((-x.numerator * den) // x.denominator), den)


def _arctan_inv(q, terms):
    """(lo, hi) enclosure of arctan(1/q), integer q >= 2: alternating series with strictly
    decreasing terms, so consecutive partial sums bracket the limit."""
    s = F(0)
    sums = []
    for k in range(terms + 1):
        s += F((-1) ** k, (2 * k + 1) * q ** (2 * k + 1))
        sums.append(s)
    a, b = sums[-2], sums[-1]
    return min(a, b), max(a, b)


def pi_enclosure(den=10 ** 50):
    """Machin: pi = 16 arctan(1/5) - 4 arctan(1/239).  Returns rationals lo < pi < hi with
    denominators den (lo rounded down, hi rounded up)."""
    l5, h5 = _arctan_inv(5, 45)
    l239, h239 = _arctan_inv(239, 15)
    lo = 16 * l5 - 4 * h239
    hi = 16 * h5 - 4 * l239
    return down(lo, den), up(hi, den)


def sqrt2_enclosure(k=50):
    """lo <= sqrt2 < hi with denominators 10^k: lo = isqrt(2*10^(2k))/10^k."""
    r = isqrt(2 * 10 ** (2 * k))
    assert r * r < 2 * 10 ** (2 * k) < (r + 1) * (r + 1)
    return F(r, 10 ** k), F(r + 1, 10 ** k)


def lambda_enclosure():
    """lambda = pi/(2 sqrt2): lo = pi_lo/(2 sqrt2_hi), hi = pi_hi/(2 sqrt2_lo)."""
    pl, ph = pi_enclosure()
    sl, sh = sqrt2_enclosure()
    return down(pl / (2 * sh), 10 ** 48), up(ph / (2 * sl), 10 ** 48)


def cos_lower(x, N=15, den=10 ** 45):
    """rational L <= cos(x) for rational 0 <= x with x^2 <= 2.
    L = sum_{k=0..N} (-1)^k x^(2k)/(2k)!, N odd.  Terms decrease in absolute value because
    x^2 <= 2 <= (2k+1)(2k+2); the series alternates; a partial sum ending in a negative term
    (N odd) is therefore a lower bound.  Result rounded DOWN to denominator den."""
    x = F(x)
    assert N % 2 == 1 and 0 <= x and x * x <= 2
    s = F(0)
    t = F(1)
    for k in range(N + 1):
        s += t if k % 2 == 0 else -t
        t = t * x * x / ((2 * k + 1) * (2 * k + 2))
    return down(s, den)


def cos_upper(x, N=14, den=10 ** 45):
    """rational U >= cos(x), same hypotheses, N even (partial sum ends in a positive term)."""
    x = F(x)
    assert N % 2 == 0 and 0 <= x and x * x <= 2
    s = F(0)
    t = F(1)
    for k in range(N + 1):
        s += t if k % 2 == 0 else -t
        t = t * x * x / ((2 * k + 1) * (2 * k + 2))
    return up(s, den)


def exp_lower(u, M=None, den=10 ** 45):
    """rational L with 0 < L <= exp(u) for rational u >= 0: partial Taylor sum (all terms
    positive, so any partial sum is a lower bound), rounded DOWN."""
    u = F(u)
    assert u >= 0
    if M is None:
        M = int(4 * u) + 60
    s = F(0)
    t = F(1)
    for k in range(M + 1):
        s += t
        t = t * u / (k + 1)
    return down(s, den)


def exp_upper(u, M=None, den=10 ** 45):
    """rational U >= exp(u) for rational u >= 0: partial sum through k = M plus the geometric
    tail bound  sum_{k>M} u^k/k! <= u^(M+1)/(M+1)! * 1/(1 - u/(M+2))  (needs u < M+2);
    rounded UP."""
    u = F(u)
    assert u >= 0
    if M is None:
        M = int(4 * u) + 60
    assert u < M + 2
    s = F(0)
    t = F(1)
    for k in range(M + 1):
        s += t
        t = t * u / (k + 1)
    s += t / (1 - u / (M + 2))
    return up(s, den)


def exp_neg_upper(u, den=10 ** 45):
    """rational U >= exp(-u) for u >= 0 (given a LOWER bound u of the true exponent, this is
    an upper bound of exp(-true)):  exp(-u) = 1/exp(u) <= 1/exp_lower(u); rounded UP."""
    return up(1 / exp_lower(u), den)


def exp_neg_lower(u, den=10 ** 45):
    """rational L <= exp(-u), u >= 0: 1/exp_upper(u), rounded DOWN."""
    return down(1 / exp_upper(u), den)


def dec(x, nd=12):
    """decimal string of a Fraction, truncated toward -infinity (display only)."""
    x = F(x)
    n = (x.numerator * 10 ** nd) // x.denominator
    sgn = "-" if n < 0 else ""
    n = abs(n)
    return f"{sgn}{n // 10 ** nd}.{n % 10 ** nd:0{nd}d}"


def bern_certify(p, a, b, bound, max_depth=40):
    """Independent of Sturm: prove p(x) < bound on [a, b] by adaptive Bernstein subdivision
    (p <= max Bernstein coefficient on each piece).  Returns the number of pieces used;
    raises if some piece of width (b-a)/2^max_depth is still undecided."""
    stack = [(F(a), F(b), 0)]
    pieces = 0
    while stack:
        l, r, dpt = stack.pop()
        if max(bernstein_coeffs(p, l, r)) < bound:
            pieces += 1
            continue
        if dpt >= max_depth:
            raise AssertionError(("undecided", l, r))
        m = (l + r) / 2
        stack.append((l, m, dpt + 1))
        stack.append((m, r, dpt + 1))
    return pieces
