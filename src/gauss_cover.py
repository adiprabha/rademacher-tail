"""Coverage map of the (x, mu) plane by Theorem G, Theorem R (C-0018) and LP cells (route_lp).

x = Q/h^2, mu = m/h, feasible region mu^2 <= x.  For every sample rectangle
[x0,x0+dx] x [mu0,mu0+dmu] (dx = 1/32, dmu = 1/256) we decide exactly (Fractions) whether
one covering source contains the WHOLE rectangle:
  G      : mu0+dmu <= kappa on every G-cell meeting [sqrt(x0), sqrt(x0+dx)]
           (kappa from logs/gauss_cert_cells.txt for z in [1/2,8]; c*z for z <= 1/2; const for z >= 8)
  R      : exists (c, z0) in the C-0018 table with mu0+dmu <= c and x0 >= z0^2
  LP     : contained in a union of OK cells of logs/lp_cert_VFT.out (checked on the 1/32 x 1/256 mesh,
           which refines the LP mesh 1/16 x 1/32, so containment is exact); 'LPu' = cells with t1=t2=0.
Rectangles entirely outside mu^2 <= x are skipped.  Output: per mu strip, the uncovered x-intervals,
for the CONDITIONAL union (G-BE + R + all LP) and the UNCONDITIONAL-ish union (G-self + R + LPu).
x range [0, 40]; mu range [0, 1].
Run: python3 -m src.gauss_cover
"""
import re
from fractions import Fraction as F


R_TABLE = [(F(1, 100), F(240, 100)), (F(1, 10), F(242, 100)), (F(1, 4), F(247, 100)),
           (F(1, 3), F(251, 100)), (F(1, 2), F(260, 100)), (F(2, 3), F(272, 100)),
           (F(3, 4), F(282, 100)), (F(9, 10), F(313, 100)), (F(99, 100), F(385, 100))]
SMALL_BE, SMALL_S = F(91, 500), F(123, 1000)
LARGE_BE, LARGE_S = F(22, 125), F(27, 250)
DX, DMU = F(1, 32), F(1, 256)
XMAX, MUMAX = 40, 1


def load_cells():
    rows = []
    with open("logs/gauss_cert_cells.txt") as f:
        for line in f:
            if not line.startswith("#"):
                z1, z2, kb, ks = line.split()
                rows.append((F(z1), F(z2), F(kb), F(ks)))
    return rows


def load_lp():
    ok, oku = [], []
    pat = re.compile(r"OK x\[([^,]+),([^\]]+)\] mu\[([^,]+),([^\]]+)\].* t1=(\S+) t2=(\S+)")
    with open("logs/lp_cert_VFT.out") as f:
        for line in f:
            mm = pat.match(line)
            if mm:
                x0, x1, m0, m1, t1, t2 = (F(v) for v in mm.groups())
                ok.append((x0, x1, m0, m1))
                if t1 == 0 and t2 == 0:
                    oku.append((x0, x1, m0, m1))
    return ok, oku


def kappa_on(rows, xa, xb, which):
    """min kappa over z in [sqrt(xa), sqrt(xb)] (conservative)."""
    import math
    zl = F(math.isqrt(int(xa * 2 ** 40)), 2 ** 20)          # <= sqrt(xa)
    zu = F(math.isqrt(int(xb * 2 ** 40)) + 1, 2 ** 20)      # >= sqrt(xb)
    vals = []
    if zl < F(1, 2):
        vals.append((SMALL_BE if which == 0 else SMALL_S) * zl)
    if zu >= 8:
        vals.append(LARGE_BE if which == 0 else LARGE_S)
    a = max(int(zl * 512) - 256, 0)
    b = min(int(zu * 512) - 256, len(rows) - 1)
    if zu > F(1, 2) and zl < 8:
        for r in rows[a:b + 1]:
            vals.append(r[2 + which])
    return min(vals)


def lp_contains(cells, xa, xb, ma, mb):
    for (x0, x1, m0, m1) in cells:
        if x0 <= xa and xb <= x1 and m0 <= ma and mb <= m1:
            return True
    return False


def main():
    rows = load_cells()
    lp, lpu = load_lp()
    nx, nm = int(XMAX / DX), int(MUMAX / DMU)
    kap_be = []
    kap_s = []
    for i in range(nx):
        xa, xb = i * DX, (i + 1) * DX
        kap_be.append(kappa_on(rows, xa, xb, 0))
        kap_s.append(kappa_on(rows, xa, xb, 1))
    report = {"cond": {}, "unc": {}}
    area = {"cond": 0, "unc": 0, "feasible": 0}
    for j in range(nm):
        ma, mb = j * DMU, (j + 1) * DMU
        for key, kap, cells in (("cond", kap_be, lp), ("unc", kap_s, lpu)):
            unc = []
            for i in range(nx):
                xa, xb = i * DX, (i + 1) * DX
                if xb < ma * ma:
                    continue          # wholly infeasible (mu^2 > x)
                if key == "cond":
                    area["feasible"] += 1
                if mb <= kap[i]:
                    continue
                if any(mb <= c and xa >= z0 * z0 for c, z0 in R_TABLE):
                    continue
                if lp_contains(cells, xa, xb, ma, mb):
                    continue
                unc.append(i)
                area[key] += 1
            # merge to intervals
            ivs = []
            for i in unc:
                if ivs and ivs[-1][1] == i:
                    ivs[-1][1] = i + 1
                else:
                    ivs.append([i, i + 1])
            report[key][j] = [(F(a) * DX, F(b) * DX) for a, b in ivs]
    for key, title in (("cond", "CONDITIONAL union G-BE + R + LP(all)"),
                       ("unc", "UNCONDITIONAL union G-self + R + LP(t1=t2=0)")):
        print("==", title, "== uncovered x-intervals per mu strip (strips merged when identical)")
        prev, start = None, 0
        for j in range(nm + 1):
            cur = report[key].get(j)
            if j == nm or cur != prev:
                if prev is not None:
                    print("  mu in [%s,%s]: %s" % (start * DMU, j * DMU,
                          " U ".join("(%s,%s)" % (float(a), float(b)) for a, b in prev) or "none"))
                prev, start = cur, j
        print("  uncovered sample rectangles: %d of %d feasible (x<=%d, mu<=%d)"
              % (area[key], area["feasible"], XMAX, MUMAX))


if __name__ == "__main__":
    main()
