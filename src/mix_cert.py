"""Per-vector exact mixture certificates and exact P++ membership for integer vectors.

All comparisons exact: numbers p + q*sqrt(D) (p, q Fractions, D = 2*sum K_i^2) via sign().

  mixture_U(v): residual R = sum_{i>=3} lattice-unimodal (checked exactly) => certificate for
                the four strict tails of R at t - s (s = +-K1 +-K2), ramps with exact lattice
                cutoffs l(t), E W^2 = 3Q + delta^2/4 (delta = lattice span).  Returns u or None.
  mixture_P(v): R = K3 e + U, U = sum_{i>=4} lattice-unimodal, eight levels t - s -+ K3 >= 0.
  in_Ppp(v):    exact membership in P1..P7, P9 (unconditional parts of Theorem P++) and P8 (conditional).
"""
from fractions import Fraction as F
from math import isqrt, gcd
from src import mix_core


class QD:
    __slots__ = ("p", "q", "D")

    def __init__(self, p, q, D):
        self.p, self.q, self.D = F(p), F(q), D

    def __add__(self, o):
        if isinstance(o, QD):
            return QD(self.p + o.p, self.q + o.q, self.D)
        return QD(self.p + o, self.q, self.D)
    __radd__ = __add__

    def __neg__(self):
        return QD(-self.p, -self.q, self.D)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if isinstance(o, QD):
            return QD(self.p * o.p + self.q * o.q * self.D, self.p * o.q + self.q * o.p, self.D)
        return QD(self.p * o, self.q * o, self.D)
    __rmul__ = __mul__

    def sign(self):
        p, q = self.p, self.q
        if q == 0:
            return (p > 0) - (p < 0)
        if p >= 0 and q > 0:
            return 1
        if p <= 0 and q < 0:
            return -1
        # opposite signs: compare p^2 with q^2 D
        c = p * p - q * q * self.D
        if c == 0:
            return 0
        return (1 if p > 0 else -1) * (1 if c > 0 else -1)

    def floor(self):
        """floor for q in Z (here q in {-1,0,1}); exact."""
        assert self.q.denominator == 1 and self.p.denominator == 1
        q = int(self.q)
        p = int(self.p)
        if q == 0:
            return p
        r = isqrt(q * q * self.D)
        exact = (r * r == q * q * self.D)
        if q > 0:
            return p + r
        return p - r if exact else p - r - 1


def ge(a, b):
    return (a - b).sign() >= 0


def lattice_info(weights):
    """support lattice of sum w_i e_i: (offset r0, span delta) with support in r0 + delta Z."""
    ws = [abs(int(w)) for w in weights if w]
    if not ws:
        return 0, 0
    g = 0
    for w in ws:
        g = gcd(g, w)
    return sum(ws) % (2 * g), 2 * g


def lattice_unimodal_law(weights):
    ws = [abs(int(w)) for w in weights if w]
    if not ws:
        return True
    d = mix_core.law(ws)
    r0, delta = lattice_info(ws)
    top = max(d)
    s = min(x for x in d if x >= 0)
    prev = d.get(s, 0)
    s += delta
    while s <= top:
        c = d.get(s, 0)
        if c > prev:
            return False
        prev = c
        s += delta
    return True


def ell(t, r0, delta):
    """l(t) = g + delta/2, g = largest lattice point <= t (t a QD with integer parts)."""
    fl = t.floor()
    g = fl - ((fl - r0) % delta)
    return F(g) + F(delta, 2)


def _cert(Ls_levels, M, tau, grid=512):
    lv = sorted(Ls_levels)
    for i in range(1, grid + 1):
        u = F(i, grid)
        good = True
        L = F(0)
        for j, l in enumerate(lv, start=1):
            L += l
            base = j - tau + tau * u
            if base <= 0:
                continue
            if 27 * tau * u * L * L < 4 * M * base ** 3:
                good = False
                break
        if good:
            return u
    return None


def setup(v):
    v = sorted((abs(int(x)) for x in v), reverse=True)
    v = v + [0] * max(0, 3 - len(v))
    N2 = sum(x * x for x in v)
    D = 2 * N2
    t = QD(0, 1, D)
    return v, N2, D, t


def mixture_U(v):
    v, N2, D, t = setup(v)
    K1, K2, res = v[0], v[1], [x for x in v[2:] if x]
    if not res:
        return "Q=0"
    if not lattice_unimodal_law(res):
        return None
    r0, delta = lattice_info(res)
    Q = sum(x * x for x in res)
    levels = [t - (K1 + K2), t - (K1 - K2), t + (K1 - K2), t + (K1 + K2)]
    if any(l.sign() < 0 for l in levels):
        return None
    ls = [ell(l, r0, delta) for l in levels]
    if min(ls) <= 0:
        return None
    M = 3 * Q + F(delta * delta, 4)
    return _cert(ls, M, 1)


def mixture_P(v):
    v, N2, D, t = setup(v)
    v = v + [0]
    K1, K2, c, res = v[0], v[1], v[2], [x for x in v[3:] if x]
    if not res:
        return None
    if not lattice_unimodal_law(res):
        return None
    r0, delta = lattice_info(res)
    Q = sum(x * x for x in res)
    levels = []
    for s in (K1 + K2, K1 - K2, -(K1 - K2), -(K1 + K2)):
        levels += [t - s - c, t - s + c]
    if any(l.sign() < 0 for l in levels):
        return None
    ls = [ell(l, r0, delta) for l in levels]
    if min(ls) <= 0:
        return None
    M = 3 * Q + F(delta * delta, 4)
    return _cert(ls, M, 2)


def in_Ppp(v):
    """Returns list of satisfied parts among P1..P9 (P8 is CONDITIONAL)."""
    v, N2, D, t = setup(v)
    v = v + [0, 0]
    a1, a2, a3, a4 = v[0], v[1], v[2], v[3]
    h = t - (a1 + a2)
    Q = N2 - a1 * a1 - a2 * a2
    Q3 = Q - a3 * a3
    out = []
    if 9 * a1 * a1 >= 8 * N2:
        out.append("P1")
    Qq = QD(Q, 0, D)
    if (ge(h * h, Qq) and ge((h + 2 * a2) * (h + 2 * a2), 2 * Qq)
            and ge((h + 2 * a1) * (h + 2 * a1), 3 * Qq)
            and ge((h + 2 * a1 + 2 * a2) * (h + 2 * a1 + 2 * a2), 4 * Qq)):
        out.append("P2")
    if Q > 0 and ge(h, 2 * a3) and ge(Qq, 9 * (h * h)):
        out.append("P3")
    if ge(t + 2 * a2, sum(v)):
        out.append("P4")
    # P5 packing (C-0027): a>=b>=c>=m3, Lambda = sum_{T<L3}(L3 - T + 2 m3) <= 2h
    L3 = sum(v[3:])
    m3 = a4
    b, c, a = a2, a3, a1
    Ts = [h + 2 * b - c, h + 2 * a - c, h + 2 * b + c, h + 2 * a + c, h + 2 * a + 2 * b - c, h + 2 * a + 2 * b + c]
    lam = QD(0, 0, D)
    for T in Ts:
        if (T - L3).sign() < 0:
            lam = lam + (L3 - T + 2 * m3)
    if ge(2 * h, lam):
        out.append("P5")
    if ge(5 * h, 32 * a3):
        out.append("P6")
    if 4 * Q3 >= N2 and 4096 * 4096 * a4 * a4 <= 151 * 151 * Q3:
        out.append("P7")
    if 100000 ** 2 * a1 * a1 <= 24711 ** 2 * N2:
        out.append("P8(cond)")
    rest = [x for x in v[2:] if x]
    if not rest or (len(set(rest)) == 1 and a1 % rest[0] == 0 and a2 % rest[0] == 0):
        out.append("P9")
    return out
