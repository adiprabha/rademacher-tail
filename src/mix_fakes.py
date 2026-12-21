"""Fake laws vs the mixture method (exact).  python3 -m src.mix_fakes

For each fake law: (1) lattice-unimodality of its residual on its minimal lattice, (2) its S-sum
(recomputed, must exceed the target), (3) whether the mixture lemma certifies the same inequality for
EVERY symmetric unimodal law with the same variance at the same point (exact rational u).
"""
from fractions import Fraction as F
from functools import reduce
from math import gcd
from src.mix_cert import QD
from src.mix_region import ok as ok_tau


def min_lattice_unimodal(absmass):
    """absmass: {|r|: prob of {+r,-r} together} (r=0 allowed). Minimal lattice of the symmetric support;
    returns (span, unimodal?)."""
    pts = sorted(set([r for r in absmass] + [-r for r in absmass]))
    diffs = [b - a for a, b in zip(pts, pts[1:])]
    den = reduce(lambda x, y: x * y // gcd(x, y), [d.denominator for d in diffs] + [p.denominator for p in pts], 1)
    g = reduce(gcd, [int(d * den) for d in diffs], 0)
    span = F(g, den)
    pos = [p for p in pts if p >= 0]
    mass = {p: (absmass[p] if p == 0 else absmass[p] / 2) for p in pos}
    s, prev, uni = pos[0], None, True
    while s <= pos[-1]:
        c = mass.get(s, F(0))
        if prev is not None and c > prev:
            uni = False
        prev = c
        s += span
    return span, uni


def S_sum(mu, absR1, x):
    """R = mu*e + R1 (R1 symmetric, law of |R1| given); returns sum_i P(R > t_i), t = 1, A, B, C."""
    A = max(x, 1 + 2 * mu)
    B = max(x + F(1, 2), 1 + 2 * mu)
    C = max(2 * x, 1 + 4 * mu)
    atoms = {}
    for r, p in absR1.items():
        for s in ([r] if r == 0 else [r, -r]):
            q = p if r == 0 else p / 2
            for e in (mu, -mu):
                atoms[s + e] = atoms.get(s + e, F(0)) + q / 2
    return sum(sum(p for v, p in atoms.items() if v > t) for t in (F(1), A, B, C))


def point_levels(mode, x, mu):
    A = max(x, 1 + 2 * mu)
    B = max(x + F(1, 2), 1 + 2 * mu)
    C = max(2 * x, 1 + 4 * mu)
    if mode == "U":
        return [F(1), A, B, C], x, 1
    return [t + s for t in (F(1), A, B, C) for s in (mu, -mu)], x - mu * mu, 2


def certify_point(mode, x, mu):
    lv, s2, tau = point_levels(mode, x, mu)
    for i in range(1, 1025):
        u = F(i, 1024)
        if ok_tau(u, lv, s2, tau):
            return u
    return None


def main():
    fakes = {
        "C-0022": (F(3, 2), F(1, 2), {F(11, 20): F(461, 840), F(31, 20): F(379, 840)}),
        "C-0033": (F(2), F(3, 4), {F(251, 1000): F(824826677641, 1496693698500), F(13, 4): F(3517, 996799)}),
        "PT": (F(2), F(13, 16), {F(377, 2000): F(3897877, 6506500), F(3627, 2000): F(2608623, 6506500)}),
        "C-0047": (F(2), F(13, 16), {F(377, 2000): F(24279, 9444424644655000), F(627, 2000): F(226343, 500185),
                                    F(47, 125): F(145559, 906875), F(3627, 2000): F(3654759042878689, 9444424644655000)}),
    }
    c33 = fakes["C-0033"][2]
    c33[F(1751, 1000)] = 1 - sum(c33.values())
    for name, (x, mu, law) in fakes.items():
        assert sum(law.values()) == 1, name
        var = sum(p * r * r for r, p in law.items())
        span, uni = min_lattice_unimodal(law)
        ss = S_sum(mu, law, x)
        uU = certify_point("U", x, mu)
        uP = certify_point("P", x, mu)
        print("%s at (x,mu)=(%s,%s): E R1^2 = %s (x-mu^2 = %s); minimal lattice span %s, lattice-unimodal: %s;"
              " fake S-sum = %s (%.5f, target <= 1/2); mixture cert for all unimodal R: u=%s;"
              " for all R = mu e + unimodal U: u=%s" % (name, x, mu, var, x - mu * mu, span, uni, ss, float(ss), uU, uP))
    # C-0015: one-step, a = 3/5, sigma^2 = 16/25, levels sqrt2 -+ 3/5, need sum of 2 strict tails <= 1/4 (tau = 1/2)
    law15 = {F(0): F(1, 4), F(7, 10): F(1, 4), F(9, 10): F(15, 32), F(21, 10): F(1, 32)}
    span, uni = min_lattice_unimodal(law15)
    a = F(3, 5)
    s2 = F(16, 25)
    M = 3 * s2
    lv = [QD(-a, 1, 2), QD(a, 1, 2)]
    tau = F(1, 2)
    found = None
    for i in range(1, 1025):
        u = F(i, 1024)
        good = True
        L = QD(0, 0, 2)
        for j, l in enumerate(lv, start=1):
            L = L + l
            base = j - tau + tau * u
            if base <= 0:
                continue
            if (27 * tau * u * (L * L) - 4 * M * base ** 3).sign() < 0:
                good = False
                break
        if good:
            found = u
            break
    print("C-0015 (one step, a=3/5): minimal lattice span %s, lattice-unimodal: %s; mixture cert (sum of the two"
          " strict tails <= 1/4) for every symmetric unimodal R with E R^2 = 16/25: u=%s" % (span, uni, found))
    # C-0028: three-step lattice regime (a,b,c,h)=(1,1,1,4/5), Q3 = 23/25. Unimodal fake: R3 = W V,
    # W = 0 w.p. 1-p, W = w w.p. p, p w^2/3 = 23/25.  pi = P(1/5 <= R3 <= 9/5), Sigma6 at T in
    # {9/5, 9/5, 19/5, 19/5, 19/5, 29/5}.
    w = F(10)
    p = F(3 * 23, 25) / (w * w)
    def tail(t):  # P(WV > t) for t >= 0
        return p * max(F(0), 1 - t / w) / 2
    pi = p * (min(w, F(9, 5)) - F(1, 5)) / (2 * w)
    sig6 = sum(tail(T) for T in [F(9, 5), F(9, 5), F(19, 5), F(19, 5), F(19, 5), F(29, 5)])
    print("C-0028-type unimodal fake: W in {0, %s}, p = %s: E R3^2 = %s, pi = %s, Sigma6 = %s, Sigma6 > pi: %s"
          % (w, p, p * w * w / 3, pi, sig6, sig6 > pi))


if __name__ == "__main__":
    main()
