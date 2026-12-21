"""Re-count equality cases by full numpy sign enumeration (independent of poly) and classify:
 'subcube'   : >=3 coordinates are +1 on every hit pattern (hit set = codim-3 subcube)
 'nontrivial': otherwise.
Usage: python3 -m src.cons_classify FILE [FILE...]   (lines 'w1,w2,... count')"""
import sys

import numpy as np


def signs_matrix(n):
    idx = np.arange(1 << n, dtype=np.int64)
    return 1 - 2 * ((idx[:, None] >> np.arange(n)) & 1)  # rows = patterns


def main():
    mats = {}
    tot = bad = 0
    kinds = {}
    nontriv = []
    for fn in sys.argv[1:]:
        for line in open(fn):
            ws, c = line.split()
            w = [int(x) for x in ws.split(",")]
            n = len(w)
            if n not in mats:
                mats[n] = signs_matrix(n)
            E = mats[n]
            y = E @ np.array(w, dtype=np.int64)
            Q2 = 2 * sum(a * a for a in w)
            hit = (y > 0) & (y.astype(object) ** 2 > Q2).astype(bool)
            cnt = int(hit.sum())
            tot += 1
            if cnt != int(c) or 8 * cnt != (1 << n):
                bad += 1
                print("MISMATCH", w, c, cnt)
            H = E[hit]
            fixed = int(np.all(H == 1, axis=0).sum())
            k = "subcube" if fixed >= 3 else "nontrivial(fixed=%d)" % fixed
            kinds[k] = kinds.get(k, 0) + 1
            if fixed < 3:
                nontriv.append(w)
    print("files", sys.argv[1:])
    print("rechecked", tot, "mismatches", bad)
    print("kinds", sorted(kinds.items()))
    nontriv.sort(key=lambda w: (-len(w), w))
    print("nontrivial equality cases:", len(nontriv))
    for w in nontriv[:80]:
        print("  NT", w)


if __name__ == "__main__":
    main()
