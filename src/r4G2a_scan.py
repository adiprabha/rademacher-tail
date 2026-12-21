"""R4-G2a certificate-independent falsification scan of the two REDUCED claims that Sections 4 and 5 prove
(they are stronger than (9), so a counterexample here would expose an error in the analytic glue):

  n=1:  E H(Y - l) >= 0 for every l > 0, every sign sum Y with steps <= 1 and Var Y = v in [0,10],
        H(z) = 1_[0,2](z) - sum_{t in T(v)} 1{z > t},  T(v) = (A,B,C,A+2,B+2,C+2).
  n=2:  E N_w(Y - x) <= Pr(|Y - x| <= 1) for every x >= 0 with v + x^2 >= 1, w = max(1,v) <= 10.

For lattice Y the left sides are piecewise constant in l (resp. x); ALL break points and one point of every open
interval between them are tested, so each listed Y is settled for every real l (resp. x).  Pure integer arithmetic.

    python3 -m src.r4G2a_scan n1 <seed> <nrandom>
    python3 -m src.r4G2a_scan n2 <seed> <nrandom>
"""
import bisect
import random
import sys
from fractions import Fraction as Fr


def law_sorted(steps):
    law = {0: 1}
    for k in steps:
        new = {}
        for s, p in law.items():
            new[s + k] = new.get(s + k, 0) + p
            new[s - k] = new.get(s - k, 0) + p
        law = new
    atoms = sorted(law)
    pref = [0]
    for a in atoms:
        pref.append(pref[-1] + law[a])
    return atoms, pref


def families(rng, nrandom, vmax):
    """yield (q, steps) with integer steps k <= q (units 1/q), sum k^2 <= vmax q^2"""
    for q in (1, 2, 3, 4, 5, 6, 8):
        for k in range(1, q + 1):
            mmax = min(48, vmax * q * q // (k * k))
            for m in range(1, mmax + 1):
                yield q, [k] * m
        for k in range(1, q):
            for m1 in range(1, min(10, vmax) + 1):
                for m2 in (1, 2, 3, 5, 8, 13):
                    if m1 * q * q + m2 * k * k <= vmax * q * q:
                        yield q, [q] * m1 + [k] * m2
    for _ in range(nrandom):
        q = rng.choice([2, 3, 4, 5, 7, 8, 12, 16])
        target = rng.randint(1, vmax * q * q)
        steps = []
        tot = 0
        while tot < target and len(steps) < 40:
            kmax = min(q, int((target - tot) ** 0.5))
            if kmax < 1:
                break
            k = rng.randint(1, kmax) if rng.random() < 0.7 else kmax
            steps.append(k)
            tot += k * k
        if steps:
            yield q, steps


def scan_n1(seed, nrandom):
    rng = random.Random(seed)
    nY = npts = 0
    zeros = ties = 0
    worst = None                      # smallest ratio central / tails
    for q, steps in families(rng, nrandom, 10):
        sk = sum(k * k for k in steps)
        if sk > 10 * q * q:
            continue
        v = Fr(sk, q * q)
        D = 2 * q * q                 # thresholds are multiples of 1/D; work in units 1/(2D)
        A = max(Fr(2), v)
        B = max(Fr(2), v + Fr(1, 2))
        C = max(B + 2, 2 * v + 1)
        T = [A, B, C, A + 2, B + 2, C + 2]
        Ti = []
        for t in T:
            x = t * 2 * D
            assert x.denominator == 1
            Ti.append(int(x))
        atoms, pref = law_sorted(steps)
        atoms = [a * 4 * q for a in atoms]            # a/q = 4q a / (2D)
        tot = pref[-1]
        W = 4 * D                                     # window width 2
        crit = set()
        for a in atoms:
            for c in [a, a - W] + [a - t for t in Ti]:
                if c > 0:
                    crit.add(c)
        crit = sorted(crit)
        pts = list(crit)
        prev = 0
        for c in crit:
            pts.append((prev + c) // 2 if (prev + c) % 2 == 0 else None)
            prev = c
        pts.append(crit[-1] + 2 if crit else 2)
        for l in pts:
            if l is None or l <= 0:
                continue
            # window: atoms in [l, l+W]
            cen = pref[bisect.bisect_right(atoms, l + W)] - pref[bisect.bisect_left(atoms, l)]
            tails = sum(tot - pref[bisect.bisect_right(atoms, t + l)] for t in Ti)
            val = cen - tails
            npts += 1
            if val < 0:
                print("COUNTEREXAMPLE n1 reduced claim: q", q, "steps", steps, "l", Fr(l, 2 * D), "E H =", Fr(val, tot))
                return False
            if val == 0:
                zeros += 1
                if tails > 0:
                    ties += 1
            if tails > 0:
                fv = Fr(cen, tails)
                if worst is None or fv < worst[0]:
                    worst = (fv, q, steps[:8], len(steps), Fr(l, 2 * D), str(v), Fr(cen, tot), Fr(tails, tot))
        nY += 1
    print("n1 reduced claim: sums", nY, "values of l tested", npts, "violations 0; E H = 0 at", zeros, "points, of which with positive tail mass:", ties)
    print("   smallest ratio central/tails (tails > 0) = %s (%.4f) at q=%d steps %s (n=%d) l=%s v=%s central=%s tails=%s" % (worst[0], float(worst[0]), worst[1], worst[2], worst[3], worst[4], worst[5], worst[6], worst[7]))
    return True


def scan_n2(seed, nrandom):
    rng = random.Random(seed)
    nY = npts = 0
    zeros = ties = 0
    worst = None
    for q, steps in families(rng, nrandom, 10):
        sk = sum(k * k for k in steps)
        if sk > 10 * q * q:
            continue
        v = Fr(sk, q * q)
        w = max(Fr(1), v)
        D = 2 * q * q
        Sw = [max(Fr(3), w), w + Fr(1, 2), w + 2, w + 2, w + Fr(5, 2), w + Fr(5, 2), 2 * w + 2, w + 4,
              w + Fr(9, 2), 2 * w + 4, 2 * w + 4, 2 * w + 6]
        Si = []
        for s in Sw:
            x = s * 2 * D
            assert x.denominator == 1
            Si.append(int(x))
        atoms, pref = law_sorted(steps)
        atoms = [a * 4 * q for a in atoms]
        tot = pref[-1]
        one = 2 * D
        # admissible x (units 1/(2D)): x >= 0 and x^2 >= (1 - v) one^2
        need = (1 - v) * one * one      # Fraction, may be <= 0
        crit = set()
        for a in atoms:
            for c in [a - one, a + one] + [a - s for s in Si]:
                if c >= 0:
                    crit.add(c)
        crit.add(0)
        crit = sorted(crit)
        tests = []
        for idx, c in enumerate(crit):
            if c * c >= need:
                tests.append(c)
            nxt = crit[idx + 1] if idx + 1 < len(crit) else c + 4
            if nxt * nxt > need and (c + nxt) % 2 == 0:
                tests.append((c + nxt) // 2)         # value on the open interval (c, nxt); part of it is admissible
        for x in tests:
            P = pref[bisect.bisect_right(atoms, x + one)] - pref[bisect.bisect_left(atoms, x - one)]
            EN = sum(tot - pref[bisect.bisect_right(atoms, s + x)] for s in Si)
            val = P - EN
            npts += 1
            if val < 0:
                print("COUNTEREXAMPLE n2 reduced claim: q", q, "steps", steps, "x", Fr(x, 2 * D), "P_x - E N_w =", Fr(val, tot))
                return False
            if val == 0:
                zeros += 1
                if EN > 0:
                    ties += 1
            if EN > 0:
                fv = Fr(P, EN)
                if worst is None or fv < worst[0]:
                    worst = (fv, q, steps[:8], len(steps), Fr(x, 2 * D), str(v), Fr(P, tot), Fr(EN, tot))
        nY += 1
    print("n2 reduced claim: sums", nY, "values of x tested", npts, "violations 0; P_x - E N_w = 0 at", zeros, "points, of which with E N_w > 0:", ties)
    print("   smallest ratio P_x / E N_w (E N_w > 0) = %s (%.4f) at q=%d steps %s (n=%d) x=%s v=%s P_x=%s EN=%s" % (worst[0], float(worst[0]), worst[1], worst[2], worst[3], worst[4], worst[5], worst[6], worst[7]))
    return True


def main():
    which, seed, nrandom = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print("r4G2a_scan", which, "seed", seed, "nrandom", nrandom)
    ok = scan_n1(seed, nrandom) if which == "n1" else scan_n2(seed, nrandom)
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
