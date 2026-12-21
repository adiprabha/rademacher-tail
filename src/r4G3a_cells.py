"""Auditor R4-G3a, Stage 3: cell-by-cell comparison "code versus text".

For every c used by the scripts, every row and every frequency j, compare
   script enclosure [lo, hi]/10^9   (functions of src/ext_round4/*.py, called read-only)
   own enclosure from the TEXT      (src.r4G3a_verify.rows61 / rows62, 1e-40 outward rounding).
If the script follows the text with outward rounding, its interval must CONTAIN the text interval.
Any cell where the script is strictly tighter than the text formula is listed (that would be a code/text mismatch
whose safety needs a separate proof).  Also compares x_i and alias terms for every certified leaf.

    python3 -m src.r4G3a_cells
"""
import importlib
from fractions import Fraction as F

from src.r4G3a_iv import PI_LO, PI_HI, cos_pt, exp_neg
from src import r4G3a_verify as own

c61 = importlib.import_module("src.ext_round4.conditional")
c62 = importlib.import_module("src.ext_round4.conditional_extension")
H = 10 ** 9


def cmp_cell(tag, mine, theirs, st):
    lo, hi = F(theirs[0], H), F(theirs[1], H)
    st["cells"] += 1
    tighter = max(lo - mine[0], mine[1] - hi)       # > 0 : script strictly tighter than text formula on one side
    looser = max(mine[0] - lo, hi - mine[1])
    st["max_looser"] = max(st["max_looser"], looser)
    if tighter > 0:
        st["tighter"] += 1
        if tighter > st["max_tighter"][0]:
            st["max_tighter"] = (tighter, tag, (float(mine[0]), float(mine[1])), (float(lo), float(hi)))


def main():
    # ---------------- 6.1
    certs = own.load_certs("src/ext_round4/conditional.py")
    leaves, _ = own.walk(certs, F(3, 10), own.setup61)
    st = dict(cells=0, tighter=0, max_tighter=(F(0), None, None, None), max_looser=F(0))
    for c in sorted(set(s[0] for _, s, _ in leaves)):
        mine = own.rows61(c61.w, c)[0]
        lo, hi = c61.fourier(c)
        for j in range(16):
            cmp_cell(("6.1", str(c), j), mine[j], (lo[j], hi[j]), st)
    print("6.1 cells:", st["cells"], "script tighter than text in", st["tighter"], "cells; max excess",
          float(st["max_tighter"][0]), st["max_tighter"][1:], "; max script looseness %.3e" % float(st["max_looser"]))
    # thresholds / x_i / alias for every leaf, and the script's own setup
    nx = 0
    for reg, (c, th), C in leaves:
        cs, ts = c61.setup(*reg)
        assert cs == c and tuple(ts) == tuple(th), ("setup mismatch", reg)
        for t in th:
            x, loss = c61.cut(t)
            tt = min(t, F(4))
            assert F(x, 10 ** 6) >= cos_pt(c61.w * tt)[1] - F(1, 10 ** 30) and F(x, 10 ** 6) >= cos_pt(c61.w * tt)[0], ("x_i below cos", reg)
            assert F(x - 1, 10 ** 6) < cos_pt(c61.w * tt)[1] + F(2, 10 ** 6)
            assert F(loss, H) >= 2 * exp_neg((2 * PI_HI / c61.w - tt) ** 2 / 2)[0], ("alias too small", reg)
            nx += 1
    print("6.1: script setup() equals own setup on all %d leaves; %d (x_i, alias) pairs: x_i >= cos(omega t_i), alias >= true value" % (len(leaves), nx))

    # ---------------- 6.2
    certs = own.load_certs("src/ext_round4/conditional_extension.py")
    leaves, _ = own.walk(certs, F(7, 20), own.setup62)
    st = dict(cells=0, tighter=0, max_tighter=(F(0), None, None, None), max_looser=F(0))
    only_mine = only_theirs = 0
    for c in sorted(set(s[0] for _, s, _ in leaves)):
        rows, labels = own.rows62(c62.w, c)
        mine = {lab[:2]: row for lab, row in zip(labels, rows)}
        theirs = {("first", None): [c62.base(c62.w * j, c) for j in range(16)]}
        for k in range(1, 17):
            g = c62.root(k)
            for f in range(35):
                S = g - F(1, H) - F(f + 1, 1000)
                T = min(k * c, g - F(f, 1000))
                if S > T:
                    continue
                theirs[(k, f)] = [c62.local(c62.w * j, c, k, S, T) for j in range(16)]
        assert len(theirs) == len(c62.fourier(c))
        for key in set(mine) | set(theirs):
            if key not in theirs:
                only_mine += 1
                print("  row only in OWN list (script omits it):", key, "c", c)
                continue
            if key not in mine:
                only_theirs += 1
                continue
            for j in range(16):
                cmp_cell(("6.2", str(c), key, j), mine[key][j], theirs[key][j], st)
        print("  c=%s rows own=%d script=%d" % (c, len(mine), len(theirs)))
    print("6.2 cells:", st["cells"], "script tighter than text in", st["tighter"], "cells; max excess",
          float(st["max_tighter"][0]), st["max_tighter"][1:], "; max script looseness %.3e" % float(st["max_looser"]))
    print("6.2 rows only in own list:", only_mine, " rows only in script list (extra rows, harmless):", only_theirs)
    nx = 0
    for reg, (c, th), C in leaves:
        cs, ts = c62.setup(*reg)
        assert cs == c and tuple(ts) == tuple(th), ("setup mismatch", reg)
        for t in th:
            x, loss = c62.cut(t)
            tt = min(t, F(4))
            assert F(x, 10 ** 6) >= cos_pt(c62.w * tt)[1] - F(1, 10 ** 30)
            assert F(loss, H) >= 2 * exp_neg((2 * PI_HI / c62.w - tt) ** 2 / 2)[0]
            nx += 1
    print("6.2: script setup() equals own setup on all %d leaves; %d (x_i, alias) pairs checked" % (len(leaves), nx))
    # delta, k <= 52
    tmax = 15 * c62.w
    print("delta in [%.12f, %.12f]; 1/delta^2 = %.4f (so |I| <= 51); 15*omega*347/1000 = %.5f < 3pi/2 = %.5f" % (
        float(PI_LO / (2 * tmax)), float(PI_HI / (2 * tmax)), float((2 * tmax / PI_LO) ** 2), float(tmax * F(347, 1000)), float(3 * PI_LO / 2)))
    print("script delta (lower) = %.12f" % float(c62.delta))


if __name__ == "__main__":
    main()
