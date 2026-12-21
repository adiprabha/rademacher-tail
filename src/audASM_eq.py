"""audASM_eq -- Stage 2/3 follow-up checks of the assembly audit (auditor ASM).  Exact integers only.

Parts
 A  recount of the sharpness examples of memos/external_round4.md Section 1 (lines 35-37) and of the packet,
    including the document's descriptions of the winning patterns.
 B  equality statistics: for the vector families of src.audASM_split (same seed), classify every vector with
    exact tail 1/8 by case, by (n, v >= 10) and by "centre empty" (Pr(|R| <= h) = 0); plus the registry's
    example (160,158,18,1^15) (C-0064) which has n = 1 and v >= 10.
 C  K6 as stated in the packet AND in the closed-tail form audited by G3a/G3b
    (Pr(|Z|>=s)+Pr(|Z|>=z)+Pr(|Z|>=y)+Pr(|Z|>=w) <= 1, i.e. inclusive tail <= 1/8 when h > 0):
    targeted integer vectors with n = 0, 9..14 residual steps, sqrt(2N2) an integer (atoms can sit exactly
    on thresholds); hypotheses decided exactly.

Run from the repo root:   python3 -m src.audASM_eq [seed]
"""
import itertools
import math
import random
import sys
import time
from collections import Counter
from fractions import Fraction

import numpy as np

from src import audASM_split as SP
from src import enum as sign_enum


def counts(w):
    """exact (strict, inclusive, cube, c0, tails, nR) for integer w; own numpy counter (int64 guarded)."""
    mags = sorted((abs(int(x)) for x in w if x != 0), reverse=True)
    a = mags + [0] * (2 - len(mags)) if len(mags) < 2 else mags
    S, d = a[0] + a[1], a[0] - a[1]
    M = 2 * sum(x * x for x in a)
    assert (sum(a) + S) ** 2 < SP.SAFE
    Rs = SP.all_sums(a[2:])
    R = np.abs(Rs)
    c0 = int(np.count_nonzero((R + S) ** 2 <= M))
    t = int(np.count_nonzero((R + d) ** 2 > M)) + int(np.count_nonzero((R > d) & ((R - d) ** 2 > M))) \
        + int(np.count_nonzero((R > S) & ((R - S) ** 2 > M)))
    # closed versions of the four tails (for part C)
    c_open = int(np.count_nonzero((R + S) ** 2 < M))                       # |R| < h
    tc = int(np.count_nonzero((R + d) ** 2 >= M)) + int(np.count_nonzero((R >= d) & ((R - d) ** 2 >= M))) \
        + int(np.count_nonzero((R >= S) & ((R - S) ** 2 >= M)))
    y = SP.all_sums(a)
    y2 = y * y
    strict = int(np.count_nonzero((y > 0) & (y2 > M)))
    incl = int(np.count_nonzero((y > 0) & (y2 >= M)))
    return dict(strict=strict, incl=incl, cube=len(y), c0=c0, tails=t, nR=len(Rs),
                closed4=(len(Rs) - c_open) + tc, S=S, d=d, M=M, a=a)


def part_A():
    print("== A. sharpness examples, exact recount ==")
    ok = True
    for w in [(1, 1, 1), (15, 15, 5, 2), (7, 7, 3, 3, 3, 1), (313, 217, 104, 32, 32), (1, 1), (2, 2, 1, 1, 1),
              (10, 10, 3, 3, 3), (160, 158, 18) + (1,) * 15]:
        r = SP.analyse(list(w))
        c = counts(w)
        st, inc, tot = sign_enum.hit_counts(w) if len(w) <= 12 else (c["strict"], c["incl"], c["cube"])
        assert (st, inc, tot) == (c["strict"], c["incl"], c["cube"])
        M = c["M"]
        rM = math.isqrt(M)
        print(f" {w if len(w) < 9 else '(160,158,18,1^15)'}: 2N2={M} isqrt={rM} square={rM*rM==M}  strict={st}/{tot}={Fraction(st,tot)}"
              f"  inclusive={Fraction(inc,tot)}  case={r['primary']} n={r['n']} flags={sorted(r['flags'])}"
              f"  centre={c['c0']}/{c['nR']} three-tails={c['tails']}/{c['nR']}")
    # document line 35: (15,15,5,2): winners are exactly the patterns with both 15s positive and the 5 positive
    w = (15, 15, 5, 2)
    M = 2 * sum(x * x for x in w)
    win = [e for e in itertools.product((1, -1), repeat=4)
           if sum(x * s for x, s in zip(w, e)) > 0 and sum(x * s for x, s in zip(w, e)) ** 2 > M]
    desc = [e for e in itertools.product((1, -1), repeat=4) if e[0] == e[1] == e[2] == 1]
    print("  (15,15,5,2): winners == {both 15s +, 5 +}:", sorted(win) == sorted(desc), len(win), "of 16; 30^2<958<31^2:", 900 < M < 961)
    ok &= sorted(win) == sorted(desc)
    # document line 37: (7,7,3,3,3,1): wins iff sum of negative weights <= 4; counts 1,1,3,3 for sums 0,1,3,4
    w = (7, 7, 3, 3, 3, 1)
    M = 2 * sum(x * x for x in w)
    byneg = Counter()
    agree = True
    for e in itertools.product((1, -1), repeat=6):
        y = sum(x * s for x, s in zip(w, e))
        neg = sum(x for x, s in zip(w, e) if s < 0)
        wins = y > 0 and y * y > M
        agree &= (wins == (neg <= 4))
        if wins:
            byneg[neg] += 1
    print("  (7,7,3,3,3,1): 15^2<252<16^2:", 225 < M < 256, " wins iff negative sum <= 4:", agree,
          " winners by negative sum:", dict(sorted(byneg.items())), "total", sum(byneg.values()), "of 64")
    ok &= agree and dict(byneg) == {0: 1, 1: 1, 3: 3, 4: 3}
    # two equal weights: hit the threshold, never exceed it
    st, inc, tot = sign_enum.hit_counts((1, 1))
    print("  (1,1): strict", st, "inclusive", inc, "of", tot)
    ok &= (st, inc, tot) == (0, 1, 4)
    print("  part A all as stated:", ok)
    return ok


def part_B(seed):
    print("\n== B. equality statistics on the Stage-1 families (same generators, same seed) ==")
    rng = random.Random(seed)
    fams = [SP.fam_random(rng, 150000), SP.fam_two_big(rng, 120000), SP.fam_boundary(rng),
            SP.fam_exact_h(rng, 25000), SP.fam_square_random(rng, 30000), SP.fam_perturb(rng, 30000)]
    eq = Counter()
    ex = {}
    total = 0
    for gen in fams:
        for w in gen:
            total += 1
            r = SP.analyse(w)
            if 8 * r["strict"] != r["ncube"]:
                continue
            c = counts(w)
            if r["primary"] == "K2":
                sub = "n>=3" if r["n"] >= 3 else f"n={r['n']},v>=10"
            else:
                sub = f"n={r['n']}"
            key = (r["primary"], sub, "centre empty" if c["c0"] == 0 else "centre NONEMPTY")
            eq[key] += 1
            if key not in ex:
                ex[key] = sorted((abs(x) for x in w if x), reverse=True)
    print(f" vectors: {total}; equality cases (tail exactly 1/8): {sum(eq.values())}")
    for k, c in sorted(eq.items()):
        print(f"  {k}: {c}   e.g. {ex[k]}")
    nonempty = sum(c for k, c in eq.items() if k[2] != "centre empty")
    print(" equality cases with nonempty centre:", nonempty)
    return eq


def part_C(seed, count):
    print("\n== C. K6: packet form (strict four-tail sum <= 1) and audited closed form, exact ==")
    rng = random.Random(seed + 1)
    made = 0
    stats = Counter()
    worst_closed = Fraction(0)
    worst_vec = None
    fails = []
    t0 = time.time()
    tries = 0
    while made < count and tries < 400 * count:
        tries += 1
        k = rng.randint(9, 14)
        u = rng.randint(2, 12)
        style = rng.randint(0, 3)
        if style == 0:
            rest = [u] * k
        elif style == 1:
            rest = [u] * (k - 2) + [max(1, u - 1)] * 2
        elif style == 2:
            rest = [rng.randint(max(1, u - 2), u) for _ in range(k)]
        else:
            rest = [u] * (k - 3) + [rng.randint(0, u) for _ in range(3)]
        rest.sort(reverse=True)
        varR = sum(x * x for x in rest)
        sig = math.sqrt(varR)
        h = rng.randint(max(rest[0], int(0.28 * sig)), int(2.2 * sig) + 1)
        sols = list(SP.solve_pair(h, rest, 6 * h + 40))
        if not sols:
            continue
        w = rng.choice(sols)
        a = w
        S = a[0] + a[1]
        M = 2 * sum(x * x for x in a)
        a3 = rest[0]
        le03 = 100 * a3 * a3 <= 9 * varR
        le0347 = 10 ** 6 * a3 * a3 <= 347 * 347 * varR
        dom = None
        if le03 and SP.s_cmp(varR, S, M, 3, 10) >= 0:
            dom = "6.1"
        elif (not le03) and le0347 and SP.s_cmp(varR, S, M, 7, 20) >= 0:
            dom = "6.2"
        if dom is None:
            stats["outside K6 domain (skipped)"] += 1
            continue
        made += 1
        c = counts(w)
        stats[f"in domain {dom}"] += 1
        assert all((x + S) ** 2 <= M for x in rest), "K6 domain should force n = 0"
        strict4 = (c["nR"] - c["c0"]) + c["tails"]
        if strict4 > c["nR"]:
            fails.append(("K6 packet form fails", w))
        if c["closed4"] > c["nR"]:
            fails.append(("K6 closed form fails", w))
        if c["closed4"] != strict4:
            stats["closed sum differs from strict sum (atom on a threshold)"] += 1
        # identity: closed four-tail sum = 8 * inclusive tail (h > 0)
        if c["closed4"] * c["cube"] != 8 * c["incl"] * c["nR"]:
            fails.append(("closed identity fails", w))
        f = Fraction(c["closed4"], c["nR"])
        if f > worst_closed:
            worst_closed, worst_vec = f, w
    print(f" vectors in K6's domain: {made} ({dict(stats)}); wall {time.time()-t0:.1f}s")
    print(f" largest closed four-tail sum: {worst_closed} = {float(worst_closed):.6f} at {worst_vec}")
    # G3a's reported extremal example (2,2,1^10): closed four-tail sum 499/512, Pr(S>=6)=499/4096, strict 99/2048
    c = counts((2, 2) + (1,) * 10)
    print(f" (2,2,1^10): closed four-tail sum {Fraction(c['closed4'], c['nR'])}, inclusive tail {Fraction(c['incl'], c['cube'])},"
          f" strict tail {Fraction(c['strict'], c['cube'])}")
    print(" K6 failures:", len(fails), fails[:5])
    return fails


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    okA = part_A()
    eq = part_B(seed)
    fails = part_C(seed, 6000)
    bad = (not okA) or bool(fails)
    print("\nRESULT:", "FAIL" if bad else "all checks consistent")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
