"""Referee: randomized exact-rational test of the *statements* as transcribed from
Keller-Klein arXiv:2006.16834v4 Lemma 3.2 (17)-(18) (p. 8, half-atom brackets of (6), p. 5)
and Bentkus-Dzindzalieta arXiv:1307.3451v2 Lemma 2.1 (2.4) and the p. 3 sum inequality
P(S>=1)+P(S>=sqrt2)+P(S>=sqrt3)+... <= 1/2 (tested for general symmetric Y with E Y^2 <= 1,
thresholds sqrt k compared via squares).  A test, not a proof.  Seed 20261221.
Usage: python3 -m src.referee_lemcheck
"""
from fractions import Fraction as F
import random
import hashlib


def sym_law(rng):
    """Symmetric law on rationals with E Y^2 = 1 exactly: atoms +-x_j (and maybe 0)."""
    k = rng.randint(1, 4)
    xs = [F(rng.randint(1, 40), 16) for _ in range(k)]
    ws = [F(rng.randint(1, 9)) for _ in range(k)]
    m2 = sum(w * x * x for w, x in zip(ws, xs))
    # P(+-x_j) = ws_j*c/2 each, plus atom at 0 of mass p0; need sum w c = 1-p0 and c*m2 = 1
    c = 1 / m2
    tot = sum(ws) * c
    if tot > 1:
        # rescale x so that total mass fits: multiply xs by s, c -> c/s^2
        s = F(rng.randint(2, 5))
        xs = [x * s for x in xs]
        m2 = sum(w * x * x for w, x in zip(ws, xs))
        c = 1 / m2
        tot = sum(ws) * c
        if tot > 1:
            return None
    law = {F(0): 1 - tot}
    for w, x in zip(ws, xs):
        law[x] = law.get(x, 0) + w * c / 2
        law[-x] = law.get(-x, 0) + w * c / 2
    return law


def P_seg(law, a, b):            # <a,b> half-atom bracket, (6) of KK
    if a >= b:
        return F(0)
    s = F(0)
    for x, p in law.items():
        if a < x < b:
            s += p
        elif x == a or x == b:
            s += p / 2
    return s


def P_ge(law, d):
    return sum(p for x, p in law.items() if x >= d)


def main():
    rng = random.Random(20261221)
    tested = viol = 0
    worst17 = worst18 = None
    for _ in range(4000):
        law = sym_law(rng)
        if law is None:
            continue
        atoms = sorted(x for x in law if 0 < x < 1)
        cs = sorted(set([F(0)] + rng.sample(atoms, min(len(atoms), 2)) + [F(rng.randint(0, 16), 16) for _ in range(2)] + [F(1)]))
        big = sorted(x for x in law if x > 1)
        ds = sorted(set([F(1)] + rng.sample(big, min(len(big), 2)) + [1 + F(rng.randint(0, 40), 16) for _ in range(2)]))
        lhs = sum((1 - cs[i] ** 2) * P_seg(law, cs[i], cs[i + 1]) for i in range(len(cs) - 1))
        r17 = sum((ds[i] ** 2 - ds[i - 1] ** 2) * P_ge(law, ds[i]) for i in range(1, len(ds)))
        INF = F(10**9)
        dd = ds + [INF]
        r18 = sum((dd[i] ** 2 - 1) * P_seg(law, dd[i], dd[i + 1]) for i in range(1, len(dd) - 1))
        tested += 1
        if r17 > lhs or r18 > lhs:
            viol += 1
        g17, g18 = lhs - r17, lhs - r18
        worst17 = g17 if worst17 is None else min(worst17, g17)
        worst18 = g18 if worst18 is None else min(worst18, g18)
        # B1 (2.4) with s=2: a^2 P(Y>=a) + (b^2-a^2) P(Y>=b) <= E Y^2 / 2 = 1/2
        a_, b_ = sorted([F(rng.randint(0, 48), 16), F(rng.randint(0, 48), 16)])
        if a_ * a_ * P_ge(law, a_) + (b_ * b_ - a_ * a_) * P_ge(law, b_) > F(1, 2):
            viol += 1
        # B1 p.3 sum: sum_k P(Y >= sqrt k) <= 1/2, compare Y^2 >= k for Y>0
        sk = sum(p * sum(1 for k in range(1, 2000) if x > 0 and x * x >= k) for x, p in law.items())
        if sk > F(1, 2):
            viol += 1
    out = f"laws_tested={tested} violations={viol} min_slack17={float(worst17):.3g} min_slack18={float(worst18):.3g}"
    print(out)
    print("sha256", hashlib.sha256(out.encode()).hexdigest())


if __name__ == "__main__":
    main()
