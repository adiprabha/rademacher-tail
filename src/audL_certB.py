"""Auditor L, Step D sample: same bound as src/audL_cert.box, but first tries the crude M <= 1/2
(valid by L3) and falls back to audL_cert.cert_cell (two-level averaging) only if that fails."""
import sys
from fractions import Fraction as F
from math import ceil, floor
from src import audL_cert as C


def box_crude(z1, z2, ma, mb):
    t1 = ((1 - mb) / z2, (1 - ma) / z1)
    t2 = (max((1 + ma) / z2, z1 - mb / z1), max((1 + mb) / z1, z2 - ma / z2))
    t3 = (max((1 + ma) / z2, z1 + (F(1, 2) - mb) / z2), max((1 + mb) / z1, z2 + (F(1, 2) - ma) / z1))
    t4 = (max((1 + 3 * ma) / z2, 2 * z1 - mb / z1), max((1 + 3 * mb) / z1, 2 * z2 - ma / z2))
    gam = 2 * C.PL(t1[0]) - 1 - 2 * ((1 - C.PL(t2[0])) + (1 - C.PL(t3[0])) + (1 - C.PL(t4[0])))
    mp2 = (mb / z1) ** 2
    err = sum(C.eta_hi(lo, hi) / 3 + (hi / 2) * F(1, 2) for lo, hi in (t1, t2, t3, t4))
    return gam - 2 * mp2 * err


def main():
    kap = F(5, 32)
    cells = set()
    for spec in sys.argv[1:]:
        a, b, s = (int(u) for u in spec.split(":"))
        cells.update(range(a, b, s))
    fails, worst = 0, None
    for j in sorted(cells):
        z1 = F(1, 2) + F(j, 512); z2 = z1 + F(1, 512)
        edges = [kap * i / 10 for i in range(11)]
        vals = [box_crude(z1, z2, a, b) for a, b in zip(edges, edges[1:])]
        if min(vals) >= 0:
            ok, mn, mode = True, min(vals), "crude"
        else:
            ok, mn, _ = C.cert_cell(z1, z2, kap); mode = "avg"
        print(j, z1, z2, "OK" if ok else "FAIL", mode, float(mn), flush=True)
        if not ok:
            fails += 1
        elif worst is None or mn < worst[0]:
            worst = (mn, j)
    print("cells", len(cells), "fails", fails, "worst", float(worst[0]), "at cell", worst[1])


if __name__ == "__main__":
    main()
