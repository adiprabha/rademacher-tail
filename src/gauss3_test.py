"""Exact falsification + coverage for Theorem G3 (memos/route_gauss3.md).

For integer weight vectors w (sorted nonincreasing, n >= 4) in families
  F1 (K,K,K,1^k), F2 (K,L,M,1^k), F3 (K,L,M,2^p,1^q):
  * exact slack 1 - 8 Pr(X > sqrt(2N)) by exact counting (binomial blocks; cross-checked with src.poly);
  * G3 master bound (rigorous lower bound of Gam3s at m' rounded up, minus K_S L3' * (2+#active tails)/8,
    with tails T >= L3 dropped exactly) -- the exact slack must be >= this bound (falsification);
  * G3 table form (logs/gauss3_cells.txt) and band form (s-bands), both via exact integer tests;
  * prior coverage C-0024 (P1,P2,P3), C-0026 (T1), C-0027 (T2), C-0029 (G-self, fine cells):
    evaluated in 60-digit Decimal (classification only; flagged if within 1e-40 of a boundary).
Run: python3 -m src.gauss3_test
"""
import bisect
import hashlib
import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import comb

from src import gauss3_cert as C
from src import gauss_phi as G
from src import poly

getcontext().prec = 60
ONE = C.ONE
D = C.D
SC = C.SC


# ---------------- exact counting ----------------
def law(tail):
    """dict value -> count for sum of tail weights with signs (tail: list of ints)."""
    blocks = {}
    for w in tail:
        blocks[w] = blocks.get(w, 0) + 1
    d = {0: 1}
    for w, k in blocks.items():
        row, cb = [], 1
        for i in range(k + 1):              # cb = comb(k, i), iteratively
            row.append((w * (k - 2 * i), cb))
            cb = cb * (k - i) // (i + 1)
        nd = {}
        for v, cv in d.items():
            for u, cu in row:
                nd[v + u] = nd.get(v + u, 0) + cv * cu
        d = nd
    return d


def exact_slack(w):
    """1 - 8 Pr(X > sqrt(2N)) exactly.  y integer: y > 0 and y^2 > 2N  <=>  y >= isqrt(2N) + 1."""
    a, b, c = w[0], w[1], w[2]
    N2 = 2 * sum(x * x for x in w)
    ymin = math.isqrt(N2) + 1
    items = sorted(law(w[3:]).items())
    vals = [v for v, _ in items]
    suf = [0] * (len(items) + 1)
    for i in range(len(items) - 1, -1, -1):
        suf[i] = suf[i + 1] + items[i][1]
    hits = 0
    for sa in (1, -1):
        for sb in (1, -1):
            for sc in (1, -1):
                base = sa * a + sb * b + sc * c
                hits += suf[bisect.bisect_left(vals, ymin - base)]
    return 1 - F(8 * hits, 1 << len(w)), hits


# ---------------- G3 forms ----------------
def encl(num2, den):
    """floor(SC*sqrt(num2/den)) (lower) for integers."""
    return math.isqrt((num2 * SC * SC) // den)


def g3_master(w):
    """Fraction lower bound on E3 = 1 - 8Pr from G3 master form; None if Q3 = 0."""
    a, b, c = w[0], w[1], w[2]
    N = sum(x * x for x in w)
    tail = w[3:]
    Q3 = sum(x * x for x in tail)
    if Q3 == 0:
        return None
    A0 = encl(a * a, N); B0 = encl(b * b, N); C0 = encl(c * c, N)
    A1, B1, C1 = A0 + 1, B0 + 1, C0 + 1
    slo = encl(Q3, N); shi = slo + 1
    m4 = tail[0]
    j = C.isqrt_ceil(-((-(m4 * m4 * D * D)) // Q3))          # >= m' D
    L3 = sum(tail)
    h_lo = C.R2LO - A1 - B1
    val = C.phi_lo(C.lo_idx(C0 + h_lo, slo, shi) - j) - C.phi_hi(C.hi_idx(C1 - h_lo, slo, shi) + j)
    xs = [(-a + b - c, C.R2LO - A1 + B0 - C1), (a - b - c, C.R2LO + A0 - B1 - C1),
          (-a + b + c, C.R2LO - A1 + B0 + C0), (a - b + c, C.R2LO + A0 - B1 + C0),
          (a + b - c, C.R2LO + A0 + B0 - C1), (a + b + c, C.R2LO + A0 + B0 + C0)]
    # T = sqrt(2N) - x' in integer scale with x' = -(signed coefficient sum); T >= L3 <=> sqrt(2N) >= L3 - (T-part)
    active = 0
    for xint, nlo in xs:
        # T_int = sqrt(2N) + xint ; tail is identically 0 iff T_int >= L3 <=> sqrt(2N) >= L3 - xint
        r = L3 - xint
        if r <= 0 or r * r <= 2 * N:
            continue
        active += 1
        val -= ONE - C.phi_lo(C.lo_idx(nlo, slo, shi) - j)
    # error: e per term, 8e = K_S L3' ; L3' = sum t^3 / Q3^{3/2}
    sq_lo = F(math.isqrt(Q3 << 80), 1 << 40)
    L3p = F(sum(x ** 3 for x in tail), 1) / (Q3 * sq_lo)
    err = C.K_S * L3p * F(2 + active, 8)
    return F(val, ONE) - err


def load_table(path="logs/gauss3_cells.txt"):
    t = {}
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                continue
            i, j, k, kap = map(int, line.split())
            t[(i, j, k)] = kap
    return t


def g3_table(w, tab, g=6):
    N = sum(x * x for x in w)
    Q3 = sum(x * x for x in w[3:])
    if Q3 == 0 or 256 * Q3 < N:
        return False
    idx = tuple(math.isqrt((x * x << (2 * g)) // N) for x in w[:3])
    kap = tab.get(idx, -1)
    if kap < 0:
        return False
    m4 = w[3]
    return m4 * m4 * D * D <= kap * kap * Q3


BANDS = [(F(1, 8), F(3, 16), 4), (F(3, 16), F(1, 4), 36), (F(1, 4), F(5, 16), 73), (F(5, 16), F(3, 8), 95),
         (F(3, 8), F(1, 2), 113), (F(1, 2), F(5, 8), 151), (F(5, 8), F(3, 4), 175), (F(3, 4), F(1), 182)]


def g3_band(w):
    N = sum(x * x for x in w)
    Q3 = sum(x * x for x in w[3:])
    if Q3 == 0:
        return False
    s2 = F(Q3, N)
    m4 = w[3]
    for sl, su, kap in BANDS:
        if sl * sl <= s2 <= su * su and m4 * m4 * D * D <= kap * kap * Q3:
            return True
    return False


# ---------------- prior claims (Decimal classification) ----------------
_GS = None
_GS_KEYS = []


def gself_cells():
    """[(z1, z2, kappa_self)] as Decimals (fine cells of C-0029), sorted by z1."""
    global _GS
    if _GS is None:
        _GS = []
        with open("logs/gauss_cert_cells.txt") as f:
            for line in f:
                if line.startswith("#"):
                    continue
                z1, z2, kb, ks = (F(x) for x in line.split())
                _GS.append(tuple(Decimal(q.numerator) / q.denominator for q in (z1, z2, ks)))
        _GS.sort()
        _GS_KEYS.extend(c[0] for c in _GS)
    return _GS


def prior(w):
    """dict of booleans for C-0024 P1/P2/P3, C-0026 T1, C-0027 T2, C-0029 G-self; plus 'near' flag."""
    N = Decimal(sum(x * x for x in w))
    rt = N.sqrt()
    v = [Decimal(x) / rt for x in w[:4]]
    a, b, c = v[0], v[1], v[2]
    r2 = Decimal(2).sqrt()
    h = r2 - a - b
    Q = 1 - a * a - b * b
    m = c
    eps = Decimal(10) ** -40
    near = []

    def le(x, y):
        if abs(x - y) < eps:
            near.append(1)
        return x <= y
    out = {}
    out["P1"] = le(2 * r2 / 3, a)
    out["P2"] = le(Q, min(h * h, (h + 2 * b) ** 2 / 2, (h + 2 * a) ** 2 / 3, (h + 2 * a + 2 * b) ** 2 / 4))
    out["P3"] = Q > 0 and le(m, h / 2) and le(3 * h, Q.sqrt())
    L = Decimal(sum(w)) / rt
    out["T1"] = le(L, r2 + 2 * b)
    L3 = Decimal(sum(w[3:])) / rt
    m3 = v[3] if len(v) > 3 else Decimal(0)
    lam = Decimal(0)
    for x in (a - b + c, -a + b + c, a - b - c, -a + b - c, -a - b + c, -a - b - c):
        T = r2 - x
        if T < L3:
            lam += L3 - T + 2 * m3
    out["T2"] = le(lam, 2 * h)
    gs = False
    if Q > 0 and h > 0:
        z = Q.sqrt() / h
        mu = m / h
        if z < Decimal("0.5"):
            gs = le(mu, Decimal(123) / 1000 * z)
        elif z >= 8:
            gs = le(mu, Decimal(27) / 250)
        else:
            cells = gself_cells()
            i0 = bisect.bisect_right(_GS_KEYS, z) - 1   # z1 <= z
            for d1, d2, ks in cells[max(0, i0 - 1):i0 + 2]:
                if d1 <= z <= d2 and le(mu, ks):
                    gs = True
                    break
    out["G"] = gs
    out["near"] = bool(near)
    out["prev"] = any(out[k] for k in ("P1", "P2", "P3", "T1", "T2", "G"))
    out["lattice"] = a + b + c >= r2
    out["m3_ge_h"] = m3 >= h
    return out


# ---------------- families ----------------
def families():
    for K in range(3, 41):
        for k in list(range(1, min(200, 2 * K * K) + 1)) + list(range(201, 2 * K * K + 1, 5)):
            yield "F1", (K, K, K) + (1,) * k
    for K in (60, 80):
        for k in range(K, int(1.6 * K * K), max(1, K // 2)):
            yield "F1", (K, K, K) + (1,) * k
    for K in range(8, 41, 4):
        for L in range(max(3, K // 2), K + 1, 3):
            for M in range(max(2, L // 2), L + 1, 3):
                for k in range(1, 2 * K * K, K):
                    yield "F2", (K, L, M) + (1,) * k
    for K in (12, 20, 28, 36):
        for L in (K, (3 * K) // 4):
            for M in (L, (2 * L) // 3):
                for q in (0, K, 4 * K, K * K):
                    for p in range(1, (K * K) // 4, max(1, K // 6) if q < K * K else K):
                        yield "F3", (K, L, M) + (2,) * p + (1,) * q


def main():
    quick = sys.argv[1:] == ["quick"]
    tab = load_table()
    hsh = hashlib.sha256()
    stats = {}
    worst_cov = None          # min exact slack among G3(master)-covered
    nearest = None            # min master bound >= 0
    min_gap = None            # min (exact - master bound) over all vectors with bound defined
    viol = 0
    poly_checks = 0
    new_examples = {}
    unc_examples = []
    form_counts = {"M": 0, "Tb": 0, "Bd": 0, "Tb_not_M": 0, "Bd_not_Tb": 0}
    for fam, w in families():
        if quick and len(w) > 60:
            continue
        ex, hits = exact_slack(w)
        if len(w) <= 26:
            s_, i_, tot = poly.hit_counts(list(w))
            assert s_ == hits, (w, s_, hits)
            poly_checks += 1
        if ex < 0:
            print("COUNTEREXAMPLE", w, ex)
            viol += 1
        bnd = g3_master(w)
        M = bnd is not None and bnd >= 0
        Tb = g3_table(w, tab)
        Bd = g3_band(w)
        if bnd is not None:
            gap = ex - bnd
            if gap < 0:
                print("G3 BOUND VIOLATED", w, float(ex), float(bnd))
                viol += 1
            if min_gap is None or gap < min_gap[0]:
                min_gap = (gap, w)
        if (Tb or Bd) and ex < 0:
            viol += 1
        G3 = M or Tb or Bd
        pr = prior(w)
        hsh.update(("%s %s %s %d%d%d\n" % (fam, w[:3] + (len(w),), ex, M, Tb, Bd)).encode())
        st = stats.setdefault(fam, {"n": 0, "lat": 0, "G3": 0, "prev": 0, "new": 0, "new_lat": 0,
                                     "unc": 0, "unc_lat": 0, "near": 0})
        st["n"] += 1
        st["lat"] += pr["lattice"]
        st["G3"] += G3
        st["prev"] += pr["prev"]
        st["near"] += pr["near"]
        form_counts["M"] += M
        form_counts["Tb"] += Tb
        form_counts["Bd"] += Bd
        form_counts["Tb_not_M"] += Tb and not M
        form_counts["Bd_not_Tb"] += Bd and not Tb
        if G3:
            if worst_cov is None or ex < worst_cov[0]:
                worst_cov = (ex, w)
            if M and (nearest is None or bnd < nearest[0]):
                nearest = (bnd, w, ex)
        if G3 and not pr["prev"]:
            st["new"] += 1
            st["new_lat"] += pr["lattice"]
            key = (fam, w[:3])
            if key not in new_examples or len(w) < len(new_examples[key][0]):
                new_examples[key] = (w, ex, M, Tb, Bd)
        if not G3 and not pr["prev"]:
            st["unc"] += 1
            st["unc_lat"] += pr["lattice"]
            if len(unc_examples) < 4000:
                unc_examples.append((w, ex, pr["m3_ge_h"]))

    def short(w):
        out, i = [], 0
        while i < len(w):
            j = i
            while j < len(w) and w[j] == w[i]:
                j += 1
            out.append("%d^%d" % (w[i], j - i) if j - i > 1 else str(w[i]))
            i = j
        return "(" + ",".join(out) + ")"
    print("poly cross-checks (n<=26):", poly_checks)
    for fam, st in stats.items():
        print(fam, st)
    print("forms:", form_counts)
    print("violations (exact slack < 0, or exact < G3 bound, or table/band-covered with negative slack):", viol)
    if worst_cov:
        print("min exact slack among G3-covered: %s ~ %.6f at %s" % (worst_cov[0], float(worst_cov[0]), short(worst_cov[1])))
    if nearest:
        print("nearest-to-boundary (smallest master bound >= 0): bound %.3e, exact slack %.6f at %s"
              % (float(nearest[0]), float(nearest[2]), short(nearest[1])))
    if min_gap:
        print("min (exact - master bound): %.6f at %s" % (float(min_gap[0]), short(min_gap[1])))
    print("newly covered examples (shortest per head triple, first 25):")
    for key in sorted(new_examples)[:25]:
        w, ex, M, Tb, Bd = new_examples[key]
        print("  %s %s n=%d exact slack %.5f forms M=%d Tb=%d Bd=%d" % (key[0], short(w), len(w), float(ex), M, Tb, Bd))
    print("still uncovered examples (lattice first, largest n per head, 15):")
    seen = {}
    for w, ex, deep in unc_examples:
        seen[w[:3]] = (w, ex, deep)
    for w, ex, deep in sorted(seen.values(), key=lambda t: -len(t[0]))[:15]:
        print("  %s n=%d exact slack %.5f m3>=h:%s" % (short(w), len(w), float(ex), deep))
    print("digest", hsh.hexdigest())
    sys.exit(1 if viol else 0)




def ranges(Ks=(10, 15, 20, 25, 30, 40, 60)):
    """(K,K,K,1^k), k = 1..2K^2: maximal k-intervals of G3-master coverage and of prior coverage;
    exact slack at interval endpoints.  Lattice iff k <= 1.5 K^2 (a+b+c >= sqrt2 <=> 2k <= 3K^2)."""
    for K in Ks:
        cur = None
        segs = []
        for k in range(1, 2 * K * K + 1):
            w = (K, K, K) + (1,) * k
            bnd = g3_master(w)
            M = bnd is not None and bnd >= 0
            P = prior(w)["prev"]
            lab = ("G3" if M else "") + ("+prev" if P else "") or "none"
            if cur is None or cur[0] != lab:
                if cur:
                    segs.append(cur)
                cur = [lab, k, k]
            else:
                cur[2] = k
        segs.append(cur)
        print("K=%d lattice k<=%d:" % (K, (3 * K * K) // 2),
              "; ".join("%s k=%d..%d" % tuple(sg) for sg in segs))
        for lab, k0, k1 in segs:
            if lab == "none" or lab == "G3":
                for k in sorted({k0, k1}):
                    ex, _ = exact_slack((K, K, K) + (1,) * k)
                    print("    %s endpoint k=%d exact slack %.5f" % (lab, k, float(ex)))


if __name__ == "__main__":
    ranges() if sys.argv[1:] == ["ranges"] else main()
