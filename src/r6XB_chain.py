"""Reviewer XB: exact test of every link of the blind proof of Theorem X.

  python3 -m src.r6XB_chain 2 <count> <seed>
  python3 -m src.r6XB_chain 1 <count> <seed>

All quantities live in Q(sqrt(m)), m = 2*sum(a_i^2); every comparison is exact.
Units: everything divided by h = sqrt(m) - a1 - a2.
"""
import random
import sys
from fractions import Fraction as Fr

from src.ext_round4 import one, two
from src.r6XB_fals import gen
from src.r6XB_lib import QS, classify, counts, dist, floor_qs, qmax, root


class Fail(Exception):
    pass


def need(cond, msg, vec):
    if not cond:
        raise Fail(f"{msg} :: {vec}")


def interp(vals, lo, hi, t):
    """Piecewise linear through integer nodes lo..hi (vals[i-lo]), constant outside.
    t is QS (already multiplied by the grid density).  Returns QS/Fraction numerator."""
    if t <= lo:
        return vals[0]
    if t >= hi:
        return vals[hi - lo]
    i = floor_qs(t)
    return vals[i - lo] + (vals[i + 1 - lo] - vals[i - lo]) * (t - i)


# ------------------------------------------------------------------ n = 2
def chain2(vec, st):
    cl = classify(vec)
    m, p = cl["m"], cl["p"]
    rt = root(m)
    h = rt - p
    need(h > 0, "h>0", vec)
    C1, C2 = cl["big"]
    small = cl["small"]
    W = cl["W"]
    a, b, c1, c2 = vec[0] / h, vec[1] / h, C1 / h, C2 / h
    need(a >= b and b >= c1 and c1 >= c2 and c2 > 1, "order", vec)
    need(all(t / h <= 1 for t in small), "small steps <= 1", vec)
    x, L, d = c1 - c2, c1 + c2, a - b
    Delta = c1 * c1 + c2 * c2 - L
    v = W / (h * h)
    U = v + Delta
    t2, t3, t4 = 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b
    need(t2 == L + U + (d - 1) * (d - 1) / 2, "t2 identity", vec)
    need(t3 == L + U + (d + 1) * (d + 1) / 2, "t3 identity", vec)
    need(t4 == 2 * L + 2 * U + d * d, "t4 identity", vec)
    need(v < 10, "v<10", vec)
    dY = dist(small)
    tot = 2 ** len(small)
    atoms = [(Fr(yo) / h if yo else QS(0, 0, m), yo, c) for yo, c in dY.items()]
    atoms = [(y if isinstance(y, QS) else QS(y, 0, m), yo, c) for y, yo, c in atoms]

    def Q(t):
        return Fr(sum(c for y, _, c in atoms if y > t), tot)

    def P(z):
        return Fr(sum(c for y, _, c in atoms if y - z <= 1 and y - z >= -1), tot)

    cuts = [ti - z for ti in (t2, t3, t4) for z in (L, x, -x, -L)]
    Px, PL = P(x), P(L)
    Qs = [Q(t) for t in cuts]
    SQ = sum(Qs)
    D = Px + PL - SQ
    c0, T2, T3, T4, tot4 = counts(vec)
    need(Fr(c0, tot4) == (Px + PL) / 2, "c0 = (Px+PL)/2", vec)
    need(Fr(T2 + T3 + T4, tot4) == SQ / 2, "SumT = (1/2) sum of 12 Q", vec)
    sumT_pos = SQ > 0
    need(sumT_pos == (Qs[0] > 0), "SumT>0 iff Q(t2-L)>0", vec)
    need(all(t >= cuts[0] for t in cuts), "t2-L is the smallest cutoff", vec)
    need(cuts[0] >= 1 + x, "t2-L >= 1+x", vec)
    ymax = max(dY)
    need(sumT_pos == (ymax / h > cuts[0] if ymax else False), "SumT>0 iff maxY>t2-L", vec)
    st["sumT>0"] += sumT_pos
    if x == 0 and sumT_pos:
        st["x=0,sumT>0"] += 1
    if W == 0:
        st["v=0"] += 1
        need(SQ == 0, "v=0 => SumT=0", vec)
        need(all(t > 0 for t in cuts), "v=0: all cutoffs positive", vec)
        return
    vx = v + x * x
    if vx <= 1:
        # ---------------- branch A
        st["branchA"] += 1
        if sumT_pos:
            st["branchA_sumT>0"] += 1
        if vx == 1:
            st["boundary v+x^2=1"] += 1
        srt = sorted(cuts, key=float)
        need(all(srt[i] <= srt[i + 1] for i in range(11)), "sort exact", vec)
        for j, s in enumerate(srt, 1):
            need(s > 0 and s * s >= j * v, f"s_j >= sqrt(jv), j={j}", vec)
        # pointwise strict counting on {Y>0}
        for y, yo, c in atoms:
            cnt = sum(1 for s in cuts if y > s)
            if yo > 0:
                need(cnt < y * y / v, "N(Y) < Y^2/v on Y>0", vec)
            else:
                need(cnt == 0, "N(Y)=0 on Y<=0", vec)
        need(2 * sum(c * yo * yo for _, yo, c in atoms if yo > 0) == tot * W,
             "E Y+^2 = v/2 exactly", vec)
        need(Px >= Fr(1, 2), "Px >= 1/2 (C-FINAL consequence)", vec)
        # the C-FINAL instance itself: Pr(W + s eps' > 2s) <= 1/8 with W = Y + x eps
        s2 = vx                                       # s^2 = v + x^2  (h-units)
        prW = Fr(sum(c for y, _, c in atoms for sg in (1, -1)
                     if y + sg * x > 0 and (y + sg * x) * (y + sg * x) > s2), 2 * tot)
        need(prW <= Fr(1, 4), "Pr(W>s) <= 1/4", vec)
        need(SQ < Fr(1, 2), "sum Q < 1/2 strictly (v>0)", vec)
        need(D > 0, "D>0 in branch A", vec)
    if vx >= 1:
        # ---------------- branch B
        st["branchB"] += 1
        if sumT_pos:
            st["branchB_sumT>0"] += 1
        r = c2 - 1
        need(Delta == x + x * x + 2 * r * (1 + x + r), "Delta identity", vec)
        need(U - (L - 1) == v - 1 + (c1 - 1) * (c1 - 1) + (c2 - 1) * (c2 - 1),
             "U-(L-1) identity", vec)
        need(U > L - 1, "U > L-1 strictly", vec)
        w = qmax(QS(1, 0, m), v)
        need(U > x + w, "U > x+w strictly", vec)
        need(L > x + 2, "L > x+2", vec)
        first = qmax(t2 - L, L + 1)
        need(Qs[0] - PL <= Q(first), "B1: Q(t2-L)-PL <= Q(max(t2-L,L+1))", vec)
        matched = [first - x, t3 - L - x, t2 - 2 * x, t2, t3 - 2 * x, t3,
                   t4 - L - x, t2 + L - x, t3 + L - x, t4 - 2 * x, t4, t4 + L - x]

        def Sw(ww):
            return [qmax(QS(3, 0, m), ww), ww + Fr(1, 2), ww + 2, ww + 2,
                    ww + Fr(5, 2), ww + Fr(5, 2), 2 * ww + 2, ww + 4,
                    ww + Fr(9, 2), 2 * ww + 4, 2 * ww + 4, 2 * ww + 6]
        SW = Sw(w)
        need(all(mt >= s for mt, s in zip(matched, SW)), "B2: cutoffs >= S(w) matched", vec)
        SQ1 = SQ - Qs[0] + Q(first)                   # after B1 (P_L spent)
        need(D >= Px - SQ1, "D >= Px - sum after B1", vec)
        rows = [k for k, row in enumerate(two.ROWS_N2) if row[0] <= 8 * w and 8 * w < row[1]]
        need(len(rows) == 1, "exactly one row with l <= 8w < u", vec)
        k = rows[0]
        l, u, J, B, G = two.ROWS_N2[k]
        st["rows2"].add(k)
        need(u > 8 * v, "u > 8v strictly", vec)
        SL = Sw(QS(Fr(l, 8), 0, m))
        Gfull = [G[max(0, min(i + J, len(G) - 1))] for i in range(-J, 10 * J + 1)]
        EN_w = EN_l = Eg = EYg = Ek = QS(0, 0, m)
        Ecent = Fr(0)
        gvals = []
        for y, yo, c in atoms:
            t = y - x
            pr = Fr(c, tot)
            nw = sum(1 for s in SW if t > s)
            nl = sum(1 for s in SL if t > s)
            need(nl >= nw, "N_{l/8} >= N_w pointwise", vec)
            cent = 1 if (t <= 1 and t >= -1) else 0
            gv = interp(Gfull, -J, 10 * J, t * J) * Fr(1, B)
            gv = gv if isinstance(gv, QS) else QS(gv, 0, m)
            need(gv >= 0, "g >= 0", vec)
            kv = t * gv + cent - nl
            need(kv >= 0, "k = t g + H_l >= 0 at atoms", vec)
            gvals.append((float(y), gv))
            EN_w = EN_w + pr * nw
            EN_l = EN_l + pr * nl
            Ecent += pr * cent
            Eg = Eg + pr * gv
            EYg = EYg + pr * (y * gv)
            Ek = Ek + pr * kv
        need(Ecent == Px, "E 1[-1,1](Y-x) = Px", vec)
        need(EN_w >= SQ1, "B2: E N_w(Y-x) >= sum of cutoffs after B1", vec)
        EH = Px - EN_l
        need(D >= EH, "D >= E H_l(Y-x)", vec)
        need(Ek == x * (-1) * Eg + EYg + EH, "E k = E[(Y-x)g] + E H_l", vec)
        fac = u / (8 * v)
        need(fac > 1, "u/(8v) > 1", vec)
        need(EYg >= 0, "E[Y g(Y-x)] >= 0", vec)
        need(Ek >= fac * EYg, "(S2) integrated: E k >= (u/8v) E[Y g(Y-x)]", vec)
        need(EH >= x * Eg + (fac - 1) * EYg, "E H_l >= x E g + (u/8v - 1) E[Y g]", vec)
        # (S2) pointwise at the actual pairs
        # (checked on the pairs produced by removing one small sign)
        if len(small) <= 6:
            for idx, bi in enumerate(small):
                rest = small[:idx] + small[idx + 1:]
                for yo_i in dist(rest):
                    vals = []
                    for sg in (1, -1):
                        t = (yo_i + sg * bi) / h - x
                        t = t if isinstance(t, QS) else QS(t, 0, m)
                        gv = interp(Gfull, -J, 10 * J, t * J) * Fr(1, B)
                        cent = 1 if (t <= 1 and t >= -1) else 0
                        nl = sum(1 for s in SL if t > s)
                        vals.append((t, gv, t * gv + cent - nl))
                    (tz, gz, kz), (ty, gy, ky) = vals
                    lhs = Fr(u, 8) * (gz - gy) / (tz - ty)
                    need(lhs <= (kz + ky) / 2, "(S2) pointwise at actual pair", vec)
                    st["S2_pairs"] += 1
        if sumT_pos:
            top = ymax / h - x
            need(top > 1, "top atom of Y-x > 1", vec)
            need(-ymax / h - x < -1, "bottom atom of Y-x < -1", vec)
            need(EYg > 0, "E[Y g(Y-x)] > 0 when SumT>0", vec)
            need(EH > 0 and D > 0, "strict: E H_l > 0 and D > 0", vec)
            if x == 0:
                st["branchB_x=0_sumT>0"] += 1
    if sumT_pos:
        need(D > 0, "THEOREM X (n=2)", vec)


# ------------------------------------------------------------------ n = 1
def chain1(vec, st):
    cl = classify(vec)
    m, p = cl["m"], cl["p"]
    rt = root(m)
    h = rt - p
    need(h > 0, "h>0", vec)
    (C,) = cl["big"]
    small = sorted(cl["small"], reverse=True)
    W = cl["W"]
    a, b, c = vec[0] / h, vec[1] / h, C / h
    need(a >= b and b >= c and c > 1, "order", vec)
    ell = c - 1
    need(ell > 0, "ell > 0", vec)
    d = a - b
    v = W / (h * h) if W else QS(0, 0, m)
    U = c * c + v
    t2, t3, t4 = 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b
    need(t2 == U + (d - 1) * (d - 1) / 2, "t2 identity", vec)
    need(t4 == 2 * U + d * d, "t4 identity", vec)
    A = qmax(QS(2, 0, m), v)
    Bq = qmax(QS(2, 0, m), v + Fr(1, 2))
    Cq = qmax(Bq + 2, 2 * v + 1)
    need(t2 - c - ell >= A and t3 - c - ell >= Bq and t4 - c - ell >= Cq, "A,B,C bounds", vec)
    need(c > 1, "2c >= 2", vec)
    Tl = [A, Bq, Cq, A + 2, Bq + 2, Cq + 2]
    true_thr = [t2 - c - ell, t3 - c - ell, t4 - c - ell,
                t2 + c - ell, t3 + c - ell, t4 + c - ell]
    need(all(tt >= tl for tt, tl in zip(true_thr, Tl)), "thresholds >= T", vec)
    dY = dist(small)
    tot = 2 ** len(small)

    def q(yo):
        return QS(Fr(yo), 0, m) / h

    zat = [(q(yo) - ell, c_) for yo, c_ in dY.items()]

    def H(z):
        return (1 if (z >= 0 and z <= 2) else 0) - sum(1 for t in Tl if z > t)

    c0p = Fr(sum(c_ for z, c_ in zat if z >= 0 and z <= 2), tot)
    sTp = Fr(sum(c_ for z, c_ in zat for t in true_thr if z > t), tot)
    c0, T2, T3, T4, tot4 = counts(vec)
    need(Fr(c0, tot4) == c0p, "c0 = Pr(0<=z<=2)", vec)
    need(Fr(T2 + T3 + T4, tot4) == sTp, "SumT = six one-sided tails of z", vec)
    EH = sum(Fr(c_, tot) * H(z) for z, c_ in zat)
    need(c0p - sTp >= EH, "c0 - SumT >= E H(z)", vec)
    sumT_pos = sTp > 0
    st["sumT>0"] += sumT_pos
    zmax = q(max(dY)) - ell
    need(sumT_pos == (zmax > true_thr[0]), "SumT>0 iff zmax > t2-c-ell", vec)
    if not small:
        st["v=0"] += 1
        need(sTp == 0, "no smalls => SumT=0", vec)
        return
    wq = q(small[0])
    need(wq <= 1, "w <= 1", vec)
    hit = 0
    for k, ((N, a0, b0, r, R, E), data) in enumerate(one.n1_rows):
        if not (N * v >= a0 and N * v <= b0 and N * wq >= r and N * wq <= R):
            continue
        hit += 1
        st["rows1"].add(k)
        st["rows1_r0" if r == 0 else "rows1_rpos"].add(k)
        L = R if r else 0
        M = E * N
        V = b0 * N - r * r
        A0 = max(2 * N, a0)
        B0 = max(2 * N, a0 + N // 2)
        C0 = max(B0 + 2 * N, 2 * a0 + N)
        T0 = [A0, B0, C0, A0 + 2 * N, B0 + 2 * N, C0 + 2 * N]
        need(all(Fr(t0, N) <= tl for t0, tl in zip(T0, Tl)), "T0/N <= T", vec)
        if r == 0:
            Xd = dY
            lam = ell
            kappa = Fr(1)
            cal = list(T0)
        else:
            Xd = dist(small[1:])
            lam = ell + Fr(R, N) - wq
            kappa = Fr(1, 2)
            cal = [t0 + zz for t0 in T0 for zz in (-R, 2 * r - R)]
        need(lam >= ell and lam > 0, "lambda >= ell > 0", vec)
        totX = sum(Xd.values())
        varX = Fr(sum(c_ * xo * xo for xo, c_ in Xd.items()), totX) / (h * h)
        need(varX <= Fr(V, N * N), "Var X <= V/N^2", vec)
        EJ = Ef = EXf = QS(0, 0, m)
        fmax = None
        xmax = max(Xd)
        for xo, c_ in Xd.items():
            y = q(xo) - lam
            Ny = N * y
            pr = Fr(c_, totX)
            Jv = (1 if (Ny >= -L and Ny <= 2 * N + 2 * r - L) else 0) \
                + (1 if (r > 0 and Ny >= R and Ny <= 2 * N - R) else 0) \
                - sum(1 for t in cal if Ny > t)
            fv = interp(data, -L, M, Ny) * Fr(1, 10 ** 9)
            fv = fv if isinstance(fv, QS) else QS(fv, 0, m)
            need(fv >= 0, "f >= 0", vec)
            need(y * fv + Jv >= 0, "y f(y) + J(y) >= 0 at atoms", vec)
            if r == 0:
                need(Jv <= H(y), "J <= H (r=0)", vec)
            else:
                z1 = y + Fr(R, N)
                z2 = y + Fr(R, N) - 2 * wq
                need(Jv <= H(z1) + H(z2), "J <= 2E[H|X] (r>0)", vec)
            EJ = EJ + pr * Jv
            Ef = Ef + pr * fv
            EXf = EXf + pr * (q(xo) * fv)
            if xo == xmax:
                fmax = fv
                ytop = y
        need(EXf >= 0, "E[X f(y)] >= 0", vec)
        need(EJ >= lam * Ef, "E J(y) >= lambda E f(y)", vec)
        need(kappa * EJ <= EH, "kappa E J <= E H(z)", vec)
        if sumT_pos:
            need(N * ytop > A0 - L, "top atom of y > (A0-L)/N", vec)
            need(fmax > 0, "f(top atom) > 0", vec)
            need(Ef > 0 and EJ > 0 and EH > 0, "strict chain", vec)
            st["rows1_sumT>0"].add(k)
    need(hit >= 1, "some row contains (v,w)", vec)
    if sumT_pos:
        need(c0p > sTp, "THEOREM X (n=1)", vec)


def gen_row(k, rng):
    """Propose an integer n=1 vector whose (v, w) lies in rectangle k of one.py."""
    (N, a0, b0, r, R, E), _ = one.n1_rows[k]
    for attempt in range(400):
        w = rng.uniform(max(r / N, 0.04), R / N)
        v = rng.uniform(max(a0 / N, w * w), b0 / N)
        if v < w * w:
            continue
        kk = max(1, min(int(v / (w * w)), rng.randint(1, 1500)))
        if rng.random() < 0.5:
            kk = max(1, int(v / (w * w)))
        rest = v - kk * w * w
        e = [w] * kk
        if rest > 1e-4:
            j = int(rest / (w * w)) + 1 + rng.randint(0, 2)
            if j > 3 and kk > 60:
                continue
            e += [(rest / j) ** 0.5] * j
        if attempt % 2 == 0:
            c = 1 + rng.random() ** 2 * 0.6
            d = 1 + rng.uniform(-0.4, 0.4)
        else:
            c = 1 + rng.random() * 2.5
            d = rng.uniform(0, 3.5)
        vv = sum(t * t for t in e)
        b = (c * c + vv + (d - 1) ** 2 / 2 - 1) / 2
        if b < c:
            continue
        K = 3000
        iv = sorted((max(1, round(K * t)) for t in [b + d, b, c] + e), reverse=True)
        cl = classify(iv)
        if cl and cl["n"] == 1 and cl["vlt10"]:
            return iv
    return None


def sorted_vectors(N, mx):
    def rec(prefix, top, left):
        if left == 0:
            yield prefix
            return
        for t in range(top, 0, -1):
            yield from rec(prefix + [t], t, left - 1)
    yield from rec([], mx, N)


def main():
    st = {"sumT>0": 0, "v=0": 0, "branchA": 0, "branchA_sumT>0": 0, "branchB": 0,
          "branchB_sumT>0": 0, "branchB_x=0_sumT>0": 0, "x=0,sumT>0": 0,
          "boundary v+x^2=1": 0, "S2_pairs": 0, "rows2": set(), "rows1": set(),
          "rows1_r0": set(), "rows1_rpos": set(), "rows1_sumT>0": set()}
    if sys.argv[1] in ("rows", "exh"):
        fails = 0
        done = {1: 0, 2: 0}
        if sys.argv[1] == "rows":
            per, seed = int(sys.argv[2]), int(sys.argv[3])
            rng = random.Random(seed)
            vecs = (gen_row(k, rng) for k in range(len(one.n1_rows)) for _ in range(per))
        else:
            vecs = sorted_vectors(int(sys.argv[2]), int(sys.argv[3]))
        for vec in vecs:
            if vec is None:
                continue
            cl = classify(vec)
            if not (cl and cl["n"] in (1, 2) and cl["vlt10"]):
                continue
            try:
                (chain2 if cl["n"] == 2 else chain1)(vec, st)
                done[cl["n"]] += 1
            except Fail as e:
                fails += 1
                print("FAIL:", e)
        out = {k: (len(v_) if isinstance(v_, set) else v_) for k, v_ in st.items()}
        print(f"chain mode={sys.argv[1:]} instances n=1:{done[1]} n=2:{done[2]} fails={fails}")
        print("stats:", out)
        print("n=2 rows hit:", sorted(st["rows2"]))
        print("n=1 rows hit:", sorted(st["rows1"]))
        print("n=1 rows hit with SumT>0:", sorted(st["rows1_sumT>0"]))
        print("n=1 rows NOT hit:", sorted(set(range(84)) - st["rows1"]))
        print("RESULT:", "PASS" if fails == 0 else "FAIL")
        sys.exit(1 if fails else 0)
    n, count, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    fails = 0
    extra = []
    if n == 2:
        extra = [[91, 55, 55, 55, 41, 9], [11988, 11016, 10996, 10984, 6987, 4011],
                 [3, 3, 2, 2, 1, 1, 1, 1]]
    else:
        extra = [[11, 11, 11, 10, 8, 4]]
    done = 0
    for i in range(count + len(extra)):
        vec = extra[i] if i < len(extra) else gen(n, rng, maxlen=10, lattice=(i % 2 == 0))
        cl = classify(vec)
        if not (cl and cl["n"] == n and cl["vlt10"]):
            continue
        try:
            (chain2 if n == 2 else chain1)(vec, st)
            done += 1
        except Fail as e:
            fails += 1
            print("FAIL:", e)
    out = {k: (len(v_) if isinstance(v_, set) else v_) for k, v_ in st.items()}
    print(f"chain n={n} instances={done} seed={seed} fails={fails}")
    print("stats:", out)
    if n == 2:
        print("n=2 rows hit:", sorted(st["rows2"]))
    else:
        print("n=1 rows hit:", sorted(st["rows1"]))
        print("n=1 rows hit with SumT>0:", sorted(st["rows1_sumT>0"]))
    print("RESULT:", "PASS" if fails == 0 else "FAIL")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
