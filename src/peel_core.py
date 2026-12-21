"""Peel-off induction core (Phase 5 Task 4c, duality worker). Exact integer/rational arithmetic.

Setting (scaled units, integer weights). X = K1 e1 + K2 e2 + R, R = sum_j c_j e_j + U,
U = Rademacher sum of the remaining weights (lattice law on p + 2Z), N = sum of all squares,
H = sqrt(2N). Strict event X > H  <=>  X >= isqrt(2N) + 1 for integer X (also when 2N is a square).
Reduction E: 4 Pr(X > H) = sum_i Pr(R > t_i), t = (h, h+2K2, h+2K1, h+2K1+2K2), h = H-K1-K2.
Peel: Pr(R > t) = 2^-r sum_sigma Pr(U > t - sigma.c).
"""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def law(weights):
    """dict value -> count for sum w_i e_i (integer weights)."""
    d = {0: 1}
    for w in weights:
        w = abs(int(w))
        if w == 0:
            d = {s: 2 * c for s, c in d.items()}
            continue
        nd = {}
        for s, c in d.items():
            nd[s + w] = nd.get(s + w, 0) + c
            nd[s - w] = nd.get(s - w, 0) + c
        d = nd
    return d


class Tail:
    """Strict/inclusive integer tails of an integer-valued law given as dict value->count."""

    def __init__(self, d):
        self.vals = sorted(d)
        self.tot = sum(d.values())
        self.suf = {}
        acc = 0
        self.sufl = []
        for v in reversed(self.vals):
            acc += d[v]
            self.sufl.append((v, acc))
        self.sufl.reverse()          # (v, count of values >= v), increasing v
        self.d = d

    def ge(self, z):
        """count of values >= integer z"""
        import bisect
        i = bisect.bisect_left(self.vals, z)
        return self.sufl[i][1] if i < len(self.vals) else 0


def count_above_H(N, shift, tail):
    """# of U-values u with u + shift > sqrt(2N)  (exact)."""
    return tail.ge(isqrt(2 * N) + 1 - shift)


def target_value(weights):
    """Exact Pr(sum w e > sqrt(2 sum w^2)) as Fraction."""
    N = sum(w * w for w in weights)
    d = law(weights)
    m = isqrt(2 * N)
    c = sum(v for s, v in d.items() if s >= m + 1)
    return F(c, sum(d.values()))


def binom_tail(k):
    """Tail object for B_k = sum of k unit signs."""
    return Tail({k - 2 * j: comb(k, j) for j in range(k + 1)})


def peeled_value(K1, K2, cs, Uweights):
    """Exact 4 Pr(X>H) = sum_i Pr(R>t_i), computed through the peel: returns
    (total Fraction, {y = sigma.c: Fraction contribution of the 4 tails of U at t_i - y, unaveraged}).
    total = 2^-r sum_y contrib[y] (with multiplicity over sigma)."""
    N = K1 * K1 + K2 * K2 + sum(c * c for c in cs) + sum(u * u for u in Uweights)
    T = Tail(law(Uweights))
    m = isqrt(2 * N)
    per = {}
    tot = F(0)
    r = len(cs)
    for sig in product((1, -1), repeat=r):
        y = sum(s * c for s, c in zip(sig, cs))
        cnt = 0
        for s in (K1 + K2, K1 - K2, K2 - K1, -K1 - K2):
            cnt += T.ge(m + 1 - s - y)
        v = F(cnt, T.tot)
        per[y] = per.get(y, 0) + v
        tot += v
    return tot / 2 ** r, per


def lattice_class(weights):
    """Classify the law of a Rademacher sum on its grid (spacing 2g, g = gcd):
    returns 'LC' (log-concave, no internal zeros), 'UNI' (unimodal, not LC), 'NON' (not unimodal)."""
    from math import gcd
    ws = [abs(int(w)) for w in weights if w]
    if not ws:
        return 'LC'
    g = 0
    for w in ws:
        g = gcd(g, w)
    ws = [w // g for w in ws]
    d = law(ws)
    S = sum(ws)
    seq = [d.get(z, 0) for z in range(-S, S + 1, 2)]   # full grid incl. zeros
    n = len(seq)
    mid = n // 2
    # unimodal about centre (symmetric): nonincreasing away from centre
    uni = all(seq[i] <= seq[i + 1] for i in range(mid)) if n > 1 else True
    if not uni:
        return 'NON'
    if any(x == 0 for x in seq):
        return 'UNI'
    lc = all(seq[i] * seq[i] >= seq[i - 1] * seq[i + 1] for i in range(1, n - 1))
    return 'LC' if lc else 'UNI'
