"""R4-G2a mutation tests: perturb ONE number in an in-memory copy of a certificate table and compare the verdicts of
the external verifier (one.check_n1 / two.check_n2, called on the monkey-patched copy; files are not touched) and of
my own verifiers (r4G2a_ver1 / r4G2a_ver2).

    python3 -m src.r4G2a_mut n1 <seed> <count>
    python3 -m src.r4G2a_mut n2 <seed> <count>
"""
import copy
import random
import sys

from src import r4G2a_ver1 as v1
from src import r4G2a_ver2 as v2
from src.ext_round4 import one, two


def ext1(rows):
    saved = one.n1_rows
    one.n1_rows = rows
    try:
        res = one.check_n1()
        return "ACCEPT", res
    except ArithmeticError as e:
        return "REJECT", str(e)
    except Exception as e:                      # malformed table (KeyError etc.)
        return "REJECT", "%s: %s" % (type(e).__name__, e)
    finally:
        one.n1_rows = saved


def own1(rows):
    try:
        return "ACCEPT", v1.verify(rows, quiet=True)
    except v1.Reject as e:
        return "REJECT", str(e)


def ext2(rows):
    saved = two.ROWS_N2
    two.ROWS_N2 = rows
    try:
        return "ACCEPT", two.check_n2()
    except ArithmeticError as e:
        return "REJECT", str(e)
    except Exception as e:
        return "REJECT", "%s: %s" % (type(e).__name__, e)
    finally:
        two.ROWS_N2 = saved


def own2(rows):
    try:
        return "ACCEPT", v2.verify(rows, quiet=True)
    except v2.Reject as e:
        return "REJECT", str(e)


def threshold(apply, check_a, check_b, hi=10 ** 12):
    """largest delta >= 0 (bisection, assuming monotone acceptance) accepted by each checker"""
    out = []
    for chk in (check_a, check_b):
        lo, up = 0, hi
        if chk(apply(up))[0] == "ACCEPT":
            out.append(None)
            continue
        while up - lo > 1:
            mid = (lo + up) // 2
            if chk(apply(mid))[0] == "ACCEPT":
                lo = mid
            else:
                up = mid
        out.append(lo)
    return out


def run_n1(seed, count):
    rng = random.Random(seed)
    base = one.n1_rows
    b_ext, b_own = ext1(copy.deepcopy(base)), own1(copy.deepcopy(base))
    print("baseline ext", b_ext, "own", b_own)
    agree = disagree = rejected = 0
    muts = []
    # (1) targeted: tightest corner test of a few rows, raise F_q just beyond the slack
    for k in (0, 43, 2, 67, 83):
        P = v1.Row(base[k])
        cnt, ms, z = P.corner_tests()
        sl, i, j, p, q = ms
        for extra in (0, 1, 1000):
            delta = sl // (2 * P.V) + extra
            muts.append(("row %d F[%d] += %d (tightest test (i,j,p,q)=%s, slack/(2V)=%d)" % (k, q, delta, (i, j, p, q), sl // (2 * P.V)),
                         k, "F", q + P.L, delta))
    # (2) random single entries
    for _ in range(count):
        k = rng.randrange(len(base))
        idx = rng.randrange(len(base[k][1]))
        delta = rng.choice([1, -1, 10 ** 3, -10 ** 3, 10 ** 5, -10 ** 5, 10 ** 6, -10 ** 6, 10 ** 7, -10 ** 7, 10 ** 8])
        muts.append(("row %d data[%d] += %d" % (k, idx, delta), k, "F", idx, delta))
    # (3) header numbers
    for k, pos, delta, name in [(0, 2, 1, "b0+1"), (0, 1, -1, "a0-1"), (0, 1, 1, "a0+1"), (2, 3, -1, "r-1"), (2, 3, 1, "r+1 (r=R)"),
                                (2, 4, 1, "R+1"), (0, 4, 1, "R+1 (r=0 row)"), (0, 5, -1, "E-1"), (0, 0, 8, "N 8->16"),
                                (66, 2, 1, "b0+1"), (83, 1, -8, "a0-8"), (83, 2, 8, "b0+8"), (40, 3, -1, "r-1"), (40, 4, 1, "R+1")]:
        muts.append(("row %d header %s" % (k, name), k, "H", pos, delta))
    for desc, k, kind, idx, delta in muts:
        rows = copy.deepcopy(base)
        if kind == "F":
            rows[k][1][idx] += delta
        else:
            rows[k][0][idx] += delta
        a, b = ext1(rows), own1(rows)
        same = a[0] == b[0]
        agree += same
        disagree += (not same)
        rejected += (a[0] == "REJECT" and b[0] == "REJECT")
        print("%-78s ext %s | own %s%s" % (desc, a[0], b[0], "" if same else "   <-- DISAGREE (%s | %s)" % (a[1], b[1])))
        if b[0] == "REJECT" and same and kind == "H":
            print("      reasons: ext '%s' | own '%s'" % (a[1], b[1]))
    print("n1 mutations", len(muts), "agree", agree, "disagree", disagree, "rejected by both", rejected)
    # (4) acceptance thresholds for two entries (bisection on delta)
    for k, off in ((0, 10), (43, 14)):
        P = v1.Row(base[k])
        idx = off + P.L

        def apply(d, k=k, idx=idx):
            rows = copy.deepcopy(base)
            rows[k][1][idx] += d
            return rows
        th = threshold(apply, ext1, own1, hi=10 ** 9)
        print("threshold: row %d F[%d] += delta accepted up to delta = ext %s | own %s  %s" % (k, off, th[0], th[1], "SAME" if th[0] == th[1] else "DIFFERENT"))
        if th[0] != th[1]:
            disagree += 1
    return disagree == 0 and rejected > 0


def run_n2(seed, count):
    rng = random.Random(seed)
    base = [(l, u, J, B, list(G)) for l, u, J, B, G in two.ROWS_N2]
    print("baseline ext", ext2(copy.deepcopy(base)), "own", own2(copy.deepcopy(base)))
    agree = disagree = rejected = 0
    muts = []
    for _ in range(count):
        k = rng.randrange(len(base))
        idx = rng.randrange(len(base[k][4]))
        delta = rng.choice([1, -1, 2, -2, 5, -5, 20, -20])
        muts.append(("row %d G[%d] += %d" % (k, idx, delta), k, 4, idx, delta))
    for k, pos, delta, name in [(0, 1, 1, "u+1 (overlap with next box)"), (3, 1, 1, "u+1"), (15, 1, 1, "u+1 (beyond 10)"), (5, 0, -1, "l-1 (overlap)"),
                                (5, 0, 1, "l+1 (gap)"), (0, 3, 1, "B+1"), (0, 3, -1, "B-1"), (7, 3, 100, "B+100"), (13, 2, 1, "J+1"), (9, 1, -1, "u-1 (gap)")]:
        muts.append(("row %d header %s" % (k, name), k, pos, None, delta))
    for desc, k, pos, idx, delta in muts:
        rows = [list(r[:4]) + [list(r[4])] for r in base]
        if idx is None:
            rows[k][pos] += delta
        else:
            rows[k][4][idx] += delta
        rows = [tuple(r) for r in rows]
        a, b = ext2(rows), own2(rows)
        same = a[0] == b[0]
        agree += same
        disagree += (not same)
        rejected += (a[0] == "REJECT" and b[0] == "REJECT")
        print("%-50s ext %s | own %s%s" % (desc, a[0], b[0], "" if same else "   <-- DISAGREE (%s | %s)" % (a[1], b[1])))
    print("n2 mutations", len(muts), "agree", agree, "disagree", disagree, "rejected by both", rejected)
    # exhaustive single-entry sensitivity: for EVERY G entry of every row, delta = +1 and -1
    tot = dis = rej = 0
    for k in range(len(base)):
        for idx in range(len(base[k][4])):
            for delta in (1, -1):
                rows = [list(r[:4]) + [list(r[4])] for r in base]
                rows[k][4][idx] += delta
                rows = [tuple(r) for r in rows]
                a, b = ext2(rows), own2(rows)
                tot += 1
                dis += (a[0] != b[0])
                rej += (a[0] == "REJECT" and b[0] == "REJECT")
                if a[0] != b[0]:
                    print("   DISAGREE row %d G[%d] %+d: ext %s own %s" % (k, idx, delta, a, b))
    print("n2 exhaustive +-1 on every G entry: mutations", tot, "disagreements", dis, "rejected by both", rej, "accepted by both", tot - dis - rej)
    return disagree == 0 and dis == 0 and rejected > 0


def main():
    which, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print("r4G2a_mut", which, "seed", seed, "count", count)
    ok = run_n1(seed, count) if which == "n1" else run_n2(seed, count)
    print("RESULT", "VERIFIERS AGREE ON ALL MUTATIONS, SOME REJECTED" if ok else "SEE DISAGREEMENTS ABOVE")
    sys.exit(0)


if __name__ == "__main__":
    main()
