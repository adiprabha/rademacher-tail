"""Round 6, analysis worker A: exact tests of the equality criterion (Conjecture E, C-0057).

    python3 -m src.r6A_eq SEED COUNT

For each positive integer vector a (sorted nonincreasing, N = len(a) >= 3), with Q = sum a_i^2,
r = sqrt(2Q) (never evaluated as a float), s12 = a1 + a2, d = a1 - a2, h = r - s12, residual R,
everything is decided by exact integer comparisons:
  tail count   #{eps in {+-1}^N : S > r}      <=> S > 0 and S^2 > 2Q   (direct, not via the identity)
  C0           #{residual signs : |R| <= h}   <=> (|R| + s12)^2 <= 2Q
  T2           |R| > r - d                    <=> (|R| + d)^2 > 2Q
  T3           |R| > r + d                    <=> |R| > d and (|R| - d)^2 > 2Q
  T4           |R| > r + s12                  <=> |R| > s12 and (|R| - s12)^2 > 2Q
  big a_i      a_i > h                        <=> (a_i + s12)^2 > 2Q
  W >= lam*h^2 (W = sum of squares of small residual entries, lam rational p/q):
               q W >= p (2Q + s12^2) - 2 p s12 r; decided by squaring with sign care.
Checks (each violation printed with the vector):
  ID   identity 2*tail = 2^(N-2) - C0 + T2 + T3 + T4 (counts)
  A    8*tail == 2^N  <=>  C0 == 0
  B    C0 == 0 => T2 = T3 = T4 = 0 and (s + d)^2 < 2Q (s = sum of residual), i.e. s < r - d strictly
  C    n == 0 => C0 > 0 and 8*tail < 2^N
  D    (n >= 3 or v >= 10) => 100*(T2+T3+T4) <= 99*C0 ; v >= 10 => 100*(T2+T3+T4) <= 87*C0
  G    C0, T2, T3, T4 are even counts (granularity 2^(3-N))
  B2   C0 == 0 => s < Q/h (stronger form proved in memos/equality_analysis.md)
  P    path lemma: C0 == 0 => |Z| > sigma + h for every signing Z of the big residual entries
Exact integer arithmetic only (numpy int64 counts; all magnitudes asserted < 2^62).
"""
import gzip
import random
import sys
from math import isqrt

import numpy as np


def res_counts(res):
    """counts[k] = #{signings : R = k - s}, s = sum(res)."""
    s = sum(res)
    c = np.zeros(2 * s + 1, dtype=np.int64 if len(res) < 60 else object)
    c[0] = 1
    if c.dtype == object:
        c[:] = 0
        c[0] = 1                      # all minus: R = -s
    for w in res:
        c2 = c.copy()
        c2[2 * w:] += c[:len(c) - 2 * w]
        c = c2
    return c


def ge_lam_h2(W, p, q, Q, s12):
    """exact: q*W >= p*h^2 with h = sqrt(2Q) - s12  <=>  2 p s12 r >= p(2Q+s12^2) - qW."""
    M = p * (2 * Q + s12 * s12) - q * W
    if M <= 0:
        return True
    return (2 * p * s12) ** 2 * 2 * Q >= M * M


def analyse(a):
    a = sorted((int(x) for x in a if x != 0), reverse=True)
    N = len(a)
    assert N >= 3 and a[-1] > 0
    Q = sum(x * x for x in a)
    Q2 = 2 * Q
    a1, a2 = a[0], a[1]
    s12, d = a1 + a2, a1 - a2
    res = a[2:]
    s = sum(res)
    assert (s + s12) ** 2 * 4 < 2 ** 62
    c = res_counts(res)
    R = np.arange(-s, s + 1, dtype=np.int64)
    nz = c > 0
    Rv, cv = R[nz], c[nz]
    absR = np.abs(Rv)
    tail = 0
    for e1 in (1, -1):
        for e2 in (1, -1):
            S = e1 * a1 + e2 * a2 + Rv
            tail += int(cv[(S > 0) & (S * S > Q2)].sum())
    C0 = int(cv[(absR + s12) ** 2 <= Q2].sum())
    T2 = int(cv[(absR + d) ** 2 > Q2].sum())
    T3 = int(cv[(absR > d) & ((absR - d) ** 2 > Q2)].sum())
    T4 = int(cv[(absR > s12) & ((absR - s12) ** 2 > Q2)].sum())
    big = [x for x in res if (x + s12) ** 2 > Q2]
    small = [x for x in res if (x + s12) ** 2 <= Q2]
    n = len(big)
    W = sum(x * x for x in small)
    v_ge10 = ge_lam_h2(W, 10, 1, Q, s12)
    v_le_quarter = not _gt_lam_h2(W, 1, 4, Q, s12)       # 4W <= h^2
    return dict(a=tuple(a), N=N, Q=Q, tail=tail, C0=C0, T2=T2, T3=T3, T4=T4, n=n, W=W,
                v_ge10=v_ge10, v_le_quarter=v_le_quarter, big=big, small=small, s=s, d=d,
                s12=s12)


def _gt_lam_h2(W, p, q, Q, s12):
    """exact strict: q*W > p*h^2."""
    M = p * (2 * Q + s12 * s12) - q * W
    if M < 0:
        return True
    lhs = (2 * p * s12) ** 2 * 2 * Q
    if M == 0:
        return lhs > 0
    return lhs > M * M


def path_check(r):
    """C0 == 0 => |Z| > sigma + h for all signings Z of the big entries.
    |Z| > sigma + h  <=>  |Z| - sigma + s12 > r  <=> (|Z|-sigma+s12 > 0 and square > 2Q)."""
    big, sigma, s12, Q2 = r["big"], sum(r["small"]), r["s12"], 2 * r["Q"]
    if not big:
        return False
    c = res_counts(big)
    L = sum(big)
    for k in np.nonzero(c)[0]:
        Z = abs(int(k) - L)
        x = Z - sigma + s12
        if not (x > 0 and x * x > Q2):
            return False
    return True


def check(r, viol, stats):
    N, tail = r["N"], r["tail"]
    T = r["T2"] + r["T3"] + r["T4"]
    full = 2 ** N
    eq = 8 * tail == full
    stats["total"] += 1
    if 2 * tail != 2 ** (N - 2) - r["C0"] + T:
        viol.append(("ID", r["a"]))
    if 8 * tail > full:
        viol.append(("TARGET", r["a"]))
    if eq != (r["C0"] == 0):
        viol.append(("A", r["a"]))
    if eq:
        stats["eq"] += 1
    if r["C0"] == 0:
        stats["c0zero"] += 1
        if T != 0 or not (r["s"] + r["d"]) ** 2 < 2 * r["Q"]:
            viol.append(("B", r["a"]))
        if not path_check(r):
            viol.append(("P", r["a"]))
        # B2: s < Q/h  <=>  s*r < Q + s*s12  <=>  2Q s^2 < (Q + s*s12)^2
        if not 2 * r["Q"] * r["s"] ** 2 < (r["Q"] + r["s"] * r["s12"]) ** 2:
            viol.append(("B2", r["a"]))
    if r["n"] == 0:
        stats["n0"] += 1
        if r["C0"] == 0 or eq:
            viol.append(("C", r["a"]))
        b = stats["n0_best"]
        if tail * b[1] > b[0] * full:
            stats["n0_best"] = (tail, full, r["a"])
        if r["v_le_quarter"]:
            stats["n0_quarter"] += 1
        # T3-consequence: c0 >= 1/(1+2v)  <=>  2*C0*W >= (2^(N-2)-C0) h^2
        if r["C0"] > 0 and not ge_lam_h2(r["W"], 2 ** (N - 2) - r["C0"], 2 * r["C0"], r["Q"], r["s12"]):
            viol.append(("C-lowerbound", r["a"]))
        if not r["v_ge10"]:
            stats["n0_vlt10"] += 1
            b = stats["n0_vlt10_best"]
            if tail * b[1] > b[0] * full:
                stats["n0_vlt10_best"] = (tail, full, r["a"])
            b = stats["n0_vlt10_ratio"]
            if r["C0"] > 0 and T * b[1] > b[0] * r["C0"]:
                stats["n0_vlt10_ratio"] = (T, r["C0"], r["a"])
    inreg = r["n"] >= 3 or r["v_ge10"]
    if inreg:
        stats["region"] += 1
        if eq:
            stats["region_eq"] += 1
        if r["C0"] > 0 and eq:
            viol.append(("D-strict", r["a"]))
        if 100 * T > 99 * r["C0"]:
            viol.append(("D99", r["a"]))
        if r["v_ge10"] and 100 * T > 87 * r["C0"]:
            viol.append(("D87", r["a"]))
        if r["C0"] > 0:
            # worst ratio T/C0 in region
            b = stats["region_ratio"]
            if T * b[1] > b[0] * r["C0"]:
                stats["region_ratio"] = (T, r["C0"], r["a"])
    for key in ("C0", "T2", "T3", "T4"):
        if r[key] % 2:
            viol.append(("G", r["a"]))


KNOWN = [(1, 1, 1), (15, 15, 5, 2), (313, 217, 104, 32, 32), (7, 7, 3, 3, 3, 1),
         (160, 158, 18) + (1,) * 15, (5, 5, 3, 1), (10, 10, 3, 1), (46, 27, 26, 5),
         (2, 2, 1, 1, 1), (11, 11, 11, 5, 5, 5, 5), (4, 4, 4) + (1,) * 9]


def families(rng):
    out = list(KNOWN)
    for K1 in range(1, 40):
        for K2 in range(1, K1 + 1):
            for k in range(0, 15):
                out.append((K1, K2) + (1,) * k)
    for x in range(1, 60):
        for y in range(1, x + 1):
            out.append((x, y, y))
    for A in range(1, 8):                     # n = 0 family (A, A, 1^(2A+1)), length <= 16
        out.append((A, A) + (1,) * (2 * A + 1))
    for name in ("cons6_eq_S1", "cons6_eq_S2", "cons6_eq_GEN", "cons5_eq_A1", "cons5_eq_B1a"):
        try:
            with gzip.open("logs/%s.txt.gz" % name, "rt") as f:
                lines = [ln for ln in f if ln.startswith("EQ vec=(")]
        except OSError:
            continue
        for ln in rng.sample(lines, min(2000, len(lines))):
            vec = tuple(int(t) for t in ln.split("vec=(")[1].split(")")[0].split(","))
            if 3 <= len(vec) <= 16 and max(vec) < 10 ** 5:
                out.append(vec)
    return out


def random_vec(rng):
    L = rng.randint(3, 16)
    mode = rng.randrange(5)
    if mode == 0:                             # uniform small entries
        M = rng.choice([2, 3, 4, 5, 8, 12, 20, 50, 200])
        return [rng.randint(1, M) for _ in range(L)]
    if mode == 1:                             # two big leaders, small residual
        M = rng.choice([1, 2, 3, 5, 10])
        res = [rng.randint(1, M) for _ in range(L - 2)]
        A = rng.randint(max(res), 300)
        return [A, rng.randint(max(res), A)] + res
    if mode == 2:                             # residual with empty centre, leaders chosen to make h small
        M = rng.choice([2, 3, 5, 10, 30])
        res = [rng.randint(1, M) for _ in range(L - 2)]
        c = res_counts(res)
        s = sum(res)
        m = min(abs(k - s) for k in np.nonzero(c)[0])
        Qr = sum(x * x for x in res)
        base = max(max(res), (Qr // (2 * max(m, 1))) + 1)
        A = rng.randint(base, 3 * base + 5)
        B = rng.randint(max(res), A)
        return [A, B] + res
    if mode == 3:                             # n = 0 near the boundary: residual steps close to h
        k = L - 2
        A = rng.randint(1, 60)
        w = rng.randint(1, 4)
        res = [w] * k
        if rng.random() < 0.5:
            res[rng.randrange(k)] = rng.randint(1, w + 1)
        return [A, rng.randint(max(max(res), A // 2), max(max(res), A))] + res
    M = rng.choice([10, 100, 1000])            # three comparable leaders and a tail
    a3 = rng.randint(1, M)
    return [rng.randint(a3, 2 * M), rng.randint(a3, 2 * M), a3] + \
        [rng.randint(1, max(1, a3 // rng.choice([1, 2, 4, 8]))) for _ in range(L - 3)]


def main():
    seed, count = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    viol = []
    stats = dict(total=0, eq=0, c0zero=0, n0=0, n0_quarter=0, n0_best=(0, 1, None), region=0, n0_vlt10=0,
                 n0_vlt10_best=(0, 1, None), n0_vlt10_ratio=(0, 1, None),
                 region_eq=0, region_ratio=(0, 1, None))
    fam = families(rng)
    for vec in fam:
        if len(vec) >= 3:
            check(analyse(vec), viol, stats)
    nfam = stats["total"]
    for _ in range(count):
        check(analyse(random_vec(rng)), viol, stats)
    print("family/known vectors:", nfam, " random vectors:", count)
    for key in ("total", "eq", "c0zero", "n0", "n0_quarter", "region", "region_eq"):
        print(key, stats[key])
    t, f, v = stats["n0_best"]
    print("largest n=0 tail: %d/%d at %s" % (t, f, v))
    print("n=0 with v<10:", stats["n0_vlt10"], " largest tail %d/%d at %s" % stats["n0_vlt10_best"],
          " largest (T2+T3+T4)/C0 %d/%d at %s" % stats["n0_vlt10_ratio"])
    t, c0, v = stats["region_ratio"]
    print("largest (T2+T3+T4)/C0 in Theorem-3 region with C0>0: %d/%d at %s" % (t, c0, v))
    for k in KNOWN:
        r = analyse(k)
        print("known", r["a"], "tail=%d/%d" % (r["tail"], 2 ** r["N"]), "C0=%d" % r["C0"],
              "T=(%d,%d,%d)" % (r["T2"], r["T3"], r["T4"]), "n=%d" % r["n"],
              "v>=10:%s" % r["v_ge10"])
    print("violations:", len(viol))
    for x in viol[:50]:
        print("VIOLATION", x)


if __name__ == "__main__":
    main()
