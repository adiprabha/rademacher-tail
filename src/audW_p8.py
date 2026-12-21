"""Auditor W, Phase 5 Task 5: rigorous upper bound of the Keller-Klein Prop. 4.2 (eq. 35)
right-hand side at x = sqrt2, written from the statement in memos/packet_C-0048.md only.

P(X >= x) = 1 - P(X < x) <= 1 - Phi(x) + I1 + I2 + I3 + (Phi(x) - 1/2) = 1/2 + I1 + I2 + I3.
I1 = int_0^q |k| g(Tu),  I2 = int_q^1 |k| h(Tu),  I3 = int_0^q k exp(-(Tu)^2/2).

Interval arithmetic on IEEE doubles: every +,-,*,/ result widened by one ulp outward;
exp/log/sin/cos results widened by 4 ulp outward (assumes libm error <= 4 ulp; glibc
documents <= 1-2 ulp for these on x86_64).  Integration: on each piece [a,b] with point m,
int f <= f(m) W + f'(m) D + max f''(I) S  (Taylor with Lagrange remainder), with
W=b-a, D=((b-m)^2-(a-m)^2)/2, S=((b-m)^3+(m-a)^3)/6, all enclosed.  Where sign(k) is not
determined on a piece the piece is bisected; at max depth the crude bound W*sup|f| is used.
T and q may be any values (Prop. 4.2 holds for all T>0, q in [0,1]); the double nearest
the requested q is used as q itself.  x = sqrt2 is enclosed by an interval.

usage: python3 -m src.audW_p8 <a1 num> <a1 den> <T num> <T den> <q float> <N pieces>
"""
import math
import sys
from fractions import Fraction

INF = math.inf


def dn(x, k=1):
    for _ in range(k):
        x = math.nextafter(x, -INF)
    return x


def up(x, k=1):
    for _ in range(k):
        x = math.nextafter(x, INF)
    return x


class Iv:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        assert lo <= hi, (lo, hi)
        self.lo, self.hi = lo, hi

    @staticmethod
    def frac(fr):
        f = float(fr)
        return Iv(dn(f), up(f))

    def __add__(s, o):
        if not isinstance(o, Iv):
            o = Iv(float(o))
        return Iv(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__

    def __neg__(s):
        return Iv(-s.hi, -s.lo)

    def __sub__(s, o):
        if not isinstance(o, Iv):
            o = Iv(float(o))
        return Iv(dn(s.lo - o.hi), up(s.hi - o.lo))

    def __rsub__(s, o):
        return Iv(float(o)) - s

    def __mul__(s, o):
        if not isinstance(o, Iv):
            o = Iv(float(o))
        p = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return Iv(dn(min(p)), up(max(p)))
    __rmul__ = __mul__

    def __truediv__(s, o):
        if not isinstance(o, Iv):
            o = Iv(float(o))
        assert o.lo > 0 or o.hi < 0, "division by interval containing 0"
        p = (s.lo / o.lo, s.lo / o.hi, s.hi / o.lo, s.hi / o.hi)
        return Iv(dn(min(p)), up(max(p)))

    def sq(s):
        if s.lo >= 0:
            return Iv(dn(s.lo * s.lo), up(s.hi * s.hi))
        if s.hi <= 0:
            return Iv(dn(s.hi * s.hi), up(s.lo * s.lo))
        return Iv(0.0, up(max(s.lo * s.lo, s.hi * s.hi)))

    def hull(s, o):
        return Iv(min(s.lo, o.lo), max(s.hi, o.hi))

    def has0(s):
        return s.lo <= 0 <= s.hi

    def mag(s):
        return max(abs(s.lo), abs(s.hi))

    def __repr__(s):
        return f"[{s.lo!r}, {s.hi!r}]"


ULP = 4
PI = Iv(dn(math.pi), up(math.pi))


def iexp(a):
    lo = math.exp(a.lo) if a.lo > -745 else 0.0
    return Iv(max(0.0, dn(lo, ULP)), up(math.exp(a.hi), ULP))


def ilog(a):
    assert a.lo > 0
    return Iv(dn(math.log(a.lo), ULP), up(math.log(a.hi), ULP))


def _contains_point(a, off, per=2 * math.pi):
    """conservatively: does [a.lo,a.hi] possibly contain off + per*j for some integer j?"""
    jlo = math.ceil((a.lo - off) / per - 1e-9)
    jhi = math.floor((a.hi - off) / per + 1e-9)
    return jlo <= jhi


def icos(a):
    if a.hi - a.lo >= 6.0:
        return Iv(-1.0, 1.0)
    c1, c2 = math.cos(a.lo), math.cos(a.hi)
    lo, hi = dn(min(c1, c2), ULP), up(max(c1, c2), ULP)
    if _contains_point(a, 0.0):
        hi = 1.0
    if _contains_point(a, math.pi):
        lo = -1.0
    return Iv(max(-1.0, lo), min(1.0, hi))


def isin(a):
    if a.hi - a.lo >= 6.0:
        return Iv(-1.0, 1.0)
    c1, c2 = math.sin(a.lo), math.sin(a.hi)
    lo, hi = dn(min(c1, c2), ULP), up(max(c1, c2), ULP)
    if _contains_point(a, math.pi / 2):
        hi = 1.0
    if _contains_point(a, -math.pi / 2):
        lo = -1.0
    return Iv(max(-1.0, lo), min(1.0, hi))


class J:
    """second-order jet (value, d/du, d2/du2), components are Iv."""
    __slots__ = ("v", "d", "dd")

    def __init__(s, v, d, dd):
        s.v, s.d, s.dd = v, d, dd

    @staticmethod
    def const(c):
        return J(c, Iv(0.0), Iv(0.0))

    def __add__(s, o):
        if not isinstance(o, J):
            return J(s.v + o, s.d, s.dd)
        return J(s.v + o.v, s.d + o.d, s.dd + o.dd)
    __radd__ = __add__

    def __neg__(s):
        return J(-s.v, -s.d, -s.dd)

    def __sub__(s, o):
        if not isinstance(o, J):
            return J(s.v - o, s.d, s.dd)
        return J(s.v - o.v, s.d - o.d, s.dd - o.dd)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, J):          # Iv or number constant
            return J(s.v * o, s.d * o, s.dd * o)
        return J(s.v * o.v, s.d * o.v + s.v * o.d,
                 s.dd * o.v + 2.0 * (s.d * o.d) + s.v * o.dd)
    __rmul__ = __mul__

    def __truediv__(s, o):
        if not isinstance(o, J):
            return J(s.v / o, s.d / o, s.dd / o)
        c = s.v / o.v
        cd = (s.d - c * o.d) / o.v
        cdd = (s.dd - 2.0 * (cd * o.d) - c * o.dd) / o.v
        return J(c, cd, cdd)

    def apply(s, f0, f1, f2):
        return J(f0, f1 * s.d, f2 * s.d.sq() + f1 * s.dd)


def jsin(a):
    sv, cv = isin(a.v), icos(a.v)
    return a.apply(sv, cv, -sv)


def jcos(a):
    sv, cv = isin(a.v), icos(a.v)
    return a.apply(cv, -sv, -cv)


def jexp(a):
    e = iexp(a.v)
    return a.apply(e, e, e)


def jpow(a, p):
    """a.v > 0, p an Iv constant: a^p = exp(p log a)."""
    la = ilog(a.v)
    f0 = iexp(p * la)
    f1 = p * iexp((p - 1.0) * la)
    f2 = p * (p - 1.0) * iexp((p - 2.0) * la)
    return a.apply(f0, f1, f2)


_FACT = [math.factorial(2 * n + 1) for n in range(16)]


def _sinc_series(z):
    """enclosures of sinc, sinc', sinc'' on interval z with |z| <= 1.6."""
    assert z.mag() <= 1.6
    z2 = z.sq()
    s0 = Iv(0.0); s1 = Iv(0.0); s2 = Iv(0.0)
    zp = Iv(1.0)          # z^(2n)
    for n in range(0, 14):
        sign = -1.0 if n % 2 else 1.0
        cf = Iv.frac(Fraction(1, _FACT[n])) if n else Iv(1.0)
        s0 = s0 + sign * (zp * cf)
        zp = zp * z2
    # derivatives: d/dz z^(2n) = 2n z^(2n-1);  d2 = 2n(2n-1) z^(2n-2)
    zodd = z      # z^(2n-1) for n=1
    zev = Iv(1.0)  # z^(2n-2) for n=1
    for n in range(1, 14):
        sign = -1.0 if n % 2 else 1.0
        cf = Iv.frac(Fraction(1, _FACT[n]))
        s1 = s1 + sign * (2.0 * n) * (zodd * cf)
        s2 = s2 + sign * (2.0 * n * (2 * n - 1)) * (zev * cf)
        zodd = zodd * z2
        zev = zev * z2
    tail = Iv(-1e-15, 1e-15)
    return s0 + tail, s1 + tail, s2 + tail


def jsinc(a):
    z = a.v
    if z.mag() <= 1.6:
        s0, s1, s2 = _sinc_series(z)
    else:
        assert z.lo > 1.0 or z.hi < -1.0
        sv, cv = isin(z), icos(z)
        s0 = sv / z
        s1 = (cv - s0) / z
        s2 = (-sv - 2.0 * s1) / z
    return a.apply(s0, s1, s2)


class Setup:
    def __init__(self, a1, T, q):
        self.a1 = Iv.frac(a1)
        self.p = Iv(1.0) / self.a1.sq()          # 1/a1^2
        self.T = Iv.frac(T)
        self.q = q
        s2 = math.sqrt(2.0)
        self.x = Iv(dn(s2), up(s2))
        self.Tx = self.T * self.x
        self.c = PI - self.Tx
        self.aT = self.a1 * self.T
        # enclosure of theta: root of exp(-y^2/2)+cos y on [0,pi]
        lo, hi = 1.0, 2.5
        F = lambda y: iexp(-(Iv(y).sq() * 0.5)) + icos(Iv(y))
        assert F(lo).lo > 0 and F(hi).hi < 0
        for _ in range(60):
            mid = (lo + hi) / 2
            fm = F(mid)
            if fm.lo > 0:
                lo = mid
            elif fm.hi < 0:
                hi = mid
            else:
                break
        self.theta = Iv(lo, hi)

    def k(self, U):
        """k(u,x,T) as a jet; U jet of u. Removable singularities handled by sinc forms."""
        Tx_u = U * self.Tx
        sinterm = jsin(Tx_u) / PI
        if U.v.hi <= 0.5:
            num = jsinc(U * self.c) * ((1.0 - U) * (self.c / PI))
            return num / jsinc(U * PI) - sinterm
        t = 1.0 - U
        return jsin(U * self.c) / (jsinc(t * PI) * PI) - sinterm

    def gauss(self, U):
        V = U * self.T
        return jexp(-(V * V) * 0.5)

    def g(self, U):
        y = U * self.aT
        assert y.v.hi < 1.5707963            # branch a1 v <= pi/2
        return self.gauss(U) - jpow(jcos(y), self.p)

    def h_branch(self, U):
        """returns ('j', jet) if one branch on whole piece, else ('crude', Iv sup-hull)."""
        y = U * self.aT
        th, pi = self.theta, PI
        if y.v.hi < th.lo:
            return "j", self.gauss(U)
        if y.v.lo > th.hi and y.v.hi < pi.lo:
            return "j", jpow(-jcos(y), self.p)
        if y.v.lo > pi.hi:
            return "j", J.const(Iv(1.0))
        # straddles a breakpoint: h <= max of all branch values (each branch <= 1)
        return "crude", Iv(0.0, 1.0)


def piece_bounds(f_point, f_iv, a, b, m):
    """upper and lower bounds of int_a^b f from Taylor at m."""
    A, B, M = Iv(a), Iv(b), Iv(m)
    W = B - A
    D = ((B - M).sq() - (M - A).sq()) * 0.5
    S = (((B - M) * (B - M).sq()) + ((M - A) * (M - A).sq())) * (1.0 / 6.0)
    base = f_point.v * W + f_point.d * D
    up_ = base + Iv(f_iv.dd.hi) * S
    lo_ = base + Iv(f_iv.dd.lo) * S
    return up_.hi, lo_.lo


def var(a, b):
    return J(Iv(a, b), Iv(1.0), Iv(0.0))


def integrate_abs_k(st, a, b, wfun, depth, maxdepth, stats):
    """bounds for int_a^b |k| w(Tu), wfun(U) returns ('j', jet) or ('crude', Iv)."""
    m = (a + b) / 2
    UI = var(a, b)
    kI = st.k(UI)
    kp = st.k(var(m, m))
    # mean value enclosure of k on piece
    kenc = kp.v + kI.d * (Iv(a) - Iv(m)).hull(Iv(b) - Iv(m))
    kenc = Iv(max(kenc.lo, kI.v.lo), min(kenc.hi, kI.v.hi))
    kind, wI = wfun(UI)
    if kind == "j" and not kenc.has0():
        sgn = 1.0 if kenc.lo > 0 else -1.0
        _, wp = wfun(var(m, m))
        fI = (kI * wI) * sgn
        fp = (kp * wp) * sgn
        u_, l_ = piece_bounds(fp, fI, a, b, m)
        return u_, max(l_, 0.0)
    if depth < maxdepth:
        u1, l1 = integrate_abs_k(st, a, m, wfun, depth + 1, maxdepth, stats)
        u2, l2 = integrate_abs_k(st, m, b, wfun, depth + 1, maxdepth, stats)
        return up(u1 + u2), dn(l1 + l2)
    stats["crude"] += 1
    wsup = wI.v.hi if kind == "j" else wI.hi
    W = Iv(b) - Iv(a)
    return (Iv(kenc.mag()) * Iv(max(wsup, 0.0)) * W).hi, 0.0


def main():
    a1 = Fraction(int(sys.argv[1]), int(sys.argv[2]))
    T = Fraction(int(sys.argv[3]), int(sys.argv[4]))
    q = float(sys.argv[5])
    N = int(sys.argv[6])
    maxdepth = int(sys.argv[7]) if len(sys.argv) > 7 else 30
    st = Setup(a1, T, q)
    stats = {"crude": 0}
    print(f"a1={a1} T={T} q(double)={q!r} N={N} theta in {st.theta}")
    # I1 and I3 on [0,q], I2 on [q,1]; uniform pieces
    I1u = I1l = I3u = I3l = 0.0
    for i in range(N):
        a = q * i / N
        b = q * (i + 1) / N if i + 1 < N else q
        u_, l_ = integrate_abs_k(st, a, b, lambda U: ("j", st.g(U)), 0, maxdepth, stats)
        I1u = up(I1u + u_); I1l = dn(I1l + l_)
        m = (a + b) / 2
        fI = st.k(var(a, b)) * st.gauss(var(a, b))
        fp = st.k(var(m, m)) * st.gauss(var(m, m))
        u_, l_ = piece_bounds(fp, fI, a, b, m)
        I3u = up(I3u + u_); I3l = dn(I3l + l_)
    I2u = I2l = 0.0
    N2 = 4 * N
    for i in range(N2):
        a = q + (1 - q) * i / N2 if i else q
        b = q + (1 - q) * (i + 1) / N2 if i + 1 < N2 else 1.0
        u_, l_ = integrate_abs_k(st, a, b, st.h_branch, 0, maxdepth, stats)
        I2u = up(I2u + u_); I2l = dn(I2l + l_)
    tot_u = Iv(0.5) + Iv(I1u) + Iv(I2u) + Iv(I3u)
    tot_l = Iv(0.5) + Iv(I1l) + Iv(I2l) + Iv(I3l)
    print(f"I1 in [{I1l!r}, {I1u!r}]")
    print(f"I2 in [{I2l!r}, {I2u!r}]")
    print(f"I3 in [{I3l!r}, {I3u!r}]")
    print(f"crude pieces: {stats['crude']}")
    print(f"certified upper bound on P(X>=sqrt2): {tot_u.hi!r}")
    print(f"(lower end of enclosure of the bound itself: {tot_l.lo!r})")
    ub = Fraction(tot_u.hi)
    print("upper bound < 1/8 :", ub < Fraction(1, 8), " slack 1/8-ub =", float(Fraction(1, 8) - ub))


if __name__ == "__main__":
    main()
