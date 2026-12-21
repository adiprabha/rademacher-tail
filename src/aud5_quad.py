"""Auditor P (Phase 5 Task 1): rigorous enclosure of the right side R of
Keller-Klein Prop 4.2 (arXiv 2006.16834v4, eq. (35)), written from the statement only.

    R = int_0^q |k| g(Tu) du + int_q^1 |k| h(Tu) du + int_0^q k e^{-(Tu)^2/2} du + int_0^x phi
    S := R - int_0^x phi  (the three integrals; this module encloses S)

At x = sqrt2:  1 - Phi(x) + R = 1/2 + S exactly, so the target needs S < -3/8.

Cells [u0,u1] (dyadic).  For each cell, the integrand f is enclosed two ways:
  (range)   int_cell f in w * range(f)          (natural interval extension)
  (2nd ord) int_cell f in w f(m) +- w^3/24 sup|f''|, f'' enclosed by interval 2-jets
            (only when f is C^2 on the cell: fixed branch of g/h, fixed sign of k,
             cell not straddling q).
The two enclosures are intersected.  Everything is outward rounded (src/aud5_iv).
"""
from fractions import Fraction
import math
import numpy as np

from src.aud5_iv import (IV, PI, HPI, SQRT2, dn, up, hull, where, sin_iv, cos_iv,
                         exp_iv, log_iv, sigma_jet_parts, frac_iv, exp_thin, sincos_thin)


# ------------------------------------------------------------------ jets
class J:
    """value / first / second derivative ranges (IV each) over a cell, w.r.t. u."""
    __slots__ = ("v", "d1", "d2")

    def __init__(self, v, d1, d2):
        self.v, self.d1, self.d2 = v, d1, d2

    def __add__(self, o):
        o = _j(o, self)
        return J(self.v + o.v, self.d1 + o.d1, self.d2 + o.d2)

    __radd__ = __add__

    def __neg__(self):
        return J(-self.v, -self.d1, -self.d2)

    def __sub__(self, o):
        o = _j(o, self)
        return J(self.v - o.v, self.d1 - o.d1, self.d2 - o.d2)

    def __rsub__(self, o):
        return _j(o, self) - self

    def __mul__(self, o):
        if isinstance(o, (int, Fraction)):
            o = frac_iv(Fraction(o))
        if isinstance(o, IV):
            return J(self.v * o, self.d1 * o, self.d2 * o)
        return J(self.v * o.v, self.d1 * o.v + self.v * o.d1,
                 self.d2 * o.v + 2 * (self.d1 * o.d1) + self.v * o.d2)

    __rmul__ = __mul__

    def __truediv__(self, o):
        q0 = self.v / o.v
        q1 = (self.d1 - q0 * o.d1) / o.v
        q2 = (self.d2 - 2 * (q1 * o.d1) - q0 * o.d2) / o.v
        return J(q0, q1, q2)


def _zero_like(a):
    return IV(np.zeros_like(a.lo))


def _j(o, ref):
    if isinstance(o, J):
        return o
    if isinstance(o, int):
        o = frac_iv(Fraction(o))
    return J(o, IV(0 * ref.v.lo), IV(0 * ref.v.lo))


def jcompose(F0, F1, F2, a):
    """F(a(u)) given ranges F0,F1,F2 of F,F',F'' over a.v."""
    return J(F0, F1 * a.d1, F2 * a.d1.sqr() + F1 * a.d2)


def jsin(a):
    s, c = sin_iv(a.v), cos_iv(a.v)
    return jcompose(s, c, -s, a)


def jcos(a):
    s, c = sin_iv(a.v), cos_iv(a.v)
    return jcompose(c, -s, -c, a)


def jexp(a):
    e = exp_iv(a.v)
    return jcompose(e, e, e, a)


def jlog(a):
    L = log_iv(a.v)
    r = a.v.recip()
    return jcompose(L, r, -(r.sqr()), a)


def jsigma(a):
    # only called with arguments that are >= 0 by construction (u >= 0, 1-u >= 0);
    # clamp the -tiny produced by outward rounding of 0.
    Y = IV(np.maximum(a.v.lo, 0.0), a.v.hi)
    s0, s1, s2 = sigma_jet_parts(Y)
    return jcompose(s0, s1, s2, a)


def jlin(c, U):
    """c*u as a jet (c an IV scalar, U cells, u >= 0)."""
    n = U.lo.shape
    return J(c * U, c.bcast(n[0]) if n else c, _zero_like(U))


def jconst(c, U):
    return J(c.bcast(U.lo.shape[0]), _zero_like(U), _zero_like(U))


# ------------------------------------------------------------------ parameters
def theta_iv():
    """enclosure of theta, the root of F(y)=exp(-y^2/2)+cos y on [0,pi].
    Uniqueness: F>0 on [0,pi/2]; F'(y) = -y e^{-y^2/2} - sin y < 0 on (0,pi)."""
    lo, hi = 1.7, 1.9
    for _ in range(60):
        mid = (lo + hi) / 2
        Fm = exp_thin(np.array([-(mid * mid) / 2])).lo[0] + sincos_thin(np.array([mid]))[1].lo[0]
        if Fm > 0:
            lo = mid
        else:
            hi = mid
    lo, hi = lo - 1e-12, hi + 1e-12

    def Fenc(y):
        Y = IV(np.array([y]))
        arg = -(Y.sqr() * frac_iv(Fraction(1, 2)))
        return exp_iv(arg) + cos_iv(Y)

    assert Fenc(lo).lo[0] > 0 and Fenc(hi).hi[0] < 0, "theta bracket not certified"
    return IV(lo, hi)


THETA = theta_iv()


class Params:
    def __init__(self, A, T, q, x=None):
        """A: Fraction (>= a_1); T, q: Fractions; x: IV (default sqrt2)."""
        self.Afr, self.Tfr, self.qfr = Fraction(A), Fraction(T), Fraction(q)
        self.A = frac_iv(self.Afr)
        self.T = frac_iv(self.Tfr)
        self.q = frac_iv(self.qfr)
        self.p = (self.A.sqr()).recip()        # 1/A^2
        self.x = SQRT2 if x is None else x
        self.TX = self.T * self.x
        self.AT = self.A * self.T
        self.halfT2 = self.T.sqr() * frac_iv(Fraction(1, 2))
        self.T2 = self.T.sqr()


# ------------------------------------------------------------------ k
def k_jet(U, P):
    """jet of k(u,x,T) = (1-u) sin(pi u - T u x)/sin(pi u) - sin(T u x)/pi on cells U.
    Three algebraically equivalent forms (no removable singularity left):
      S (small u):  (1-u)[cos a - cos(pi u) (Tx/pi) sigma(a)/sigma(pi u)] - sin(a)/pi
      M:            (1-u) sin(b)/sin(pi u) - sin(a)/pi
      L (u>=1/2):   sin(b) / (pi sigma(pi(1-u))) - sin(a)/pi
    with a = Txu, b = (pi - Tx)u, sigma(y) = sin(y)/y."""
    n = U.lo.shape[0]
    out = [IV(np.empty(n), np.empty(n)) for _ in range(3)]
    gS = (U.hi * P.TX.hi <= 3.0) & (U.hi <= 0.25)
    gL = U.lo >= 0.5
    gM = ~gS & ~gL
    assert np.all(U.hi[gM] <= 0.5) and np.all(U.lo[gM] > 0)
    one = frac_iv(Fraction(1))
    PmTX = PI - P.TX
    invpi = PI.recip()
    for grp, mask in (("S", gS), ("M", gM), ("L", gL)):
        idx = np.nonzero(mask)[0]
        if idx.size == 0:
            continue
        Ug = U.take(idx)
        ujet = jlin(one, Ug)
        a = jlin(P.TX, Ug)
        b = jlin(PmTX, Ug)
        sina = jsin(a)
        if grp == "S":
            piu = jlin(PI, Ug)
            ratio = jsigma(a) / jsigma(piu)
            inner = jcos(a) - (jcos(piu) * ratio) * (P.TX * invpi)
            k = (1 - ujet) * inner - sina * invpi
        elif grp == "M":
            piu = jlin(PI, Ug)
            k = ((1 - ujet) * jsin(b)) / jsin(piu) - sina * invpi
        else:
            s = 1 - ujet                                   # in [0, 1/2]
            ps = J(PI * s.v, -PI.bcast(idx.size), _zero_like(Ug))
            den = jsigma(ps) * PI
            k = jsin(b) / den - sina * invpi
        for comp, src in zip(out, (k.v, k.d1, k.d2)):
            comp.lo[idx] = src.lo
            comp.hi[idx] = src.hi
    return J(*out)


# ------------------------------------------------------------------ integrand
def _safe_pos(c, floor=2.0 ** -60):
    ok = c.v.lo > floor
    v = IV(np.where(ok, c.v.lo, 0.5), np.where(ok, c.v.hi, 0.5))
    return J(v, where(ok, c.d1, _zero_like(v)), where(ok, c.d2, _zero_like(v))), ok


def _power_p(c, P):
    """c^p = exp(p log c), c a jet with c.v > 0 where ok; elsewhere range [0, 1]."""
    cs, ok = _safe_pos(c)
    r = jexp(jlog(cs) * P.p)
    v = IV(np.where(ok, r.v.lo, 0.0), np.where(ok, np.minimum(r.v.hi, 1.0), 1.0))
    return J(v, r.d1, r.d2), ok


def _sel(mask, a, b):
    return J(where(mask, a.v, b.v), where(mask, a.d1, b.d1), where(mask, a.d2, b.d2))


def integrand(U, P):
    """returns (range IV of f over cell, d2 IV, ok2 mask)."""
    n = U.lo.shape[0]
    k = k_jet(U, P)
    one = frac_iv(Fraction(1))
    ujet = jlin(one, U)
    E = jexp(-(ujet * ujet) * P.halfT2)                  # exp(-(Tu)^2/2)
    Avj = jlin(P.AT, U)
    Av = Avj.v
    c = jcos(Avj)
    cp, okc = _power_p(c, P)                             # cos(Av)^{1/A^2}
    mcp, okm = _power_p(-c, P)                           # (-cos(Av))^{1/A^2}
    ONE = jconst(one, U)
    kpos = k.v.lo > 0
    kneg = k.v.hi < 0
    kabs_max = k.v.mag()

    # ---- piece 1 : |k| g + k E   on [0,q]
    g1 = Av.hi < HPI.lo
    g2 = Av.lo > HPI.hi
    gamb = ~g1 & ~g2
    gpE = _sel(g1, 2 * E - cp, 2 * E + ONE)
    gmE = _sel(g1, -cp, ONE)
    # ambiguous branch: 0 <= g <= E + 1 (g >= 0 since cos(Av)^{1/A^2} <= e^{-v^2/2} there)
    gR = IV(np.zeros(n), up(E.v.hi + 1.0))
    gpE_v = where(gamb, gR + E.v, gpE.v)
    gmE_v = where(gamb, gR - E.v, gmE.v)
    P1_pos = k * gpE
    P1_neg = (-k) * gmE
    kp = IV(np.zeros(n), np.maximum(k.v.hi, 0.0))
    kn = IV(np.zeros(n), np.maximum(-k.v.lo, 0.0))
    P1_str = hull(kp * gpE_v, kn * gmE_v)
    P1_v = where(kpos, k.v * gpE_v, where(kneg, (-k.v) * gmE_v, P1_str))
    P1_d2 = where(kpos, P1_pos.d2, P1_neg.d2)
    ok1 = (kpos | kneg) & (g2 | (g1 & okc))

    # ---- piece 2 : |k| h   on [q,1]
    h1 = Av.hi < THETA.lo
    h3 = Av.lo > PI.hi
    h2 = (Av.lo > THETA.hi) & (Av.hi < PI.lo)
    hamb = ~h1 & ~h2 & ~h3
    H = _sel(h1, E, _sel(h2, mcp, ONE))
    H_v = where(hamb, IV(np.zeros(n), np.ones(n)), H.v)
    P2_pos = k * H
    P2_v = where(kpos, k.v * H_v, where(kneg, (-k.v) * H_v,
                                         IV(np.zeros(n), up(kabs_max * H_v.hi))))
    P2_d2 = where(kpos, P2_pos.d2, -P2_pos.d2)
    ok2p = (kpos | kneg) & ~hamb & ~(h2 & ~okm)

    in1 = U.lo < P.q.hi
    in2 = U.hi > P.q.lo
    strad = in1 & in2
    f_v = where(strad, hull(P1_v, P2_v), where(in1, P1_v, P2_v))
    f_d2 = where(in1, P1_d2, P2_d2)
    ok2 = ~strad & np.where(in1, ok1, ok2p)
    # guard against non-finite values
    ok2 &= np.isfinite(f_d2.lo) & np.isfinite(f_d2.hi)
    assert np.all(np.isfinite(f_v.lo)) and np.all(np.isfinite(f_v.hi))
    return f_v, f_d2, ok2


def cell_enclosures(u0, u1, P):
    U = IV(u0, u1)
    f_v, f_d2, ok2 = integrand(U, P)
    w = u1 - u0
    W = IV(dn(w), up(w))
    rng = W * f_v
    m = (u0 + u1) / 2                       # exact (dyadic cells)
    Mi = IV(m)
    fm, _, _ = integrand(Mi, P)
    M2 = np.where(ok2, f_d2.mag(), 0.0)
    e2 = up(W.hi * W.hi)
    e2 = up(e2 * W.hi)
    e2 = up(e2 * M2)
    e2 = up(e2 / 24.0)
    mid = W * fm
    lo2 = dn(mid.lo - e2)
    hi2 = up(mid.hi + e2)
    lo = np.where(ok2, np.maximum(rng.lo, lo2), rng.lo)
    hi = np.where(ok2, np.minimum(rng.hi, hi2), rng.hi)
    return lo, hi, ok2


def exact_sum(arr):
    return sum((Fraction(float(t)) for t in arr.tolist()), Fraction(0))


def enclose_S(P, target=1e-7, n0=2 ** 12, max_cells=2_000_000, rounds=40, verbose=False):
    """rigorous [L, U] (Fractions) for S = sum of the three integrals; adaptive."""
    u0 = np.arange(n0, dtype=np.float64) / n0
    u1 = (np.arange(n0, dtype=np.float64) + 1) / n0
    # force q as a grid point if it is dyadic and representable (else straddle cell)
    for r in range(rounds):
        lo, hi, ok2 = cell_enclosures(u0, u1, P)
        slack = hi - lo
        tot = math.fsum(slack.tolist())
        if verbose:
            print(f"  round {r}: cells={u0.size} slack={tot:.3e} "
                  f"U~{math.fsum(hi.tolist()):.9f}", flush=True)
        if tot <= target or u0.size >= max_cells:
            break
        order = np.argsort(-slack)
        cs = np.cumsum(slack[order])
        kcut = int(np.searchsorted(cs, 0.6 * tot)) + 1
        split = np.zeros(u0.size, bool)
        split[order[:kcut]] = True
        mids = (u0[split] + u1[split]) / 2
        u0 = np.concatenate([u0[~split], u0[split], mids])
        u1 = np.concatenate([u1[~split], mids, u1[split]])
        srt = np.argsort(u0)
        u0, u1 = u0[srt], u1[srt]
    assert u0[0] == 0.0 and u1[-1] == 1.0 and np.all(u1[:-1] == u0[1:])
    L = exact_sum(lo)
    Uu = exact_sum(hi)
    info = dict(cells=int(u0.size), slack=float(tot), n_second_order=int(ok2.sum()),
                n_range_only=int((~ok2).sum()),
                slack_range_only=math.fsum(slack[~ok2].tolist()),
                slack_second_order=math.fsum(slack[ok2].tolist()))
    return L, Uu, info
