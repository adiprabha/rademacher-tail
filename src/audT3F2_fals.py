"""Auditor T3-F2: exact falsifier for external round-3 Theorem 3.

Statement tested.  Integer weights a >= b >= r_1 >= ... >= r_m >= 1 (residual r).
  V = sum r_i^2,  N = H^2 = 2(a^2+b^2+V),  h = H-a-b,  d = a-b,
  t2 = H-d, t3 = H+d, t4 = H+a+b.
  (9):  #{|R| <= h}  >=  #{|R| > t2} + #{|R| > t3} + #{|R| > t4}   (R = sum +-r_i).
  small weight: r <= h;  n = #{r > h};  v = (sum of small r^2)/h^2.
  Theorem 3: (9) holds if v >= 10 or n >= 3.

All decisions are exact integer comparisons (K = isqrt(N)):
  integer m <= H  <=>  m <= K ;   integer m > H  <=>  m >= K+1.
  |R| <= h       <=>  |R| <= K-a-b
  |R| > t2       <=>  |R| >= K+1-d ;  |R| > t3 <=> |R| >= K+1+d ; |R| > t4 <=> |R| >= K+1+a+b
  r small        <=>  r+a+b <= K
  v >= 10        <=>  s >= 10 (H-A)^2, A=a+b  <=>  2A sqrt(10 s) >= Q := 10N-10A^2-s
                 <=>  Q <= 0 or 40 A^2 s >= Q^2          (s = sum of small squares, s>0)
No float enters a decision.  numpy int64 is used only where all quantities are < 2^62
(asserted); K from float sqrt is corrected exactly.

Run only as:  python3 -m src.audT3F2_fals <mode> [args]
"""
import sys
import random
import itertools
from math import isqrt
from fractions import Fraction

import numpy as np

from src import enum as sign_enum


# ---------------------------------------------------------------- distribution of |R|
def abs_counts(res):
    """list c with c[m] = #sign patterns with |R| = m, for m = 0..W (Kronecker big-int product)."""
    m = len(res)
    k = 8 * ((m + 1) // 8 + 1)          # bits per coefficient, multiple of 8, 2^k > 2^m
    P = 1
    for r in res:
        P = P + (P << (k * r))
    W = sum(res)
    nb = k // 8
    data = P.to_bytes((W + 1) * nb, "little")
    sub = [int.from_bytes(data[j * nb:(j + 1) * nb], "little") for j in range(W + 1)]
    c = [0] * (W + 1)
    for j, cnt in enumerate(sub):       # subset weight j (signs -) -> R = W-2j
        c[abs(W - 2 * j)] += cnt
    assert sum(c) == 2 ** m
    return c


def cum_le(c):
    out, t = [], 0
    for x in c:
        t += x
        out.append(t)
    return out


# ---------------------------------------------------------------- scalar exact check
def check_scalar(a, b, res):
    """Exact evaluation of everything for one weight vector.  Returns dict."""
    assert a >= b >= (max(res) if res else 0) and b >= 0
    V = sum(r * r for r in res)
    N = 2 * (a * a + b * b + V)
    K = isqrt(N)
    A, d = a + b, a - b
    c = abs_counts(res)
    cl = cum_le(c)
    W = len(c) - 1
    total = 2 ** len(res)

    def le(m):                           # #{|R| <= m}
        if m < 0:
            return 0
        return cl[min(m, W)]

    def ge(m):                           # #{|R| >= m}
        return total - le(m - 1)

    centre = le(K - A)
    tails = ge(K + 1 - d) + ge(K + 1 + d) + ge(K + 1 + A)
    small = [r for r in res if r + A <= K]
    large = [r for r in res if r + A > K]
    s = sum(r * r for r in small)
    Q = 10 * N - 10 * A * A - s
    v10 = (s > 0) and (Q <= 0 or 40 * A * A * s >= Q * Q)
    veq10 = (s > 0) and (Q > 0) and (40 * A * A * s == Q * Q)
    weight_eq_h = (K * K == N) and any(r + A == K for r in res)
    return dict(a=a, b=b, res=tuple(res), N=N, K=K, n=len(large), s=s, v10=v10, veq10=veq10,
                weight_eq_h=weight_eq_h, centre=centre, tails=tails, total=total,
                hyp=(v10 or len(large) >= 3))


def describe(info):
    a, b = info["a"], info["b"]
    H = info["N"] ** 0.5                 # float, display only
    h = H - a - b
    vfl = info["s"] / (h * h) if h > 0 else float("nan")
    return ("a=%d b=%d res=%s N=%d K=%d h~%.6f n=%d s=%d v~%.5f v>=10:%s hyp:%s centre=%d tails=%d total=%d"
            % (a, b, info["res"], info["N"], info["K"], h, info["n"], info["s"], vfl,
               info["v10"], info["hyp"], info["centre"], info["tails"], info["total"]))


def cross_check(a, b, res):
    """Compare with the independent enumerator on the full vector (equivalence C-0013 as a code sanity check)."""
    info = check_scalar(a, b, res)
    strict, _incl, tot = sign_enum.hit_counts([a, b] + list(res))
    lhs = 2 * strict
    rhs = info["total"] - info["centre"] + info["tails"]
    assert tot == 4 * info["total"]
    assert lhs == rhs, (a, b, res, strict, info)
    # (9) <=> strict/tot <= 1/8
    assert (info["centre"] >= info["tails"]) == (8 * strict <= tot)
    return info


# ---------------------------------------------------------------- vectorised grid check
def grid_check(res, bs, ds):
    """res: tuple of positive ints (sorted desc). bs, ds: 1-D int arrays; grid a=b+d over all pairs with b >= max(res).
    Returns per-grid arrays (flattened) : a, b, hyp, n, v10, centre, tails  and total."""
    m = len(res)
    assert m <= 60
    c = abs_counts(res)
    W = len(c) - 1
    total = 2 ** m
    cl = np.zeros(W + 2, dtype=np.int64)          # cl[j+1] = #{|R| <= j}, cl[0] = 0
    cl[1:] = np.cumsum(np.array(c, dtype=np.int64))
    assert int(cl[-1]) == total
    B, D = np.meshgrid(np.asarray(bs, dtype=np.int64), np.asarray(ds, dtype=np.int64), indexing="ij")
    B = B.ravel()
    D = D.ravel()
    Aa = B + D                                     # a
    V = sum(r * r for r in res)
    N = 2 * (Aa * Aa + B * B + V)
    assert int(N.max()) < 2 ** 50
    K = np.sqrt(N.astype(np.float64)).astype(np.int64)
    K -= (K * K > N)
    K += ((K + 1) * (K + 1) <= N)
    assert bool(np.all(K * K <= N)) and bool(np.all((K + 1) * (K + 1) > N))
    S = Aa + B                                     # a+b
    hf = K - S
    assert int(hf.min()) >= 0
    centre = cl[np.minimum(hf, W) + 1]

    def ge(mm):                                    # #{|R| >= mm}
        idx = np.clip(mm, 0, W + 1)                # le(mm-1) = cl[mm] for 0<=mm<=W+1
        return total - cl[idx]

    tails = ge(K + 1 - D) + ge(K + 1 + D) + ge(K + 1 + S)
    n = np.zeros_like(B)
    s = np.zeros_like(B)
    weq = np.zeros(B.shape, dtype=bool)            # some residual weight equals h exactly
    for r in set(res):
        mult = res.count(r)
        sm = (r + S <= K)
        n += mult * (~sm)
        s += mult * r * r * sm
        weq |= (K * K == N) & (r + S == K)
    Q = 10 * N - 10 * S * S - s
    assert int(np.abs(Q).max()) < 2 ** 31 and int((40 * S * S * s).max()) < 2 ** 62
    v10 = (s > 0) & ((Q <= 0) | (40 * S * S * s >= Q * Q))
    hyp = v10 | (n >= 3)
    return dict(a=Aa, b=B, K=K, N=N, hyp=hyp, n=n, s=s, v10=v10, centre=centre, tails=tails, total=total, weq=weq,
                veq10=(s > 0) & (Q > 0) & (40 * S * S * s == Q * Q))


class Stats:
    def __init__(self):
        self.cases = 0
        self.hyp = {}            # class -> count
        self.viol = []           # hypothesis holds and (9) fails
        self.viol_nohyp = []     # (9) fails without hypothesis (would refute TARGET)
        self.eq_pos = {}         # class -> count of equality with positive sides
        self.eq_zero = {}        # class -> count of 0 = 0
        self.best = {}           # class -> (ratio Fraction tails/centre or inf marker, config)
        self.veq10 = 0
        self.weq_h = 0

    def absorb(self, res, g):
        tot = g["total"]
        self.cases += g["a"].size
        bad_any = g["centre"] < g["tails"]
        if bool(bad_any.any()):
            for i in np.nonzero(bad_any)[0][:5]:
                rec = (int(g["a"][i]), int(g["b"][i]), res, bool(g["hyp"][i]))
                (self.viol if rec[3] else self.viol_nohyp).append(rec)
        hyp = g["hyp"]
        if not bool(hyp.any()):
            return
        self.veq10 += int((g["veq10"] & hyp).sum())
        self.weq_h += int((g["weq"] & hyp).sum())
        ncl = np.minimum(g["n"], 3)
        for cls_n in range(4):
            for cls_v in (0, 1):
                mask = hyp & (ncl == cls_n) & (g["v10"] == bool(cls_v))
                cnt = int(mask.sum())
                if not cnt:
                    continue
                key = "n%s%s_%s" % ("=" if cls_n < 3 else ">=", cls_n, "v>=10" if cls_v else "v<10")
                self.hyp[key] = self.hyp.get(key, 0) + cnt
                ce = g["centre"][mask]
                ta = g["tails"][mask]
                eqm = ce == ta
                self.eq_pos[key] = self.eq_pos.get(key, 0) + int((eqm & (ce > 0)).sum())
                self.eq_zero[key] = self.eq_zero.get(key, 0) + int((eqm & (ce == 0)).sum())
                pos = ta > 0
                if bool(pos.any()):
                    # exploration ordering by float ratio; the stored record is exact
                    ratio = ta[pos] / np.maximum(ce[pos], 0.5)
                    j = int(np.argmax(ratio))
                    idxs = np.nonzero(mask)[0][np.nonzero(pos)[0][j]]
                    cej, taj = int(g["centre"][idxs]), int(g["tails"][idxs])
                    fr = Fraction(taj, cej) if cej else None
                    cur = self.best.get(key)
                    if cur is None or (fr is None and cur[0] is not None) or (
                            fr is not None and cur[0] is not None and fr > cur[0]):
                        self.best[key] = (fr, (int(g["a"][idxs]), int(g["b"][idxs]), res, cej, taj, tot))

    def report(self, title):
        print("== %s" % title)
        print("grid points checked: %d" % self.cases)
        print("hypothesis cases by class: %s" % dict(sorted(self.hyp.items())))
        print("equality with positive sides: %s" % dict(sorted(self.eq_pos.items())))
        print("equality 0=0: %s" % dict(sorted(self.eq_zero.items())))
        print("cases with v == 10 exactly (hyp): %d" % self.veq10)
        print("cases with some residual weight == h exactly (hyp): %d" % self.weq_h)
        for key in sorted(self.best):
            fr, cfg = self.best[key]
            print("worst tails/centre in class %s: %s  (%s)  at a=%d b=%d res=%s centre=%d tails=%d total=%d"
                  % (key, fr, ("%.6f" % float(fr)) if fr is not None else "centre=0<tails", *cfg))
        print("VIOLATIONS of Theorem 3 (hyp holds, (9) fails): %d %s" % (len(self.viol), self.viol[:10]))
        print("violations of (9) outside the hypothesis (would refute TARGET): %d %s"
              % (len(self.viol_nohyp), self.viol_nohyp[:10]))
        sys.stdout.flush()


# ---------------------------------------------------------------- modes
def mode_vectors():
    print("== mandatory vectors and code sanity (cross-check against src/enum.py)")
    for vec in [(10, 10, 3, 3, 3), (7, 7, 3, 3, 3, 1), (1, 1, 1), (1, 1), (5, 5, 5), (3, 3, 3, 1, 1)]:
        a, b, res = vec[0], vec[1], list(vec[2:])
        info = cross_check(a, b, res)
        st, inc, tot = sign_enum.hit_counts(list(vec))
        print("%s : %s ; strict tail = %d/%d = %s ; (9) %s ; equality:%s"
              % (vec, describe(info), st, tot, Fraction(st, tot),
                 "holds" if info["centre"] >= info["tails"] else "FAILS", info["centre"] == info["tails"]))
    # random cross-checks scalar vs enum vs grid
    rng = random.Random(20261221)
    nchk = 0
    for _ in range(3000):
        m = rng.randint(0, 9)
        res = sorted((rng.randint(1, 9) for _ in range(m)), reverse=True)
        b = rng.randint(max(res) if res else 0, 14)
        a = b + rng.randint(0, 8)
        if a == 0:
            continue
        info = cross_check(a, b, res)
        if res:
            g = grid_check(tuple(res), [b], [a - b])
            assert int(g["centre"][0]) == info["centre"] and int(g["tails"][0]) == info["tails"]
            assert bool(g["hyp"][0]) == info["hyp"] and int(g["n"][0]) == info["n"]
            assert bool(g["v10"][0]) == info["v10"]
        nchk += 1
    print("cross-checks passed (scalar vs src/enum.py vs vectorised grid): %d random vectors, seed 20261221" % nchk)


def mode_exh(amax, kmax):
    """All a >= b >= r1 >= ... >= rk >= 1, a <= amax, 1 <= k <= kmax."""
    st = Stats()
    for k in range(1, kmax + 1):
        for res in itertools.combinations_with_replacement(range(amax, 0, -1), k):
            bs = np.arange(res[0], amax + 1)
            ds = np.arange(0, amax + 1)
            g = grid_check(res, bs, ds)
            keep = g["a"] <= amax
            g = {key: (val[keep] if isinstance(val, np.ndarray) else val) for key, val in g.items()}
            st.absorb(res, g)
    st.report("exhaustive a<=%d, residual length 1..%d" % (amax, kmax))


def mode_mix(c1max, c2max, c3max, c4max, lmax, nlarge, bmax, dmax):
    """Small part c1*[1]+c2*[2]+c3*[3]+c4*[4]; plus up to nlarge extra weights from 2..lmax; grid over (b,d).
    (Which weights are 'small' is decided exactly per grid point, not assumed.)"""
    st = Stats()
    nres = 0
    for c4 in range(c4max + 1):
        for c3 in range(c3max + 1):
            for c2 in range(c2max + 1):
                for c1 in range(c1max + 1):
                    base = [4] * c4 + [3] * c3 + [2] * c2 + [1] * c1
                    if sum(x * x for x in base) < 10:
                        continue
                    for nl in range(nlarge + 1):
                        for extra in itertools.combinations_with_replacement(range(lmax, 1, -1), nl):
                            res = tuple(sorted(base + list(extra), reverse=True))
                            if len(res) > 58:
                                continue
                            bs = np.arange(res[0], bmax + 1)
                            if bs.size == 0:
                                continue
                            ds = np.arange(0, dmax + 1)
                            st.absorb(res, grid_check(res, bs, ds))
                            nres += 1
    st.report("mix c1<=%d c2<=%d c3<=%d c4<=%d, <=%d extra weights in 2..%d, b<=%d, d<=%d; residuals=%d"
              % (c1max, c2max, c3max, c4max, nlarge, lmax, bmax, dmax, nres))


def mode_rand(seed, trials, M):
    """Quasi-real weights at scale M (h near M): small weights in [1,M], 0..4 large weights slightly or far above M."""
    rng = random.Random(seed)
    st = Stats()
    for _ in range(trials):
        target_v = rng.choice([10.0, 10.2, 10.5, 11, 12, 14, 3, 6, 9, 0.5])
        style = rng.randint(0, 3)
        small = []
        s = 0
        while s < target_v * M * M and len(small) < 50:
            if style == 0:
                w = rng.randint(max(1, M - 2), M)
            elif style == 1:
                w = rng.choice([M, M, max(1, (2 * M) // 3), max(1, M // 2)])
            elif style == 2:
                w = rng.randint(1, M)
            else:
                w = rng.choice([max(1, M // 3), max(1, M // 2), M])
            small.append(w)
            s += w * w
        nl = rng.choice([0, 1, 1, 2, 2, 3, 3, 4])
        large = []
        for _j in range(nl):
            large.append(rng.choice([M + 1, M + 1, M + 2, rng.randint(M + 1, 2 * M), rng.randint(M + 1, 6 * M)]))
        res = tuple(sorted(small + large, reverse=True))
        V = sum(r * r for r in res)
        # choose (a,b) so that h is near M:  2hH = h^2 + d^2 + 2V with H = a+b+h
        ds = np.array(sorted(set([0, 1, 2, M // 2, M, 2 * M, 3 * M, 5 * M, 9 * M])), dtype=np.int64)
        centre_sum = max(2 * res[0], int(V / M) - M // 2)
        lo = max(res[0], centre_sum // 2 - 6 * M)
        hi = centre_sum // 2 + 6 * M
        bs = np.arange(lo, hi + 1)
        st.absorb(res, grid_check(res, bs, ds))
    st.report("random quasi-real, seed %d, trials %d, scale M=%d" % (seed, trials, M))


def main():
    mode = sys.argv[1]
    args = [int(x) for x in sys.argv[2:]]
    if mode == "vectors":
        mode_vectors()
    elif mode == "exh":
        mode_exh(*args)
    elif mode == "mix":
        mode_mix(*args)
    elif mode == "rand":
        mode_rand(*args)
    else:
        raise SystemExit("unknown mode")


if __name__ == "__main__":
    main()
