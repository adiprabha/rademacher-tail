"""R4-G3b adversarial falsification attempt (float EXPLORATION + rigorous confirmation of the best candidates).

For each certified region (leaf) with polynomial C and step cap c, the scripts claim
    1e-9 sum_j C_j phi(j omega) <= B_leaf := (script value - alias terms)      for EVERY configuration with max u_i <= c.
Search (numpy floats, labelled NUMERICAL) over three-scale configurations
    m1 steps u1, m2 steps u2, remaining variance w in infinitesimal steps:  phi(t) = cos(t u1)^m1 cos(t u2)^m2 exp(-t^2 w/2)
for the largest value of the left side, per leaf.  The best candidate of each section is then turned into an integer
vector (dust = unit steps) and re-evaluated with rigorous intervals against the exact integer script bound.

    python3 -m src.r4G3b_adv [seed] [samples_per_leaf]
"""
import sys
from fractions import Fraction as F

import numpy as np

sys.dont_write_bytecode = True

from src.r4G3b_iv import phi_iv
from src.r4G3b_code import SPEC, leaves, H


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 60000
    rng = np.random.default_rng(seed)
    print("R4-G3b adversarial search; seed", seed, "samples per leaf", K, "(float exploration, then rigorous confirmation)")
    allok = True
    for kind in ("61", "62"):
        sp = SPEC[kind]
        mod = sp["mod"]
        lv, _ = leaves(kind)
        mod.values.clear()
        mod.tree(mod.CERTS)
        vals = list(mod.values)
        om = float(sp["om"])
        tj = om * np.arange(16)
        best_overall = None
        min_gap = None
        nviol_float = 0
        for li, (x, val) in enumerate(zip(lv, vals)):
            c = float(x["c"])
            C = np.array(x["C"], dtype=float) * 1e-9
            loss = sum(mod.cut(ti)[1] for ti in x["t"])
            Bleaf = (val - H * loss) / 1e18
            # structured sampling: half resonant-targeted (u1 near pi/t_j or pi/(2 t_j) multiples), half uniform
            u1 = rng.uniform(0.02, c, K)
            jj = rng.integers(6, 16, K // 2)
            tgt = np.pi / tj[jj] * rng.choice([1.0, 1.0, 0.5, 1.5], K // 2) * rng.normal(1.0, 0.01, K // 2)
            u1[:K // 2] = np.clip(tgt, 0.02, c)
            m1max = np.floor(1.0 / u1 ** 2)
            m1 = np.floor(rng.uniform(0, 1, K) ** 0.5 * (m1max + 1)).clip(0, m1max)
            m1[: K // 4] = m1max[: K // 4]
            rem = 1.0 - m1 * u1 ** 2
            u2 = rng.uniform(0.01, c, K)
            m2max = np.floor(np.maximum(rem, 0) / u2 ** 2)
            m2 = np.floor(rng.uniform(0, 1, K) * (m2max + 1)).clip(0, m2max)
            w = np.maximum(rem - m2 * u2 ** 2, 0.0)
            phi = (np.cos(np.outer(u1, tj)) ** m1[:, None]) * (np.cos(np.outer(u2, tj)) ** m2[:, None]) \
                * np.exp(-np.outer(w, tj ** 2) / 2)
            val_f = phi @ C
            i = int(np.argmax(val_f))
            gap = Bleaf - float(val_f[i])
            if gap < 0:
                nviol_float += 1
            if min_gap is None or gap < min_gap:
                min_gap = gap
                best_overall = (li, float(val_f[i]), Bleaf, float(u1[i]), int(m1[i]), float(u2[i]), int(m2[i]), float(w[i]), x, val, loss)
        li, vf, Bleaf, a_u1, a_m1, a_u2, a_m2, a_w, x, val, loss = best_overall
        print(" sec %s: %d leaves; float violations %d; smallest (B_leaf - found value) = %.3e at leaf #%d "
              "(s in [%s,%s], r in [%s,%s]%s, c=%s): found %.6f vs B_leaf %.6f; config m1=%d u1=%.5f m2=%d u2=%.5f dust variance %.5f"
              % (kind, len(lv), nviol_float, min_gap, li, x["l"], x["u"], x["p"], x["q"], " (r>=1 line)" if x["far"] else "",
                 x["c"], vf, Bleaf, a_m1, a_u1, a_m2, a_u2, a_w))
        # rigorous confirmation of the best candidate
        N = 4000.0 / max(a_u1 if a_m1 else 0.0, a_u2 if a_m2 else 0.0, 0.05)
        g = {}
        if a_m1:
            g[int(round(a_u1 * N))] = g.get(int(round(a_u1 * N)), 0) + a_m1
        if a_m2:
            g[int(round(a_u2 * N))] = g.get(int(round(a_u2 * N)), 0) + a_m2
        used = sum(m * a * a for a, m in g.items())
        dust = int(round(N * N - used))
        if dust > 0:
            g[1] = g.get(1, 0) + dust
        groups = sorted(g.items(), reverse=True)
        Q = sum(m * a * a for a, m in groups)
        amax = groups[0][0]
        adm = amax * amax <= x["c"] ** 2 * Q
        hi = F(0)
        lo = F(0)
        for j, Cj in enumerate(x["C"]):
            pl, ph = phi_iv(groups, j * sp["om"]) if j else (F(1), F(1))
            if Cj >= 0:
                lo += F(Cj, H) * pl
                hi += F(Cj, H) * ph
            else:
                lo += F(Cj, H) * ph
                hi += F(Cj, H) * pl
        Bex = F(val - H * loss, H * H)
        print("   rigorous: integer configuration %s (admissible for c: %s): value in [%.9f, %.9f], exact B_leaf %.9f, value <= B_leaf: %s"
              % (groups, adm, float(lo), float(hi), float(Bex), hi <= Bex))
        allok &= (nviol_float == 0) and (hi <= Bex or not adm)
    print("RESULT:", "no configuration found above any per-leaf bound" if allok else "SEE ABOVE")


if __name__ == "__main__":
    main()
