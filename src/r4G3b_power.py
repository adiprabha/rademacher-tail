"""R4-G3b: sensitivity (mutation) test of the truth-test harness, and worst examples.

Deliberately WRONG variants of the sec 6.1 enclosures are fed to the same rigorous comparison used in
src/r4G3b_code.py part E; each must be caught by at least one explicit configuration.  The control (the true
enclosure of the script conditional.fourier) must have zero violations.  Also prints, per kind of bound, the
configuration that comes closest to the script's enclosure at a frequency j >= 1 (worst example).

    python3 -m src.r4G3b_power [seed] [nrandom]
"""
import importlib
import random
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True

from src.r4G3b_iv import PI_LO, PI_HI, cos_iv, exp_iv, sqrt_iv, phi_iv, ipow, dn
from src import r4G3b_blind as blind

cond = importlib.import_module("src.ext_round4.conditional")
H = 10 ** 9
OM = F(7, 10)


def high_variant(t, c, kset):
    best = {0: F(0), 1: F(0)}
    for k in kset:
        _, sk = sqrt_iv(k)
        e = t * t + k * PI_LO * PI_LO - 2 * PI_HI * t * min(k * c, sk)
        b = min(exp_iv(-e / 2)[1], F(1))
        best[k & 1] = max(best[k & 1], b)
    return -best[1], best[0]


def enclosure(variant, c):
    lo, hi = cond.fourier(c)
    lo = [F(x, H) for x in lo]
    hi = [F(x, H) for x in hi]
    m = int(1 / (c * c))
    for j in range(1, 16):
        t = j * OM
        low = 2 * t * c <= cond.pi0
        if variant == "M1_drop_k0" and not low:
            lo[j], hi[j] = high_variant(t, c, range(1, 46))
        elif variant == "M2_swap_parity" and not low:
            lo[j], hi[j] = -hi[j], -lo[j]
        elif variant == "M3_k_ge_floor(1/c^2)" and not low:
            lo[j], hi[j] = high_variant(t, c, range(m, 46))
        elif variant == "M4_low_bound_one_factor_fewer" and low:
            cl = cos_iv(t * c)[1]
            rest = sqrt_iv(1 - m * c * c)[0]
            lo[j] = ipow((cl, cl), m - 1)[1] * cos_iv(t * rest)[1]
        elif variant == "M5_low_upper_exp(-t^2/2)(1-1e-6)" and low:
            hi[j] = hi[j] * (1 - F(1, 10 ** 6))
    return lo, hi


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    nrandom = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    rng = random.Random(seed)
    variants = ["control", "M1_drop_k0", "M2_swap_parity", "M3_k_ge_floor(1/c^2)",
                "M4_low_bound_one_factor_fewer", "M5_low_upper_exp(-t^2/2)(1-1e-6)"]
    c = F(3, 10)
    enc = {v: enclosure(v, c) for v in variants}
    viol = {v: 0 for v in variants}
    first = {}
    worst = {"low_lower": (F(10), None), "low_upper": (F(10), None), "high_upper": (F(10), None), "high_lower": (F(10), None)}
    n = 0
    ext_min = [F(10)] * 16
    ext_max = [F(-10)] * 16
    ext_tag = [[None, None] for _ in range(16)]
    for tag, g in blind.families(rng, nrandom):
        Q = sum(m * a * a for a, m in g)
        amax = max(a for a, m in g)
        if amax * amax * 100 > 9 * Q:
            continue
        n += 1
        ph = [None] + [phi_iv(g, j * OM) for j in range(1, 16)]
        for j in range(1, 16):
            if ph[j][0] < ext_min[j]:
                ext_min[j] = ph[j][0]
                ext_tag[j][0] = tag
            if ph[j][1] > ext_max[j]:
                ext_max[j] = ph[j][1]
                ext_tag[j][1] = tag
        for v in variants:
            lo, hi = enc[v]
            for j in range(1, 16):
                pl, phh = ph[j]
                if phh < lo[j] or pl > hi[j]:
                    viol[v] += 1
                    first.setdefault(v, (tag, j, float(pl), float(lo[j]), float(hi[j])))
        lo, hi = enc["control"]
        for j in range(1, 16):
            pl, phh = ph[j]
            low = 2 * j * OM * c <= cond.pi0
            for key, marg in ((("low_lower" if low else "high_lower"), pl - lo[j]), (("low_upper" if low else "high_upper"), hi[j] - phh)):
                if marg < worst[key][0]:
                    worst[key] = (marg, (tag, j, float(pl), float(lo[j]), float(hi[j])))
    print("R4-G3b harness sensitivity; seed", seed, "configurations with c_* <= 3/10:", n, "; enclosure at c = 3/10, omega = 7/10")
    okc = viol["control"] == 0
    okm = all(viol[v] > 0 for v in variants[1:])
    for v in variants:
        print("  %-36s violations %6d  first: %s" % (v, viol[v], first.get(v)))
    print("worst examples (smallest margin to the script's enclosure, j >= 1):")
    for key in worst:
        print("  %-11s margin %.3e  %s" % (key, float(worst[key][0]), worst[key][1]))
    print("per-frequency table at c = 3/10 (high branch only): script [lo, hi], maximising k (odd, even), extreme phi found")
    lo, hi = enc["control"]
    for j in range(1, 16):
        t = j * OM
        if 2 * t * c <= cond.pi0:
            continue
        arg = {}
        for par in (1, 0):
            bestk, bestv = None, F(-1)
            for k in range(par, 46, 2):
                _, sk = sqrt_iv(k)
                e = t * t + k * PI_LO * PI_LO - 2 * PI_HI * t * min(k * c, sk)
                b = min(exp_iv(-e / 2)[1], F(1))
                if b > bestv:
                    bestk, bestv = k, b
            arg[par] = bestk
        print("  j=%2d t=%5.2f  lo %.6e (k=%d)  hi %.6e (k=%d) | min phi %.6e (%s) ratio %.3f | max phi %.6e (%s) ratio %.3f"
              % (j, float(t), float(lo[j]), arg[1], float(hi[j]), arg[0], float(ext_min[j]), ext_tag[j][0],
                 float(ext_min[j] / lo[j]), float(ext_max[j]), ext_tag[j][1], float(ext_max[j] / hi[j])))
    print("RESULT: control clean:", okc, "; mutants caught:", {v: viol[v] > 0 for v in variants[1:]})


if __name__ == "__main__":
    main()
