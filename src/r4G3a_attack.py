"""Auditor R4-G3a, Stage 3: attack the SCRIPTS' enclosures with explicit configurations.

For explicit admissible vectors u (sum u_i^2 = 1 up to 1e-40 enclosures, max u_i <= c) the true phi(j*omega) is
enclosed rigorously (src.r4G3a_iv) and compared with the integer enclosures [lo_j, hi_j]/10^9 that the audited scripts
compute (their functions fourier / base / local are CALLED here, read-only; this is a test of the code, not a re-derivation).
A rigorous violation (true enclosure disjoint from the script's interval, on the wrong side) is reported as FAIL.

    python3 -m src.r4G3a_attack <seed> <n>
"""
import importlib
import random
import sys
from fractions import Fraction as F

from src.r4G3a_iv import PI_LO, PI_HI, dn, up, sqrt_iv, cos_iv

c61 = importlib.import_module("src.ext_round4.conditional")
c62 = importlib.import_module("src.ext_round4.conditional_extension")
H = 10 ** 9


def imul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return dn(min(c)), up(max(c))


def normalise(w):
    W = sum(x * x for x in w)
    slo, shi = sqrt_iv(W)
    return [(dn(x / shi), up(x / slo)) for x in w]


def phi_iv(t, u):
    r = (F(1), F(1))
    for a, b in u:
        r = imul(r, cos_iv(t * a, t * b))
    return r


def ceil1000(x):
    return F(-((-x.numerator * 1000) // x.denominator), 1000)


def compare(ph, lo, hi, st, tag):
    """script claims lo/H <= phi <= hi/H."""
    L, U = F(lo, H), F(hi, H)
    if ph[1] < L or ph[0] > U:
        st["fail"] += 1
        print("FAIL", tag, "phi in [%.12g, %.12g]" % (float(ph[0]), float(ph[1])), "script [%.12g, %.12g]" % (float(L), float(U)))
        return
    st["checks"] += 1
    sl = min(ph[0] - L, U - ph[1])
    if sl < 0:
        st["inconclusive"] += 1
    if st["minslack"] is None or sl < st["minslack"][0]:
        st["minslack"] = (sl, tag)


# ------------------------------------------------------------------------------- 6.1
def configs61(rng, c):
    kind = rng.randrange(6)
    cf = float(c)
    if kind == 0:      # exact extremal of (d): m steps at c, remainder
        m = int(1 / (c * c))
        rem = 1 - m * c * c
        u = [(c, c)] * m
        if rem > 0:
            u.append(sqrt_iv(rem))
        return u
    if kind == 1:      # k equal steps
        k = rng.randrange(int(1 / cf ** 2) + 1, 60)
        return normalise([F(1)] * k)
    if kind == 2:      # near-equal big steps + dust
        k = rng.randrange(int(1 / cf ** 2) + 1, 30)
        w = [F(1000 + rng.randrange(-20, 1), 1000) for _ in range(k)] + [F(rng.randrange(1, 150), 1000) for _ in range(rng.randrange(0, 20))]
        return normalise(w)
    if kind == 3:      # extremal at a smaller c' <= c
        cp = F(rng.randrange(int(cf * 700), int(cf * 1000) + 1), 1000)
        m = int(1 / (cp * cp))
        rem = 1 - m * cp * cp
        u = [(cp, cp)] * m
        if rem > 0:
            u.append(sqrt_iv(rem))
        return u
    if kind == 4:      # two levels
        k1 = rng.randrange(1, 12)
        k2 = rng.randrange(1, 60)
        return normalise([F(rng.randrange(600, 1000), 1000)] * k1 + [F(rng.randrange(1, 600), 1000)] * k2)
    n = rng.randrange(12, 70)
    return normalise([F(rng.randrange(1, 1000), 1000) for _ in range(n)])


def attack61(rng, n):
    st = dict(checks=0, fail=0, inconclusive=0, minslack=None, configs=0)
    cs = [F(1, 5), F(219, 1000), F(49, 200), F(271, 1000), F(283, 1000), F(289, 1000), F(299, 1000), F(3, 10)]
    w = c61.w
    for it in range(n):
        c = rng.choice(cs)
        u = configs61(rng, c)
        if max(b for a, b in u) > c:
            continue
        st["configs"] += 1
        lo, hi = c61.fourier(c)
        for j in range(c61.d + 1):
            ph = phi_iv(w * j, u)
            compare(ph, lo[j], hi[j], st, ("6.1", str(c), j, it))
    return st


# ------------------------------------------------------------------------------- 6.2
def configs62(rng):
    kind = rng.randrange(7)
    if kind == 0:      # k equal steps, k = 9..11 (c_* in (0.3, 0.347])
        k = rng.choice([9, 10, 11])
        return normalise([F(1)] * k)
    if kind == 1:      # near-equal k steps, tiny spread, optional dust: lands in the slices
        k = rng.choice([9, 9, 10, 10, 11, 11, 12, 13, 14, 15, 16])
        sp = rng.choice([0, 1, 2, 5, 10, 20, 40])
        w = [F(1000 + (rng.randrange(-sp, sp + 1) if sp else 0), 1000) for _ in range(k)]
        if k >= 12 or rng.random() < 0.3:
            w[0] = w[0] * F(rng.randrange(1000, 1250), 1000)
        nd = rng.choice([0, 0, 1, 2, 5, 12])
        w += [F(rng.randrange(1, rng.choice([20, 60, 150])), 1000) for _ in range(nd)]
        return normalise(w)
    if kind == 2:      # q big steps + a few steps just above delta (in I, rarely in J)
        q = rng.randrange(4, 10)
        e = rng.randrange(1, 12)
        w = [F(1000 + rng.randrange(-30, 31), 1000) for _ in range(q)] + [F(rng.randrange(420, 520), 1000) for _ in range(e)]
        w += [F(rng.randrange(1, 300), 1000) for _ in range(rng.randrange(0, 10))]
        return normalise(w)
    if kind == 3:      # many medium steps: k > 16
        k = rng.randrange(17, 52)
        w = [F(1000 + rng.randrange(-100, 101), 1000) for _ in range(k)]
        w += [F(rng.randrange(1, 400), 1000) for _ in range(rng.randrange(0, 20))]
        return normalise(w)
    if kind == 4:      # extremal of (d) at c' in (0.3, 0.347]
        cp = F(rng.randrange(301, 348), 1000)
        m = int(1 / (cp * cp))
        rem = 1 - m * cp * cp
        u = [(cp, cp)] * m
        if rem > 0:
            u.append(sqrt_iv(rem))
        return u
    if kind == 5:      # two levels
        k1 = rng.randrange(1, 10)
        k2 = rng.randrange(1, 50)
        return normalise([F(rng.randrange(700, 1000), 1000)] * k1 + [F(rng.randrange(1, 700), 1000)] * k2)
    n = rng.randrange(9, 60)
    return normalise([F(rng.randrange(1, 1000), 1000) for _ in range(n)])


def attack62(rng, n):
    st = dict(checks=0, fail=0, inconclusive=0, minslack=None, configs=0, first=0, slice=0, undecided=0,
              norow=0, cells=dict())
    w = c62.w
    d = c62.d
    tmax = d * w
    dlo, dhi = PI_LO / (2 * tmax), PI_HI / (2 * tmax)
    grid = [F(i, 1000) for i in (310, 320, 330, 340, 347)]
    for it in range(n):
        u = configs62(rng)
        cst = max(b for a, b in u)
        if cst > F(347, 1000):
            continue
        Iset = [x for x in u if x[0] > dhi]
        Oset = [x for x in u if x[1] < dlo]
        if len(Iset) + len(Oset) != len(u):
            st["undecided"] += 1
            continue
        k = len(Iset)
        D = (sum(a for a, b in Iset), sum(b for a, b in Iset))
        cands = [c for c in grid if c >= cst]
        cc = [cands[0], grid[-1]] if cands[0] != grid[-1] else [grid[-1]]
        phs = [phi_iv(w * j, u) for j in range(d + 1)]
        st["configs"] += 1
        for c in cc:
            used = False
            sk = sqrt_iv(F(k)) if k else (F(0), F(0))
            in_first = (k == 0) or (k > 16) or (D[1] <= sk[0] - F(35, 1000))
            maybe_first = (k == 0) or (k > 16) or (D[0] <= sk[1] - F(35, 1000))
            if in_first:
                used = True
                st["first"] += 1
                for j in range(d + 1):
                    lo, hi = c62.base(w * j, c)
                    compare(phs[j], lo, hi, st, ("6.2-first", str(c), k, j, it))
            if 1 <= k <= 16 and not in_first:
                g = c62.root(k)
                for f in range(35):
                    S = g - F(1, H) - F(f + 1, 1000)
                    T = min(k * c, g - F(f, 1000))
                    if S > T:
                        continue
                    if S <= D[0] and D[1] <= T:
                        used = True
                        st["slice"] += 1
                        key = (k, str(c))
                        st["cells"][key] = st["cells"].get(key, 0) + 1
                        for j in range(d + 1):
                            lo, hi = c62.local(w * j, c, k, S, T)
                            compare(phs[j], lo, hi, st, ("6.2-slice", str(c), k, f, j, it))
            if not used and not maybe_first:
                st["norow"] += 1
                print("NO ROW for configuration", k, float(D[0]), str(c))
    return st


def main():
    seed = int(sys.argv[1])
    n = int(sys.argv[2])
    rng = random.Random(seed)
    print("seed", seed, "n", n)
    s1 = attack61(rng, n)
    print("6.1 script enclosures vs explicit vectors:", {k: (v if k != "minslack" else (float(v[0]), v[1])) for k, v in s1.items()})
    s2 = attack62(rng, n)
    cells = s2.pop("cells")
    print("6.2 script enclosures vs explicit vectors:", {k: (v if k != "minslack" else (float(v[0]), v[1])) for k, v in s2.items()})
    print("6.2 slice rows hit, by (k, c):", sorted(cells.items()))
    print("RESULT", "NO VIOLATION" if s1["fail"] == 0 and s2["fail"] == 0 and s2["norow"] == 0 else "VIOLATIONS FOUND")


if __name__ == "__main__":
    main()
