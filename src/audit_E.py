"""Auditor A exact cross-check of Reduction E (memos/audit_reductionE.md).

For nonnegative integer vectors w (sorted decreasing, padded with zeros to length >= 2):
  a = w[0], b = w[1], R = w[2:], m = max(R, default 0), Q = sum R^2,
  t = sqrt(T2), T2 = 2*sum w^2, s = a+b, d = a-b, h = t - s.
Checks, all exact (numbers of the form alpha + beta*t with rational alpha, beta):
  (I1) Pr(X>t) == (1/8)[H(h)+H(t-d)+H(t+d)+H(2t-h)]  (E1 identity, vs src.poly strict count)
  (I2) target <=> (E)
  (I3) one-step bracket (C-0003) == (1/2)[H(h)+H(t-d)+H(t+d)+H(2t-h)]
  (I4) E7 cutoffs A,B,C <= cuts t-d, t+d, 2t-h; and S(R,h) => (E)
  (I5) E4 feasibility: (d-h)^2 >= 2(h^2+2mh-Q) holds (b >= m by construction), E2/E3 identities.
Run: python3 -m src.audit_E
"""
import itertools
from fractions import Fraction as F

from src import poly


class Qt:
    """alpha + beta*t, t = sqrt(T2) > 0, T2 a positive integer (or t = 0 if T2 = 0)."""
    def __init__(self, al, be, T2):
        self.al, self.be, self.T2 = F(al), F(be), T2

    def __sub__(self, o):
        o = lift(o, self.T2)
        return Qt(self.al - o.al, self.be - o.be, self.T2)

    def __add__(self, o):
        o = lift(o, self.T2)
        return Qt(self.al + o.al, self.be + o.be, self.T2)

    def __mul__(self, o):
        o = lift(o, self.T2)
        return Qt(self.al * o.al + self.be * o.be * self.T2, self.al * o.be + self.be * o.al, self.T2)

    def inv(self):
        den = self.al ** 2 - self.be ** 2 * self.T2
        assert den != 0
        return Qt(self.al / den, -self.be / den, self.T2)

    def sign(self):
        a, b = self.al, self.be
        if b == 0 or self.T2 == 0:
            return (a > 0) - (a < 0)
        sb = 1 if b > 0 else -1
        if a == 0 or (a > 0) == (b > 0):
            return sb if not (a == 0 and b == 0) else 0
        # opposite signs: compare a^2 with b^2 T2
        c = b * b * self.T2 - a * a
        return sb * ((c > 0) - (c < 0))

    def __eq__(self, o):
        return (self - o).sign() == 0


def lift(x, T2):
    return x if isinstance(x, Qt) else Qt(x, 0, T2)


def residual_dist(R):
    dist = {}
    for sg in itertools.product((1, -1), repeat=len(R)):
        v = sum(s * r for s, r in zip(sg, R))
        dist[v] = dist.get(v, 0) + 1
    return dist, 2 ** len(R)


def H(dist, tot, x):          # Pr(|R| > x), strict
    return F(sum(c for v, c in dist.items() if (lift(abs(v), x.T2) - x).sign() > 0), tot)


def Hle(dist, tot, x):        # Pr(|R| <= x)
    return 1 - H(dist, tot, x)


def check(w):
    w = sorted(w, reverse=True) + [0, 0]
    a, b, R = w[0], w[1], w[2:]
    m = max(R) if R else 0
    Q = sum(r * r for r in R)
    T2 = 2 * sum(x * x for x in w)
    t = Qt(0, 1, T2)
    s, d = a + b, a - b
    h = t - s
    dist, tot = residual_dist(R)
    strict, _, total = poly.hit_counts([x for x in w if x])
    prob = F(strict, total)
    if Q == 0:
        assert prob == 0, ("E0", w)
        if T2 > 0:
            assert h.sign() >= 0
        return "Q0"
    assert h.sign() > 0, ("h>0", w)
    cuts = [t - d, t + d, t * 2 - h]
    p = Hle(dist, tot, h)
    rhs = sum(H(dist, tot, c) for c in cuts)
    # I1
    assert prob == F(1, 8) * (H(dist, tot, h) + rhs), ("I1", w)
    # I2
    assert (prob <= F(1, 8)) == (p >= rhs), ("I2", w)
    assert 8 * prob == 1 - p + rhs, ("I2-identity", w)
    # I3: one-step with R1 = b e2 + R
    d1 = {}
    for v, c in dist.items():
        for e in (b, -b):
            d1[v + e] = d1.get(v + e, 0) + c
    br = H(d1, 2 * tot, t - a) + H(d1, 2 * tot, t + a)
    assert br == F(1, 2) * (H(dist, tot, h) + rhs), ("I3", w)
    assert (prob <= F(1, 8)) == (br <= F(1, 2))
    # I5: E2, E3, E4
    hi = h.inv()
    assert lift(Q, T2) == t * h - (h * h + d * d) * F(1, 2), ("E2", w)
    assert t - d == hi * Q + (lift(d, T2) - h) * (lift(d, T2) - h) * hi * F(1, 2), ("E3a", w)
    assert t + d == hi * Q + (lift(d, T2) + h) * (lift(d, T2) + h) * hi * F(1, 2), ("E3b", w)
    assert t * 2 - h == hi * (2 * Q) + hi * (d * d), ("E3c", w)
    feas = ((lift(d, T2) - h) * (lift(d, T2) - h) - (h * h + h * (2 * m) - Q) * 2).sign() >= 0
    assert feas == (b >= m), ("E4", w)
    # I4: cutoffs
    QH = hi * Q
    A = [h + 2 * m, QH]
    B = [h + 2 * m, QH + h * F(1, 2)]
    C = [h + 4 * m, QH * 2]
    for lst, cut in ((A, cuts[0]), (B, cuts[1]), (C, cuts[2])):
        for x in lst:
            assert (cut - x).sign() >= 0, ("E7", w)
    mx = lambda u, v: u if (u - v).sign() >= 0 else v
    S = p >= H(dist, tot, mx(*A)) + H(dist, tot, mx(*B)) + H(dist, tot, mx(*C))
    if S:
        assert p >= rhs, ("S=>E", w)
    return ("S" if S else "notS") + ("" if p >= rhs else "_Efail")


def vectors():
    seen = set()
    for n in range(1, 7):
        for v in itertools.combinations_with_replacement(range(0, 5), n):
            v = tuple(sorted(v, reverse=True))
            if v not in seen:
                seen.add(v)
                yield list(v)
    for v in ([3, 3, 3], [1, 1, 1], [1, 1], [3, 3, 1, 1, 1, 1], [5, 5, 3, 3, 3], [7, 2, 2, 2, 2, 2, 2],
              [2, 2, 2, 2, 2, 1, 1, 1], [6, 5, 4, 3, 2, 1], [10, 1, 1, 1, 1, 1, 1, 1, 1], [3, 3, 3, 3, 3, 3, 3]):
        yield v


def main():
    tally = {}
    n = 0
    for v in vectors():
        r = check(v)
        tally[r] = tally.get(r, 0) + 1
        n += 1
    print("vectors checked:", n)
    for k in sorted(tally):
        print(k, tally[k])
    print("ALL ASSERTIONS PASSED (E0,E1,E2,E3,E4,E6 identities; E7 cutoffs; S=>E)")


if __name__ == "__main__":
    main()
