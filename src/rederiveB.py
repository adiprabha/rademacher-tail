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
