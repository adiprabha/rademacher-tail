"""Reviewer L2 (round 5, blind): exact falsification of T2, T3, T4, T8, Theorem 3 (scaled).

Distributions are exact Fractions.  Exponentials enter only T2/T4 and are enclosed
rigorously (src.r5L2_t10.exp_bounds).  A check FAILS only if the enclosure proves
a violation; UNDECIDED is reported separately.

    python3 -m src.r5L2_falsify SEED ITERS
"""
import random
import sys
from fractions import Fraction as Fr
from src.r5L2_t10 import exp_bounds, integral_bounds


def dist(ws):
    d = {Fr(0): Fr(1)}
    for w in ws:
        nd = {}
        for y, p in d.items():
            for s in (1, -1):
                k = y + s * w
                nd[k] = nd.get(k, 0) + p / 2
        d = nd
    return d


def pr(d, pred):
    return sum((p for y, p in d.items() if pred(y)), Fr(0))


def fclamp(y, x):
    return min(Fr(1), max(Fr(0), (y - x + 1) / 2))


def rand_weight(rng, lo1=False):
    den = rng.choice([1, 2, 3, 4, 5, 7, 8, 10, 16])
    r = rng.random()
    if r < 0.08:
        return Fr(0)
    if r < 0.2:
        return Fr(1)
    return Fr(rng.randint(1, den), den)


def cand_x(d, lo, hi):
    """x values in [lo,hi] where p_x or the ramps change: support +-1, +-tiny."""
    c = {Fr(lo), Fr(hi)}
    for y in d:
        for e in (-1, 1, 0):
            for eps in (0, Fr(1, 997), -Fr(1, 997)):
                z = y + e + eps
                if lo <= z <= hi:
                    c.add(z)
    return c


def main():
    seed, iters = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    cnt = {k: [0, 0, 0] for k in ("T2", "T3", "T4", "T8", "THM", "THM_outside")}  # pass, fail, undecided
    fails = []
    for it in range(iters):
        m = rng.randint(0, 7)
        ws = [rand_weight(rng) for _ in range(m)]
        d = dist(ws)
        v = sum(w * w for w in ws)
        # ---- T3 ----
        for x in list(cand_x(d, -3, 4))[:40]:
            px = pr(d, lambda y: abs(y - x) <= 1)
            lhs = sum(p * y * (fclamp(y, x) - fclamp(-y, x)) for y, p in d.items() if y > 0)
            ok = v * px >= lhs
            if x >= 0:
                ok &= (x + 1) * pr(d, lambda y: y >= x + 1) <= v * px
                ok &= sum(p * fclamp(y, x) for y, p in d.items()) <= (1 + v) * px
            cnt["T3"][0 if ok else 1] += 1
            if not ok:
                fails.append(("T3", ws, x))
        # ---- T8 ----
        Dp = Fr(rng.randint(0, 12), 4)
        T = v + Dp
        a = pr(d, lambda y: y > T) + pr(d, lambda y: y > T + Fr(1, 2))
        for x in cand_x(d, 0, Dp + 1):
            px = pr(d, lambda y: abs(y - x) <= 1)
            ok = a <= 2 * px
            cnt["T8"][0 if ok else 1] += 1
            if not ok:
                fails.append(("T8", ws, Dp, x))
        # ---- T2 (rigorous enclosure) ----
        if it % 3 == 0:
            t = Fr(rng.randint(0, 24), 8)
            x = Fr(rng.randint(-16, 24), 8)
            px = pr(d, lambda y: abs(y - x) <= 1)
            up = lo = Fr(0)
            for y, p in d.items():
                c = p * fclamp(y, x) * (y - v * t)
                if c == 0:
                    continue
                el, eh = exp_bounds(t * y)
                up += c * (eh if c > 0 else el)
                lo += c * (el if c > 0 else eh)
            rl, rh = exp_bounds(t * (x + 1))
            if up <= v * rl * px:
                cnt["T2"][0] += 1
            elif lo > v * rh * px:
                cnt["T2"][1] += 1
                fails.append(("T2", ws, t, x))
            else:
                cnt["T2"][2] += 1
        # ---- T4 (rigorous lower bound of the RHS) ----
        if it % 3 == 1:
            x = Fr(rng.randint(0, 16), 8)
            eta = Fr(rng.randint(0, 4), 4)
            Dp = max(Fr(0), x - eta) + Fr(rng.randint(0, 4), 8)
            D = Fr(rng.randint(1, 16), 8)
            z = Fr(rng.randint(-8, 16), 8)
            T = max(x + 1, v + Dp + z) + Fr(rng.choice([0, 0, 1, 3]), 8)
            px = pr(d, lambda y: abs(y - x) <= 1)
            lhs = pr(d, lambda y: y > T)
            Il, Ih = integral_bounds(eta, v, D, 12)
            k = (D * D / 2 - D) * v - D * z
            el, eh = exp_bounds(k)
            rlo = el * (1 + v + v * Il) * px
            rhi = eh * (1 + v + v * Ih) * px
            if lhs <= rlo:
                cnt["T4"][0] += 1
            elif lhs > rhi:
                cnt["T4"][1] += 1
                fails.append(("T4", ws, x, eta, Dp, D, z, T))
            else:
                cnt["T4"][2] += 1
        # ---- Theorem 3 (scaled) ----
        n = rng.randint(0, 4)
        bs = [1 + rand_weight(rng) * rng.choice([0, 1, 2]) for _ in range(n)]
        dd = Fr(rng.randint(0, 12), 4)
        R = {}
        dz = dist(bs)
        for y, p in d.items():
            for zz, q in dz.items():
                R[y + zz] = R.get(y + zz, 0) + p * q
        L = sum(bs)
        Dl = sum(b * b - b for b in bs)
        V = v + L + Dl
        t2, t3, t4 = V + (dd - 1) ** 2 / 2, V + (dd + 1) ** 2 / 2, 2 * V + dd * dd
        lhs = pr(R, lambda r: abs(r) <= 1)
        rhs = sum(pr(R, lambda r: abs(r) > tt) for tt in (t2, t3, t4))
        key = "THM" if (n >= 3 or v >= 10) else "THM_outside"
        ok = lhs >= rhs
        cnt[key][0 if ok else 1] += 1
        if not ok and key == "THM":
            fails.append(("THM", ws, bs, dd))
        if not ok and key == "THM_outside" and len([f for f in fails if f[0] == "THM_outside"]) < 3:
            fails.append(("THM_outside", ws, bs, dd, lhs, rhs))
    # a few v >= 10 instances with n <= 2 (many weights)
    for it in range(40):
        m = rng.randint(10, 13)
        ws = [rand_weight(rng) for _ in range(m)]
        if sum(w * w for w in ws) < 10:
            ws = [Fr(1)] * 10 + ws[:m - 10]
        d = dist(ws)
        v = sum(w * w for w in ws)
        n = rng.randint(0, 2)
        bs = [1 + Fr(rng.randint(0, 8), 4) for _ in range(n)]
        dd = Fr(rng.randint(0, 12), 4)
        dz = dist(bs)
        R = {}
        for y, p in d.items():
            for zz, q in dz.items():
                R[y + zz] = R.get(y + zz, 0) + p * q
        L = sum(bs); Dl = sum(b * b - b for b in bs); V = v + L + Dl
        ts = (V + (dd - 1) ** 2 / 2, V + (dd + 1) ** 2 / 2, 2 * V + dd * dd)
        ok = pr(R, lambda r: abs(r) <= 1) >= sum(pr(R, lambda r: abs(r) > tt) for tt in ts)
        cnt["THM"][0 if ok else 1] += 1
        if not ok:
            fails.append(("THM_v10", ws, bs, dd))
    print("counts [pass, fail, undecided]:", cnt)
    print("failures (first 10):", fails[:10])
    real = [f for f in fails if f[0] != "THM_outside"]
    print("RESULT:", "NO VIOLATION" if not real else "VIOLATION FOUND")
    sys.exit(0 if not real else 1)


if __name__ == "__main__":
    main()
