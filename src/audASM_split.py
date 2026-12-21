"""audASM_split -- Stage 1 of the assembly audit (auditor ASM).

Mechanical test of the case split used to assemble C-FINAL from K1..K6 exactly as
stated in memos/packet_final.md, plus an exact evaluation of the strict tail and of
inequality (9) for every test vector.  Written from the packet alone.

Every decision is an exact integer comparison (no floats, no surds):
  M = 2*sum w^2, S = a1+a2, d = a1-a2 (magnitudes sorted), "h" = sqrt(M) - S.
  h = 0        <=> S^2 = M
  a_i > h      <=> (a_i + S)^2 > M
  v >= p/q     <=> q*V >= p*h^2 = p*(M + S^2 - 2 S sqrt M)
               <=> sqrt(4 p^2 S^2 M) >= A,  A = p*(M+S^2) - q*V   (sign decided by squaring)
  strict hit   <=> y > 0 and y^2 > M
  |R| <= h     <=> (|R| + S)^2 <= M
  |R| > sqrtM - d  <=> (|R| + d)^2 > M
  |R| > sqrtM + d  <=> |R| > d and (|R| - d)^2 > M
  |R| > sqrtM + S  <=> |R| > S and (|R| - S)^2 > M      (= 2 sqrt2 - h in unit norm)

K1 is tested separately as an exact identity on every vector:
  8 * Pr(X > sqrt2) = Pr(|R|>h) + Pr(|R|>sqrt2-d0) + Pr(|R|>sqrt2+d0) + Pr(|R|>2sqrt2-h),
  where the left side is counted on the full cube by a counter that never forms R.

Run from the repo root:   python3 -m src.audASM_split [seed] [scale]
"""
import itertools
import math
import random
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction

import numpy as np

from src import enum as sign_enum

SAFE = 1 << 61


def sgn_surd(A, B2):
    """sign of sqrt(B2) - A for integers A and B2 >= 0."""
    if A < 0:
        return 1
    diff = B2 - A * A
    return (diff > 0) - (diff < 0)


def v_cmp(V, S, M, p, q):
    """sign of v - p/q where v = V / h^2, h = sqrt(M) - S > 0 (exact)."""
    A = p * (M + S * S) - q * V
    return sgn_surd(A, 4 * p * p * S * S * M)


def s_cmp(varR, S, M, p, q):
    """sign of s - p/q where s = h / sigma, sigma^2 = varR > 0 (exact)."""
    C = q * q * (M + S * S) - p * p * varR
    return -sgn_surd(C, 4 * q ** 4 * S * S * M)


def all_sums(ws):
    """numpy int64 array of all 2^k signed sums (exact while |sums| is small)."""
    sums = np.zeros(1, dtype=np.int64)
    for w in ws:
        sums = np.concatenate((sums + w, sums - w))
    return sums


def all_sums_py(ws):
    sums = [0]
    for w in ws:
        sums = [s + w for s in sums] + [s - w for s in sums]
    return sums


def analyse(w):
    """Return a dict with the exact classification and exact counts for integer vector w."""
    mags = sorted((abs(int(x)) for x in w if x != 0), reverse=True)
    assert mags, "zero vector is outside TARGET"
    nnz = len(mags)
    a = mags + [0] * (2 - nnz) if nnz < 2 else mags     # zero padding: a_2 = 0 for length 1
    a1, a2 = a[0], a[1]
    rest = a[2:]
    S, d = a1 + a2, a1 - a2
    N2 = sum(x * x for x in a)
    M = 2 * N2
    assert S * S <= M, "Cauchy-Schwarz violated?"
    hzero = (S * S == M)
    varR = sum(x * x for x in rest)
    out = {"nnz": nnz, "hzero": hzero, "varR0": varR == 0}
    # K1 side claim: Var R > 0  =>  h > 0
    assert not (varR > 0 and hzero), ("K1: VarR>0 but h=0", w)

    applicable = set()
    n = None
    flags = set()
    if varR == 0:
        applicable.add("K1z")
    if not hzero:
        big = [x for x in rest if (x + S) ** 2 > M]
        small = [x for x in rest if (x + S) ** 2 <= M]
        n = len(big)
        V = sum(x * x for x in small)
        c10 = v_cmp(V, S, M, 10, 1)
        c14 = v_cmp(V, S, M, 1, 4)
        if any(x > 0 and (x + S) ** 2 == M for x in rest):
            flags.add("a_i=h")
        if c10 == 0:
            flags.add("v=10")
        if c14 == 0:
            flags.add("v=1/4")
        if V == 0 and varR > 0:
            flags.add("v=0 (VarR>0)")
        # hypotheses of the components exactly as stated in the packet
        if n >= 3 or c10 >= 0:
            applicable.add("K2")
        if n == 0 and c14 <= 0:
            applicable.add("K3a")
        if n == 0 and c14 >= 0 and c10 <= 0:
            applicable.add("K3b")
        if n == 1 and c10 <= 0:
            applicable.add("K4")
        if n == 2 and c10 <= 0:
            applicable.add("K5")
        # K6 (only used inside K3; recorded to test the statement itself)
        if varR > 0:
            a3 = rest[0]
            cs_le_03 = 100 * a3 * a3 <= 9 * varR
            cs_le_0347 = 10 ** 6 * a3 * a3 <= 347 * 347 * varR
            if (cs_le_03 and s_cmp(varR, S, M, 3, 10) >= 0) or \
               ((not cs_le_03) and cs_le_0347 and s_cmp(varR, S, M, 7, 20) >= 0):
                applicable.add("K6")
        # primary assignment used in the assembly proof
        if varR == 0:
            primary = "K1z"
        elif n >= 3 or c10 >= 0:
            primary = "K2"
        elif n == 0 and c14 <= 0:
            primary = "K3a"
        elif n == 0:
            primary = "K3b"
        elif n == 1:
            primary = "K4"
        elif n == 2:
            primary = "K5"
        else:
            primary = None
    else:
        primary = "K1z"
        flags.add("h=0")
    assert primary is not None, ("UNASSIGNED", w)
    assert primary in applicable, ("primary outside stated range", w, primary, applicable)
    out.update(primary=primary, applicable=frozenset(applicable), n=n, flags=flags)

    # exact counts
    tot = sum(a)
    nR = 1 << len(rest)
    if (tot + S) ** 2 < SAFE and len(a) <= 22:
        Rs = all_sums(rest)
        R = np.abs(Rs)
        c0 = int(np.count_nonzero((R + S) ** 2 <= M))
        t1 = int(np.count_nonzero((R + d) ** 2 > M))
        t2 = int(np.count_nonzero((R > d) & ((R - d) ** 2 > M)))
        t3 = int(np.count_nonzero((R > S) & ((R - S) ** 2 > M)))
        # full cube, counted without the two-sided reduction (independent of c0,t1,t2,t3)
        y = all_sums(a)
        y2 = y * y
        strict = int(np.count_nonzero((y > 0) & (y2 > M)))
        incl = int(np.count_nonzero((y > 0) & (y2 >= M)))
    else:
        Rl = [abs(r) for r in all_sums_py(rest)]
        c0 = sum(1 for r in Rl if (r + S) ** 2 <= M)
        t1 = sum(1 for r in Rl if (r + d) ** 2 > M)
        t2 = sum(1 for r in Rl if r > d and (r - d) ** 2 > M)
        t3 = sum(1 for r in Rl if r > S and (r - S) ** 2 > M)
        ys = all_sums_py(a)
        strict = sum(1 for y in ys if y > 0 and y * y > M)
        incl = sum(1 for y in ys if y > 0 and y * y >= M)
    ncube = 4 * nR
    rM = math.isqrt(M)
    out.update(strict=strict, incl=incl, ncube=ncube,
               nine=(c0 >= t1 + t2 + t3), nine_eq=(c0 == t1 + t2 + t3),
               # K1:  8*strict/2^(r+2) = ((nR - c0) + t1 + t2 + t3)/nR
               k1_identity=(2 * strict == (nR - c0) + t1 + t2 + t3),
               sqM=(rM * rM == M))
    return out


# ---------------------------------------------------------------- vector families
def fam_random(rng, count):
    for _ in range(count):
        L = rng.randint(1, 12)
        hi = rng.choice((2, 3, 5, 10, 30, 100, 1000, 10 ** 4))
        while True:
            w = [rng.randint(-hi, hi) for _ in range(L)]
            if any(w):
                break
        yield w


def fam_two_big(rng, count):
    """two dominant weights, residual of mixed sizes so that n in 0..5 and v ranges widely."""
    for _ in range(count):
        a1 = rng.randint(20, 2000)
        a2 = rng.randint(max(1, a1 // 4), a1)
        k = rng.randint(1, 11)
        scale = rng.choice((1, 2, 3, 5, 8, 13, 21, 34, 55, 89))
        rest = [rng.randint(0, min(a2, scale * rng.choice((1, 1, 1, 2, 4)))) for _ in range(k)]
        w = [a1, a2] + rest
        rng.shuffle(w)
        yield [x * rng.choice((1, -1)) for x in w]


def solve_pair(h, rest, dmax):
    """all (a1,a2) with a1>=a2>=max(rest), sqrt(2*sum sq) = a1+a2+h exactly (so 'h' is the true h):
    (a1+a2+h)^2 = 2a1^2+2a2^2+2Q'  <=>  d^2 + 2*sum(rest^2) - h^2 = 2*S*h."""
    Q = 2 * sum(x * x for x in rest) - h * h
    top = max(rest) if rest else 0
    for d in range(0, dmax + 1):
        num = d * d + Q
        if num <= 0 or num % (2 * h):
            continue
        S = num // (2 * h)
        if S < d or (S - d) % 2:
            continue
        a2 = (S - d) // 2
        if a2 < top or a2 == 0:
            continue
        yield [(S + d) // 2, a2] + list(rest)


def fam_exact_h(rng, count):
    """integer vectors with sqrt(2N2) an integer, residuals built around the true h:
    copies of h (a_i = h), V = 10 h^2 (v = 10), V = h^2/4 (v = 1/4), big ones above h."""
    made = 0

    def small_sets(h):
        yield [h] * 10                                         # v = 10
        if h % 5 == 0:
            u = h // 5
            yield [h] * 9 + [4 * u, 3 * u]                     # v = 10
            yield [h] * 8 + [4 * u, 3 * u, 4 * u, 3 * u]       # v = 10
        if h % 2 == 0:
            yield [h // 2]                                     # v = 1/4
            yield [h // 2] * 4                                 # v = 1
            if h % 4 == 0:
                yield [h // 4] * 4                             # v = 1/4
            if h % 10 == 0:
                yield [4 * h // 10, 3 * h // 10]               # v = 1/4
        for k in (1, 2, 3, 4):
            yield [h] * k                                      # a_i = h, v = k
        yield []                                               # v = 0
        yield [h, h - 1] if h > 1 else [h]

    hs = list(range(1, 41)) + [48, 64, 96, 100, 128]
    for h in hs:
        for small in small_sets(h):
            bigsets = [[]]
            for nb in (1, 2, 3, 4):
                for _ in range(3):
                    bigsets.append(sorted((h + rng.randint(1, 6 * h + 3) for _ in range(nb)), reverse=True))
            for bigs in bigsets:
                rest = sorted(bigs + small, reverse=True)
                if len(rest) > 14 or not rest:
                    continue
                sols = list(solve_pair(h, rest, 40 * h + 400))
                rng.shuffle(sols)
                for w in sols[:6]:
                    yield w
                    made += 1
                    if made >= count:
                        return


def fam_square_random(rng, count):
    """random residual, then a pair making sqrt(2N2) an integer (sums can hit endpoints exactly)."""
    made = 0
    while made < count:
        h = rng.randint(1, 30)
        k = rng.randint(1, 8)
        rest = sorted((rng.randint(0, 3 * h) for _ in range(k)), reverse=True)
        sols = list(solve_pair(h, rest, 300))
        if not sols:
            continue
        yield rng.choice(sols)
        made += 1


SHARP = [(1, 1, 1), (15, 15, 5, 2), (7, 7, 3, 3, 3, 1), (313, 217, 104, 32, 32), (1, 1)]


def fam_boundary(rng):
    # lengths 1, 2, 3 exhaustively over -6..6 (zeros allowed inside)
    for L in (1, 2, 3):
        for w in itertools.product(range(-6, 7), repeat=L):
            if any(w):
                yield list(w)
    # length 4 nonneg sorted up to 9
    for w in itertools.combinations_with_replacement(range(0, 10), 4):
        if any(w):
            yield list(w)
    # all-equal, with and without zero padding
    for L in range(1, 17):
        for k in (1, 2, 7):
            yield [k] * L
            yield [k] * L + [0, 0]
    # h = 0: two equal weights (plus zeros), signs arbitrary
    for k in (1, 2, 3, 1000):
        yield [k, k]
        yield [k, -k]
        yield [-k, -k, 0]
        yield [0, k, 0, k, 0]
    # sharp examples, scaled and with zero padding
    for w in SHARP:
        for K in (1, 2, 3, 10):
            yield [K * x for x in w]
            yield [K * x for x in w] + [0]


def fam_perturb(rng, count):
    """neighbourhoods of the sharp examples: scale K, perturb every coordinate by -1/0/+1 (or more)."""
    out = 0
    for w in SHARP:
        for K in (1, 2, 5, 10, 100, 1000, 10 ** 6):
            L = len(w)
            for delta in itertools.product((-1, 0, 1), repeat=L):
                v = [K * x + e for x, e in zip(w, delta)]
                if any(v):
                    yield v
                    out += 1
            for _ in range(60):
                v = [K * x + rng.randint(-3, 3) for x in w] + [rng.randint(0, 3) for _ in range(rng.randint(0, 3))]
                if any(v):
                    yield v
                    out += 1
    # equal blocks  (k,..,k, 1,..,1)
    for k in range(1, 12):
        for p in range(1, 7):
            for q in range(0, 9):
                yield [k] * p + [1] * q
                out += 1
    while out < count:
        w = list(rng.choice(SHARP))
        K = rng.choice((3, 7, 20, 50, 333))
        v = [K * x + rng.randint(-2, 2) for x in w]
        v += [rng.randint(0, K) for _ in range(rng.randint(0, 4))]
        if any(v):
            yield v
            out += 1


# ---------------------------------------------------------------- driver
def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    scale = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    rng = random.Random(seed)
    t0 = time.time()
    fams = [
        ("A random (len 1..12, mixed ranges, zeros, signs)", fam_random(rng, int(150000 * scale))),
        ("B two-big + mixed residual", fam_two_big(rng, int(120000 * scale))),
        ("C boundary (len<=3 exhaustive, len 4 sorted, all-equal, h=0, sharp)", fam_boundary(rng)),
        ("D exact-h constructions (a_i=h, v=10, v=1/4, sqrt(2N2) integer)", fam_exact_h(rng, int(25000 * scale))),
        ("E random with sqrt(2N2) integer", fam_square_random(rng, int(30000 * scale))),
        ("F perturbations of sharp examples", fam_perturb(rng, int(30000 * scale))),
    ]
    print(f"audASM_split seed={seed} scale={scale}")
    grand = Counter()
    bycase = defaultdict(lambda: {"count": 0, "max": Fraction(0), "eq": 0, "eqex": [], "nine_eq": 0})
    overlaps = Counter()
    flagcount = Counter()
    flagcase = Counter()
    nnzcase = Counter()
    failures = []
    crosschecked = 0
    k1_tested = 0
    eight = Fraction(1, 8)
    for name, gen in fams:
        cnt = 0
        fcase = Counter()
        for w in gen:
            r = analyse(w)
            cnt += 1
            p = r["primary"]
            fcase[p] += 1
            nnzcase[(p, min(r["nnz"], 6))] += 1
            tail = Fraction(r["strict"], r["ncube"])
            b = bycase[p]
            b["count"] += 1
            if tail > b["max"]:
                b["max"] = tail
            if tail == eight:
                b["eq"] += 1
                if len(b["eqex"]) < 4:
                    key = sorted((abs(x) for x in w if x), reverse=True)
                    if key not in b["eqex"]:
                        b["eqex"].append(key)
            if r["nine_eq"]:
                b["nine_eq"] += 1
            overlaps[tuple(sorted(r["applicable"] - {"K6"}))] += 1
            for f in r["flags"]:
                flagcount[f] += 1
                flagcase[(f, p)] += 1
            if r["sqM"]:
                flagcount["sqrt(2N2) integer"] += 1
            if r["incl"] != r["strict"]:
                flagcount["inclusive != strict"] += 1
                if 8 * r["incl"] > r["ncube"]:
                    flagcount["inclusive tail > 1/8"] += 1
            if "K6" in r["applicable"]:
                flagcount["K6 hypothesis holds"] += 1
                if not r["nine"]:
                    failures.append(("K6 statement fails", w))
            # the checks
            if tail > eight:
                failures.append(("TAIL > 1/8", w, str(tail), p))
            k1_tested += 1
            if not r["k1_identity"]:
                failures.append(("K1 identity fails", w))
            if r["nine"] != (tail <= eight):
                failures.append(("K1 iff fails", w))
            if not r["nine"]:
                failures.append(("(9) fails", w, p))
            if r["varR0"] and r["strict"] != 0:
                failures.append(("VarR=0 but strict tail > 0", w))
            # cross-check own counter against src/enum.py on a sample of short vectors
            if cnt % 40 == 0 and len(w) <= 11:
                st, inc, total = sign_enum.hit_counts(w)
                crosschecked += 1
                if Fraction(st, total) != tail or Fraction(inc, total) != Fraction(r["incl"], r["ncube"]):
                    failures.append(("counter mismatch vs src.enum", w))
        grand[name] = cnt
        print(f"family {name}: {cnt} vectors; primary cases {dict(sorted(fcase.items()))}; t={time.time()-t0:.1f}s")
        sys.stdout.flush()
    total = sum(grand.values())
    print(f"\nTOTAL vectors: {total}")
    print("\nprimary case     count      max tail   #tail=1/8   #(9) with equality   examples with tail = 1/8")
    for p in ("K1z", "K2", "K3a", "K3b", "K4", "K5"):
        b = bycase[p]
        print(f"  {p:5s} {b['count']:12d} {str(b['max']):>12s} {b['eq']:10d} {b['nine_eq']:10d}   {b['eqex']}")
    print("\nprimary case x number of nonzero coefficients (6 = six or more):")
    for k, c in sorted(nnzcase.items()):
        print(f"  {k}: {c}")
    print("\nsets of components whose stated hypotheses hold (K6 omitted), with multiplicity:")
    for k, c in sorted(overlaps.items(), key=lambda kv: -kv[1]):
        print(f"  {k}: {c}")
    print("\nboundary flags hit (count):")
    for k, c in sorted(flagcount.items()):
        print(f"  {k}: {c}")
    print("\nboundary flag x primary case:")
    for k, c in sorted(flagcase.items()):
        print(f"  {k}: {c}")
    print(f"\nK1 identity 8*Pr(X>sqrt2) = sum of four two-sided strict tails: tested on {k1_tested} vectors")
    print(f"cross-checked own cube counter against src.enum.hit_counts: {crosschecked} vectors")
    print("unassigned vectors: 0 (assert)   primary-outside-stated-range: 0 (assert)")
    print(f"FAILURES: {len(failures)}")
    for f in failures[:50]:
        print("  ", f)
    print(f"wall {time.time()-t0:.1f}s")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
