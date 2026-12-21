"""Reviewer XB, Stage 2: the escalation memo's table facts TF-A, TF-B and its
own n = 2 case-3 chain (K, P_x, sharpened certificate), exactly.

  python3 -m src.r6XB_stage2 tables
  python3 -m src.r6XB_stage2 chain <count> <seed>
  python3 -m src.r6XB_stage2 exh <N> <max>
"""
import random
import sys
from fractions import Fraction as Fr

from src.ext_round4 import one, two
from src.r6XB_chain import Fail, interp, need, sorted_vectors
from src.r6XB_fals import gen
from src.r6XB_lib import QS, classify, dist, qmax, root


def tables():
    ok = True
    # ---- TF-A
    mins = []
    i0_r0, i0_rp = [], []
    for k, ((N, a, b, r, R, E), data) in enumerate(one.n1_rows):
        L = R if r else 0
        M = E * N
        F = dict(enumerate(data, -L))
        zeros = [i for i in range(-L, M + 1) if F[i] == 0]
        i0 = max(zeros)
        initial = zeros == list(range(-L, i0 + 1))
        A0 = max(2 * N, a)
        good = (i0 + L < A0) and initial and F[M] > 0 and A0 - L <= M
        ok &= good
        mins.append(A0 - L - i0)
        (i0_rp if r else i0_r0).append(i0)
        if not good:
            print("TF-A FAILS row", k)
    print(f"TF-A: all 84 rows: {ok}; min(A0 - L - i0) = {min(mins)}; "
          f"rows r>0: {len(i0_rp)}, max i0 = {max(i0_rp)}; "
          f"rows r=0: {len(i0_r0)}, max i0 = {max(i0_r0)}")
    # ---- TF-B
    last = 8
    g0max = Fr(0)
    okB = True
    ncell = 0
    for k, (l, u, J, B, G) in enumerate(two.ROWS_N2):
        M = 10 * J

        def g(i):
            return G[max(0, min(i + J, len(G) - 1))]
        S8 = [max(24, l), l + 4, l + 16, l + 16, l + 20, l + 20, 2 * l + 16,
              l + 32, l + 36, 2 * l + 32, 2 * l + 32, 2 * l + 48]    # 8*S(l/8), own formula
        Sfr = sorted(Fr(t, 8) for t in S8)
        wl = Fr(l, 8)
        Sdef = sorted([max(Fr(3), wl), wl + Fr(1, 2), wl + 2, wl + 2, wl + Fr(5, 2),
                       wl + Fr(5, 2), 2 * wl + 2, wl + 4, wl + Fr(9, 2), 2 * wl + 4,
                       2 * wl + 4, 2 * wl + 6])
        iv = Sfr == Sdef and min(Sdef) >= Fr(3, 2)
        g0 = Fr(g(0), B)
        g0max = max(g0max, g0)
        i_ok = g0 < 1 and g(-J) == 0
        # cell bounds A_i >= 0, own formula from lines 396-403
        ii_ok = True
        for i in range(-J - 1, M + 1):
            if i == -J - 1:
                Ai = 0
            elif i == M:
                Ai = M * g(M) - 12 * J * B
            else:
                cnt = sum(1 for s in Sdef if J * s < i + 1)
                Ai = i * g(i + (1 if i < 0 else 0)) + J * B * ((1 if -J <= i < J else 0) - cnt)
            ncell += 1
            if Ai < 0:
                ii_ok = False
                print("TF-B(ii) FAILS row", k, "cell", i, Ai)
        iii = (l == last and l < u)
        last = u
        okB &= iv and i_ok and ii_ok and iii
    okB &= last == 80
    print(f"TF-B: (i) max g(0) = {g0max}, g(-1)=0; (ii) A_i >= 0 on {ncell} cells; "
          f"(iii) tiling 8..{last}; (iv) cuts = 8*S(l/8), min S >= 3/2: all {okB}")
    print("check_n2:", two.check_n2(), "check_n1:", one.check_n1())
    print("RESULT:", "PASS" if ok and okB else "FAIL")
    return ok and okB


def memo_chain2(vec, st):
    """Escalation memo, section 3, as written."""
    cl = classify(vec)
    m, p = cl["m"], cl["p"]
    h = root(m) - p
    C1, C2 = cl["big"]
    small = cl["small"]
    W = cl["W"]
    a, b, c1, c2 = vec[0] / h, vec[1] / h, C1 / h, C2 / h
    x, L = c1 - c2, c1 + c2
    if W == 0:
        return
    v = W / (h * h)
    U = v + c1 * c1 + c2 * c2 - L
    t2, t3, t4 = 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b
    dY = dist(small)
    tot = 2 ** len(small)
    atoms = [(QS(Fr(yo), 0, m) / h, yo, c) for yo, c in dY.items()]
    cuts = [ti - z for ti in (t2, t3, t4) for z in (L, x, -x, -L)]
    SQ = sum(Fr(sum(c for y, _, c in atoms if y > t), tot) for t in cuts)
    Px = Fr(sum(c for y, _, c in atoms if y - x <= 1 and y - x >= -1), tot)
    PL = Fr(sum(c for y, _, c in atoms if y - L <= 1 and y - L >= -1), tot)
    D = Px + PL - SQ
    pos = SQ > 0
    vx = v + x * x
    if vx <= 1:
        st["case2"] += 1
        # memo step 2: m >= 1 => m < Y+^2/v ; D > P_L
        anym = False
        for y, yo, c in atoms:
            mm = sum(1 for s in cuts if y > s)
            if mm >= 1:
                anym = True
                need(yo > 0 and mm < y * y / v, "memo 2: m < Y+^2/v when m>=1", vec)
        need(anym == pos, "memo 2: Pr(m>=1)>0 iff SumT>0", vec)
        need(Px >= Fr(1, 2), "memo 2: Px >= 1/2", vec)
        if pos:
            st["case2_pos"] += 1
            need(SQ < Fr(1, 2) and D > PL, "memo 2: D > P_L", vec)
    if vx >= 1:
        st["case3"] += 1
        r = c2 - 1
        w = qmax(QS(1, 0, m), v)
        need(U - x - v == x * x + 2 * r * (1 + x + r) and U - x - v > 0, "memo 3a: U-x-v", vec)
        need(U - x - 1 == (vx - 1) + 2 * r * (1 + x + r) and U - x - 1 > 0, "memo 3a: U-x-1", vec)
        need(t2 - L > x + 1, "memo 3a: t2-L > x+1", vec)
        rows = [k for k, row in enumerate(two.ROWS_N2) if row[0] <= 8 * w and 8 * w < row[1]]
        need(len(rows) == 1, "row", vec)
        l, u, J, B, G = two.ROWS_N2[rows[0]]
        st["rows"].add(rows[0])
        wl = Fr(l, 8)
        SL = [max(Fr(3), wl), wl + Fr(1, 2), wl + 2, wl + 2, wl + Fr(5, 2), wl + Fr(5, 2),
              2 * wl + 2, wl + 4, wl + Fr(9, 2), 2 * wl + 4, 2 * wl + 4, 2 * wl + 6]
        Gfull = [G[max(0, min(i + J, len(G) - 1))] for i in range(-J, 10 * J + 1)]
        g0 = Fr(Gfull[J], B)
        K = Eg = EYg = EH = QS(0, 0, m)
        for y, yo, c in atoms:
            t = y - x
            pr = Fr(c, tot)
            gv = interp(Gfull, -J, 10 * J, t * J) * Fr(1, B)
            gv = gv if isinstance(gv, QS) else QS(gv, 0, m)
            cent = 1 if (t <= 1 and t >= -1) else 0
            Hl = cent - sum(1 for s in SL if t > s)
            kv = t * gv + Hl
            need(kv >= 0, "memo 3b: k >= 0", vec)
            if cent:
                need(Hl == 1 and kv >= 1 - g0, "memo 3c: k >= 1-g(0) on [-1,1]", vec)
            K = K + pr * kv
            Eg = Eg + pr * gv
            EYg = EYg + pr * (y * gv)
            EH = EH + pr * Hl
        need(D >= EH, "memo 3b: D >= E H_l", vec)
        need(EYg <= (8 * v / u) * K, "memo 3b: E[Yg] <= (8v/u) K", vec)
        slack = 1 - 8 * v / u
        need(slack > 0, "memo 3b: 1 - 8v/u > 0", vec)
        need(EH >= slack * K + x * Eg, "memo 3b: E H_l >= (1-8v/u)K + xEg", vec)
        need(K >= (1 - g0) * Px, "memo 3c: K >= (1-g(0)) Px", vec)
        need(D >= slack * (1 - g0) * Px, "memo: D >= (1-8v/u)(1-g(0))Px", vec)
        if pos:
            st["case3_pos"] += 1
            if x == 0:
                st["case3_pos_x0"] += 1
            need(max(dY) / h > x + 1, "memo 3a: Ymax > x+1", vec)
            need(Px >= Fr(1, tot) and Px > 0, "memo 3a: Px >= 2^-k", vec)
            need(D > 0, "memo: D > 0", vec)


def main():
    mode = sys.argv[1]
    if mode == "tables":
        sys.exit(0 if tables() else 1)
    st = {"case2": 0, "case2_pos": 0, "case3": 0, "case3_pos": 0, "case3_pos_x0": 0,
          "rows": set()}
    fails = done = 0
    if mode == "chain":
        count, seed = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(seed)
        vecs = (gen(2, rng, maxlen=10, lattice=(i % 2 == 0)) for i in range(count))
    else:
        vecs = sorted_vectors(int(sys.argv[2]), int(sys.argv[3]))
    for vec in vecs:
        cl = classify(vec)
        if not (cl and cl["n"] == 2 and cl["vlt10"]):
            continue
        try:
            memo_chain2(vec, st)
            done += 1
        except Fail as e:
            fails += 1
            print("FAIL:", e)
    st["rows"] = sorted(st["rows"])
    print(f"memo chain n=2 mode={sys.argv[1:]} instances={done} fails={fails}")
    print("stats:", st)
    print("RESULT:", "PASS" if fails == 0 else "FAIL")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
