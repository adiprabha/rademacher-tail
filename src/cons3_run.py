"""Phase 3 constructions campaigns.  Drives the C counter src/c/cons3_enum.c
(cross-checked by src.cons3_ctest) with generated prefixes.  Exact integers.

  python3 -m src.cons3_run <campaign> OUTFILE

Every list evaluated = prefix ++ (nonincreasing multiset from V, length in
[lmin, lmax]).  A campaign is a list of jobs (prefix generator, V, lmin, lmax).
Output: per-job SUMMARY (lists, disproofs, equality count), EQ samples, top
near misses (ratio c / 2^(n-3) < 1)."""
import hashlib
import itertools
import os
import subprocess
import sys

SRC = os.path.join("src", "c", "cons3_enum.c")
BIN = "/tmp/claude-0/s/575874993120/scratchpad/cons3_enum_bin3"


def build():
    if not os.path.exists(BIN) or os.path.getmtime(BIN) < os.path.getmtime(SRC):
        subprocess.check_call(["gcc", "-O2", "-o", BIN, SRC, "-lm"])
    return hashlib.sha256(open(SRC, "rb").read()).hexdigest()


def tails(vals, lmin, lmax):
    vals = sorted(vals, reverse=True)
    for l in range(lmin, lmax + 1):
        yield from itertools.combinations_with_replacement(vals, l)


def box(center, rad):
    """all sorted perturbations center_i + delta_i, |delta_i| <= rad, entries >= 1 (deduped)."""
    seen = set()
    for dl in itertools.product(range(-rad, rad + 1), repeat=len(center)):
        v = tuple(sorted((c + d for c, d in zip(center, dl)), reverse=True))
        if v[-1] >= 1 and v not in seen:
            seen.add(v)
            yield v


R = lambda a, b: list(range(a, b + 1))

CAMPAIGNS = {
    # ---- task 3: exhaustive sorted lists (no prefix) ----
    "exh24": [([()], R(1, 24), 1, 13)],
    "exh40": [([()], R(1, 40), 1, 9)],
    "exh60": [([()], R(1, 60), 1, 7)],
    "exh16": [([()], R(1, 16), 1, 16)],
    "exhsmall": [([()], R(1, 12), 1, 20), ([()], R(1, 8), 1, 28), ([()], R(1, 4), 1, 50)],
    # ---- task 1 (ii)/(iii)/(i): arbitrary heads of size 2..3 (values 1..H) over tail libraries ----
    "heads23": [(lambda: tails([1, 2, 3], 0, 20), R(1, 160), 2, 3),
                (lambda: tails([1, 2, 3, 4, 5], 0, 11), R(1, 100), 2, 3),
                (lambda: tails([2, 3], 0, 24), R(1, 160), 2, 3),
                (lambda: tails([1, 2], 21, 32), R(1, 120), 2, 3)],
    # heads of size 4..5 (values 1..H) over small tail libraries
    "heads45": [(lambda: tails([1, 2, 3], 0, 10), R(1, 48), 4, 5),
                (lambda: tails([1, 2, 3, 4, 5, 6], 0, 5), R(1, 40), 4, 5)],
    # ---- task 1 multiscale: dominant triple/pair near K*(pattern) +- delta, plus 0..2 medium
    #      weights (enumerated in V) and a small tail in the prefix ----
    "multiscale": [],
    # ---- task 2: atoms at the threshold, scaled by K, perturbed, + small tails ----
    "atoms": [],
}

for K in (30, 60, 120):
    smalls = [t for t in tails([1, 2, 3], 0, 8)]
    # subcube type: three dominant ~K
    CAMPAIGNS["multiscale"].append(
        (lambda K=K, smalls=smalls: (h + t for h in box((K, K, K), 4) for t in smalls),
         R(4, K // 2), 0, 2))
    # fixed=2 type: two dominant ~K (a = b and a != b), medium weights
    CAMPAIGNS["multiscale"].append(
        (lambda K=K, smalls=smalls: (h + t for h in box((K, K), 6) for t in smalls),
         R(4, K), 0, 2))
    # arc (x, y, y), x < 4y: x = K*r for r in {3/2, 2, 5/2, 3}, y = K
    CAMPAIGNS["multiscale"].append(
        (lambda K=K, smalls=smalls: (h + t for x in (3 * K // 2, 2 * K, 5 * K // 2, 3 * K)
                                     for h in box((x, K, K), 3) for t in smalls),
         R(4, K // 2), 0, 1))

for K in (10, 20):
    for pat, rad, V, lo, hi in [((2, 1, 1, 1, 1), 2, R(1, 8), 0, 6),
                                ((1, 1), 4, R(1, 6), 3, 8),
                                ((2, 2, 2, 2, 1, 1), 1, R(1, 6), 0, 6),
                                ((3, 2, 1, 1, 1, 1, 1, 1), 1, R(1, 4), 0, 5),
                                ((1,) * 8, 1, R(1, 5), 0, 5)]:
        CAMPAIGNS["atoms"].append(
            (lambda K=K, pat=pat, rad=rad: box(tuple(K * p for p in pat), rad), V, lo, hi))


# ---- task 4: two-step parametrisation; residual r scaled by s, all head pairs a >= b in 1..A
#      (each integer vector (a, b, s*r) is one rational point (h, d) of the E plane, mesh 1/s) ----
RESID = [(3,) * 5 + (2,), (4,) * 5 + (3,), (5,) * 5 + (3,), (5,) * 5 + (4,), (6,) * 5 + (4,), (6,) * 5 + (5,),
         (7,) * 5 + (5,), (7,) * 5 + (6,), (8,) * 5 + (7,), (7, 7, 7, 7, 6, 5), (1,) * 13, (5,) * 5 + (4, 1),
         (6,) * 5 + (5, 1), (1,) * 7, (1,) * 11, (1,) * 23, (2, 1, 1, 1), (2, 2, 1, 1, 1), (3, 2, 2, 1, 1, 1, 1),
         (2,) * 6 + (1,) * 5, (3, 3, 2, 2, 2, 1, 1, 1), (4, 3, 3, 3, 2, 2, 1)]
CAMPAIGNS["epairs"] = []
for sc in range(1, 17):
    for r in RESID:
        A = min(3 * sc * sum(r), 2400)
        CAMPAIGNS["epairs"].append(([tuple(sc * x for x in r)], R(1, A), 2, 2))

CAMPAIGNS["blocks4"] = [
    (lambda: (c for c in itertools.combinations(range(30, 1, -1), 4)), [1, 2, 3], 0, 16),
    (lambda: (tuple(x for v, k in zip(c, ks) for x in [v] * k)
              for c in itertools.combinations(range(16, 1, -1), 4)
              for ks in itertools.product((1, 2), repeat=4)), [1, 2, 3], 0, 12),
    (lambda: (c for c in itertools.combinations(range(40, 3, -1), 4)), [2, 3], 0, 20)]

CAMPAIGNS["atoms2"] = [
    (lambda: box((24, 12, 12, 12, 12), 3), R(1, 6), 0, 7),
    (lambda: box((8,) * 8, 2), R(1, 4), 0, 6),
    (lambda: box((24, 24, 24, 24, 12, 12), 2), R(1, 5), 0, 6),
    (lambda: box((36, 24, 12, 12, 12, 12, 12, 12), 1), R(1, 4), 0, 6),
    (lambda: box((12, 12), 6), R(1, 4), 2, 12)]


def main():
    name, outp = sys.argv[1], sys.argv[2]
    sha = build()
    tot = {"lists": 0, "disproofs": 0, "equality": 0}
    near = []
    with open(outp, "w") as out:
        out.write("campaign %s  C source sha256 %s\n" % (name, sha))
        for ji, (gen, V, lo, hi) in enumerate(CAMPAIGNS[name]):
            pres = list(gen()) if callable(gen) else gen
            p = subprocess.Popen([BIN, ",".join(map(str, V)), str(lo), str(hi), "8"],
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            data = "\n".join(" ".join(map(str, x)) for x in pres) + "\n"
            res, _ = p.communicate(data)
            assert p.returncode == 0, "C counter failed on job %d (rc %s)" % (ji, p.returncode)
            head = "job %d: %d prefixes (len %s..%s), V=%s..%s (%d values), tail len %d..%d" % (
                ji, len(pres), min(map(len, pres)), max(map(len, pres)), min(V), max(V), len(V), lo, hi)
            out.write(head + "\n" + res)
            for line in res.splitlines():
                if line.startswith("SUMMARY"):
                    f = dict(x.split("=") for x in line.split()[1:])
                    for k in tot:
                        tot[k] += int(f[k])
                    print(head, line, flush=True)
                if line.startswith("FORCED") or line.startswith("EQFEW"):
                    print(line, flush=True)
                if line.startswith("DISPROOF"):
                    print(line, flush=True)
                if line.startswith("NEAR"):
                    near.append(line)
        out.write("TOTAL %s\n" % tot)
    print("TOTAL", tot)
    key = lambda l: -float(l.split("ratio=")[1].split()[0])
    for l in sorted(near, key=key)[:8]:
        print(l)


if __name__ == "__main__":
    main()
