"""R4-G3b: does the scripts' own verify() reject polynomials that are NOT majorants?

For every certified leaf, lower C_0 by just more than the exact slack found on a rational grid (41 points per
interval, both endpoints), so that P' - j < 0 at an explicit rational point; the scripts' verify() must return False.
Also: raise one cut x_i is not possible through the public interface, so instead shift thresholds: verify() with the
thresholds of a DIFFERENT (smaller) box must fail whenever the grid shows a negative value.

    python3 -m src.r4G3b_mut
"""
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True

from src.r4G3b_code import SPEC, leaves, cheb_power, H, QQ


def grid_slack(mod, t, C):
    P = [F(a, H) for a in cheb_power(C)]
    xx = [F(1)] + [F(mod.cut(ti)[0], QQ) for ti in t] + [F(-1)]
    best = None
    for j in range(5):
        a, b = xx[j], xx[j + 1]
        if a == b:
            continue
        for g in range(41):
            pt = b + (a - b) * F(g, 40)
            v = F(0)
            for coef in reversed([P[0] - j] + P[1:]):
                v = v * pt + coef
            best = v if best is None else min(best, v)
    return best


def main():
    tot = acc = 0
    acc2 = tot2 = 0
    for kind in ("61", "62"):
        mod = SPEC[kind]["mod"]
        lv, _ = leaves(kind)
        slacks = []
        for x in lv:
            s = grid_slack(mod, x["t"], x["C"])
            slacks.append(s)
            assert s >= 0
            delta = int(s * H) + 2                       # P' = P - delta/1e9 < 0 at a grid point
            C2 = list(x["C"])
            C2[0] -= delta
            tot += 1
            assert mod.verify(x["c"], x["t"], list(x["C"])) is True      # control: the original passes
            if mod.verify(x["c"], x["t"], C2):
                acc += 1
        # wrong-box test: polynomial of leaf i against thresholds of leaf i2 (if the grid finds a negative value)
        for i, x in enumerate(lv):
            for i2 in (i - 1, i + 1):
                if not (0 <= i2 < len(lv)):
                    continue
                y = lv[i2]
                try:
                    s = grid_slack(mod, y["t"], x["C"])
                except Exception:
                    continue
                if s < 0:
                    tot2 += 1
                    try:
                        if mod.verify(y["c"], y["t"], list(x["C"])):
                            acc2 += 1
                    except ArithmeticError:
                        pass
        print("sec %s: leaves %d ; grid slack min %.3e max %.3e" % (kind, len(lv), float(min(slacks)), float(max(slacks))))
    print("mutant polynomials (C_0 lowered past the grid slack):", tot, "; accepted by the scripts' verify():", acc)
    print("wrong-box pairs with an explicit negative grid value:", tot2, "; accepted by the scripts' verify():", acc2)
    print("RESULT:", "no false acceptance" if acc == 0 and acc2 == 0 else "FALSE ACCEPTANCE")


if __name__ == "__main__":
    main()
