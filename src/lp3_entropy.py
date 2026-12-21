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


if __name__ == "__main__" and not (len(sys.argv) > 1 and sys.argv[1] == "cert"):
    main()


# ---------------- exact (rational-bracket) version: python3 -m src.lp3_entropy cert ----------------
def _log_r(r, terms=60):
    """bracket of log r for rational r in [1, 2]: 2 atanh(z), z = (r-1)/(r+1) <= 1/3."""
    z = (r - 1) / (r + 1)
    s, zk = Fr(0), z
    for k in range(terms):
        s += zk / (2 * k + 1)
        zk *= z * z
    rem = zk / (2 * terms + 1) / (1 - z * z)  # tail <= z^(2T+1)/((2T+1)(1-z^2))
    return 2 * s, 2 * (s + rem)


LN2 = _log_r(Fr(2))
GAMMA_LO = Fr(5772156649015328, 10 ** 16)   # Euler gamma = 0.57721566490153286...
C_HI = 2 - GAMMA_LO - LN2[0]                 # >= 2 - gamma - log 2


def log_br(y):
    y = Fr(y)
    assert y > 0
    k = 0
    while y >= 2:
        y /= 2; k += 1
    while y < 1:
        y *= 2; k -= 1
    lo, hi = _log_r(y)
    return (lo + k * LN2[0], hi + k * LN2[1]) if k >= 0 else (lo + k * LN2[1], hi + k * LN2[0])


def phi_lo(s):
    if s == 0:
        return Fr(0)
    lo, hi = log_br(s * s)
    return s * s * lo


def phi_min_exact(lo, hi):
    """rational lower bound of min_{s in [lo,hi]} s^2 log s^2 (hi None = oo)."""
    c = [phi_lo(lo)] + ([phi_lo(hi)] if hi is not None else [])
    if (hi is None or hi > Fr(3, 5)) and lo < Fr(61, 100):
        c.append(Fr(-36788, 100000))  # -1/e >= -0.36788
    return min(c)


def ent_row_exact(L, vlo, vhi):
    M = L.mesh
    dense = {}
    for j in range(M.nat - 1):
        lo, hi = M.bounds(j)
        v = phi_min_exact(lo, hi)
        if v:
            dense[j] = v
    tN = M.t[M.N]
    rhs = max((q * log_br(q)[1] + C_HI * q) if q > 0 else Fr(0) for q in (vlo, vhi))
    return Row("ENT", rhs, dense=dense, b2=log_br(tN * tN)[0])


def cert_main(cells_arg):
    from src.lp3_coupled import run_lp
    cells = json.load(open("logs/lp2_cells.json"))
    cells = cells if isinstance(cells, list) else cells["cells"]
    want = [tuple(s.split(",")) for s in cells_arg]
    certs, out = [], []
    for c in cells:
        key = (c["x0"], c["x1"], c["mu0"], c["mu1"])
        if c["status"] != "fail" or (want and key not in want):
            continue
        x0, x1, m0, m1 = map(Fr, key)
        d, smax = params(x1)
        L = LP2(x0, x1, m0, m1, d, smax, "VFHW")
        ex = coupled_rows(L, L.cell.vhi, "M") + [ent_row_exact(L, L.cell.vlo, L.cell.vhi)]
        v, cert = run_lp(L, ex, certs, f"LP2 VFHW+M+ENT {list(key)}")
        rec = {"cell": list(key), "val": v, "cert": cert}
        out.append(rec)
        print(json.dumps(rec), flush=True)
    json.dump({"cells": out, "certs": certs, "C_HI": str(C_HI)}, open("logs/lp3_entropy_certs.json", "w"))
    print("certified:", sum(r["cert"] is not None for r in out), "of", len(out))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "cert":
    cert_main(sys.argv[2:])
