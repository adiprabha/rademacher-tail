"""Exact (Python int) counters for the Phase 5 constructions families.

A: w = (K1,K2,K3,1^k);  B: w = (K1,K2,1^k,2^j).
count = #{e : y = w.e > 0, y^2 > 2Q},  Q = sum w^2.  Threshold t = isqrt(2Q)+1
(y integer: y^2 > 2Q  <=>  y >= t).  Disproof iff 8*count > 2^n.

The 1^k block with i minus signs contributes k-2i (mult C(k,i)); the 2^j block with
b minus signs contributes 2j-4b (mult C(j,b)).  For head signed sum h:
  A: hits(h) = F_k(floor((k+h-t)/2)),   F_k(m) = sum_{i<=m} C(k,i)
  B: hits(h) = sum_b C(j,b) F_k(floor((k+2j-4b+h-t)/2))
"""
from math import comb, isqrt
from itertools import product


class Row:
    """Exact prefix sums F_k(m) of binomial row k, walked outward from the centre."""
    def __init__(self, k):
        self.k = k
        self.c = (k - 1) // 2           # largest i with i < k/2
        # F(c) = (2^k - [k even] C(k,k/2)) / 2
        mid = comb(k, k // 2) if k % 2 == 0 else 0
        self.Fc = ((1 << k) - mid) // 2
        self.cache = {self.c: self.Fc}
        self.lo = self.c                # cache holds F(m) for m in [lo, c]
        self.Clo = comb(k, self.c) if self.c >= 0 else 0  # C(k, lo)

    def F(self, m):
        k = self.k
        if m < 0:
            return 0
        if m >= k:
            return 1 << k
        if m > self.c:
            return (1 << k) - self.F(k - 1 - m)
        while self.lo > m:
            # F(lo-1) = F(lo) - C(k,lo);  C(k,lo-1) = C(k,lo)*lo/(k-lo+1)
            f = self.cache[self.lo] - self.Clo
            self.Clo = self.Clo * self.lo // (k - self.lo + 1)
            self.lo -= 1
            self.cache[self.lo] = f
        return self.cache[m]


_rows = {}


def row(k):
    r = _rows.get(k)
    if r is None:
        if len(_rows) > 64:
            _rows.clear()
        r = _rows[k] = Row(k)
    return r


def heads(H):
    out = []
    for s in product((1, -1), repeat=len(H)):
        out.append((s, sum(a * e for a, e in zip(H, s))))
    return out


def count_A(K1, K2, K3, k, detail=False):
    Q = K1 * K1 + K2 * K2 + K3 * K3 + k
    t = isqrt(2 * Q) + 1
    R = row(k)
    per = [(s, R.F((k + h - t) // 2)) for s, h in heads((K1, K2, K3))]
    c = sum(x for _, x in per)
    return (c, k + 3, per) if detail else (c, k + 3)


def count_B(K1, K2, k, j, detail=False):
    Q = K1 * K1 + K2 * K2 + k + 4 * j
    t = isqrt(2 * Q) + 1
    R = row(k)
    per = []
    for s, h in heads((K1, K2)):
        tot = 0
        for b in range(j + 1):
            m = (k + 2 * j - 4 * b + h - t) // 2
            if m < 0:
                break
            tot += comb(j, b) * R.F(m)
        per.append((s, tot))
    c = sum(x for _, x in per)
    return (c, k + j + 2, per) if detail else (c, k + j + 2)


def count_heads_tail(Hd, tail_blocks):
    """General: head list Hd, tail = [(value, mult)]; exact via tail distribution dict."""
    d = {0: 1}
    for a, m in tail_blocks:
        nd = {}
        for y, cnt in d.items():
            for i in range(m + 1):
                z = y + a * (m - 2 * i)
                nd[z] = nd.get(z, 0) + cnt * comb(m, i)
        d = nd
    Q = sum(x * x for x in Hd) + sum(a * a * m for a, m in tail_blocks)
    t = isqrt(2 * Q) + 1
    n = len(Hd) + sum(m for _, m in tail_blocks)
    ys = sorted(d)
    # suffix sums over the tail distribution
    suf = {}
    acc = 0
    for y in reversed(ys):
        acc += d[y]
        suf[y] = acc
    import bisect
    c = 0
    per = []
    for s, h in heads(tuple(Hd)):
        need = t - h
        i = bisect.bisect_left(ys, need)
        x = suf[ys[i]] if i < len(ys) else 0
        per.append((s, x))
        c += x
    return c, n, per


def forced(w):
    """number of forced coordinates: w_i > J, J = floor((W - floor(sqrt(2Q)) - 1)/2)."""
    W = sum(w)
    Q = sum(x * x for x in w)
    J = (W - isqrt(2 * Q) - 1) // 2
    return sum(1 for x in w if x > J)
