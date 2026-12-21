"""EXPLORATORY (float rows, NOT a certificate): does the p -> 2+ limit of Haagerup's
Gaussian-dominated moment bound, E[s^2 log(s^2/q)] <= c q with c = 2 - gamma - log 2,
lower the one-peel LP2 value on lp2 fail cells?  CONDITIONAL on Haagerup (1981), not read.

    python3 -m src.lp3_entropy [ncells]

Row: sum_j nu_j min_{s in atom j} s^2 log s^2 + log(t_N^2) sig2 <= max_{q in [vlo,vhi]} (q log q + c q).
Uses lp2 rows VFHW (+ M6, M8 from lp3_coupled).  Values are float LP optima only.
"""
import json
import math
import sys
from fractions import Fraction as Fr

from src.lp2_core import LP2, Row
from src.lp2_cert import params
from src.lp3_coupled import coupled_rows

C = 2 - 0.5772156649015329 - math.log(2)


def phi_min(lo, hi):
    f = lambda s: 0.0 if s == 0 else s * s * math.log(s * s)
    cands = [lo] + ([hi] if hi is not None else [])
    z = math.exp(-0.5)
    if hi is not None and lo < z < hi:
        cands.append(z)
    if hi is None and lo < z:
        cands.append(z)
    return min(f(c) for c in cands) - 1e-12


def ent_row(L, vlo, vhi):
    M = L.mesh
    dense = {}
    for j in range(M.nat - 1):
        lo, hi = M.bounds(j)
        dense[j] = Fr(phi_min(float(lo), float(hi)))
    tN = float(M.t[M.N])
    qs = [float(vlo), float(vhi)]
    rhs = max(q * math.log(q) + C * q for q in qs if q > 0)
    # tail: s^2 log s^2 >= log(tN^2) s^2 for s > tN >= 1
    return Row("ENT", Fr(rhs + 1e-12), dense=dense, b2=Fr(math.log(tN * tN)))


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 57
    cells = json.load(open("logs/lp2_cells.json"))
    cells = cells if isinstance(cells, list) else cells["cells"]
    fails = [c for c in cells if c["status"] == "fail"][:n]
    for c in fails:
        x0, x1, m0, m1 = (Fr(c[k]) for k in ("x0", "x1", "mu0", "mu1"))
        d, smax = params(x1)
        out = {}
        for tag in ("KBM", "KBM+ENT"):
            L = LP2(x0, x1, m0, m1, d, smax, "VFHW")
            ex = coupled_rows(L, L.cell.vhi, "KBM")
            if tag.endswith("ENT"):
                ex.append(ent_row(L, L.cell.vlo, L.cell.vhi))
            L.rows = list(L.rows) + ex
            sol, rows, hist = L.run(maxit=40, top=40)
            out[tag] = None if sol is None else round(hist[-1], 5)
        print([c["x0"], c["x1"], c["mu0"], c["mu1"]], out, flush=True)


if __name__ == "__main__":
    main()
