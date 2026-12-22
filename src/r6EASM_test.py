"""Reviewer EASM, Stage 1: exact tests of the assembly of Theorem E.

Run:  python3 -m src.r6EASM_test --seed 20261221 --nrand 130000
Integer vectors only.  Every comparison with sqrt(2)*||a|| = sqrt(2S) is decided
on integers by squaring (S = sum a_i^2).  numpy int64 is used only to hold the
2^N integer sums of a full sign enumeration (N <= 14); all magnitudes stay
far below 2^62 (asserted).  Vectors with N > 14 use an exact dict convolution.
"""
import argparse
import random
import sys
from math import isqrt

import numpy as np

CASES = ["C0:N<=2[A4]", "C1:N=3[A4]", "C2a:n=0,v<=1/4[A7,A8]",
         "C2b:n=0,1/4<v<10[A7,(M)]", "C2c:n=0,v>=10[A6,A7]",
         "C3a:n in{1,2},v>=10[A6]", "C3b:n in{1,2},v<10[X]", "C4:n>=3[A6]"]


def normalise(vec):
    return sorted((abs(x) for x in vec if x != 0), reverse=True)


def sign_AB(A, B, twoS):
    """sign of A + B*sqrt(twoS), integers, B >= 0."""
    if B == 0:
        return (A > 0) - (A < 0)
    if A >= 0:
        return 1
    l, r = B * B * twoS, A * A
    return (l > r) - (l < r)


def cmp_W_ch2(W, num, den, p, twoS):
    """sign of W - (num/den)*h^2, h = sqrt(twoS) - p >= 0.
    den*W - num*(twoS + p^2) + 2*num*p*sqrt(twoS)."""
    return sign_AB(den * W - num * (twoS + p * p), 2 * num * p, twoS)


def classify(a):
    """a: sorted positive integers.  Returns (list of matching cases, info).
    Each case has its own independent predicate (no if/elif chain)."""
    N = len(a)
    S = sum(x * x for x in a)
    twoS = 2 * S
    a1 = a[0]
    a2 = a[1] if N >= 2 else 0
    p = a1 + a2
    assert p * p <= twoS                      # h >= 0 (A4, Cauchy-Schwarz)
    h0 = (p * p == twoS)
    res = a[2:]
    big = [x for x in res if (x + p) ** 2 > twoS]       # a_i > h
    small = [x for x in res if (x + p) ** 2 <= twoS]    # a_i <= h
    eqh = [x for x in res if (x + p) ** 2 == twoS]      # a_i = h exactly
    n = len(big)
    W = sum(x * x for x in small)
    info = dict(N=N, n=n, h0=h0, a3eqh=(N >= 3 and (a[2] + p) ** 2 == twoS),
                anyeqh=bool(eqh), v0=(W == 0))
    if h0:
        assert N == 2 and a1 == a2            # A4: h = 0 iff N = 2, a1 = a2
        c14 = c10 = None
    else:
        c14 = cmp_W_ch2(W, 1, 4, p, twoS)     # sign(v - 1/4)
        c10 = cmp_W_ch2(W, 10, 1, p, twoS)    # sign(v - 10)
    info.update(v_eq_quarter=(c14 == 0), v_eq_10=(c10 == 0), c14=c14, c10=c10)
    m = []
    if N <= 2:
        m.append(0)
    if N == 3:
        m.append(1)
    if N >= 4 and n == 0 and c14 <= 0:
        m.append(2)
    if N >= 4 and n == 0 and c14 > 0 and c10 < 0:
        m.append(3)
    if N >= 4 and n == 0 and c10 >= 0:
        m.append(4)
    if N >= 4 and n in (1, 2) and c10 >= 0:
        m.append(5)
    if N >= 4 and n in (1, 2) and c10 < 0:
        m.append(6)
    if N >= 4 and n >= 3:
        m.append(7)
    # component hypotheses (as stated in the packet), independent of the split
    hyp = dict(
        A4=(N <= 3 or h0),
        A6=((not h0) and (n >= 3 or c10 >= 0)),
        A7=(n == 0 and N >= 3),
        A8=(n == 0 and N >= 3 and (not h0) and c14 <= 0),
        M=(n == 0 and (not h0) and c14 >= 0 and c10 <= 0),
        X=((not h0) and n in (1, 2) and c10 < 0),
    )
    return m, info, hyp, (S, twoS, p, a1 - a2, sum(res), W)


def all_sums(vals):
    s = np.zeros(1, dtype=np.int64)
    for x in vals:
        s = np.concatenate((s + x, s - x))
    return s


def conv_dist(vals):
    d = {0: 1}
    for x in vals:
        e = {}
        for k, c in d.items():
            e[k + x] = e.get(k + x, 0) + c
            e[k - x] = e.get(k - x, 0) + c
        d = e
    return d


def stats_enum(a, twoS, p, d):
    """exact counts by full sign enumeration (N <= 14)."""
    N = len(a)
    assert sum(a) < 2 ** 30
    full = all_sums(a)
    tc = int(np.count_nonzero((full > 0) & (full * full > twoS)))
    bd = int(np.count_nonzero((full > 0) & (full * full == twoS)))
    R = all_sums(a[2:])
    aR = np.abs(R)
    c0 = int(np.count_nonzero((aR + p) ** 2 <= twoS))
    c0bd = int(np.count_nonzero((aR + p) ** 2 == twoS))
    T2 = int(np.count_nonzero((aR + d) ** 2 > twoS))
    T3 = int(np.count_nonzero((aR - d > 0) & ((aR - d) ** 2 > twoS)))
    T4 = int(np.count_nonzero((aR - p > 0) & ((aR - p) ** 2 > twoS)))
    inpp = (R + p > 0) & ((R + p) ** 2 > twoS)          # tail patterns with ++
    tpp = int(np.count_nonzero(inpp))
    rpos = int(np.count_nonzero(R > 0))
    same = bool(np.array_equal(inpp, R > 0))
    return dict(tc=tc, bd=bd, c0=c0, c0bd=c0bd, T=T2 + T3 + T4, tpp=tpp,
                rpos=rpos, same=same, M=R.size)


def stats_conv(a, twoS, p, d):
    """same counts by exact convolution (any N)."""
    full = conv_dist(a)
    tc = sum(c for k, c in full.items() if k > 0 and k * k > twoS)
    bd = sum(c for k, c in full.items() if k > 0 and k * k == twoS)
    Rd = conv_dist(a[2:])
    c0 = sum(c for k, c in Rd.items() if (abs(k) + p) ** 2 <= twoS)
    c0bd = sum(c for k, c in Rd.items() if (abs(k) + p) ** 2 == twoS)
    T2 = sum(c for k, c in Rd.items() if (abs(k) + d) ** 2 > twoS)
    T3 = sum(c for k, c in Rd.items() if abs(k) - d > 0 and (abs(k) - d) ** 2 > twoS)
    T4 = sum(c for k, c in Rd.items() if abs(k) - p > 0 and (abs(k) - p) ** 2 > twoS)
    tpp = sum(c for k, c in Rd.items() if k + p > 0 and (k + p) ** 2 > twoS)
    rpos = sum(c for k, c in Rd.items() if k > 0)
    same = all(((k + p > 0 and (k + p) ** 2 > twoS) == (k > 0)) for k in Rd)
    return dict(tc=tc, bd=bd, c0=c0, c0bd=c0bd, T=T2 + T3 + T4, tpp=tpp,
                rpos=rpos, same=same, M=sum(Rd.values()))


def solve_head(res, h, rng, pmax=4000):
    """find (a1,a2) with a2 >= max(res) and sqrt(2S) = a1+a2+h exactly:
    (a1-a2)^2 = 2*h*p + h^2 - 2Q."""
    Q = sum(x * x for x in res)
    mx = max(res) if res else 1
    sols = []
    for p in range(2 * mx, pmax):
        d2 = 2 * h * p + h * h - 2 * Q
        if d2 < 0:
            continue
        dd = isqrt(d2)
        if dd * dd == d2 and (dd - p) % 2 == 0 and p - dd >= 2 * mx:
            sols.append(((p + dd) // 2, (p - dd) // 2))
            if len(sols) >= 6:
                break
    return sols


def dress(a, rng, maxlen=14):
    """random signs, random permutation, random zeros (keeping length <= maxlen),
    random positive integer scale."""
    v = [x * rng.choice((1, -1)) for x in a]
    k = rng.choice((1, 1, 1, 2, 3, 7))
    v = [x * k for x in v]
    z = rng.randint(0, max(0, min(3, maxlen - len(v))))
    v += [0] * z
    rng.shuffle(v)
    return v


def gen(rng, nrand):
    out = []                                   # (tag, vector)
    # 1. random
    for _ in range(nrand):
        L = rng.randint(1, 14)
        M = rng.choice((2, 3, 5, 10, 30, 100, 1000))
        v = [rng.randint(-M, M) for _ in range(L)]
        if not any(v):
            v[rng.randrange(L)] = rng.choice((-1, 1)) * rng.randint(1, M)
        out.append(("rand", v))
    # 2. two heads + residual of mixed sizes (many equality / near-miss)
    for _ in range(40000):
        K1 = rng.randint(2, 400)
        K2 = rng.randint(max(1, K1 - isqrt(4 * K1) - 2), K1)
        S0 = 2 * (K1 * K1 + K2 * K2)
        hh = max(1, isqrt(S0) - K1 - K2 + 1)
        k = rng.randint(1, 10)
        res = [rng.randint(1, max(1, min(K2, rng.choice((hh, 2 * hh, 4 * hh, K2)))))
               for _ in range(k)]
        out.append(("heads", dress([K1, K2] + res, rng)))
    # 3. equality families
    for _ in range(12000):                     # (K1,K2,1^k), k odd
        k = rng.choice((1, 3, 5, 7, 9, 11))
        K2 = rng.randint(1, 300)
        K1 = K2 + rng.randint(0, 40)
        out.append(("K1K2ones", dress([K1, K2] + [1] * k, rng)))
    for _ in range(8000):                      # (x,y,y)
        y = rng.randint(1, 200)
        x = rng.randint(1, 6 * y)
        out.append(("xyy", dress([x, y, y], rng)))
    named = [[15, 15, 5, 2], [313, 217, 104, 32, 32], [7, 7, 3, 3, 3, 1]]
    for nm in named:
        out.append(("named", list(nm)))
        for _ in range(200):
            out.append(("named", dress(nm, rng)))
        # near-misses: +-1 on one coordinate of a scaled copy
        for sc in (1, 2, 3, 5, 10, 50):
            for i in range(len(nm)):
                for dl in (-1, 1):
                    w = [x * sc for x in nm]
                    w[i] += dl
                    out.append(("named_pm1", dress(w, rng)))
    # 4. constructed boundaries
    cnt = dict(a3h=0, vq=0, v10=0)
    for _ in range(30000):
        kind = rng.choice(("a3h", "a3h_big", "vq", "vq_big", "v10", "v10_big"))
        if kind.startswith("a3h"):
            h = rng.randint(1, 30)
            res = [h] + [rng.randint(1, h) for _ in range(rng.randint(0, 6))]
            if kind == "a3h_big":
                res += [rng.randint(h + 1, 3 * h + 1) for _ in range(rng.randint(1, 3))]
        elif kind.startswith("vq"):
            c = rng.randint(1, 6)
            base = rng.choice(([3, 4], [1, 1, 1, 1], [5, 12], [1, 2, 2], [2, 3, 6],
                               [1] * 9, [2, 2, 1], [8, 15], [1, 1, 1, 1, 2, 2, 2]))
            res = [c * x for x in base]
            h = 2 * isqrt(sum(x * x for x in res))
            if kind == "vq_big":
                res += [rng.randint(h + 1, 3 * h) for _ in range(rng.randint(1, 3))]
        else:
            c = rng.randint(1, 5)
            base = rng.choice(([1] * 10, [3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 1],
                               [2] * 9 + [1] * 4))
            # sum of squares = 10*h0^2 with h0 = 1, 3, 2
            h = c * isqrt(sum(x * x for x in base) // 10)
            res = [c * x for x in base]
            if kind == "v10_big" and len(res) <= 11:
                res += [rng.randint(h + 1, 3 * h + 2)
                        for _ in range(rng.randint(1, 12 - len(res)))]
        res.sort(reverse=True)
        sols = solve_head(res, h, rng)
        if not sols:
            continue
        a1, a2 = rng.choice(sols)
        cnt[kind.split("_")[0]] += 1
        out.append(("bdry_" + kind, dress([a1, a2] + res, rng)))
    for _ in range(3000):                      # h = 0
        k = rng.randint(1, 10 ** 6)
        out.append(("h0", dress([k, k], rng)))
    for _ in range(9000):                      # N <= 3
        L = rng.randint(1, 3)
        M = rng.choice((2, 5, 20, 1000))
        out.append(("short", dress([rng.randint(1, M) for _ in range(L)], rng)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261221)
    ap.add_argument("--nrand", type=int, default=130000)
    ap.add_argument("--xcheck", type=int, default=3000)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    vecs = gen(rng, args.nrand)
    extra = [("named18", [160, 158, 18] + [1] * 15),
             ("named18", [-1] * 7 + [0, 158, -18, 160] + [1] * 8)]
    per_case = {c: dict(n=0, eq=0, c0pos=0, c0pos_Tpos=0, c0pos_T0=0, mincentre=0)
                for c in CASES}
    per_tag = {}
    bd = dict(N1=0, N2=0, N3=0, h0=0, a3_eq_h=0, some_ai_eq_h=0, v_eq_quarter=0,
              v_eq_10=0, n12_v_ge10=0, n_ge3_v_lt_quarter=0, v0_n1=0, v0_n2=0,
              v0_n_ge3=0, c0zero_n0=0, T0_c0pos=0, had_zero=0, had_neg=0,
              unsorted=0)
    viol = dict(unassigned=0, double=0, identity=0, cfinal=0, E_main=0, Ei=0,
                Eii=0, s_lt=0, tailset=0, boundary_at_eq=0, A7=0, A8=0, M=0,
                A6=0, X=0, A4=0, A3=0, xcheck=0, central_bdry_at_eq=0)
    ei_but_not_eq = 0
    tailset_but_not_eq = 0
    n_eq = 0
    n_total = 0
    first_viol = []
    maxratio = (0, 1)
    xc = 0
    for tag, v in vecs + extra:
        a = normalise(v)
        N = len(a)
        m, info, hyp, (S, twoS, p, d, s, W) = classify(a)
        n_total += 1
        per_tag[tag] = per_tag.get(tag, 0) + 1
        if len(m) == 0:
            viol["unassigned"] += 1
            first_viol.append(("unassigned", v))
            continue
        if len(m) > 1:
            viol["double"] += 1
            first_viol.append(("double", v))
        case = CASES[m[0]]
        if N <= 14:
            st = stats_enum(a, twoS, p, d)
            if xc < args.xcheck and n_total % 60 == 0:
                xc += 1
                if stats_conv(a, twoS, p, d) != st:
                    viol["xcheck"] += 1
                    first_viol.append(("xcheck", v))
        else:
            st = stats_conv(a, twoS, p, d)
        tc, c0, T, M = st["tc"], st["c0"], st["T"], st["M"]
        full = 1 << N
        assert M == (1 << max(N - 2, 0))
        bad = []
        # identity C-0013 in counts (N >= 2): 2*tc = M - c0 + T
        if N >= 2 and 2 * tc != M - c0 + T:
            bad.append("identity")
        if N == 1 and tc != 0:
            bad.append("identity")
        if 8 * tc > full:
            bad.append("cfinal")
        eq = (8 * tc == full)
        if eq != (c0 == 0):
            bad.append("E_main")
        if st["tpp"] == tc and not eq:
            ei_but_not_eq += 1
        if st["same"] and st["tpp"] == tc and not eq:
            tailset_but_not_eq += 1
        if eq:
            n_eq += 1
            if st["tpp"] != tc:
                bad.append("Ei")
            if c0 != 0:
                bad.append("Eii")
            if not ((s + d) ** 2 < twoS):
                bad.append("s_lt")
            if not (st["same"] and st["tpp"] == tc and st["rpos"] == tc):
                bad.append("tailset")
            if st["bd"] != 0:
                bad.append("boundary_at_eq")
            if st["c0bd"] != 0:
                bad.append("central_bdry_at_eq")
        # component conclusions wherever the component hypotheses hold
        if hyp["A4"]:
            if N <= 2 and not (c0 == M and tc == 0):
                bad.append("A4")
            if N == 3 and not (8 * tc in (0, full) and eq == (c0 == 0)
                               and eq == (sum(a) ** 2 > twoS)):
                bad.append("A4")
        if c0 == 0 and not info["h0"] and not (T == 0 and eq and (s + d) ** 2 < twoS):
            bad.append("A3")
        if hyp["A7"] and c0 == 0:
            bad.append("A7")
        if hyp["A8"] and not 8 * tc < full:
            bad.append("A8")
        if hyp["M"] and not (10 ** 6 * (M - c0 + T) <= (10 ** 6 - 3) * M):
            bad.append("M")
        if hyp["A6"]:
            if not (T <= c0 and (c0 == 0 or T < c0)):
                bad.append("A6")
            if c0 > 0 and T * maxratio[1] > maxratio[0] * c0:
                maxratio = (T, c0)
        if hyp["X"] and T > 0 and not c0 > T:
            bad.append("X")
        for b in bad:
            viol[b] += 1
            if len(first_viol) < 20:
                first_viol.append((b, v))
        pc = per_case[case]
        pc["n"] += 1
        pc["eq"] += eq
        if c0 > 0:
            pc["c0pos"] += 1
            if T > 0:
                pc["c0pos_Tpos"] += 1
            else:
                pc["c0pos_T0"] += 1
                bd["T0_c0pos"] += 1
            if N >= 3 and c0 == 2:
                pc["mincentre"] += 1
        n, c14, c10 = info["n"], info["c14"], info["c10"]
        bd["N1"] += (N == 1)
        bd["N2"] += (N == 2)
        bd["N3"] += (N == 3)
        bd["h0"] += info["h0"]
        bd["a3_eq_h"] += info["a3eqh"]
        bd["some_ai_eq_h"] += info["anyeqh"]
        bd["v_eq_quarter"] += bool(info["v_eq_quarter"])
        bd["v_eq_10"] += bool(info["v_eq_10"])
        if N >= 4:
            bd["n12_v_ge10"] += (n in (1, 2) and c10 >= 0)
            bd["n_ge3_v_lt_quarter"] += (n >= 3 and c14 < 0)
            bd["v0_n1"] += (n == 1 and info["v0"])
            bd["v0_n2"] += (n == 2 and info["v0"])
            bd["v0_n_ge3"] += (n >= 3 and info["v0"])
        if N >= 3 and n == 0 and c0 == 0:
            bd["c0zero_n0"] += 1
        bd["had_zero"] += any(x == 0 for x in v)
        bd["had_neg"] += any(x < 0 for x in v)
        bd["unsorted"] += (list(v) != sorted(v, reverse=True))
    print("seed", args.seed, "vectors", n_total, "(length<=14:", n_total - len(extra),
          ", length 18:", len(extra), ")")
    print("per generator tag:", per_tag)
    print("case table: case | vectors | equality(tail=1/8) | c0>0 | c0>0&SumT>0 |"
          " c0>0&SumT=0 | minimal centre (exactly 2 central patterns)")
    tot = 0
    for c in CASES:
        pc = per_case[c]
        tot += pc["n"]
        print("  %-28s %7d %7d %7d %7d %7d %7d" % (c, pc["n"], pc["eq"], pc["c0pos"],
              pc["c0pos_Tpos"], pc["c0pos_T0"], pc["mincentre"]))
    print("sum over cases:", tot, " unassigned:", viol["unassigned"],
          " doubly assigned:", viol["double"])
    print("boundary counts:", bd)
    print("equality cases total:", n_eq)
    print("violations:", viol)
    print("conv-vs-enumeration cross-checks run:", xc)
    print("(E-i) holds [tail set inside {e1=e2=+}] but tail != 1/8:", ei_but_not_eq)
    print("tail set == {e1=e2=+, R>0} but tail != 1/8:", tailset_but_not_eq)
    print("max SumT/c0 seen in A6 region (c0>0): %d/%d" % maxratio)
    print("first violations:", first_viol[:20])
    nv = sum(viol.values())
    print("TOTAL VIOLATIONS:", nv)
    return 0 if nv == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
