"""E check on the worst S instances (smallest S slack) from logs/s_test_*.out.
Run:  python3 -m src.e_worst logs/s_test_M8_L16.out
"""
import re
import sys
from fractions import Fraction as F

from src import e_check, s_test

rows = []
for line in open(sys.argv[1]):
    mt = re.match(r"\s+(\S+)\s+w=\[([0-9, ]+)\]\s+l=(\d+)", line)
    if mt:
        rows.append((mt.group(1), [int(x) for x in mt.group(2).split(",")], int(mt.group(3))))
print("worst S cells read:", len(rows))
all_ok = True
for rel, w, l in rows:
    res = s_test.Residual(w)
    step = 2 if (l > 0 or res.L % 2 == 0) else 1
    hs = [F(l) + F(step * k, 8) for k in range(0 if l > 0 else 1, 8)]
    s_exact = min(F(res.s_slack_at(h), res.total) for h in hs)
    e_min, arg, evals, ncross, ok = e_check.scan_e(w, hs, do_cross=2)
    all_ok = all_ok and ok and e_min >= 0
    print("w=%s cell=[%d,%d): S cell slack %s, min exact S slack at 8 sample h %s, "
          "min E slack %s at (h,d)=%s over %d feasible samples, %d cross-checked enum+poly ok=%s, gap E-S=%s"
          % (w, l, l + step, rel, s_exact, e_min, arg, evals, ncross, ok, e_min - s_exact))
print("ALL E >= 0 and cross-checks ok:", all_ok)
