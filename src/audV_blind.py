"""Auditor V, Task 4c(B,C), Step A (blind): exact checks of (C1)-(C3) and an
exact falsifier for statement (B) on integer vectors with lattice-unimodal residual.

Run: python3 -m src.runlog --range "..." -- python3 -m src.audV_blind [part]
All arithmetic exact (Fractions / integers; sqrt thresholds by integer squares).
"""
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd, isqrt

from src import poly
from src import enum as sign_enum


# ---------- generic exact law tools ----------
def law_of_signs(weights):
    """dict value -> count for sum of +-w (integer weights)."""
    c = poly.subset_counts([abs(int(w)) for w in weights])
    W = len(c) - 1
    return {W - 2 * j: cj for j, cj in enumerate(c) if cj}


def lattice_unimodal(law):
    """law: dict value(Fraction or int) -> mass (>0). Symmetric required.
    Returns (ok, delta). Grid = coarsest symmetric grid containing supp
    (any finer grid only adds zero-mass interior points)."""
    pts = sorted(law)
    if any(law.get(-x) != law[x] for x in pts):
        return False, None
    if len(pts) == 1:
        return True, None
    diffs = [pts[i + 1] - pts[i] for i in range(len(pts) - 1)]
    # spacing 2*delta = gcd of differences (rational gcd)
    den = 1
    for d in diffs + pts:
        den = den * F(d).denominator // gcd(den, F(d).denominator)
    g = 0
    for d in diffs:
        g = gcd(g, int(d * den))
    two_delta = F(g, den)
    delta = two_delta / 2
    # centered grid: points must be delta*(odd) or delta*(even)
    ks = [F(x) / delta for x in pts]
    if any(k.denominator != 1 for k in ks):
        return False, delta
    par = {int(k) % 2 for k in ks}
    if len(par) != 1:
        return False, delta
    mx = pts[-1]
    grid = []
    x = mx
    while x >= 0:
        grid.append(x)
        x -= two_delta
    prev = None
    for x in reversed(grid):  # from centre outward
        m = law.get(x, 0)
        if prev is not None and m > prev:
            return False, delta
        prev = m
    return True, delta


def four_tail(law, a2, b2, total_sq):
    """For law of scaled residual R (values v, masses), weights a,b given via squares
    is awkward; we use integer a,b instead (see four_tail_int)."""
    raise NotImplementedError


def tail_gt(law, c, S2):
    """Pr(R + c > sqrt(S2)) exactly, c rational, S2 = 2*sum w^2 (rational>=0):
    condition y=R+c >0 and y^2 > S2."""
    tot = sum(law.values())
    hit = sum(m for v, m in law.items() if v + c > 0 and (v + c) ** 2 > S2)
    return F(hit) / tot


def prX(law, a, b, S2):
    """Pr(a e1 + b e2 + R > sqrt(S2)) exactly."""
    return sum(tail_gt(law, s1 * a + s2 * b, S2) for s1 in (1, -1) for s2 in (1, -1)) / 4


# ---------- (C) ----------
def part_C():
    print("== (C1) a=b=1/sqrt(2627), sqrt(2627)R uniform on {+-15,+-45,+-75}")
    law = {v: 1 for v in (-75, -45, -15, 15, 45, 75)}
    tot = sum(law.values())
    var = F(sum(m * v * v for v, m in law.items()), tot)
    print(" var(scaled R) =", var, " 1+1+var =", 2 + var, " (need 2627)")
    print(" symmetric/lattice-unimodal:", lattice_unimodal(law))
    S2 = 2 * 2627  # sqrt2 * sqrt2627 squared
    # thresholds t_i = sqrt(S2) - c, c in {2,0,0,-2}; Pr(R>t) via R + c > sqrt(S2)
    qs = [tail_gt(law, c, S2) for c in (2, 0, 0, -2)]
    print(" one-sided q1..q4 =", qs, " sum =", sum(qs), " >1/2:", sum(qs) > F(1, 2))
    # Pr(R<=h) vs sum_{i=2..4} Pr(|R|>t_i); |R|>t <=> R>t or -R>t; symmetric -> 2q
    P_le_h = 1 - qs[0]
    rhs = 2 * (qs[1] + qs[2] + qs[3])
    print(" Pr(R<=h) =", P_le_h, " sum_{2..4} Pr(|R|>t_i) =", rhs, " strict <:", P_le_h < rhs)
    print(" weak q1+2q2+2q3+2q4 =", qs[0] + rhs)
    print(" Pr(X>sqrt2) =", prX(law, 1, 1, S2), " >1/8:", prX(law, 1, 1, S2) > F(1, 8))
    # integer check of thresholds: 70 < h*sqrt2627 < 71 etc.
    print(" isqrt(5254) =", isqrt(5254), "(so sqrt5254 in (72,73), h_scaled in (70,71))")
    print(" mass dyadic? masses 1/6 -> not a Rademacher law")

    print("== (C2) weights 1,1; R: 3/10 at 0 + 7/10 uniform on {-10,-8,..,10}")
    law = {}
    law[0] = F(3, 10)
    for v in range(-10, 11, 2):
        law[v] = law.get(v, 0) + F(7, 110)
    tot = sum(law.values())
    assert tot == 1
    var = sum(m * v * v for v, m in law.items())
    print(" masses:", {v: str(m) for v, m in sorted(law.items())})
    print(" var =", var, " total 1+1+var =", 2 + var)
    print(" lattice-unimodal:", lattice_unimodal(law), " (delta=1=b)")
    S2 = 2 * (2 + var)
    qs = [tail_gt(law, c, S2) for c in (2, 0, 0, -2)]
    print(" q1..q4 =", [str(q) for q in qs], " sum =", sum(qs), " >1/2:", sum(qs) > F(1, 2))
    print(" weak q1+2(q2+q3+q4) =", qs[0] + 2 * (qs[1] + qs[2] + qs[3]))
    p = prX(law, 1, 1, S2)
    print(" Pr(X>sqrt2) =", p, " >1/8:", p > F(1, 8))
    print(" sigma/20 bound: delta<=sigma/20 <=> 400*delta^2 <= var:", 400 <= var)

    print("== (C3)")
    for w in ([3, 1], [3, 1, 1]):
        L = law_of_signs(w)
        print(" weights", w, "law", sorted(L.items()), "lattice-unimodal:", lattice_unimodal(L))
        seq = [L[k] for k in sorted(L)]
        uni = all(seq[i] <= seq[i + 1] for i in range(len(seq) // 2)) and \
            all(seq[i] >= seq[i + 1] for i in range(len(seq) // 2, len(seq) - 1))
        print("   masses on ordered support", seq, "unimodal as sequence:", uni)
    # exhaustive n<=2 and n=3 small: which are not lattice-unimodal / not seq-unimodal
    print(" exhaustive integer weights <= 12, n <= 3:")
    for n in (1, 2, 3):
        bad_lat, bad_seq = [], []
        for w in combinations_with_replacement(range(1, 13), n):
            w = sorted(w, reverse=True)
            if gcd(*w) != 1 if n > 1 else w[0] != 1:
                continue
            L = law_of_signs(w)
            ok, _ = lattice_unimodal(L)
            seq = [L[k] for k in sorted(L)]
            mid = len(seq) // 2
            uni = all(seq[i] <= seq[i + 1] for i in range(mid)) and \
                all(seq[i] >= seq[i + 1] for i in range(mid, len(seq) - 1))
            if not ok:
                bad_lat.append(tuple(w))
            if not uni:
                bad_seq.append(tuple(w))
        print(f"  n={n}: primitive not lattice-unimodal: {len(bad_lat)} first {bad_lat[:6]}; "
              f"not unimodal on ordered support: {len(bad_seq)} first {bad_seq[:6]}")


# ---------- (B) falsifier ----------
def check_vector(w):
    """w sorted nonincreasing positive ints, n>=2. Returns (unimodal, strict_count, 2^n)."""
    res = w[2:]
    L = law_of_signs(res) if res else {0: 1}
    ok, _ = lattice_unimodal(L)
    s, _, tot = poly.hit_counts(w)
    return ok, s, tot


def part_B_small(maxw=6, maxn=9):
    tested = unimodal = 0
    worst = None
    minpos = None
    viol = []
    nonuni_viol = []
    for n in range(2, maxn + 1):
        for w in combinations_with_replacement(range(1, maxw + 1), n):
            w = sorted(w, reverse=True)
            ok, s, tot = check_vector(w)
            tested += 1
            fr = F(s, tot)
            if fr > F(1, 8):
                (viol if ok else nonuni_viol).append(w)
            if ok:
                unimodal += 1
                slack = F(1, 8) - fr
                if worst is None or slack < worst[0]:
                    worst = (slack, w)
                if slack > 0 and (minpos is None or slack < minpos[0]):
                    minpos = (slack, w)
    print(f"[small] maxw={maxw} n=2..{maxn}: multisets={tested} unimodal-residual={unimodal} "
          f"violations(unimodal)={len(viol)} violations(non-unimodal)={len(nonuni_viol)}")
    print(f"[small] min slack 1/8-Pr over unimodal = {worst[0]} at {worst[1]}")
    print(f"[small] min POSITIVE slack over unimodal = {minpos[0]} at {minpos[1]}")
    # count equality cases
    eq = 0
    for n in range(2, maxn + 1):
        for w in combinations_with_replacement(range(1, maxw + 1), n):
            w = sorted(w, reverse=True)
            ok, s, tot = check_vector(w)
            if ok and F(s, tot) == F(1, 8):
                eq += 1
    print(f"[small] equality cases (unimodal) = {eq}")
    # cross-check a sample with direct enumeration
    import random
    rng = random.Random(1)
    for _ in range(200):
        n = rng.randint(2, 9)
        w = sorted([rng.randint(1, maxw) for _ in range(n)], reverse=True)
        assert sign_enum.hit_counts(w)[0] == poly.hit_counts(w)[0]
        L = law_of_signs(w[2:]) if w[2:] else {0: 1}
        L2 = {}
        for y in sign_enum.signed_sums(w[2:]):
            L2[y] = L2.get(y, 0) + 1
        assert L == (L2 if w[2:] else {0: 1})
    print("[small] 200 random cross-checks vs src.enum: OK (seed 1)")
    return viol


def family(res_list_iter, Kmax, label):
    """For each residual multiset (integers), if lattice-unimodal, scan all
    K1>=K2>=max(res) up to Kmax using residual law + prefix counts."""
    tested = nres = nuni = 0
    worst = None
    viol = []
    for res in res_list_iter:
        nres += 1
        L = law_of_signs(res) if res else {0: 1}
        ok, _ = lattice_unimodal(L)
        if not ok:
            continue
        nuni += 1
        vals = sorted(L)
        tot = sum(L.values())
        sq = sum(r * r for r in res)
        m = max(res) if res else 1
        for K1 in range(m, Kmax + 1):
            for K2 in range(m, K1 + 1):
                S2 = 2 * (K1 * K1 + K2 * K2 + sq)
                y0 = isqrt(S2) + 1  # smallest positive integer y with y^2 > S2
                hit = 0
                for c in (K1 + K2, K1 - K2, K2 - K1, -K1 - K2):
                    thr = y0 - c  # need R >= thr
                    hit += sum(L[v] for v in vals if v >= thr)
                tested += 1
                fr = F(hit, 4 * tot)
                if fr > F(1, 8):
                    viol.append((K1, K2, tuple(res)))
                slack = F(1, 8) - fr
                if worst is None or slack < worst[0]:
                    worst = (slack, (K1, K2) + tuple(res))
    print(f"[{label}] residuals={nres} unimodal={nuni} vectors tested={tested} "
          f"violations={len(viol)} min slack={worst[0] if worst else None} at "
          f"{(worst[1][:2], worst[1][2:]) if worst else None}")
    if viol:
        print("   first violations:", viol[:5])
    return viol


def part_B_families(Kmax=40):
    family(([1] * i + [2] * j for i in range(0, 41) for j in range(0, 16) if i + j > 0),
           Kmax, "K1,K2,1^i,2^j  i<=40 j<=15")
    family(([1] * i + [3] * j for i in range(0, 41) for j in range(0, 13) if i + j > 0),
           Kmax, "K1,K2,1^i,3^j  i<=40 j<=12")
    family(([c] * j + [1] * i for c in range(4, 9) for i in range(0, 31) for j in range(1, 9)),
           Kmax, "K1,K2,c^j,1^i  c=4..8 i<=30 j<=8")


def part_unimodal_tables():
    """Which (c^j,1^i) and (2^j,1^i) residuals are lattice-unimodal."""
    for c in range(2, 7):
        print(f" c={c}: rows j=1..8, minimal i>=? such that (c^j,1^i) lattice-unimodal for i in [i0,40]:")
        for j in range(1, 9):
            okset = [i for i in range(0, 41) if lattice_unimodal(law_of_signs([c] * j + [1] * i))[0]]
            # describe
            fails = [i for i in range(0, 41) if i not in okset]
            print(f"   j={j}: unimodal i in {okset[:12]}{'...' if len(okset) > 12 else ''}; "
                  f"fail i (<=40) = {fails}")


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part in ("C", "all"):
        part_C()
    if part in ("Bsmall", "all"):
        part_B_small()
    if part == "Bbig":
        part_B_small(int(sys.argv[2]), int(sys.argv[3]))
    if part in ("Bfam", "all"):
        part_B_families()
    if part in ("tables", "all"):
        part_unimodal_tables()
