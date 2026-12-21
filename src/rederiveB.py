"""Auditor Y, blind rederivation of external claim (B).  Exact rationals only.

    python3 -m src.rederiveB b1            # polynomial inequalities used in the B1 proof
    python3 -m src.rederiveB env KMAX      # relaxed mixture envelope, nmax=m>=3, K<=KMAX
    python3 -m src.rederiveB ones12 KMAX   # exact laws, residual weights in {1,2}, K<=KMAX

Grid units (delta = 1).  X = R/delta in p+2Z, Var X = K.  For U_m (W=m+1 points),
2Pr(U_m > tau) = (1 - l(tau)/W)_+ with l(tau) = tau'+1, tau' = max{x in p+2Z : x <= tau}.
"""
import sys
from fractions import Fraction as Fr
from math import isqrt


# ---------------------------------------------------------------- B1 inequalities
def check_poly_monotone(lhs, rhs, lo, hi, depth=0):
    """Prove lhs(r) > rhs(r) on [lo,hi] for lhs, rhs nondecreasing: lhs(lo) > rhs(hi) on pieces."""
    if lhs(lo) > rhs(hi):
        return 1
    if depth > 40:
        raise RuntimeError("no split found at %s" % lo)
    mid = (lo + hi) / 2
    return check_poly_monotone(lhs, rhs, lo, mid, depth + 1) + \
        check_poly_monotone(lhs, rhs, mid, hi, depth + 1)


def b1():
    R = Fr(2, 3)
    tests = {
        "k2: 27(1+r^2)^2 > r(2+3r)^3": (lambda r: 27 * (1 + r * r) ** 2, lambda r: r * (2 + 3 * r) ** 3),
        "k3: 27(2+r^2)^2 > r(4+3r)^3": (lambda r: 27 * (2 + r * r) ** 2, lambda r: r * (4 + 3 * r) ** 3),
        "k4: 16 > r(2+r)^3": (lambda r: Fr(16), lambda r: r * (2 + r) ** 3),
    }
    for name, (L, Rh) in tests.items():
        n = check_poly_monotone(L, Rh, Fr(0), R)
        print("OK", name, "on [0,2/3], pieces:", n)
    # mu = 1 branch: discriminants
    # k3: 7s^2 - 6 sqrt2 s + 6 > 0 : disc = 72 - 168 < 0
    print("OK mu=1 k3 disc", 72 - 4 * 7 * 6, "< 0")
    # k2: (17/9)a^2 - 2 sqrt2 a + 10/9 > 0 : disc = 8 - 4*(17/9)*(10/9)
    print("OK mu=1 k2 disc", Fr(8) - 4 * Fr(17, 9) * Fr(10, 9), "< 0")
    print("OK mu=1 k4 32 > 256/9:", Fr(32) > Fr(256, 9))


# ---------------------------------------------------------------- lattice helpers
def lval(tau, p):
    """l(tau) = tau'+1, tau' = max{x in p+2Z: x <= tau}; tau a Fraction >= 0."""
    import math
    f = math.floor(tau)
    if (f - p) % 2:
        f -= 1
    return f + 1


def ramps(ls, W):
    return sum((Fr(W - l, W) for l in ls if l < W), Fr(0))


def envelope(ls, K, p, Wmax):
    """sup E F(W) over laws of W on {W ≡ p+1 mod 2, 1<=W<=Wmax} with E W^2 = 3K+1."""
    M = 3 * K + 1
    Ws = [W for W in range(1, Wmax + 1) if (W - p - 1) % 2 == 0]
    F = {W: ramps(ls, W) for W in Ws}
    lo = [W for W in Ws if W * W <= M]
    hi = [W for W in Ws if W * W >= M]
    if not lo or not hi:
        return None  # moment constraint infeasible
    best = Fr(-1)
    arg = None
    for w1 in lo:
        for w2 in hi:
            if w1 == w2:
                v = F[w1]
            else:
                x1, x2 = w1 * w1, w2 * w2
                th = Fr(M - x1, x2 - x1)
                v = (1 - th) * F[w1] + th * F[w2]
            if v > best:
                best, arg = v, (w1, w2)
    return best, arg


def sample_points(bps, lo, hi):
    bps = sorted(set(x for x in bps if lo < x < hi))
    pts = list(bps)
    edges = [lo] + bps + [hi]
    for u, v in zip(edges, edges[1:]):
        pts.append((u + v) / 2)
    pts.append(hi)
    return sorted(set(pts))


def relaxed_taus(s, K, m):
    """Worst case (smallest) thresholds under: tau1=s, tau2>=max(s+2m,K/s), tau3>=tau2,
    tau4>=max(s+4m, 2K/s)."""
    T = max(s + 2 * m, Fr(K) / s)
    return [s, T, T, max(s + 4 * m, Fr(2 * K) / s)]


def breakpoints(K, m, smax):
    b = set()
    for c in range(0, int(smax) + 4 * m + 3):
        b.add(Fr(c))
        b.add(Fr(c - 2 * m))
        b.add(Fr(c - 4 * m))
        if c > 0:
            b.add(Fr(K, c))
            b.add(Fr(2 * K, c))
    return b


def env(KMAX):
    worst = (Fr(-1), None)
    fails = 0
    for K in range(9, KMAX + 1):
        for m in range(3, isqrt(K) + 1):
            Nmax = K - m * m + m
            smax = Fr(Nmax + 2)
            pts = sample_points(breakpoints(K, m, smax), Fr(1), smax)
            for p in (0, 1):
                for s in pts:
                    ls = [lval(t, p) for t in relaxed_taus(s, K, m)]
                    r = envelope(ls, K, p, Nmax + 1)
                    if r is None:
                        continue
                    v, arg = r
                    if v > worst[0]:
                        worst = (v, (K, m, p, s, ls, arg))
                    if v > 1:
                        fails += 1
                        if fails <= 20:
                            print("FAIL K=%d m=%d p=%d s=%s l=%s W=%s val=%s" % (K, m, p, s, ls, arg, v))
        if K % 25 == 0:
            print("K<=%d worst %s at %s fails %d" % (K, worst[0], worst[1], fails), flush=True)
    print("DONE env KMAX=%d worst=%s (%s) at %s fails=%d" % (KMAX, worst[0], float(worst[0]), worst[1], fails))


# ---------------------------------------------------------------- weights in {1,2}
def law(weights):
    """dict x -> count over 2^n sign patterns, x = signed sum."""
    from src import poly
    c = poly.subset_counts(weights)
    Wt = len(c) - 1
    return {Wt - 2 * j: cj for j, cj in enumerate(c) if cj}, 2 ** len(weights)


def lattice_unimodal(dist, p):
    xs = sorted(x for x in dist if x >= 0)
    top = max(xs)
    prev = None
    start = p
    for x in range(start, top + 1, 2):
        q = dist.get(x, 0)
        if prev is not None and q > prev:
            return False
        prev = q
    return True


def ones12(KMAX):
    worst = (Fr(-1), None)
    fails = 0
    count = 0
    for x in range(0, KMAX // 4 + 1):
        for y in range(0, KMAX - 4 * x + 1):
            if x + y == 0:
                continue
            if y == 0:
                continue  # all weights 2: rescale grid -> all ones, covered by x'=0,y'=x
            K = 4 * x + y
            ws = [2] * x + [1] * y
            m = 2 if x else 1
            dist, tot = law(ws)
            N = 2 * x + y
            p = N % 2
            if not lattice_unimodal(dist, p):
                continue
            count += 1
            # tail counts: Pr(X > tau) depends on l(tau)
            xs = sorted(dist)
            def tail(tau):
                return Fr(sum(c for v, c in dist.items() if v > tau), tot)
            smax = Fr(N + 2)
            pts = sample_points(breakpoints(K, m, smax), Fr(1), smax)
            for s in pts:
                v = sum(tail(t) for t in relaxed_taus(s, K, m))
                if v > worst[0]:
                    worst = (v, (x, y, s))
                if v > Fr(1, 2):
                    fails += 1
                    if fails <= 20:
                        print("FAIL x=%d y=%d s=%s taus=%s val=%s" % (x, y, s, relaxed_taus(s, K, m), v))
    print("DONE ones12 KMAX=%d unimodal configs=%d worst=%s (%s) at %s fails=%d"
          % (KMAX, count, worst[0], float(worst[0]), worst[1], fails))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "b1":
        b1()
    elif cmd == "env":
        env(int(sys.argv[2]))
    elif cmd == "ones12":
        ones12(int(sys.argv[2]))


# ---------------------------------------------------------------- exact (s,d) parametrisation
# grid units: g = sqrt(2Q), S = a+b, d = a-b.  s = g-S, g+S = (d^2+2K)/s, so
#   tau1 = s, tau2 = ((d-s)^2+2K)/(2s), tau3 = ((d+s)^2+2K)/(2s), tau4 = (d^2+2K)/s,
# and b = (S-d)/2 >= m  <=>  (d^2+2K)/s - s - 2d >= 4m.
def box_lower_taus(s0, s1, d0, d1, K, m):
    # On the feasible set s^2 < d^2+2K (since s(g+S) = d^2+2K and S > 0), tau2, tau3, tau4
    # are decreasing in s; tau3, tau4 increasing in d.  Use the corner s = s1 when the whole
    # box satisfies s1^2 <= d0^2 + 2K, else the crude bound.
    if s1 * s1 <= d0 * d0 + 2 * K:
        gap = max(Fr(0), d0 - s1, s1 - d1)
        c2 = (gap * gap + 2 * K) / (2 * s1)
        c3 = ((d0 + s1) ** 2 + 2 * K) / (2 * s1)
    else:
        gap = max(Fr(0), d0 - s1, s0 - d1)
        c2 = (gap * gap + 2 * K) / (2 * s1)
        c3 = ((d0 + s0) ** 2 + 2 * K) / (2 * s1)
    t1 = s0
    t2 = max(c2, s0 + 2 * m)
    t3 = max(c3, t2)
    t4 = max((d0 * d0 + 2 * K) / s1, s0 + 2 * d0 + 4 * m, t3 + 2 * m)
    return [t1, t2, t3, t4]


def box_feasible(s0, s1, d0, d1, K, m):
    return (d1 * d1 + 2 * K) / s0 - s0 - 2 * d0 - 4 * m >= 0


def box_cover(K, m, p, Nmax, value, maxdepth=14):
    """value(ls) -> quantity that must be <= bound (returns (ok, worst, bad boxes))."""
    smax = Nmax + 2
    import math
    D = smax + math.isqrt(2 * smax * (Nmax + 2)) + 2
    memo = {}
    worst = [Fr(-1), None]
    bad = []

    def val(ls):
        key = tuple(ls)
        if key not in memo:
            memo[key] = value(ls)
        return memo[key]

    def rec(s0, s1, d0, d1, depth):
        if not box_feasible(s0, s1, d0, d1, K, m):
            return
        ls = [lval(t, p) for t in box_lower_taus(s0, s1, d0, d1, K, m)]
        v = val(ls)
        if v[0]:
            if v[1] > worst[0]:
                worst[0], worst[1] = v[1], (s0, s1, d0, d1, ls)
            return
        if depth >= maxdepth:
            bad.append((s0, s1, d0, d1, ls, v[1]))
            return
        sm, dm = (s0 + s1) / 2, (d0 + d1) / 2
        for a0, a1 in ((s0, sm), (sm, s1)):
            for b0, b1 in ((d0, dm), (dm, d1)):
                rec(a0, a1, b0, b1, depth + 1)

    for c in range(1, smax):
        for e in range(0, D):
            rec(Fr(c), Fr(c + 1), Fr(e), Fr(e + 1), 0)
    return worst, bad


def env2(KMIN, KMAX):
    tot_bad = 0
    gworst = (Fr(-1), None)
    for K in range(KMIN, KMAX + 1):
        for m in range(3, isqrt(K) + 1):
            Nmax = K - m * m + m
            for p in (0, 1):
                def value(ls):
                    r = envelope(ls, K, p, Nmax + 1)
                    if r is None:
                        return (True, Fr(0))
                    return (r[0] <= 1, r[0])
                worst, bad = box_cover(K, m, p, Nmax, value)
                if worst[0] > gworst[0]:
                    gworst = (worst[0], (K, m, p, worst[1]))
                for bb in bad[:5]:
                    print("BAD K=%d m=%d p=%d box=%s" % (K, m, p, bb))
                tot_bad += len(bad)
        print("K=%d done; worst so far %s (%.6f) at %s; bad=%d" % (K, gworst[0], float(gworst[0]), gworst[1], tot_bad), flush=True)
    print("DONE env2 K=%d..%d worst=%s bad=%d" % (KMIN, KMAX, gworst[0], tot_bad))


def ones12b(KMAX):
    tot_bad = 0
    gworst = (Fr(-1), None)
    count = 0
    for x in range(0, KMAX // 4 + 1):
        for y in range(1, KMAX - 4 * x + 1):
            K = 4 * x + y
            ws = [2] * x + [1] * y
            m = 2 if x else 1
            dist, tot = law(ws)
            N = 2 * x + y
            p = N % 2
            if not lattice_unimodal(dist, p):
                continue
            count += 1
            pos = sorted((v, c) for v, c in dist.items())

            def value(ls, dist=dist, tot=tot):
                # Pr(X > tau) = Pr(X >= l+1) since X in p+2Z, l = tau'+1
                v = sum(Fr(sum(c for xx, c in dist.items() if xx >= l + 1), tot) for l in ls)
                return (v <= Fr(1, 2), v)
            worst, bad = box_cover(K, m, p, N, value)
            if worst[0] > gworst[0]:
                gworst = (worst[0], (x, y, worst[1]))
            for bb in bad[:5]:
                print("BAD x=%d y=%d box=%s" % (x, y, bb))
            tot_bad += len(bad)
    print("DONE ones12b KMAX=%d unimodal configs=%d worst=%s (%.6f) at %s bad=%d"
          % (KMAX, count, gworst[0], float(gworst[0]), gworst[1], tot_bad))


if __name__ == "__main__" and sys.argv[1] in ("env2", "ones12b"):
    if sys.argv[1] == "env2":
        env2(int(sys.argv[2]), int(sys.argv[3]))
    else:
        ones12b(int(sys.argv[2]))


# ---------------------------------------------------------------- majorant lemma (Dk)
# F(L) <= 1 + (mu/M)(L^2 - M), M = 3K+1, mu = ell/rho, rho^2 = 4M/27 = (12K+4)/27, holds for all
# L > 0 if ell <= min(l_1, rho) and  ell * Lam_k^2 >= ((k-1) rho + ell)^3  (k=2,3,4)  [AM-GM].
# Lower bounds on s in [s0,s1], any d >= 0 (lattice, l_j > tau_j - 1, l_1 >= max(1, s-1)):
#   Lam2 >= l1 + K/s - 1, Lam3 >= l1 + s + 2K/s - 2, Lam4 >= l1 + s + 4K/s - 3.
def rho_bounds(K, scale=10 ** 9):
    num = (12 * K + 4) * scale * scale
    r = isqrt(num // 27)
    lo = Fr(r, scale)
    while lo * lo * 27 > 12 * K + 4:
        lo -= Fr(1, scale)
    hi = lo + Fr(1, scale)
    while hi * hi * 27 < 12 * K + 4:
        hi += Fr(1, scale)
    assert lo * lo * 27 <= 12 * K + 4 <= hi * hi * 27
    return lo, hi


def dk_interval(K, s0, s1, rlo, rhi):
    l1 = max(Fr(1), s0 - 1)
    ell = min(l1, rlo)
    lams = [l1 + Fr(K) / s1 - 1, l1 + s0 + Fr(2 * K) / s1 - 2, l1 + s0 + Fr(4 * K) / s1 - 3]
    for k, lam in zip((2, 3, 4), lams):
        if lam <= 0 or ell * lam * lam < ((k - 1) * rhi + ell) ** 3:
            return False
    return True


def dk_cover(K, smax, rlo, rhi, maxdepth=12):
    """Return list of s-intervals in [1, smax] NOT certified by Dk."""
    left = []

    def rec(a, b, dep):
        if dk_interval(K, a, b, rlo, rhi):
            return
        if dep >= maxdepth or b - a <= Fr(1, 64):
            left.append((a, b))
            return
        m = (a + b) / 2
        rec(a, m, dep + 1)
        rec(m, b, dep + 1)
    for c in range(1, int(smax)):
        rec(Fr(c), Fr(c + 1), 0)
    return left


def analytic():
    # Case A (s-1 >= rho, mu=1), K >= 312: Lam2 >= 2k-2, Lam3 >= 4k-3, Lam4 >= 4sqrt2 k - 4 (k=sqrt K).
    # Need (2k-2)^2 >= 8rho^2, (4k-3)^2 >= 27rho^2, (4sqrt2 k-4)^2 >= 64 rho^2, i.e. with K=k^2:
    #   q2 = (4/9)k^2 - 8k + 76/27 >= 0, q3 = 4k^2 - 24k + 5 >= 0, and for q4 use 4sqrt2 >= 5656/1000:
    #   (5656/1000 k - 4)^2 >= (256/9)(k^2 + 1/3).
    k0 = Fr(1766, 100)
    assert k0 * k0 <= 312
    q2 = Fr(4, 9) * k0 ** 2 - 8 * k0 + Fr(76, 27)
    q3 = 4 * k0 ** 2 - 24 * k0 + 5
    c = Fr(5656, 1000)
    assert c * c <= 32
    q4 = (c * k0 - 4) ** 2 - Fr(256, 9) * (k0 ** 2 + Fr(1, 3))
    print("Case A at k0=17.66 (k0^2<=312): q2=%s q3=%s q4=%s; all increasing for k>=k0" % (float(q2), float(q3), float(q4)))
    assert q2 > 0 and q3 > 0 and q4 > 0 and c * k0 > 4
    # monotone: q2' = (8/9)k - 8 > 0 for k > 9; q3' > 0 for k > 3; q4' = 2c(ck-4) - (512/9)k > 0 for k >= k0
    assert Fr(8, 9) * k0 - 8 > 0
    assert 2 * c * (c * k0 - 4) - Fr(512, 9) * k0 > 0
    # Case B (s-1 < rho): ell = max(1,s-1) in [1,rho), x = ell/rho in [eps,1], eps = 1/rho <= 1/11
    # (rho >= 11 iff K >= 271.9; we need K >= 312).  Polynomial forms (multiplied by eps^5 (ell+1)^2):
    #  D2: x[(x^2+9/4) - (4/3)e^2]^2 >= (1+x)^3 (x+e)^2
    #  D3: x[(2x^2+9/2) + x e - (5/3)e^2]^2 >= (2+x)^3 (x+e)^2
    #  D4: x[(2x^2+9) - (10/3)e^2]^2 >= (3+x)^3 (x+e)^2
    E1 = Fr(1, 11)
    forms = {
        2: (lambda x0, e1, x1, e0: x0 * ((x0 * x0 + Fr(9, 4)) - Fr(4, 3) * e1 * e1) ** 2,
            lambda x1, e1: (1 + x1) ** 3, Fr(81, 16) - 2 * Fr(4, 3) * Fr(9, 4) * E1 * E1),
        3: (lambda x0, e1, x1, e0: x0 * ((2 * x0 * x0 + Fr(9, 2)) + x0 * e0 - Fr(5, 3) * e1 * e1) ** 2,
            lambda x1, e1: (2 + x1) ** 3, Fr(81, 4) - 2 * Fr(5, 3) * Fr(9, 2) * E1 * E1),
        4: (lambda x0, e1, x1, e0: x0 * ((2 * x0 * x0 + 9) - Fr(10, 3) * e1 * e1) ** 2,
            lambda x1, e1: (3 + x1) ** 3, Fr(81) - 2 * Fr(10, 3) * 9 * E1 * E1),
    }
    for k, (lhs, rhs3, inner_sq_lo) in forms.items():
        # small-x zone x in [e, X]: (x+e)^2 <= 4x^2, so suffices inner^2 >= 4 x (c+x)^3,
        # inner^2 >= inner_sq_lo (inner increasing in x, minimal at x=0, e=E1, e*x term >= 0).
        X = Fr(1, 8)
        assert inner_sq_lo >= 4 * X * rhs3(X, E1), (k, float(inner_sq_lo), float(4 * X * rhs3(X, E1)))
        # main zone x in [X, 1], e in [0, E1]: box cover
        pieces = 0
        stack = [(X, Fr(1), Fr(0), E1, 0)]
        while stack:
            x0, x1, e0, e1, dep = stack.pop()
            if lhs(x0, e1, x1, e0) >= rhs3(x1, e1) * (x1 + e1) ** 2:
                pieces += 1
                continue
            assert dep < 30, ("fail", k, x0, x1, e0, e1)
            xm, em = (x0 + x1) / 2, (e0 + e1) / 2
            stack += [(x0, xm, e0, em, dep + 1), (xm, x1, e0, em, dep + 1),
                      (x0, xm, em, e1, dep + 1), (xm, x1, em, e1, dep + 1)]
        print("Case B D%d: small-x zone OK; main zone pieces %d" % (k, pieces))
    print("ANALYTIC OK: Dk holds for all K >= 312 and all s > 1")


def hybrid(kind, KMIN, KMAX):
    """kind 'env' (m=3 dominates m>=3) or 'ones12' (exact laws, residual weights in {1,2})."""
    gworst = (Fr(-1), None)
    tot_bad = 0
    nconf = 0
    for K in range(KMIN, KMAX + 1):
        rlo, rhi = rho_bounds(K)
        if kind == "env":
            if K < 9:
                continue
            confs = [(3, K - 9 + 3, p, None) for p in (0, 1)]
        else:
            confs = []
            for x in range(0, K // 4 + 1):
                y = K - 4 * x
                if y < 1:
                    continue
                ws = [2] * x + [1] * y
                dist, tot = law(ws)
                N = 2 * x + y
                if lattice_unimodal(dist, N % 2):
                    confs.append((2 if x else 1, N, N % 2, (dist, tot, x, y)))
        for m, Nmax, p, extra in confs:
            nconf += 1
            smax = Fr(Nmax + 2)
            left = dk_cover(K, smax, rlo, rhi)
            if not left:
                continue
            if extra is None:
                def value(ls, K=K, p=p, Nmax=Nmax):
                    r = envelope(ls, K, p, Nmax + 1)
                    if r is None:
                        return (True, Fr(0))
                    return (r[0] <= 1, r[0])
            else:
                dist, tot = extra[0], extra[1]

                def value(ls, dist=dist, tot=tot):
                    v = sum(Fr(sum(c for xx, c in dist.items() if xx >= l + 1), tot) for l in ls)
                    return (2 * v <= 1, 2 * v)
            worst, bad = box_cover_s(K, m, p, Nmax, value, left)
            if worst[0] > gworst[0]:
                gworst = (worst[0], (K, m, p, extra[2:] if extra else None, worst[1]))
            for bb in bad[:5]:
                print("BAD K=%d m=%d p=%d %s box=%s" % (K, m, p, extra[2:] if extra else "", bb))
            tot_bad += len(bad)
        if K % 10 == 0:
            print("K=%d done; worst(2T or envelope) %s (%.6f) at %s bad=%d" % (K, gworst[0], float(gworst[0]), gworst[1], tot_bad), flush=True)
    print("DONE hybrid %s K=%d..%d configs=%d worst=%s (%.6f) at %s bad=%d" % (kind, KMIN, KMAX, nconf, gworst[0], float(gworst[0]), gworst[1], tot_bad))


class _Stop(Exception):
    pass


def box_cover_s(K, m, p, Nmax, value, sints, maxdepth=14, stop_on_bad=False):
    import math
    try:
        return _box_cover_s(K, m, p, Nmax, value, sints, maxdepth, stop_on_bad)
    except _Stop as e:
        return [Fr(-1), None], [e.args[0]]


def _box_cover_s(K, m, p, Nmax, value, sints, maxdepth, stop_on_bad):
    import math
    memo = {}
    worst = [Fr(-1), None]
    bad = []

    def val(ls):
        key = tuple(ls)
        if key not in memo:
            memo[key] = value(ls)
        return memo[key]

    def rec(s0, s1, d0, d1, depth):
        if not box_feasible(s0, s1, d0, d1, K, m):
            return
        ls = [lval(t, p) for t in box_lower_taus(s0, s1, d0, d1, K, m)]
        if ls[1] >= Nmax + 1 and ls[0] >= 1:
            return  # only ramp 1 can be active: F <= 1 - l1/W < 1, tail-sum <= Pr(X > tau1) <= 1/2
        v = val(ls)
        if v[0]:
            if v[1] > worst[0]:
                worst[0], worst[1] = v[1], (s0, s1, d0, d1, ls)
            return
        if depth >= maxdepth or (stop_on_bad and depth >= 6):
            if stop_on_bad:
                raise _Stop((s0, s1, d0, d1, ls, v[1]))
            bad.append((s0, s1, d0, d1, ls, v[1]))
            return
        sm, dm = (s0 + s1) / 2, (d0 + d1) / 2
        for a0, a1 in ((s0, sm), (sm, s1)):
            for b0, b1 in ((d0, dm), (dm, d1)):
                rec(a0, a1, b0, b1, depth + 1)

    for s0, s1 in sints:
        D = int(s1 + math.isqrt(int(2 * s1 * (Nmax + 2)) + 1) + 2)
        for e in range(0, D):
            rec(s0, s1, Fr(e), Fr(e + 1), 0)
    return worst, bad


if __name__ == "__main__" and sys.argv[1] in ("analytic", "hybrid"):
    if sys.argv[1] == "analytic":
        analytic()
    else:
        hybrid(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))


# ---------------------------------------------------------------- faster envelope (upper hull)
def envelope_hull(ls, K, p, Wmax):
    """Same value as envelope(): upper concave hull of (W^2, F(W)) evaluated at M = 3K+1."""
    M = 3 * K + 1
    pts = []
    for W in range(1 if p == 0 else 2, Wmax + 1, 2):
        act = [l for l in ls if l < W]
        pts.append((W * W, Fr(len(act) * W - sum(act), W)))
    if not pts or pts[0][0] > M or pts[-1][0] < M:
        return None
    hull = []
    for P in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            # remove middle point if it lies on/below segment hull[-2] -> P
            if (y2 - y1) * (P[0] - x1) <= (P[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(P)
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        if x1 <= M <= x2:
            return y1 + (y2 - y1) * Fr(M - x1, x2 - x1), None
    for x, y in hull:
        if x == M:
            return y, None
    return None


def dk_box(ls, rlo, rhi):
    ell = min(Fr(ls[0]), rlo)
    if ell <= 0:
        return False
    lam = 0
    for k in range(1, 5):
        lam += ls[k - 1]
        if k >= 2 and ell * lam * lam < ((k - 1) * rhi + ell) ** 3:
            return False
    return True


def hybrid2(kind, KMIN, KMAX):
    gworst = (Fr(-1), None)
    tot_bad = 0
    nconf = 0
    for K in range(KMIN, KMAX + 1):
        rlo, rhi = rho_bounds(K)
        if kind == "env":
            if K < 9:
                continue
            confs = [(3, K - 9 + 3, p, None) for p in (0, 1)]
        else:
            confs = []
            for x in range(0, K // 4 + 1):
                y = K - 4 * x
                if y < 1:
                    continue
                ws = [2] * x + [1] * y
                dist, tot = law(ws)
                N = 2 * x + y
                if lattice_unimodal(dist, N % 2):
                    confs.append((2 if x else 1, N, N % 2, (dist, tot, x, y)))
        for m, Nmax, p, extra in confs:
            nconf += 1
            left = dk_cover(K, Fr(Nmax + 2), rlo, rhi)
            if not left:
                continue
            if extra is None:
                def value(ls, K=K, p=p, Nmax=Nmax):
                    if dk_box(ls, rlo, rhi):
                        return (True, Fr(0))
                    r = envelope_hull(ls, K, p, Nmax + 1)
                    if r is None:
                        return (True, Fr(0))
                    return (r[0] <= 1, r[0])
            else:
                dist, tot = extra[0], extra[1]
                top = max(dist)
                cum = {}
                acc = 0
                for xx in range(top, -top - 3, -1):
                    acc += dist.get(xx, 0)
                    cum[xx] = acc  # #{X >= xx}

                def value(ls, cum=cum, tot=tot, top=top):
                    if dk_box(ls, rlo, rhi):
                        return (True, Fr(0))
                    v = Fr(sum(cum[l + 1] if l + 1 <= top else 0 for l in ls), tot)
                    return (2 * v <= 1, 2 * v)
            worst, bad = box_cover_s(K, m, p, Nmax, value, left)
            if worst[0] > gworst[0]:
                gworst = (worst[0], (K, m, p, extra[2:] if extra else None, worst[1]))
            for bb in bad[:5]:
                print("BAD K=%d m=%d p=%d %s box=%s" % (K, m, p, extra[2:] if extra else "", bb))
            tot_bad += len(bad)
        if K % 10 == 0:
            print("K=%d done; worst(2T or envelope; 0 = Dk-certified) %s (%.6f) at %s bad=%d" % (K, gworst[0], float(gworst[0]), gworst[1], tot_bad), flush=True)
    print("DONE hybrid2 %s K=%d..%d configs=%d worst=%s (%.6f) at %s bad=%d" % (kind, KMIN, KMAX, nconf, gworst[0], float(gworst[0]), gworst[1], tot_bad))


def selftest_hull(n=300):
    import random
    rnd = random.Random(1)
    for _ in range(n):
        K = rnd.randint(9, 80)
        p = rnd.randint(0, 1)
        Wmax = rnd.randint(int((3 * K + 1) ** 0.5) + 1, K + 1)
        ls = sorted(rnd.randint(0, K + 2) for _ in range(4))
        ls = [l + ((l - p - 1) % 2) for l in ls]
        a = envelope(ls, K, p, Wmax)
        b = envelope_hull(ls, K, p, Wmax)
        assert (a is None) == (b is None), (ls, K, p, Wmax, a, b)
        if a:
            assert a[0] == b[0], (ls, K, p, Wmax, a, b)
    print("hull == pairwise envelope on", n, "random cases")


if __name__ == "__main__" and sys.argv[1] in ("hybrid2", "selftest"):
    if sys.argv[1] == "selftest":
        selftest_hull()
    else:
        hybrid2(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))


def mixture_value_fn(K, p, Nmax, rlo, rhi):
    def value(ls):
        if dk_box(ls, rlo, rhi):
            return (True, Fr(0))
        r = envelope_hull(ls, K, p, Nmax + 1)
        if r is None:
            return (True, Fr(0))
        return (r[0] <= 1, r[0])
    return value


def exact_value_fn(dist, tot, rlo, rhi):
    top = max(dist)
    cum = {}
    acc = 0
    for xx in range(top, -top - 3, -1):
        acc += dist.get(xx, 0)
        cum[xx] = acc

    def value(ls):
        if dk_box(ls, rlo, rhi):
            return (True, Fr(0))
        v = Fr(sum(cum[l + 1] if l + 1 <= top else 0 for l in ls), tot)
        return (2 * v <= 1, 2 * v)
    return value


def hybrid3(KMIN, KMAX):
    """Per K: (i) mixture-only with m=3, Nmax=K-6 (dominates all m>=3);
    (ii) mixture-only with m=1, Nmax=K (dominates all residuals with weights in {1,2});
    (iii) if (ii) leaves bad boxes, exact laws of every lattice-unimodal 2^x 1^y with 4x+y=K."""
    stats = {"m3": [Fr(-1), None, 0], "m1": [Fr(-1), None, 0], "exact": [Fr(-1), None, 0]}
    k_exact = []
    nexact = 0
    for K in range(KMIN, KMAX + 1):
        rlo, rhi = rho_bounds(K)
        jobs = []
        if K >= 9:
            jobs += [("m3", 3, K - 6, p) for p in (0, 1)]
        jobs += [("m1", 1, K, p) for p in (0, 1)]
        m1bad = False
        for tag, m, Nmax, p in jobs:
            left = dk_cover(K, Fr(Nmax + 2), rlo, rhi)
            if not left:
                continue
            worst, bad = box_cover_s(K, m, p, Nmax, mixture_value_fn(K, p, Nmax, rlo, rhi), left,
                                     stop_on_bad=(tag == "m1"))
            st = stats[tag]
            if worst[0] > st[0]:
                st[0], st[1] = worst[0], (K, p, worst[1])
            if tag == "m3":
                st[2] += len(bad)
                for bb in bad[:3]:
                    print("BAD m3 K=%d p=%d box=%s" % (K, p, bb))
            elif bad:
                m1bad = True
        if m1bad:
            k_exact.append(K)
            for x in range(0, K // 4 + 1):
                y = K - 4 * x
                if y < 1:
                    continue
                ws = [2] * x + [1] * y
                dist, tot = law(ws)
                N = 2 * x + y
                p = N % 2
                if not lattice_unimodal(dist, p):
                    continue
                nexact += 1
                m = 2 if x else 1
                left = dk_cover(K, Fr(N + 2), rlo, rhi)
                if not left:
                    continue
                worst, bad = box_cover_s(K, m, p, N, exact_value_fn(dist, tot, rlo, rhi), left)
                st = stats["exact"]
                if worst[0] > st[0]:
                    st[0], st[1] = worst[0], (K, x, y, worst[1])
                st[2] += len(bad)
                for bb in bad[:3]:
                    print("BAD exact K=%d x=%d y=%d box=%s" % (K, x, y, bb))
        if K % 10 == 0:
            print("K=%d done; m3 worst %s bad %d; exact worst %s bad %d; K needing exact so far %d" % (
                K, float(stats["m3"][0]), stats["m3"][2], float(stats["exact"][0]), stats["exact"][2], len(k_exact)), flush=True)
    print("DONE hybrid3 K=%d..%d" % (KMIN, KMAX))
    print("m>=3 (mixture, m=3 dominant): worst envelope %s at %s, bad=%d" % (stats["m3"][0], stats["m3"][1], stats["m3"][2]))
    print("m<=2 mixture-only (m=1, N=K) failed at K in %s" % k_exact)
    print("m<=2 exact laws: %d unimodal configs at those K; worst 2T %s at %s, bad=%d" % (nexact, stats["exact"][0], stats["exact"][1], stats["exact"][2]))


if __name__ == "__main__" and sys.argv[1] == "hybrid3":
    hybrid3(int(sys.argv[2]), int(sys.argv[3]))


def sanity(n_trials=3000, seed=7):
    """Falsification test: random integer vectors (A, B, residual) with lattice-unimodal residual;
    exact strict-hit fraction via src.poly must be <= 1/8."""
    import random
    from src import poly
    rnd = random.Random(seed)
    worst = (Fr(0), None)
    tested = 0
    for _ in range(n_trials):
        r = rnd.randint(1, 12)
        top = rnd.choice([1, 2, 3, 4, 6])
        res = [rnd.randint(1, top) for _ in range(r)]
        dist, tot = law(res)
        if not lattice_unimodal(dist, sum(res) % 2):
            continue
        mx = max(res)
        B = rnd.randint(mx, mx + 8)
        A = rnd.randint(B, B + 12)
        st, inc, total = poly.hit_counts([A, B] + res)
        f = Fr(st, total)
        tested += 1
        if f > worst[0]:
            worst = (f, (A, B, res))
        assert f <= Fr(1, 8), (A, B, res, f)
    print("sanity: %d unimodal-residual integer vectors, max strict fraction %s at %s" % (tested, worst[0], worst[1]))


if __name__ == "__main__" and sys.argv[1] == "sanity":
    sanity()


# ---------------------------------------------------------------- Stage 2: own replay of the doc's (10) and M<=2 counts
# (written from the text of memos/external_proof_3weights.md, section 2; NOT from verify_rademacher.py)
def _doc_bounds(K, m, B):
    z = m + 2
    u0 = max(m + 2 * B, K // z)
    v0 = max(u0, (2 * K + z * z) // (2 * z))
    w0 = max(v0, (2 * K) // z)
    return (m, u0, v0, w0)


def _ell(t, p):
    return 1 + p + 2 * ((t - p) // 2)


def doc10(KMAX=399):
    n_int = 0
    n_fail = 0
    for K in range(1, KMAX + 1):
        p = K % 2
        C = 3 * K + 1
        Ws = list(range(1 + p, K + 2, 2))
        for m in range(p, K - 1, 2):
            E = [_ell(t, p) for t in _doc_bounds(K, m, 3)]
            lo, hi = Fr(0), Fr(24)
            for W in Ws:
                A = 24 * C * (sum(max(W - e, 0) for e in E) - W)
                Bp = W * (W * W - C)
                if Bp > 0:
                    lo = max(lo, Fr(A, Bp))
                elif Bp < 0:
                    hi = min(hi, Fr(A, Bp))
                elif A > 0:
                    lo = Fr(25)
            import math
            ok = math.ceil(lo) <= math.floor(hi)
            n_int += 1
            if not ok:
                n_fail += 1
                if n_fail <= 10:
                    print("doc10 EMPTY K=%d m=%d E=%s lo=%s hi=%s" % (K, m, E, lo, hi))
    print("doc10: %d (K,m) intersections, %d empty" % (n_int, n_fail))
    # M <= 2 exact counts
    n_cmp = 0
    n_bad = 0
    for j in range(0, 100):
        coeffs = [1]
        for _ in range(j):  # times (1 + x^2)
            new = coeffs + [0, 0]
            for l, c in enumerate(coeffs):
                new[l + 2] += c
            coeffs = new
        for i in range(0, 400 - 4 * j):
            if i > 0:  # times (1 + x)
                new = coeffs + [0]
                for l, c in enumerate(coeffs):
                    new[l + 1] += c
                coeffs = new
            K = i + 4 * j
            if K == 0:
                continue
            W0 = i + 2 * j
            Bm = 2 if j else 1
            pref = [0]
            for c in coeffs:
                pref.append(pref[-1] + c)
            tot = pref[-1]
            assert tot == 2 ** (i + j)
            p = K % 2
            for m in range(p, K - 1, 2):
                cnt = 0
                for t in _doc_bounds(K, m, Bm):
                    r = max(0, (W0 - t + 1) // 2)
                    cnt += pref[min(r, len(coeffs))]
                n_cmp += 1
                if 2 * cnt > tot:
                    n_bad += 1
                    if n_bad <= 10:
                        print("M<=2 FAIL i=%d j=%d m=%d" % (i, j, m))
    print("M<=2: %d comparisons, %d failures" % (n_cmp, n_bad))


if __name__ == "__main__" and sys.argv[1] == "doc10":
    doc10()
