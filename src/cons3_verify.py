"""Independent recount of every shortlisted list in logs/cons3_*.out
(DISPROOF, NEAR = best near misses per job, EQ/EQFEW = equality samples) with
src.poly (subset polynomial), src.cons_lib.count_dist (dict DP on y) and, for
n <= 20, src.enum (direct sign enumeration).  For equality samples it also
recounts the forced coordinates (coordinates equal to +1 on every hit) by
explicit enumeration when n <= 20.   python3 -m src.cons3_verify"""
import glob
from itertools import product

from src import enum as sign_enum
from src import poly
from src.cons_lib import count_dist


def parse(line):
    f = {}
    for tok in line.split(" w=")[0].split()[1:]:
        if "=" in tok:
            k, v = tok.split("=", 1)
            f[k] = v
    w = [int(x) for x in line.split(" w=")[1].split()]
    return f, w


def forced(w):
    n, S2 = len(w), 2 * sum(x * x for x in w)
    hits = [e for e in product((1, -1), repeat=n)
            if sum(a * b for a, b in zip(w, e)) > 0 and sum(a * b for a, b in zip(w, e)) ** 2 > S2]
    return sum(all(e[i] == 1 for e in hits) for i in range(n))


def main():
    items = {}
    for fn in sorted(glob.glob("logs/cons3_*.out")):
        for line in open(fn):
            tag = line.split(" ")[0]
            if tag in ("DISPROOF", "NEAR", "EQ", "EQFEW"):
                f, w = parse(line)
                key = (tag, tuple(w))
                if key not in items:
                    items[key] = (fn, f)
    nchk = mism = 0
    byfile = {}
    for (tag, w), (fn, f) in sorted(items.items(), key=lambda kv: kv[1][0]):
        if byfile.get((fn, tag), 0) >= 40:      # shortlist: at most 40 per file and tag
            continue
        byfile[(fn, tag)] = byfile.get((fn, tag), 0) + 1
        n = len(w)
        cp = poly.hit_counts(w)[0]
        cd = count_dist(w)
        ce = sign_enum.hit_counts(w)[0] if n <= 20 else None
        claimed = int(f["c"]) if "c" in f else (1 << (n - 3))
        ok = cp == cd == claimed and (ce is None or ce == cp)
        extra = ""
        if tag in ("EQ", "EQFEW") and n <= 20:
            extra = " forced=%d" % forced(w)
        nchk += 1
        mism += not ok
        print("%s %-5s n=%d claimed=%d poly=%d dist=%d enum=%s 8c-2^n=%d%s %s w=%s" % (
            "OK " if ok else "BAD", tag, n, claimed, cp, cd, ce, 8 * cp - 2 ** n, extra, fn.split("/")[-1], list(w)))
    print("checked %d shortlisted lists, mismatches %d, disproofs %d" % (
        nchk, mism, sum(1 for k in items if k[0] == "DISPROOF")))


if __name__ == "__main__":
    main()
