"""Auditor A4b, Stage 1 falsification attempt for T4 and T4-inclusive.

    python3 -m src.audA4b_fals exact  WMAX NMAX     (EXACT-FINITE, integers only)
    python3 -m src.audA4b_fals real   SEED EVALS    (NUMERICAL, floats)
    python3 -m src.audA4b_fals range  WMIN WMAX NMAX   (EXACT-FINITE, weights in WMIN..WMAX)
    python3 -m src.audA4b_fals rand   SEED EVALS HI    (EXACT evaluation of randomly chosen
                                                     integer vectors, entries 1..HI)

exact: every multiset of integer weights from {1..WMAX} with at most NMAX entries and
       16*max(w)^2 <= Q = sum w^2 (i.e. a_max <= 1/4 after normalisation).  For each one the
       exact counts  #{eps : S^2 <= 2Q}  (closed) and  #{eps : S^2 < 2Q}  (open) out of 2^n,
       S = sum eps_i w_i; comparisons are integer (S^2 vs 2Q).  Reports the minima.
real:  random-restart hill climb over real vectors with max|a_i| <= 1/4 (several coordinates
       pinned near 1/4), minimising the fraction of sign patterns with |S| <= sqrt2*|a|.
       Also spot-checks the characteristic-function boxes used in the proof.
"""
import sys
from fractions import Fraction as F
from math import isqrt

import os

B = int(os.environ.get('A4B_B', '64'))        # bits per packed count; need 2^n < 2^B - 1
KSQ = int(os.environ.get('A4B_KSQ', '16'))   # constraint KSQ*max^2 <= Q (default 16: a_max <= 1/4)
MASK1 = (1 << B) - 1


def counts(poly, W, Q, n):
    """poly = packed subset-sum counts (B-bit fields).  Returns (#closed, #open)."""
    r = isqrt(2 * Q)                       # |S| <= r  <=>  S^2 <= 2Q
    ro = r if r * r < 2 * Q else r - 1     # |S| <= ro <=>  S^2 < 2Q
    res = []
    for rr in (r, ro):
        s_lo = max(0, -((rr - W) // 2))    # ceil((W - rr)/2)
        s_hi = min(W, (W + rr) // 2)
        if s_hi < s_lo:
            res.append(0)
            continue
        win = (poly >> (B * s_lo)) & ((1 << (B * (s_hi - s_lo + 1))) - 1)
        res.append(win % MASK1 if win else 0)   # digit sum base 2^B (total <= 2^n < 2^B-1)
    return res[0], res[1]


def exact(WMAX, NMAX, WMIN=1):
    assert NMAX < B - 1
    best_c = (F(2), None)
    best_o = (F(2), None)
    nvec = 0
    below_c = []
    below_o = []
    T = F(75263587, 10 ** 8)
    low_o = []

    def rec(w, poly, n, W, Q, mult):
        nonlocal best_c, best_o, nvec
        if n > 0:
            mx0 = max(mult)                  # weights are added in decreasing order
            # even filling every remaining slot with weight w cannot reach Q >= 16 max^2
            if Q + (NMAX - n) * w * w < KSQ * mx0 * mx0:
                return
        if w == WMIN - 1:
            if n == 0:
                return
            mx = max(k for k in mult)        # largest weight with positive multiplicity
            if KSQ * mx * mx > Q:
                return
            nvec += 1
            c, o = counts(poly, W, Q, n)
            pc, po = F(c, 2 ** n), F(o, 2 ** n)
            if pc < best_c[0]:
                best_c = (pc, dict(mult))
            if po < best_o[0]:
                best_o = (po, dict(mult))
            if pc < T:
                below_c.append((pc, dict(mult)))
            if po < T:
                below_o.append((po, dict(mult)))
            if po < F(78, 100):
                low_o.append((po, pc, dict(mult)))
            return
        p = poly
        for m in range(0, NMAX - n + 1):
            if m > 0:
                p = p + (p << (B * w))
                mult[w] = m
            rec(w - 1, p, n + m, W + m * w, Q + m * w * w, mult)
        mult.pop(w, None)

    # only primitive-ish duplicates are harmless; enumerate everything
    rec(WMAX, 1, 0, 0, 0, {})
    print(f"EXACT-FINITE: weights in {WMIN}..{WMAX}, length <= {NMAX}, {KSQ}*max^2 <= sum of squares")
    print(f"vectors examined: {nvec}")
    for name, b in (("closed Pr(|Y| <= sqrt2)", best_c), ("open   Pr(|Y| <  sqrt2)", best_o)):
        p, mult = b
        print(f"min {name} = {p.numerator}/{p.denominator} = {float(p):.8f} at "
              f"{{weight: multiplicity}} = {dict(sorted(mult.items()))}")
    print(f"vectors with closed prob < 75263587/10^8: {len(below_c)}")
    print(f"vectors with open   prob < 75263587/10^8: {len(below_o)}")
    low_o.sort(key=lambda t: t[0])
    print("lowest open probabilities (< 0.78):")
    for po, pc, mult in low_o[:12]:
        print(f"   open {float(po):.8f}  closed {float(pc):.8f}  {dict(sorted(mult.items()))}")
    below34 = [x for x in below_o if x[0] <= F(3, 4)]
    print(f"vectors with open prob <= 3/4: {len(below34)}")
    if KSQ == 16:
        assert not below_c and not below_o
    else:
        assert not below34


def real(seed, evals):
    import numpy as np
    rng = np.random.default_rng(seed)
    lam = np.pi / (2 * np.sqrt(2.0))
    signs_cache = {}

    def signs(n):
        if n not in signs_cache:
            m = n - 1                                  # fix eps_n = +1 (symmetry)
            idx = np.arange(1 << m, dtype=np.int64)
            S = np.ones((1 << m, n), dtype=np.float64)
            for k in range(m):
                S[:, k] = 1 - 2 * ((idx >> k) & 1)
            signs_cache[n] = S
        return signs_cache[n]

    def norm(b):
        return b / np.sqrt((b * b).sum())

    def proj(b):
        """normalise and force max|a| <= 1/4 by iterated clipping."""
        a = norm(np.abs(b))
        for _ in range(60):
            if a.max() <= 0.25 + 1e-15:
                break
            big = a >= 0.25
            rest = np.sqrt(max(1e-300, (a[~big] ** 2).sum()))
            target = np.sqrt(max(0.0, 1 - big.sum() / 16.0))
            a = np.where(big, 0.25, a * target / rest)
        return a

    def f(a):
        y = np.abs(signs(len(a)) @ a)
        r2 = np.sqrt(2.0)
        return float((y <= r2 + 1e-9).mean()), float((y < r2 - 1e-9).mean())

    best = (2.0, None, None)
    besto = (2.0, None, None)
    used = 0
    box_viol = 0
    box_checked = 0
    while used < evals:
        n = int(rng.integers(16, 20))
        k = int(rng.integers(0, 16))                    # coordinates pinned at 1/4
        if rng.random() < 0.5:
            b = np.concatenate([np.full(k, 1.0), rng.uniform(0.2, 1.0, n - k)])
        else:
            b = np.abs(1 + 0.15 * rng.standard_normal(n))
        a = proj(b)
        if a.max() > 0.25 + 1e-12 or abs((a * a).sum() - 1) > 1e-9:
            continue
        # spot-check the boxes of the proof on this vector
        for j in range(1, 10):
            t = j * lam
            phi = float(np.prod(np.cos(a * t)))
            box_checked += 1
            if t < 2 * np.pi:
                ok = np.cos(t / 4) ** 16 - 1e-12 <= phi <= np.exp(-t * t / 2) + 1e-12
            else:
                ok = abs(phi) <= np.exp(-(4 * np.pi - t) ** 2 / 2) + 1e-12
            box_viol += (not ok)
        fc, fo = f(a)
        used += 1
        scale = 0.05
        for it in range(40):
            if used >= evals:
                break
            a2 = proj(a * (1 + scale * rng.standard_normal(n)))
            if a2.max() > 0.25 + 1e-12:
                continue
            g, go = f(a2)
            used += 1
            if g <= fc:
                if g < fc:
                    scale = min(0.1, scale * 1.3)
                a, fc, fo = a2, g, go
            else:
                scale = max(1e-4, scale * 0.8)
            if go < besto[0]:
                besto = (go, g, a2.copy())
        if fc < best[0]:
            best = (fc, fo, a.copy())
        if fo < besto[0]:
            besto = (fo, fc, a.copy())
    np.set_printoptions(precision=6, linewidth=150)
    print(f"NUMERICAL (floats): seed {seed}, {used} evaluations, n in 16..19, max|a_i| <= 1/4")
    print(f"min closed fraction Pr(|Y| <= sqrt2) found: {best[0]:.8f} (open {best[1]:.8f})")
    print("  vector:", np.sort(best[2])[::-1])
    print(f"min open fraction Pr(|Y| < sqrt2 - 1e-9) found: {besto[0]:.8f} (closed {besto[1]:.8f})")
    print("  vector:", np.sort(besto[2])[::-1])
    print(f"characteristic-function box checks: {box_checked}, violations: {box_viol}")


def rand(seed, evals, HI):
    """EXACT evaluation (integer DP) of integer vectors chosen by random restarts + local
    moves; the choice of vectors is random, each reported probability is exact."""
    import random
    rng = random.Random(seed)

    def ev(v):
        p = 1
        for w in v:
            p += p << (B * w)
        n, W, Q = len(v), sum(v), sum(w * w for w in v)
        c, o = counts(p, W, Q, n)
        return F(c, 2 ** n), F(o, 2 ** n)

    def ok(v):
        return min(v) >= 1 and 16 * max(v) ** 2 <= sum(w * w for w in v)

    best_c = (F(2), None)
    best_o = (F(2), None)
    T = F(75263587, 10 ** 8)
    used = 0
    hist = {}
    while used < evals:
        n = rng.randint(16, 30)
        mode = rng.random()
        if mode < 0.4:
            base = rng.randint(max(1, HI // 2), HI)
            v = [max(1, base - rng.randint(0, max(1, base // 6))) for _ in range(n)]
        elif mode < 0.7:
            a, b = rng.randint(1, HI), rng.randint(1, HI)
            k = rng.randint(0, n)
            v = [a] * k + [b] * (n - k)
        else:
            v = [rng.randint(max(1, HI // 3), HI) for _ in range(n)]
        if not ok(v):
            continue
        target = rng.randint(0, 1)              # 0: minimise closed, 1: minimise open
        cur = ev(v)
        used += 1
        for it in range(60):
            v2 = list(v)
            for _ in range(rng.randint(1, 3)):
                i = rng.randrange(len(v2))
                v2[i] += rng.choice((-3, -2, -1, 1, 2, 3))
            if not ok(v2):
                continue
            r = ev(v2)
            used += 1
            if r[target] <= cur[target]:
                v, cur = v2, r
            for b, x in ((0, r[0]), (1, r[1])):
                pass
            if r[0] < best_c[0]:
                best_c = (r[0], sorted(v2, reverse=True))
            if r[1] < best_o[0]:
                best_o = (r[1], sorted(v2, reverse=True))
            assert r[0] >= T and r[1] >= T, ("COUNTEREXAMPLE", v2, r)
        if cur[0] < best_c[0]:
            best_c = (cur[0], sorted(v, reverse=True))
        if cur[1] < best_o[0]:
            best_o = (cur[1], sorted(v, reverse=True))
        key = round(float(cur[target]), 3)
        hist[(target, key)] = hist.get((target, key), 0) + 1
    print(f"EXACT evaluation, random choice: seed {seed}, {used} vectors, n in 16..30, entries 1..{HI}")
    for name, b in (("closed Pr(|Y| <= sqrt2)", best_c), ("open   Pr(|Y| <  sqrt2)", best_o)):
        print(f"min {name} = {b[0].numerator}/{b[0].denominator} = {float(b[0]):.8f} at {b[1]}")
    print("no vector below 75263587/10^8 (asserted for every evaluated vector)")
    for target in (0, 1):
        ks = sorted(k for (t, k) in hist if t == target)[:6]
        print(f"  local-search end values, target {'open' if target else 'closed'}:",
              [(k, hist[(target, k)]) for k in ks])


if __name__ == "__main__":
    if sys.argv[1] == "exact":
        exact(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "range":
        exact(int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[2]))
    elif sys.argv[1] == "rand":
        rand(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    else:
        real(int(sys.argv[2]), int(sys.argv[3]))
