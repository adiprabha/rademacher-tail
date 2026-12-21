"""Route (i) falsification tests: reflection injection, interval comparison,
covering/Chebyshev and bathtub lower bounds on p, and S in the diffuse regime.

Exact integers/Fractions only.  Run from repo root:
    python3 -m src.refl_check
Parts
  P1  brute force: for every list (entries 0..4, length 1..8, two step orders) and every
      level l in (1/2)Z, 0 < l <= L, the map  eps -> (eps_1..eps_tau, -eps_{tau+1}..)
      (tau = first k with S_k >= l) is an involution of {tau <= n}, tau is preserved,
      R' = 2 S_tau - R and l <= S_tau < l + m.
  P2  interval comparison (Lemma 2): #{R in [u, u+2h-2m]} <= #{R in [-h, h)} for every
      half-integer h with m < h <= L+1 and every half-integer u with h <= u <= L
      (for L > 80 both grids are thinned to step floor(L/40)/2).
  P3  Lemma 3 (covering + Chebyshev): p > 3(1-c)/(4(2z+2-3c)), c = m/h, z = sqrt(Q)/h,
      for every half-integer h with m < h (compared by squaring, exact).
  P4  Lemma 4 (bathtub): Q >= h^2 g_c(p), c = m/h, same h range.
  P5  S exactly (src.s_test.Residual.s_slack_at) at every quarter-integer h in the
      regime m <= h/2, Q >= 9 h^2.
Lists: P1 as stated; P2-P5 over all nonincreasing lists entries 1..4 length 1..12,
plus 1^n (n<=400), 2^n (n<=150), (3,2,1)-blocks, and (k, 1^n) mixtures.
"""
import hashlib
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

from src import poly
from src.s_test import Residual


# ---------------- P1: the reflection map itself ----------------------------
def p1_list(w):
    n = len(w)
    m = max(w) if w else 0
    L = sum(w)
    bad = 0
    checks = 0
    for order in (list(range(n)), list(range(n))[::-1]):
        ws = [w[i] for i in order]
        vecs = list(product((1, -1), repeat=n))
        for two_l in range(1, 2 * L + 1):
            lev = F(two_l, 2)

            def tau_of(e):
                s = 0
                for k in range(n):
                    s += ws[k] * e[k]
                    if s >= lev:
                        return k + 1, s
                return None, None

            for e in vecs:
                t, st = tau_of(e)
                r = sum(x * y for x, y in zip(ws, e))
                if r >= lev and t is None:
                    bad += 1
                if t is None:
                    continue
                checks += 1
                e2 = tuple(e[:t]) + tuple(-x for x in e[t:])
                t2, st2 = tau_of(e2)
                r2 = sum(x * y for x, y in zip(ws, e2))
                e3 = tuple(e2[:t2]) + tuple(-x for x in e2[t2:])
                if not (t2 == t and st2 == st and e3 == e and r2 == 2 * st - r
                        and lev <= st < lev + m):
                    bad += 1
    return bad, checks


# ---------------- distributions --------------------------------------------
def abs_counts(w):
    """cnt[v] = #{eps : R = v}, as dict over integer v, and total."""
    coeffs = poly.subset_counts(w)
    L = len(coeffs) - 1
    d = {}
    for j, c in enumerate(coeffs):
        if c:
            d[L - 2 * j] = d.get(L - 2 * j, 0) + c
    return d, sum(coeffs)


class Dist:
    def __init__(self, w):
        self.w = tuple(w)
        self.Q = sum(x * x for x in w)
        self.m = max(w)
        self.L = sum(w)
        d, self.total = abs_counts(w)
        L = self.L
        # cum[k] = #{R <= k - L - 1}, index k = 0..2L+1  (R integer in [-L, L])
        self.cum = [0] * (2 * L + 2)
        run = 0
        for v in range(-L, L + 1):
            run += d.get(v, 0)
            self.cum[v + L + 1] = run

    def le(self, x):
        """#{R <= x}, x rational."""
        k = x.numerator // x.denominator  # floor
        if k < -self.L:
            return 0
        if k >= self.L:
            return self.total
        return self.cum[k + self.L + 1]

    def lt(self, x):
        """#{R < x}."""
        k = -((-x.numerator) // x.denominator)  # ceil
        return self.le(F(k - 1))

    def closed(self, a, b):
        return self.le(b) - self.lt(a) if b >= a else 0

    def p(self, h):
        return self.closed(-h, h)


def g_c(c, p):
    """g_c(p) = sum_{K>=0} (s_K^2 - s_{K-1}^2) (1 - (2K+1)p)^+,  s_K = 1 + 2K(1-c), s_{-1} = 0."""
    tot = F(0)
    K = 0
    prev = F(0)
    while (2 * K + 1) * p < 1:
        s = 1 + 2 * K * (1 - c)
        tot += (s * s - prev * prev) * (1 - (2 * K + 1) * p)
        prev = s
        K += 1
    return tot


def lists_main():
    for n in range(1, 13):
        for combo in combinations_with_replacement(range(4, 0, -1), n):
            yield combo
    for n in range(13, 401):
        yield (1,) * n
    for n in range(13, 151):
        yield (2,) * n
    for k in range(1, 41):
        yield (3,) * k + (2,) * k + (1,) * k
    for top in range(2, 7):
        for n in range(10, 201, 7):
            yield (top,) + (1,) * n
            yield (top, top) + (1,) * n


def p3_only():
    bad = n = 0
    for w in lists_main():
        D = Dist(w)
        Q, m, L, T = D.Q, D.m, D.L, D.total
        for two_h in range(2 * m + 1, 2 * L + 3):
            h = F(two_h, 2)
            c, p = F(m) / h, F(D.p(h), T)
            rhs = 3 * (1 - c) - 4 * p * (2 - 3 * c)
            n += 1
            if not (rhs <= 0 or 64 * p * p * Q > h * h * rhs * rhs):
                bad += 1
                print("P3 FAIL", w, h)
    print("P3-only checks=%d failures=%d" % (n, bad))
    return 1 if bad else 0


def main():
    if "--p3only" in sys.argv:
        return p3_only()
    H = hashlib.sha256()
    # P1
    bad1 = chk1 = nl1 = 0
    for n in range(1, 9):
        for combo in combinations_with_replacement(range(4, -1, -1), n):
            if sum(combo) == 0:
                continue
            b, c = p1_list(combo)
            bad1 += b
            chk1 += c
            nl1 += 1
    print("P1 reflection map: lists=%d checks=%d failures=%d" % (nl1, chk1, bad1))
    H.update(("P1 %d %d %d\n" % (nl1, chk1, bad1)).encode())

    stats = {k: [0, 0] for k in ("P2", "P3", "P4", "P5")}
    worst = {"P2": None, "P3": None, "P4": None, "P5": None}
    nl = 0
    for w in lists_main():
        nl += 1
        D = Dist(w)
        Q, m, L, T = D.Q, D.m, D.L, D.total
        stp = max(1, L // 40)          # large lists: h and u on a coarser half-integer grid
        for two_h in range(2 * m + 1, 2 * L + 3, stp):
            h = F(two_h, 2)
            pc = D.p(h)
            # P2
            ww = 2 * h - 2 * m
            img = D.closed(-h, h) - (D.le(h) - D.lt(h))  # [-h, h)
            for two_u in range(two_h, 2 * L + 1, stp):
                u = F(two_u, 2)
                lhs = D.closed(u, u + ww)
                stats["P2"][0] += 1
                if lhs > img:
                    stats["P2"][1] += 1
                    print("P2 FAIL", w, h, u, lhs, img)
                r = F(img - lhs, T)
                if lhs > 0 and (worst["P2"] is None or r < worst["P2"][0]):
                    worst["P2"] = (r, w, h, u)
            c = F(m) / h
            p = F(pc, T)
            # P3: p > 3(1-c)/(4(2z+2-3c))  <=>  8p sqrt(Q)/h > 3(1-c) - 4p(2-3c)
            rhs = 3 * (1 - c) - 4 * p * (2 - 3 * c)
            ok3 = rhs <= 0 or 64 * p * p * Q > h * h * rhs * rhs
            stats["P3"][0] += 1
            if not ok3:
                stats["P3"][1] += 1
                print("P3 FAIL", w, h)
            # P4: Q >= h^2 g_c(p)
            g = g_c(c, p)
            stats["P4"][0] += 1
            if Q < h * h * g:
                stats["P4"][1] += 1
                print("P4 FAIL", w, h, p, g)
            rr = F(Q) / (h * h * g) if g > 0 else None
            if rr is not None and (worst["P4"] is None or rr < worst["P4"][0]):
                worst["P4"] = (rr, w, h)
            H.update(("%s|%s|%s|%s\n" % (w, h, pc, ok3)).encode())
        # P5: S in the regime m <= h/2, Q >= 9h^2, quarter-integer h
        if Q >= 36 * m * m:
            R = Residual(w)
            four_h = 8 * m
            while 16 * Q >= 9 * four_h * four_h:
                h = F(four_h, 4)
                sl = R.s_slack_at(h)
                stats["P5"][0] += 1
                if sl < 0:
                    stats["P5"][1] += 1
                    print("P5 FAIL", w, h, sl)
                r = F(sl, R.total)
                if worst["P5"] is None or r < worst["P5"][0]:
                    worst["P5"] = (r, w, h)
                H.update(("S%s|%s|%s\n" % (w, h, sl)).encode())
                four_h += 1
    print("lists:", nl)
    for k in ("P2", "P3", "P4", "P5"):
        print("%s checks=%d failures=%d" % (k, stats[k][0], stats[k][1]))
    r, w, h, u = worst["P2"]
    print("P2 tightest (slack/2^n, list, h, u):", float(r), w if len(w) < 20 else "len%d:%s" % (len(w), w[:3]), h, u)
    r, w, h = worst["P4"]
    print("P4 tightest Q/(h^2 g_c(p)):", float(r), w if len(w) < 20 else "len%d:%s" % (len(w), w[:3]), h)
    r, w, h = worst["P5"]
    print("P5 smallest S slack in regime:", float(r), "len%d:%s" % (len(w), w[:4]), h)
    print("digest", H.hexdigest())
    return 0 if all(stats[k][1] == 0 for k in stats) and bad1 == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
