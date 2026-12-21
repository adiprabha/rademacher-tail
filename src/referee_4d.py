"""Referee, Phase 5 Task 4d: P++ (P1..P11) vs external T2, T3, T4 (round 3).

Written from TARGET.md, memos/packet_C-0048.md and ONLY the hypothesis
statements of memos/external_round3.md (Thm 2 l.1045-1062, Thm 3 l.2112-2135,
Thm 4 l.2443-2470, gap l.2689-2712).  Proofs are not judged here.

Integer weights w (sorted desc), N2 = sum w^2, r = sqrt(2 N2) (= sqrt2 in
normalised units times N), s = w1 + w2, hN = r - s (= h*N >= 0).
  T4 : 16 w1^2 <= N2                                   (a_max <= 1/4)
  T3 : large_i  <=>  w_i > hN  <=>  (w_i + s)^2 > 2 N2   (i >= 3)
       n = #large ;  M = sum of w_i^2 over small i ;  v = M / hN^2
       v >= 10  <=>  sqrt(M/10) + s >= r
                <=>  c + 2 s sqrt(10 M) >= 0,  c = M + 10 s^2 - 20 N2
       T3 holds iff n >= 3 or v >= 10.
  T2 : residual w[2:] (nonzero) takes exactly two values x > y with y | x
       (so x = A y, A >= 2 integer); leaders >= x automatically.
       (One-valued residuals are LU, i.e. in P11; Thm 2 says so itself.)
  P10 = referee_4c.A_form, P11 = referee_4c.B_form (lattice-unimodal residual).
  P1..P7: src.replay_Pplus.hyps; P8: a1 <= 0.24711; P9: referee_4c.P9_form.
All tests exact (integer squares), no floats in any decision.

Usage: python3 -m src.referee_4d {xcheck|disj SEED|wit|uncov N WMAX|slice SEED}
"""
import sys
import random
from math import isqrt, gcd
from functools import reduce
from itertools import combinations_with_replacement as cwr

from src import referee_4c as R4
from src import replay_Pplus as RP
from src import poly


def srt(w):
    return R4.srt(w)


def T4(w):
    w = srt(w)
    return 16 * w[0] ** 2 <= sum(x * x for x in w)


def t3_data(w):
    """(n, M, v>=10 flag) exactly."""
    w = srt(w)
    N2 = sum(x * x for x in w)
    if len(w) < 3:
        return 0, 0, False
    s = w[0] + w[1]
    n = 0
    M = 0
    for x in w[2:]:
        if (x + s) ** 2 > 2 * N2:
            n += 1
        else:
            M += x * x
    c = M + 10 * s * s - 20 * N2
    if c >= 0:
        big = True
    else:
        big = 40 * s * s * M >= c * c
    # degenerate h = 0 only for (k,k) (no residual): excluded above
    return n, M, big


def T3(w):
    n, M, big = t3_data(w)
    return n >= 3 or big


def T2(w):
    w = srt(w)
    vals = sorted(set(w[2:]), reverse=True)
    return len(vals) == 2 and vals[0] % vals[1] == 0


def all_regions(w):
    w = srt(w)
    r = R4.regions(w)              # P1..P9
    r["P10"] = R4.A_form(w)
    r["P11"] = R4.B_form(w)
    r["T2"] = T2(w)
    r["T3"] = T3(w)
    r["T4"] = T4(w)
    return r


def external(r):
    return r["T2"] or r["T3"] or r["T4"] or r["P10"] or r["P11"]


def ffeat(w):
    """float diagnostics only (printing)."""
    w = srt(w)
    N = sum(x * x for x in w) ** 0.5
    a = [x / N for x in w] + [0, 0, 0, 0]
    h = 2 ** 0.5 - a[0] - a[1]
    Q = 1 - a[0] ** 2 - a[1] ** 2
    n, M, _ = t3_data(w)
    return dict(a1=a[0], a2=a[1], a3=a[2], h=h, Q_h2=Q / h / h if h else float("inf"),
                v=(M / N / N) / h / h if h else float("inf"), n=n, a3_h=a[2] / h if h else 0)


def prob(w):
    w = srt(w)
    if len(w) <= 4000 and sum(w) <= 200000:
        return RP.prob_fast(w)
    return None


def fmt(w):
    w = srt(w)
    out = []
    i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        out.append(f"{w[i]}^{j-i}" if j - i > 1 else f"{w[i]}")
        i = j
    return "(" + ",".join(out) + ")"


def show(w, tag=""):
    r = all_regions(w)
    f = ffeat(w)
    p = prob(w)
    if p is None:
        ps = "n/a"
    elif p.denominator < 10 ** 8:
        ps = f"{p} = {float(p):.6f}"
    else:
        ps = f"{float(p):.9f} (exact, 2^-{p.denominator.bit_length() - 1} denominator)"
    inr = [k for k in ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11",
                       "T2", "T3", "T4"] if r[k]]
    print(f"{tag} {fmt(w)} len={len(srt(w))} in={inr} a1={f['a1']:.4f} h={f['h']:.4f} "
          f"n={f['n']} v={f['v']:.3f} Q/h2={f['Q_h2']:.3f} a3/h={f['a3_h']:.3f} Pr={ps}")
    return r


# ---------------------------------------------------------------- xcheck
def xcheck(seed=11):
    """exact tests vs float tests away from ties."""
    rng = random.Random(seed)
    bad = 0
    tot = 0
    for _ in range(20000):
        m = rng.randint(3, 30)
        top = rng.choice([1, 3, 10, 40])
        w = srt([rng.randint(1, rng.randint(1, top)) for _ in range(m)])
        N = sum(x * x for x in w) ** 0.5
        a = [x / N for x in w]
        h = 2 ** 0.5 - a[0] - a[1]
        if h < 1e-9:
            continue
        large = [x for x in a[2:] if x > h + 1e-12]
        near = [x for x in a[2:] if abs(x - h) < 1e-9]
        small = sum(x * x for x in a[2:] if x <= h + 1e-12)
        v = small / h / h
        if near or abs(v - 10) < 1e-9 or abs(a[0] - 0.25) < 1e-12:
            continue
        tot += 1
        f3 = len(large) >= 3 or v >= 10
        f4 = a[0] <= 0.25
        if f3 != T3(w) or f4 != T4(w):
            bad += 1
            print("mismatch", w, f3, T3(w), f4, T4(w))
    # targeted: vectors with v near 10 and n near thresholds
    for w in [(10, 10, 3, 3, 3), (10, 10, 3, 3, 2), (7, 7, 3, 3, 3, 1), (4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1),
              (11, 11, 11, 5, 5, 5, 5)]:
        show(w, "  sample")
    print(f"xcheck: {tot} vectors compared, {bad} mismatches")
    # T2 sanity
    assert T2((5, 4, 2, 2, 1)) and T2((9, 9, 3, 1, 1)) and not T2((9, 9, 3, 2)) and not T2((5, 5, 1, 1))
    print("T2 sanity ok")


# ---------------------------------------------------------------- disjointness falsification
def disj(seed=5, iters=400000):
    """Search integer vectors for members of claimed-empty intersections."""
    rng = random.Random(seed)
    pairs = [("P1", "T3"), ("P1", "T4"), ("P2", "T3"), ("P2", "T4"), ("P3", "T4"), ("P4", "T4"),
             ("P5", "T4"), ("P7", "T3"), ("P8", "notT4")]
    hits = {p: 0 for p in pairs}
    inter = {}
    seen = {k: 0 for k in ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"]}
    for it in range(iters):
        mode = it % 4
        if mode == 0:     # big heads
            a = rng.randint(1, 400)
            b = rng.randint(1, a)
            m = rng.randint(1, 25)
            c = rng.randint(1, max(1, b))
            w = [a, b] + [rng.randint(1, c) for _ in range(m)]
        elif mode == 1:   # many small
            m = rng.randint(3, 200)
            c = rng.randint(1, 6)
            w = [rng.randint(1, 60), rng.randint(1, 60)] + [rng.randint(1, c) for _ in range(m)]
        elif mode == 2:   # near-equal heads, few residual
            a = rng.randint(5, 300)
            w = [a, a - rng.randint(0, a // 3)] + [rng.randint(1, max(1, a // rng.randint(1, 8)))
                                                    for _ in range(rng.randint(1, 8))]
        else:             # flat
            m = rng.randint(4, 120)
            w = [rng.randint(1, 20) for _ in range(m)]
        w = srt(w)
        r = R4.regions(w)
        r["T3"] = T3(w)
        r["T4"] = T4(w)
        r["notT4"] = not r["T4"]
        for k in seen:
            seen[k] += r[k]
        for p in pairs:
            if r[p[0]] and r[p[1]]:
                hits[p] += 1
                if hits[p] <= 3:
                    print("HIT", p, fmt(w))
        for k in ["P3", "P4", "P5", "P6", "P7"]:
            for t in ["T3", "T4"]:
                if r[k] and r[t]:
                    inter[(k, t)] = inter.get((k, t), 0) + 1
                    if inter[(k, t)] == 1:
                        print("example", k, "and", t, fmt(w) if len(w) < 40 else fmt(w)[:200])
    print("region hit counts:", seen)
    print("claimed-empty intersections, hits:", {f"{a}&{b}": v for (a, b), v in hits.items()})
    print("observed nonempty intersections:", {f"{a}&{b}": v for (a, b), v in inter.items()})


# ---------------------------------------------------------------- witnesses
WIT = {
    "P1": [(100, 3, 3) + (2,) * 12],
    "P2": [(100, 3, 3) + (2,) * 12, (214, 41, 38, 37, 32, 14, 11, 8, 8, 7, 6, 6, 5, 5, 4, 4, 3, 3, 3, 3, 3,
                                       2, 2, 2, 2, 2, 2, 1, 1, 1, 1)],
    "P3": [(40, 40, 3) + (2,) * 176, (40, 39, 3) + (2,) * 171],
    "P4": [(10, 10, 9, 2) + (1,) * 8],
    "P5": [(10, 10, 9, 2) + (1,) * 8, (18, 8, 7, 3, 2, 2, 2, 2, 2, 1, 1, 1)],
    "P6": [(30, 15, 3) + (2,) * 341, (145, 9, 8, 7, 4, 3, 1, 1, 1, 1, 1, 1)],
    "P7": [(30, 30, 30, 3) + (2,) * 1655, (30, 30, 30, 3) + (2,) * 1700],
    "P11": [(5, 5, 3, 2) + (1,) * 8, (3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1)],
    "C6cube": [(30, 30, 3) + (2,) * 2400],
    # partial-domination examples (region AND external)
    "P3&T3": [(700, 700, 3) + (2,) * 5000],
    "P4&T3": [(10, 10, 3, 3, 3)],
    "P5&T3": [(10, 10, 3, 3, 3)],
    "P6&T3": [(650, 650) + (10,) * 1600],
    "P6&T4": [(3, 3, 3) + (2,) * 1000],
    "P7&T4": [(3, 3, 3) + (2,) * 1000],
    "P10&T2": [(9, 9, 3, 1, 1, 1)],
    "P11&T3": [(10, 10, 3, 3, 3)],
}


def wit():
    for k, lst in WIT.items():
        for w in lst:
            r = show(w, k)
            reg = k.split("&")[0]
            if reg in r and not r[reg]:
                print("   !! not in region", reg)
            if "&" not in k and k != "P11" and k != "C6cube" and external(r):
                print("   !! covered externally")
            if k == "P11" and (r["T2"] or r["T3"] or r["T4"] or r["P10"]):
                print("   !! P11 witness covered by T2/T3/T4/P10")
            if k == "C6cube":
                ww = srt(w)
                N2 = sum(x * x for x in ww)
                # sum a^3 <= 0.0826  <=>  (sum w^3)^2 * 10^8 <= 826^2 * N2^3
                ok = (sum(x ** 3 for x in ww)) ** 2 * 10 ** 8 <= 826 ** 2 * N2 ** 3
                print("   C-0006 cube condition:", ok, "external:", external(r))


def gap_flags(w):
    """Two further conditions from the document's gap list (l.2706-2709), exact:
    cm  : residual has positive central mass, Pr(|R| <= h) > 0
    big : residual absolute sum L exceeds V/h  (V = Var R = q / N2 scaled)."""
    w = srt(w)
    N2 = sum(x * x for x in w)
    s = w[0] + w[1] if len(w) >= 2 else sum(w)
    res = w[2:]
    q = sum(x * x for x in res)
    L = sum(res)
    c = poly.subset_counts(res)
    # values L - 2t ; |y| <= hN  <=> (|y| + s)^2 <= 2 N2
    cm = any(c[t] and (abs(L - 2 * t) + s) ** 2 <= 2 * N2 for t in range(len(c)))
    # L > q / hN  <=>  L (r - s) > q  <=>  L r > q + L s  <=> 2 N2 L^2 > (q + L s)^2
    big = 2 * N2 * L * L > (q + L * s) ** 2
    return cm, big


# ---------------------------------------------------------------- uncovered census
def uncov(N, WMAX):
    for W in range(2, WMAX + 1):
        tot = 0
        old = []
        for ms in cwr(range(1, W + 1), N):
            if max(ms) != W:
                continue
            w = srt(ms)
            if reduce(gcd, w) != 1:
                continue
            tot += 1
            r = all_regions(w)
            if any(r[k] for k in ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11"]):
                continue
            old.append((w, r))
        rem = [(w, r) for (w, r) in old if not (r["T2"] or r["T3"] or r["T4"])]
        byT = {t: sum(1 for (_, r) in old if r[t]) for t in ["T2", "T3", "T4"]}
        print(f"N={N} max={W}: gcd1 {tot}; uncovered by P1..P11: {len(old)}; newly covered T2/T3/T4: {byT}; remaining {len(rem)}")
        for w, r in old:
            tag = "REMAIN" if (w, r) in rem else "now:" + "+".join(t for t in ["T2", "T3", "T4"] if r[t])
            p = prob(w)
            f = ffeat(w)
            cm, bg = gap_flags(w)
            tag += "" if (cm and bg) else "[gap-excl cm=%d L>V/h=%d]" % (cm, bg)
            print(f"   {tag:10s} {fmt(w)} Pr={p.numerator}/{p.denominator} ({float(p):.5f}) n={f['n']} v={f['v']:.2f} a1={f['a1']:.3f}")


# ---------------------------------------------------------------- slice statistics
def slice_stats(seed=3, iters=300000):
    """Random integer vectors in the remaining slice: ranges of features (NUMERICAL)."""
    rng = random.Random(seed)
    cnt = 0
    lo = {}
    hi = {}
    fails = {}
    for it in range(iters):
        a = rng.randint(1, 60)
        b = rng.randint(1, a)
        m = rng.randint(1, 30)
        c = rng.randint(1, b)
        w = srt([a, b] + [rng.randint(1, c) for _ in range(m)])
        if len(w) < 12:
            continue
        r = all_regions(w)
        if any(r[k] for k in r):
            continue
        cnt += 1
        f = ffeat(w)
        f["a4_sQ3"] = 0
        for k, v in f.items():
            lo[k] = min(lo.get(k, 9e9), v)
            hi[k] = max(hi.get(k, -9e9), v)
    print("slice samples", cnt)
    for k in lo:
        print(f"  {k}: [{lo[k]:.4f}, {hi[k]:.4f}]")


REGS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11"]


def find(seed=9, iters=300000):
    """Random search: per region, shortest witnesses in region and in none of T2,T3,T4,P10,P11
    (for P11: none of T2,T3,T4,P10).  Also 'only' witnesses (in no other P_j)."""
    rng = random.Random(seed)
    best = {}
    for it in range(iters):
        mode = it % 5
        if mode == 0:
            a = rng.randint(1, 300); b = rng.randint(1, a)
            w = [a, b] + [rng.randint(1, max(1, b // rng.randint(1, 10))) for _ in range(rng.randint(1, 30))]
        elif mode == 1:
            w = [rng.randint(1, 80), rng.randint(1, 80)] + [rng.randint(1, rng.randint(1, 6)) for _ in range(rng.randint(3, 150))]
        elif mode == 2:
            a = rng.randint(5, 300)
            w = [a, a - rng.randint(0, a // 3)] + [rng.randint(1, max(1, a // rng.randint(1, 12))) for _ in range(rng.randint(1, 12))]
        elif mode == 3:
            a = rng.randint(3, 40); k = rng.randint(1, 3)
            w = [a] * k + [rng.randint(1, a) for _ in range(rng.randint(1, 3))] + [rng.randint(1, 3) for _ in range(rng.randint(5, 300))]
        else:
            a = rng.randint(1, 400); b = rng.randint(1, a)
            w = [a, b] + [rng.randint(1, max(1, a // 4)) for _ in range(rng.randint(1, 8))]
        w = srt(w)
        if len(w) < 12:
            continue
        r = all_regions(w)
        ext = r["T2"] or r["T3"] or r["T4"] or r["P10"]
        for k in REGS:
            if not r[k]:
                continue
            if ext or (k != "P11" and r["P11"]):
                continue
            only = not any(r[j] for j in REGS if j != k)
            key = (k, only)
            sc = (len(w), max(w))
            if key not in best or sc < best[key][0]:
                best[key] = (sc, w)
            if k == "P6" and r["P6"] and not r["T4"]:
                pass
    for key in sorted(best):
        show(best[key][1], f"{key[0]}{' only' if key[1] else ''}")


def p3search():
    """P3 witnesses with 9 <= Q/h^2 < 10 (so not T3), residual (3,2^m), (3,3,2^m)."""
    found = 0
    for K in range(40, 400):
        for K2 in (K, K - 1, K - 2):
            for res in ((3,), (3, 3)):
                for m in range(1, 4 * K * K):
                    w = [K, K2] + list(res) + [2] * m
                    N2 = sum(x * x for x in w)
                    if 100 * K * K < 63 * 63 * N2 // 100:  # a1 < 0.63 approx: stop growing m
                        break
                    r = all_regions(w)
                    if r["P3"] and not external(r):
                        show(w, "P3wit")
                        found += 1
                        break
                if found >= 4:
                    return


def newcov(seed=13, iters=150000):
    """Vectors (len >= 12) covered by T3 (resp. T2, T4) and by none of P1..P11 (new coverage)."""
    rng = random.Random(seed)
    cnt = {"T2": 0, "T3": 0, "T4": 0, "T3n>=3": 0, "T3v>=10": 0}
    ex = {}
    tot = 0
    for it in range(iters):
        mode = it % 3
        if mode == 0:
            a = rng.randint(5, 200); b = a - rng.randint(0, a // 4)
            c = rng.randint(1, max(1, a // 3))
            w = [a, b] + [rng.randint(1, c) for _ in range(rng.randint(10, 40))]
        elif mode == 1:
            a = rng.randint(20, 300); b = a - rng.randint(0, a // 6)
            w = [a, b] + [rng.randint(1, rng.randint(1, 8)) for _ in range(rng.randint(10, 400))]
        else:
            w = [rng.randint(1, 30) for _ in range(rng.randint(12, 60))]
        w = srt(w)
        if len(w) < 12:
            continue
        r = all_regions(w)
        if any(r[k] for k in REGS):
            continue
        tot += 1
        for t in ["T2", "T3", "T4"]:
            if r[t]:
                cnt[t] += 1
                if t not in ex or len(w) < len(ex[t]):
                    ex[t] = w
        if r["T3"]:
            n, M, big = t3_data(w)
            if n >= 3:
                cnt["T3n>=3"] += 1
                if "n3" not in ex or len(w) < len(ex["n3"]):
                    ex["n3"] = w
            if big:
                cnt["T3v>=10"] += 1
                if "v10" not in ex or len(w) < len(ex["v10"]):
                    ex["v10"] = w
    print("vectors outside P1..P11:", tot, "newly covered:", cnt)
    for k, w in ex.items():
        show(w, "new-" + k)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "xcheck":
        xcheck()
    elif cmd == "disj":
        disj(int(sys.argv[2]) if len(sys.argv) > 2 else 5, int(sys.argv[3]) if len(sys.argv) > 3 else 400000)
    elif cmd == "wit":
        wit()
    elif cmd == "uncov":
        uncov(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "find":
        find(int(sys.argv[2]) if len(sys.argv) > 2 else 9, int(sys.argv[3]) if len(sys.argv) > 3 else 300000)
    elif cmd == "p3":
        p3search()
    elif cmd == "newcov":
        newcov(int(sys.argv[2]) if len(sys.argv) > 2 else 13)
    elif cmd == "slice":
        slice_stats(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
