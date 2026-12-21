"""Separate E from S: direct exact check of (E) for a residual law, a rational
h > 0 and rational feasible d >= 0 (free scale).

  t = Q/h + (h^2 + d^2)/(2h),  a = (t - h + d)/2,  b = (t - h - d)/2,
  feasible  <=>  d >= 0 and (d - h)^2 >= 2(h^2 + 2mh - Q)   (i.e. b >= m),
  (E)  p(h) >= H(t - d) + H(t + d) + H(2t - h),
       t - d = Q/h + (d-h)^2/(2h), t + d = Q/h + (d+h)^2/(2h), 2t - h = 2Q/h + d^2/h.
For rational h, d the threshold t is rational and t^2 = 2(a^2 + b^2 + Q), so
(E) is the target for the vector (a, b, w) -- cross-checked here against
src/enum.py and src/poly.py on the integer vector obtained by clearing
denominators:   #hits = (2^k - E_slack_count)/2 * ... (see cross_check).

A Law is any symmetric law given by atoms of |R| (so the same code evaluates
the formal inequalities S and E on non-Rademacher laws such as the 17/128
obstruction).   Run:  python3 -m src.e_check
"""
import math
from fractions import Fraction as F

from src import poly
from src import enum as sign_enum


class Law:
    def __init__(self, atoms, m):
        """atoms: {|r| (Fraction): mass (Fraction)}, total mass 1; m: step bound used in S / feasibility."""
        self.atoms = sorted((F(r), F(p)) for r, p in atoms.items())
        assert sum(p for _, p in self.atoms) == 1
        self.Q = sum(p * r * r for r, p in self.atoms)
        self.m = F(m)
        self.L = self.atoms[-1][0]

    @classmethod
    def rademacher(cls, weights):
        coeffs = poly.subset_counts(weights)
        big, tot = len(coeffs) - 1, sum(coeffs)
        atoms = {}
        for j, c in enumerate(coeffs):
            if c:
                r = F(abs(big - 2 * j))
                atoms[r] = atoms.get(r, 0) + F(c, tot)
        return cls(atoms, max(weights) if weights else 0)

    def H(self, x):
        return sum(p for r, p in self.atoms if r > x)

    def p(self, h):
        return sum(p for r, p in self.atoms if r <= h)

    def s_slack(self, h):
        Q, m = self.Q, self.m
        return (self.p(h) - self.H(max(h + 2 * m, Q / h)) - self.H(max(h + 2 * m, Q / h + h / 2))
                - self.H(max(h + 4 * m, 2 * Q / h)))

    def feasible(self, h, d):
        return d >= 0 and (d - h) ** 2 >= 2 * (h * h + 2 * self.m * h - self.Q)

    def cuts(self, h, d):
        Q = self.Q
        return (Q / h + (d - h) ** 2 / (2 * h), Q / h + (d + h) ** 2 / (2 * h), 2 * Q / h + d * d / h)

    def e_slack(self, h, d):
        c1, c2, c3 = self.cuts(h, d)
        return self.p(h) - self.H(c1) - self.H(c2) - self.H(c3)

    def d_candidates(self, h, grid=240):
        """Rational d >= 0 to test: a uniform grid up to where all cuts exceed L,
        plus points at and on both sides of every (float-located) breakpoint of
        the three cuts and of the feasibility boundary.  Each E evaluation is
        exact; coverage of d is by sampling (the E slack is piecewise constant
        in d between breakpoints)."""
        Q, m, L = self.Q, self.m, self.L
        dmax = h + F(math.isqrt(int(2 * h * L) + 1) + 2)
        cands = {dmax * F(i, grid) for i in range(grid + 1)}
        hf = float(h)
        levels = [float(r) for r, _ in self.atoms]
        roots = []
        for k in levels:
            x = 2 * hf * k - 2 * float(Q)
            if x >= 0:
                s = math.sqrt(x)
                roots += [hf + s, hf - s, -hf + s]
            y = hf * k - 2 * float(Q)
            if y >= 0:
                roots.append(math.sqrt(y))
        dd = 2 * (hf * hf + 2 * float(m) * hf - float(Q))
        if dd >= 0:
            roots += [hf + math.sqrt(dd), hf - math.sqrt(dd)]
        eps = F(1, 10 ** 6)
        for b in roots:
            if b >= 0:
                fb = F(b).limit_denominator(10 ** 7)
                cands |= {fb - eps, fb + eps, F(b).limit_denominator(1000)}
        return sorted(d for d in cands if d >= 0 and self.feasible(h, d))


def cross_check(weights, h, d):
    """For a Rademacher residual: E slack (as a count) from the residual law vs
    the strict hit count of the full integer vector via poly AND enum.
    Returns (e_slack_count, hits, total_full, ok)."""
    law = Law.rademacher(weights)
    Q = law.Q
    t = Q / h + (h * h + d * d) / (2 * h)
    a, b = (t - h + d) / 2, (t - h - d) / 2
    den = math.lcm(a.denominator, b.denominator)
    vec = [int(a * den), int(b * den)] + [int(w) * den for w in weights]
    assert 2 * sum(x * x for x in vec) == (t * den) ** 2          # t = sqrt2 * norm exactly
    hp = poly.hit_counts(vec)
    ok = True
    if len(vec) <= 18:
        ok = sign_enum.hit_counts(vec) == hp
    total_r = 2 ** len(weights)
    slack = law.e_slack(h, d) * total_r
    assert slack.denominator == 1
    # 8*Pr(X>t) = 1 - p + H1 + H2 + H3  =>  hits = (total_r - slack) / 2
    ok = ok and 2 * hp[0] == total_r - slack
    return int(slack), hp[0], hp[2], ok


def scan_e(weights, h_values, do_cross=3):
    """Min E slack over feasible sampled d for each h.
    Returns (min_slack, argmin, n_evals, n_cross_checked, cross_ok).  The
    do_cross lowest-slack sample points whose integer vector is small enough
    (sum of weights <= 2*10^5) are cross-checked against poly and enum."""
    law = Law.rademacher(weights)
    best, arg, evals = None, None, 0
    small = []
    for h in h_values:
        for d in law.d_candidates(h):
            sl = law.e_slack(h, d)
            evals += 1
            if best is None or sl < best:
                best, arg = sl, (h, d)
            if d.denominator <= 4000:
                small.append((sl, h, d))
    small.sort()
    crossed, cross_ok = 0, True
    for sl, h, d in small:
        if crossed >= do_cross:
            break
        t = law.Q / h + (h * h + d * d) / (2 * h)
        den = math.lcm(((t - h + d) / 2).denominator, ((t - h - d) / 2).denominator)
        if den * (t - h + sum(weights)) > 2 * 10 ** 5:
            continue
        crossed += 1
        cross_ok = cross_ok and cross_check(weights, h, d)[3]
    return best, arg, evals, crossed, cross_ok


def family_aa1m(a_max=40):
    """(a, a, 1^m), odd m <= 2a: residual 1^m, d = 0, h = sqrt(4a^2+2m) - 2a.
    Exact: 0 < h < 1 (so p = 0, S cell [0,1) is the trivial case) and all
    three exact cuts are >= t > 2a >= m = L (so E reads 0 >= 0: equality)."""
    bad = []
    for a in range(1, a_max + 1):
        for m in range(1, 2 * a + 1, 2):
            n2 = 4 * a * a + 2 * m                 # t^2
            h_pos = n2 > 4 * a * a                 # h > 0
            h_lt1 = n2 < (2 * a + 1) ** 2          # h < 1
            cuts_ge_L = n2 >= m * m and 2 * a >= m  # t >= 2a >= L = m, cuts >= t - d = t
            if not (h_pos and h_lt1 and cuts_ge_L and poly.fractions([a, a] + [1] * m)[0] == F(1, 8)):
                bad.append((a, m))
    return bad


if __name__ == "__main__":
    print("== (a,a,1^m) family, a <= 40, odd m <= 2a: exceptions to [0<h<1, p=0, E is 0>=0 with equality, fraction 1/8]:",
          family_aa1m())
    # neighbourhood of the family: residual 1^m, rational (h, d) with h in (0, 3]
    worst = None
    evals = ncross = 0
    for m in range(1, 24, 2):
        hs = [F(i, 16) for i in range(1, 49)]
        sl, arg, ev, nc, ok = scan_e([1] * m, hs, do_cross=2)
        evals += ev
        ncross += nc
        assert ok
        if worst is None or sl < worst[0]:
            worst = (sl, m, arg)
    print("== residual 1^m (odd m <= 23), h in {1/16..3}, sampled feasible d: %d exact E evaluations (%d cross-checked vs enum+poly), min E slack = %s at m=%d (h,d)=%s"
          % (evals, ncross, worst[0], worst[1], worst[2]))

    print("== 17/128 law (not a Rademacher sum) used formally as a residual law:")
    for m in (F(0), F(3, 5)):
        law = Law({F(0): F(1, 4), F(7, 10): F(1, 4), F(9, 10): F(15, 32), F(21, 10): F(1, 32)}, m)
        hs = [F(i, 200) for i in range(1, 441)]
        s_min = min((law.s_slack(h), h) for h in hs)
        e_min, e_arg, n = None, None, 0
        for h in hs[::4]:
            for d in law.d_candidates(h, grid=120):
                n += 1
                sl = law.e_slack(h, d)
                if e_min is None or sl < e_min:
                    e_min, e_arg = sl, (h, d)
        print("   step bound m=%s: Q=%s; min S slack over h in {1/200..11/5}: %s at h=%s; "
              "min E slack over %d sampled feasible (h,d): %s at (h,d)=%s"
              % (m, law.Q, s_min[0], s_min[1], n, e_min, e_arg))
