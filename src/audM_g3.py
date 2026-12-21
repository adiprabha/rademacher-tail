"""Auditor M: independent re-certification of Theorem G3 (memos/route_gauss3.md).

Shares no code with src/gauss3_* or src/gauss_phi / src/gauss_cert.  Own pi (Machin),
own Phi enclosures (alternating Taylor series of Phi - 1/2 in directed-rounding integer
fixed point), own box test.  Every decision is an integer comparison.

Modes:  phi | bands | table | mtest | ktest | examples | edge
Run:    python3 -m src.runlog --range "..." -- python3 -m src.audM_g3 <mode>
"""
import math
import random
import sys
from fractions import Fraction as F

from src import poly

WB = 260            # working bits for series
P = 110             # output bits of Phi enclosures
ONE = 1 << P
D = 4096            # grid
JMAX = 8 * D


# ---------------- pi and 1/sqrt(2 pi) ----------------
def _atan_inv(n, W):
    lo = hi = 0
    k = 0
    while True:
        den = (2 * k + 1) * n ** (2 * k + 1)
        tlo = (1 << W) // den
        thi = -((-(1 << W)) // den)
        if k % 2 == 0:
            lo += tlo; hi += thi
        else:
            lo -= thi; hi -= tlo
        if thi < 4:
            return lo - thi, hi + thi      # alternating, decreasing: remainder <= next term <= this term
        k += 1


def _pi(W):
    a5 = _atan_inv(5, W)
    a239 = _atan_inv(239, W)
    return 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]


PI_LO, PI_HI = _pi(WB)
SQ2PI_LO = math.isqrt(2 * PI_LO << WB)          # sqrt(2 pi) * 2^WB, lower
SQ2PI_HI = math.isqrt(2 * PI_HI << WB) + 1
INV_LO = (1 << (2 * WB)) // SQ2PI_HI           # 2^WB / sqrt(2 pi), lower
INV_HI = -((-(1 << (2 * WB))) // SQ2PI_LO)
# K_S = 4 + sqrt(2 pi); rational upper/lower bounds as (num, 2^WB)
KS_HI_NUM = (4 << WB) + SQ2PI_HI
KS_LO_NUM = (4 << WB) + SQ2PI_LO


def phi_pos(X, q):
    """(lo, hi) of 2^P * Phi(x), x = X / 2^q >= 0."""
    assert X >= 0
    if X == 0:
        return ONE // 2, ONE // 2
    X2 = X * X
    den = 1 << (2 * q)
    plo = (X << WB) >> q
    phi = -((-(X << WB)) >> q)
    slo, shi = plo, phi
    k = 0
    while True:
        k += 1
        d = den * 2 * k
        plo = (plo * X2) // d
        phi = -((-phi * X2) // d)
        tlo = plo // (2 * k + 1)
        thi = -((-phi) // (2 * k + 1))
        if k % 2 == 0:
            slo += tlo; shi += thi
        else:
            slo -= thi; shi -= tlo
        if k * den > X2 + 2 * den and thi < (1 << (WB - P - 20)):
            slo -= thi; shi += thi
            break
    slo = max(slo, 0)
    lo = (ONE // 2) + ((slo * INV_LO) >> (2 * WB - P))
    hi = (ONE // 2) + -((-(shi * INV_HI)) >> (2 * WB - P))
    return lo, min(hi, ONE)


def phi_enc(X, q):
    """(lo, hi) of 2^P Phi(X/2^q), any sign."""
    if X >= 0:
        return phi_pos(X, q)
    lo, hi = phi_pos(-X, q)
    return ONE - hi, ONE - lo


GLO, GHI = None, None


def build_grid():
    global GLO, GHI
    GLO, GHI = [], []
    for j in range(JMAX + 1):
        lo, hi = phi_pos(j, 12)
        GLO.append(lo); GHI.append(hi)


def plo(j):                       # lower bound of Phi(y) for every y >= j/D
    if j >= 0:
        return GLO[min(j, JMAX)]
    return ONE - GHI[-j] if -j <= JMAX else 0


def phi_(j):                      # upper bound of Phi(y) for every y <= j/D
    if j >= 0:
        return GHI[j] if j <= JMAX else ONE
    return ONE - GLO[min(-j, JMAX)]


# ---------------- box test ----------------
E = 60
U = 1 << E
R2LO = math.isqrt(2 << (2 * E))
R2HI = R2LO + 1
SIGNS6 = [(1, -1, 1), (-1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1), (-1, -1, -1)]


def qlo(N, slo, shi):             # floor(D * lower bound of N/s)
    return (N * D) // (shi if N >= 0 else slo)


def qhi(N, slo, shi):             # ceil(D * upper bound of N/s)
    return -((-N * D) // (slo if N >= 0 else shi))


def err_int(K):
    num = KS_HI_NUM * K * ONE
    den = D << WB
    return -((-num) // den)


def box_val(A0, A1, B0, B1, C0, C1, sl, su, K):
    """None if the box holds no admissible point; else integer lower bound of
    Gamma3s(kappa) - K_S*kappa over it (units 2^-P)."""
    # sorted tightening: a >= b >= c
    B1 = min(B1, A1); C1 = min(C1, B1)
    B0 = max(B0, C0); A0 = max(A0, B0)
    if A0 > A1 or B0 > B1 or C0 > C1:
        return None
    s2max = U * U - A0 * A0 - B0 * B0 - C0 * C0
    if s2max <= 0:
        return None
    s2min = U * U - A1 * A1 - B1 * B1 - C1 * C1
    shi = math.isqrt(s2max) + 1
    slo = math.isqrt(s2min) if s2min > 0 else 0
    if shi < sl or slo > su:
        return None
    slo = max(slo, sl); shi = min(shi, su)
    assert slo > 0
    hlo = R2LO - A1 - B1
    v = plo(qlo(C0 + hlo, slo, shi) - K) - phi_(qhi(C1 - hlo, slo, shi) + K)
    lo_hi = ((A0, A1), (B0, B1), (C0, C1))
    for sg in SIGNS6:
        xhi = sum(iv[1] if e > 0 else -iv[0] for e, iv in zip(sg, lo_hi))
        Tlo = R2LO - xhi
        v -= phi_(K - qlo(Tlo, slo, shi))
    return v - err_int(K)


def box_ok(A0, A1, B0, B1, C0, C1, sl, su, K, depth, stats):
    stats[0] += 1
    v = box_val(A0, A1, B0, B1, C0, C1, sl, su, K)
    if v is None or v >= 0:
        return True
    if depth == 0:
        stats[1].append((A0, B0, C0, A1 - A0))
        return False
    ha, hb, hc = (A0 + A1) // 2, (B0 + B1) // 2, (C0 + C1) // 2
    for a0, a1 in ((A0, ha), (ha, A1)):
        for b0, b1 in ((B0, hb), (hb, B1)):
            for c0, c1 in ((C0, hc), (hc, C1)):
                if not box_ok(a0, a1, b0, b1, c0, c1, sl, su, K, depth - 1, stats):
                    return False
    return True


BANDS = [(F(1, 8), F(3, 16), 4), (F(3, 16), F(1, 4), 36), (F(1, 4), F(5, 16), 73),
         (F(5, 16), F(3, 8), 95), (F(3, 8), F(1, 2), 113), (F(1, 2), F(5, 8), 151),
         (F(5, 8), F(3, 4), 175), (F(3, 4), F(1), 182)]


def band(sl, su, K, g=5, depth=6):
    sli, sui = int(sl * U), int(su * U)
    n = 1 << g
    w = U >> g
    stats = [0, []]
    for i in range(n):
        for j in range(i + 1):
            for k in range(j + 1):
                if not box_ok(i * w, (i + 1) * w, j * w, (j + 1) * w, k * w, (k + 1) * w,
                              sli, sui, K, depth, stats):
                    return False, stats
    return True, stats


def mode_bands(which):
    for idx in which:
        sl, su, K = BANDS[idx]
        ok, st = band(sl, su, K)
        print("band [%s,%s] K=%d: %s  boxes evaluated %d  first fail %s" %
              (sl, su, K, "CERTIFIED" if ok else "FAIL", st[0], st[1][:1]), flush=True)
        # sharpness probe (non-deciding for the claim): does K+ceil(K/10)+1 also pass at this depth?
        if ok and len(sys.argv) > 3 and sys.argv[3] == "probe":
            K2 = K + K // 10 + 1
            ok2, st2 = band(sl, su, K2, depth=4)
            print("   probe K=%d: %s" % (K2, "passes" if ok2 else "fails"), flush=True)


def mode_table(path="logs/gauss3_cells.txt", depth=4):
    rows = []
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                continue
            i, j, k, K = map(int, line.split())
            rows.append((i, j, k, K))
    pos = [r for r in rows if r[3] > 0]
    pos.sort(key=lambda r: r[3])
    sel = pos[:300]                                   # 300 smallest positive kappa
    rest = pos[300:]
    sel += rest[::max(1, len(rest) // 700)]           # ~700 spread over the remainder
    if len(sys.argv) > 2 and sys.argv[2] == "all":
        sel = pos
    w = U >> 6
    sl, su = U >> 4, U
    nfail = 0
    nboxes = 0
    for (i, j, k, K) in sel:
        st = [0, []]
        ok = box_ok(i * w, (i + 1) * w, j * w, (j + 1) * w, k * w, (k + 1) * w, sl, su, K, depth, st)
        nboxes += st[0]
        if not ok:
            nfail += 1
            print("FAIL box", i, j, k, "K", K, st[1][:1])
    print("table: rows %d, positive %d, re-certified selection %d (300 smallest K = %d..%d, rest stride), "
          "failures %d, sub-box evaluations %d" % (len(rows), len(pos), len(sel), pos[0][3], pos[299][3],
                                                   nfail, nboxes))
    return rows


# ---------------- per-vector (M), exact LHS ----------------
EV = 64
UV = 1 << EV


def isq_lo(x):                    # floor(sqrt(x) * 2^EV), x integer
    return math.isqrt(x << (2 * EV))


def div_iv(nlo, nhi, dlo, dhi):   # interval of n/d (scale 2^EV) for d>0
    lo = min(nlo * UV // dlo, nlo * UV // dhi)
    hi = max(-((-nhi * UV) // dlo), -((-nhi * UV) // dhi))
    return lo, hi


def m_bound(w, prec_hi=True, k=3):
    """Enclosure (lo, hi) of 2^P * RHS of (M) for integer weight list w (any order/sign).
    Returns also |A| and whether s>0."""
    v = sorted((abs(int(x)) for x in w), reverse=True)
    v = [x for x in v]
    a, b, c = (v + [0, 0, 0])[:3]
    tail = [x for x in v[3:] if x > 0]
    N2 = sum(x * x for x in v)
    Q = N2 - a * a - b * b - c * c
    if Q <= 0:
        return None
    L3 = sum(tail)
    m = tail[0]
    t2 = 2 * N2
    tlo = isq_lo(t2); thi = tlo + 1 if tlo * tlo != t2 << (2 * EV) else tlo
    slo = isq_lo(Q); shi = slo + 1 if slo * slo != Q << (2 * EV) else slo
    hlo, hhi = tlo - (a + b) * UV, thi - (a + b) * UV
    mlo, mhi = div_iv(m * UV, m * UV, slo, shi)
    # L3' = sum tail^3 / s^3
    c3 = sum(x ** 3 for x in tail)
    l3lo = c3 * UV ** 4 // (shi ** 3)
    l3hi = -((-c3 * UV ** 4) // (slo ** 3))
    ulo, uhi = div_iv(c * UV + hlo, c * UV + hhi, slo, shi)
    llo, lhi = div_iv(c * UV - hhi, c * UV - hlo, slo, shi)
    # window: Phi(u - m') - Phi(l + m')
    w1 = (phi_enc(ulo - mhi, EV)[0], phi_enc(uhi - mlo, EV)[1])
    w2 = (phi_enc(llo + mlo, EV)[0], phi_enc(lhi + mhi, EV)[1])
    lo = w1[0] - w2[1]
    hi = w1[1] - w2[0]
    nA = 0
    for sg in SIGNS6:
        x = sg[0] * a + sg[1] * b + sg[2] * c
        # T = sqrt(t2) - x < L3  <=>  sqrt(t2) < L3 + x
        y = L3 + x
        if y > 0 and t2 < y * y:
            nA += 1
            Tl, Th = tlo - x * UV, thi - x * UV
            ql, qh = div_iv(Tl, Th, slo, shi)
            # Phibar(T/s - m') = Phi(m' - T/s)
            lo -= phi_enc(mhi - ql, EV)[1]
            hi -= phi_enc(mlo - qh, EV)[0]
    # error (2+|A|) K_S L3'/8
    elo = (2 + nA) * KS_LO_NUM * l3lo * ONE // (8 << (WB + EV))
    ehi = -((-(2 + nA) * KS_HI_NUM * l3hi * ONE) // (8 << (WB + EV)))
    return lo - ehi, hi - elo, nA


def exact_slack(w):
    st, inc, tot = poly.hit_counts([abs(int(x)) for x in w])
    return F(tot - 8 * st, tot)


def gk_bound(w, k):
    """Enclosure of 2^P * RHS of G_k (route_gauss3 §6) for integer weights; heads = k largest."""
    v = sorted((abs(int(x)) for x in w), reverse=True)
    head, tail = v[:k], [x for x in v[k:] if x > 0]
    if not tail:
        return None
    N2 = sum(x * x for x in v)
    Q = sum(x * x for x in tail)
    Lk = sum(tail)
    m = tail[0]
    t2 = 2 * N2
    tlo = isq_lo(t2); thi = tlo + 1 if tlo * tlo != t2 << (2 * EV) else tlo
    slo = isq_lo(Q); shi = slo + 1 if slo * slo != Q << (2 * EV) else slo
    mlo, mhi = div_iv(m * UV, m * UV, slo, shi)
    c3 = sum(x ** 3 for x in tail)
    l3lo = c3 * UV ** 4 // (shi ** 3)
    l3hi = -((-c3 * UV ** 4) // (slo ** 3))
    cnt = 0
    slo_sum = shi_sum = 0      # bracket of sum(Phibar + e) * 2^P
    nmid = 0
    for mask in range(1 << k):
        x = sum((h if (mask >> i) & 1 else -h) for i, h in enumerate(head))
        # T = sqrt(t2) - x ; T < -Lk <=> sqrt(t2) < x - Lk
        y1 = x - Lk
        if y1 > 0 and t2 < y1 * y1:
            cnt += 1
            continue
        y2 = Lk + x
        if y2 > 0 and t2 < y2 * y2:          # T < Lk
            nmid += 1
            ql, qh = div_iv(tlo - x * UV, thi - x * UV, slo, shi)
            slo_sum += phi_enc(mlo - qh, EV)[0]
            shi_sum += phi_enc(mhi - ql, EV)[1]
    elo = nmid * KS_LO_NUM * l3lo * ONE // (8 << (WB + EV))
    ehi = -((-nmid * KS_HI_NUM * l3hi * ONE) // (8 << (WB + EV)))
    # RHS = 1 - 2^{3-k} [cnt + sum]
    def rhs(sm, e):
        return F(1) - F(8, 1 << k) * (cnt + F(sm + e, ONE))
    return rhs(shi_sum, ehi), rhs(slo_sum, elo)


def families_M(rnd):
    fams = []
    # small n random
    for _ in range(600):
        n = rnd.randint(4, 14)
        fams.append([rnd.randint(1, 9) for _ in range(n)])
    # ties, c = b = a
    for K in range(1, 31):
        for kk in (1, 2, 3, 5, 8, 13, 21, 34, 55, 2 * K * K // 3 + 1, 2 * K * K):
            if kk <= 600:
                fams.append([K, K, K] + [1] * kk)
    for K in range(2, 25):
        for J in range(1, K + 1):
            fams.append([K, K, K, J, J, J, 1, 1])
            fams.append([K, K, K] + [J] * 6)
            fams.append([K, K - 1, K - 1] + [J] * 5 + [1] * 3)
    # 2*sum w^2 a perfect square => integer levels and window ends; atoms of R3 coincide
    cnt = 0
    while cnt < 400:
        n = rnd.randint(4, 16)
        w = [rnd.randint(1, 7) for _ in range(n)]
        t2 = 2 * sum(x * x for x in w)
        r = math.isqrt(t2)
        if r * r == t2:
            fams.append(w); cnt += 1
    fams.append([1] * 8); fams.append([1] * 18); fams.append([1] * 32); fams.append([1] * 50)
    fams.append([2, 2, 2, 1, 1, 1, 1, 1, 1]); fams.append([1, 1, 1, 1])
    return fams


def mode_mtest(seed=20261221):
    build_grid()
    rnd = random.Random(seed)
    fams = families_M(rnd)
    viol = 0; tested = 0; sq = 0; worst = None; wrong_viol = 0; wrong_ex = None
    atom_hits = 0
    for w in fams:
        r = m_bound(w)
        if r is None:
            continue
        lo, hi, nA = r
        ex = exact_slack(w)
        tested += 1
        t2 = 2 * sum(x * x for x in w)
        if math.isqrt(t2) ** 2 == t2:
            sq += 1
        if ex * ONE < hi:                      # possible violation: exact < upper enclosure of RHS
            if ex * ONE < lo:
                viol += 1
                print("VIOLATION", w, float(ex), lo / ONE)
            else:
                print("UNDECIDED", w, float(ex), lo / ONE, hi / ONE)
        gap = ex - F(hi, ONE)
        if worst is None or gap < worst[0]:
            worst = (gap, w, float(ex), lo / ONE)
    print("mtest: vectors %d (2*sum w^2 square: %d), violations %d" % (tested, sq, viol))
    print("  min(exact - RHS_hi) = %.6g at %s (exact %.6g, RHS %.6g)" %
          (float(worst[0]), worst[1][:12], worst[2], worst[3]))


def mode_power(seed=20261221):
    """Power check: deliberately wrong variants of (M) must be violated somewhere."""
    build_grid()
    rnd = random.Random(seed)
    fams = families_M(rnd)
    v_noerr = 0; v_noshift = 0; ex1 = ex2 = None
    for w in fams:
        r = m_bound(w)
        if r is None:
            continue
        lo, hi, nA = r
        ex = exact_slack(w)
        # variant 1: drop the error term entirely (keep m' shifts)
        v = sorted((abs(int(x)) for x in w), reverse=True)
        tail = [x for x in v[3:] if x > 0]
        Q = sum(x * x for x in tail)
        c3 = sum(x ** 3 for x in tail)
        l3 = c3 / Q ** 1.5
        e = (2 + nA) * (4 + math.sqrt(2 * math.pi)) * l3 / 8
        if ex < lo / ONE + e - 1e-9 and ex < (hi / ONE + e):
            v_noerr += 1; ex1 = ex1 or (w, float(ex), lo / ONE + e)
    print("power: variant 'no error term' (float, non-deciding) violated on %d vectors, e.g. %s" % (v_noerr, ex1))


def mode_ktest(seed=7):
    build_grid()
    rnd = random.Random(seed)
    vecs = []
    for _ in range(150):
        n = rnd.randint(3, 15)
        vecs.append([rnd.randint(1, 12) for _ in range(n)])
    for K in (6, 10, 20):
        for J in (1, 2, 3, K // 2):
            for p in (2, 3, 5):
                vecs.append([K, K, K] + [J] * p + [1] * rnd.randint(1, 20))
    for K in (10, 20):
        vecs.append([K, 4 * K // 5, 3 * K // 5] + [K // 2] * 3 + [1] * 20)
    vecs.append([20, 20, 20] + [10] * 5 + [1] * 20)
    vecs.append([20, 16, 12, 10, 10, 10] + [1] * 20)
    cnt = 0
    while cnt < 60:
        n = rnd.randint(5, 14)
        w = [rnd.randint(1, 6) for _ in range(n)]
        t2 = 2 * sum(x * x for x in w)
        if math.isqrt(t2) ** 2 == t2:
            vecs.append(w); cnt += 1
    tested = viol = und = 0
    best = None
    for w in vecs:
        ex = exact_slack(w)
        n = len(w)
        for k in range(1, min(n - 1, 10) + 1):
            r = gk_bound(w, k)
            if r is None:
                continue
            lo, hi = r
            tested += 1
            if ex < hi:
                if ex < lo:
                    viol += 1; print("VIOLATION G_k", k, w, float(ex), float(lo))
                else:
                    und += 1
            g = ex - hi
            if best is None or g < best[0]:
                best = (g, k, w[:10], float(ex), float(lo))
    print("ktest: vectors %d, (vector,k) pairs %d, violations %d, undecided %d" % (len(vecs), tested, viol, und))
    print("  min(exact - RHS_hi) = %.6g at k=%d %s (exact %.6g, RHS %.6g)" % (float(best[0]), *best[1:]))


def head_box_K(w):
    """Normalized (a,b,c), s, m' enclosures in float for reporting + exact containment tests."""
    v = sorted((abs(int(x)) for x in w), reverse=True)
    return v


def mode_examples():
    build_grid()
    cells = {}
    with open("logs/gauss3_cells.txt") as f:
        for line in f:
            if not line.startswith("#"):
                i, j, k, K = map(int, line.split())
                cells[(i, j, k)] = K
    exs = [[15] * 3 + [1] * 434, [20] * 3 + [1] * 456, [40] * 3 + [1] * 696, [60] * 3 + [1] * 1072,
           [60] * 3 + [1] * 114, [40] * 3 + [1] * 76, [60] * 3 + [1] * 1071]
    for w in exs:
        v = sorted(w, reverse=True)
        a, b, c = v[:3]
        N2 = sum(x * x for x in v)
        Q = N2 - a * a - b * b - c * c
        m = v[3]
        # (T): boxes containing (a,b,c)/sqrt(N2): i <= 64 a/sqrtN2 <= i+1  <=>  i^2 N2 <= 4096 a^2 <= (i+1)^2 N2
        def idxs(x):
            out = []
            for i in range(64):
                if i * i * N2 <= 4096 * x * x <= (i + 1) * (i + 1) * N2:
                    out.append(i)
            return out
        Tok = False; Tinfo = []
        if 256 * Q >= N2:      # s >= 1/16
            for i in idxs(a):
                for j in idxs(b):
                    for k in idxs(c):
                        K = cells.get((i, j, k))
                        if K is None or K <= 0:
                            Tinfo.append(((i, j, k), K)); continue
                        # |a4| <= (K/4096) s  <=>  4096^2 m^2 <= K^2 Q
                        ok = (4096 * m) ** 2 <= K * K * Q
                        Tinfo.append(((i, j, k), K, ok))
                        Tok = Tok or ok
        Bok = False; Binfo = None
        for sl, su, K in BANDS:
            # s in [sl, su] <=> sl^2 N2 <= Q <= su^2 N2
            if sl * sl * N2 <= Q <= su * su * N2:
                ok = (4096 * m) ** 2 <= K * K * Q
                Binfo = (str(sl), str(su), K, ok)
                Bok = Bok or ok
        r = m_bound(w)
        ex = exact_slack(w)
        need = 4096 * m / math.sqrt(Q)
        print("%s^3,1^%d: n=%d exact slack %.6f | (M) RHS in [%.6g, %.6g] |A|=%d | (T) %s | (B) %s | "
              "4096 m' = %.3f | |a4|>=h: %s" % (a, len(v) - 3, len(v), float(ex), r[0] / ONE, r[1] / ONE, r[2],
                                                 Tinfo, Binfo, need,
                                                 # |a4| >= h <=> m + a + b >= sqrt(2 N2)
                                                 (m + a + b) ** 2 >= 2 * N2))
        print("    covered by (M): %s, (T): %s, (B): %s" % (r[0] >= 0, Tok, Bok))


def mode_edge(seed=11, ntrip=300):
    """(T)/(B) at their boundary: for random heads (A,B,C) and tail 1^q, the smallest q in [8,1400]
    at which (B) [resp. (T) alone] first applies; exact slack there must be >= 0."""
    cells = {}
    with open("logs/gauss3_cells.txt") as f:
        for line in f:
            if not line.startswith("#"):
                i, j, k, K = map(int, line.split())
                cells[(i, j, k)] = K
    rnd = random.Random(seed)

    def covB(N2, Q):
        return any(sl * sl * N2 <= Q <= su * su * N2 and 4096 ** 2 <= K * K * Q for sl, su, K in BANDS)

    def covT(A, B, C, N2, Q):
        if 256 * Q < N2:
            return False
        ix = lambda x: [i for i in range(64) if i * i * N2 <= 4096 * x * x <= (i + 1) * (i + 1) * N2]
        return any(cells.get((i, j, k), -1) > 0 and 4096 ** 2 <= cells[(i, j, k)] ** 2 * Q
                   for i in ix(A) for j in ix(B) for k in ix(C))

    nB = nT = bad = 0
    mins = {}
    for _ in range(ntrip):
        A = rnd.randint(2, 40); B = rnd.randint(1, A); C = rnd.randint(1, B)
        firstB = firstT = None
        for q in range(8, 1401):
            N2 = A * A + B * B + C * C + q
            if firstB is None and covB(N2, q):
                firstB = q
            if firstT is None and not covB(N2, q) and covT(A, B, C, N2, q):
                firstT = q
            if firstB is not None and firstT is not None:
                break
        for tag, q in (("B", firstB), ("T", firstT)):
            if q is None:
                continue
            w = [A, B, C] + [1] * q
            ex = exact_slack(w)
            if tag == "B":
                nB += 1
            else:
                nT += 1
            if ex < 0:
                bad += 1; print("COUNTEREXAMPLE to (%s)" % tag, A, B, C, q)
            if tag not in mins or ex < mins[tag][0]:
                mins[tag] = (ex, A, B, C, q)
    print("edge: %d head triples; boundary vectors (B) %d, (T)-not-(B) %d; negative exact slack: %d" % (ntrip, nB, nT, bad))
    for t, v in mins.items():
        print("  min exact slack at first-covered q, form %s: %.6f at (A,B,C,q)=%s" % (t, float(v[0]), v[1:]))


def mode_phi():
    build_grid()
    worst = 0.0
    for j in range(0, JMAX + 1, 37):
        x = j / D
        f = 0.5 * math.erfc(-x / math.sqrt(2))
        lo, hi = GLO[j] / ONE, GHI[j] / ONE
        if not (lo <= f + 1e-15 and f - 1e-15 <= hi):
            print("MISMATCH", j, lo, f, hi)
        worst = max(worst, (GHI[j] - GLO[j]) / ONE)
        if j > 0:
            assert GLO[j] >= GLO[j - 37] and GHI[j] >= GHI[j - 37]
    print("phi: grid %d points, max enclosure width %.3g, pi in [%.20f..], sqrt(2pi) hi %.20f, KS_hi %.12f" %
          (JMAX + 1, worst, PI_LO / 2 ** WB, SQ2PI_HI / 2 ** WB, KS_HI_NUM / 2 ** WB))
    print("  Phibar(8) enclosure", (ONE - GHI[JMAX]) / ONE, (ONE - GLO[JMAX]) / ONE, "erfc:",
          0.5 * math.erfc(8 / math.sqrt(2)))


def main():
    mode = sys.argv[1]
    if mode == "phi":
        mode_phi()
    elif mode == "bands":
        build_grid()
        which = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else range(8)
        mode_bands(which)
    elif mode == "bandK":          # bandK idx K [depth]
        build_grid()
        sl, su, _ = BANDS[int(sys.argv[2])]
        dep = int(sys.argv[4]) if len(sys.argv) > 4 else 6
        ok, st = band(sl, su, int(sys.argv[3]), depth=dep)
        print("band [%s,%s] K=%s depth %d: %s boxes %d first fail %s" % (sl, su, sys.argv[3], dep,
              "CERTIFIED" if ok else "FAIL", st[0], [(x[0] / U, x[1] / U, x[2] / U, x[3] / U) for x in st[1][:1]]))
    elif mode == "table":
        build_grid()
        mode_table()
    elif mode == "mtest":
        mode_mtest()
    elif mode == "power":
        mode_power()
    elif mode == "ktest":
        mode_ktest()
    elif mode == "examples":
        mode_examples()
    elif mode == "edge":
        mode_edge()


if __name__ == "__main__":
    main()
