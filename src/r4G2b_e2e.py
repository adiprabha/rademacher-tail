"""R4-G2b end-to-end chain check on random admissible integer vectors with n = 1 and n = 2.

For each vector (unnormalised integer weights, exact enumeration, all scaled quantities exact in Q(sqrt(2K))):
  TARGET count  ==  (9) slack / 8                       (H1 identity)
  n = 1: (9) slack == G2.1 slack >= E H(z) ; for every row containing (v,w):
         J <= H resp. J <= H(z+)+H(z-) pointwise, E J >= lambda E f >= 0, and the two integrated hypotheses.
  n = 2: 2*(9) slack == P_x + P_L - sum Q ; small regime: P_x >= 1/2, s_j^2 >= j v, sum Q(s_j) <= 1/2;
         large regime: absorption, matched S(w) bounds, E N_w(Y-x) <= P_x, and for every row containing w:
         E H_l(Y-x) >= x E g(Y-x) >= 0 and E[Y g] <= E[(Y-x) g + H_l].
The certificate functions are evaluated from the row data through src/r4G2b_lib (written from the text).

  python3 -m src.r4G2b_e2e <vectors> <seed>
"""
import random
import sys
from fractions import Fraction as Fr

from src.r4G2b_lib import SCALE, Row1, Row2, S_tuple, Surd, load_n1_rows, load_n2_rows


def law(weights):
    dist = {0: 1}
    for wt in weights:
        nd = {}
        for s, c in dist.items():
            nd[s + wt] = nd.get(s + wt, 0) + c
            nd[s - wt] = nd.get(s - wt, 0) + c
        dist = nd
    return dist


def smax(a, b):
    return a if a >= b else b


class Fail(Exception):
    pass


def need(cond, *info):
    if not cond:
        raise Fail(info)


def gen_targeted(rng):
    """choose scaled parameters (floats, only to steer the search), then round to an integer vector;
    the integer vector is afterwards classified and treated exactly."""
    for _ in range(200):
        nbig = rng.choice([1, 2])
        m = rng.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 11])
        wt = rng.choice([1.0, 1.0, rng.uniform(0.05, 1.0), rng.uniform(0.4, 1.0)])
        mode = rng.random()
        if mode < 0.35:
            steps = [wt] * m
        elif mode < 0.6:
            steps = [wt] + [rng.uniform(0.02, wt) for _ in range(m - 1)]
        else:
            k = rng.randint(1, m)
            steps = [wt] * k + [rng.uniform(0.02, wt) * rng.choice([1.0, 0.3]) for _ in range(m - k)]
        v = sum(t * t for t in steps)
        d = rng.choice([0.0, 0.0, rng.uniform(0, 1.2), rng.uniform(0, 4.0)])
        if nbig == 1:
            c = 1 + rng.choice([rng.uniform(0.001, 0.05), rng.uniform(0.001, 0.6), rng.uniform(0.0, 1.6)])
            bigs = [c]
            s = v + c * c - 0.5 + d * d / 2
        else:
            c2 = 1 + rng.choice([rng.uniform(0.001, 0.05), rng.uniform(0.001, 0.6)])
            xx = rng.choice([0.0, rng.uniform(0, 0.3), rng.uniform(0, 1.5)])
            c1 = c2 + xx
            bigs = [c1, c2]
            s = v + c1 * c1 + c2 * c2 - 0.5 + d * d / 2
        b = (s - d) / 2
        a = (s + d) / 2
        if b < max(bigs):
            continue
        lam = rng.choice([6, 8, 12, 16, 24, 40])
        ints = [max(1, round(lam * t)) for t in [a, b] + bigs + steps]
        head = sorted(ints[:2], reverse=True)
        rest = sorted(ints[2:], reverse=True)
        if rest[0] > head[1]:
            continue
        return head + rest
    return gen_plain(rng)


def gen(rng):
    if rng.random() < 0.75:
        return gen_targeted(rng)
    return gen_plain(rng)


def gen_plain(rng):
    ksm = rng.randint(0, 9)
    top = rng.choice([1, 1, 2, 3, 4, 6, 8])
    smalls = [rng.randint(1, top) for _ in range(ksm)]
    nbig = rng.choice([1, 2])
    bigs = [rng.randint(1, 30) for _ in range(nbig)]
    a2 = rng.randint(max(bigs + [1]), 60)
    a1 = a2 + rng.choice([0, 0, 0, 1, 2, rng.randint(0, 25)])
    # the two leaders must be the two largest coefficients: sort the whole vector
    return sorted([a1, a2] + bigs + smalls, reverse=True)


def check_vector(vec, rows1, rows2, stats):
    if any(vec[i] < vec[i + 1] for i in range(len(vec) - 1)) or vec[-1] <= 0:
        raise ValueError("generator bug: vector must be positive and nonincreasing")
    a1, a2 = vec[0], vec[1]
    res = vec[2:]
    K = sum(t * t for t in vec)
    D = 2 * K
    s = Surd(0, 1, D)
    h = s - (a1 + a2)
    if h.sign() <= 0:
        return "h=0"
    nbig = sum(1 for t in res if (t + a1 + a2) ** 2 > D)        # a_i > h
    if nbig not in (1, 2):
        return "n=%d" % min(nbig, 3)
    inv_h = Surd(1, 0, D) / h
    d0 = a1 - a2
    # ---- TARGET count and (9) in original units
    full = law(vec)
    totfull = 2 ** len(vec)
    wins = sum(c for val, c in full.items() if val > 0 and val * val > D)
    need(8 * wins <= totfull, "TARGET FAILS", vec)
    Rl = law(res)
    totR = 2 ** len(res)
    cen = sum(c for val, c in Rl.items() if Surd(abs(val), 0, D) <= h)
    t2o, t3o, t4o = s - d0, s + d0, s + (a1 + a2)
    tails = sum(c for val, c in Rl.items() for t in (t2o, t3o, t4o) if Surd(abs(val), 0, D) > t)
    slack9 = Fr(cen - tails, totR)
    need(Fr(1, 8) - Fr(wins, totfull) == slack9 / 8, "H1 identity fails", vec)
    need(slack9 >= 0, "(9) fails", vec)
    if any(Surd(abs(val), 0, D) == h for val in Rl):
        stats["atom of R exactly at the closed endpoint h"] = stats.get("atom of R exactly at the closed endpoint h", 0) + 1
    if any(Surd(abs(val), 0, D) == t for val in Rl for t in (t2o, t3o, t4o)):
        stats["atom of R exactly on a strict cutoff"] = stats.get("atom of R exactly on a strict cutoff", 0) + 1
    if slack9 == 0:
        stats["(9) tight (slack 0)"] = stats.get("(9) tight (slack 0)", 0) + 1
    # ---- scaled units
    a = a1 * inv_h
    b = a2 * inv_h
    d = a - b
    one = Surd(1, 0, D)
    bigw = res[:nbig]
    small = res[nbig:]
    need(all((t + a1 + a2) ** 2 <= D for t in small), "small part not small", vec)
    v = sum(t * t for t in small) * inv_h * inv_h
    if small and (small[0] + a1 + a2) ** 2 == D:
        key = "n=%d: largest small coefficient exactly equal to h (step 1)" % nbig
        stats[key] = stats.get(key, 0) + 1
    if len(small) >= 2 and small[0] == small[1]:
        key = "n=%d: largest small coefficient repeated" % nbig
        stats[key] = stats.get(key, 0) + 1
    if len(small) == 1:
        key = "n=%d: small part has exactly one step" % nbig
        stats[key] = stats.get(key, 0) + 1
    if not small:
        key = "n=%d: small part empty" % nbig
        stats[key] = stats.get(key, 0) + 1
    Yl = law(small)
    totY = 2 ** len(small)
    Ys = {val: val * inv_h for val in Yl}                         # scaled values
    t2 = one + 2 * b
    t3 = one + 2 * a
    t4 = t3 + 2 * b
    if v > 10:
        stats["H2 region (v>10)"] = stats.get("H2 region (v>10)", 0) + 1
        return "v>10"
    if nbig == 1:
        c = bigw[0] * inv_h
        l = c - 1
        U = c * c + v
        need(t2 == U + (d - 1) * (d - 1) * Fr(1, 2) and t3 == U + (d + 1) * (d + 1) * Fr(1, 2) and t4 == U * 2 + d * d,
             "threshold identities n=1", vec)
        w = (small[0] * inv_h) if small else Surd(0, 0, D)
        need(w <= 1 and l > 0, "w<=1, l>0", vec)
        cenY = sum(cnt for val, cnt in Yl.items() if Ys[val] >= l and Ys[val] <= l + 2)
        tl = 0
        for t in (t2, t3, t4):
            for val, cnt in Yl.items():
                if Ys[val] > t - c:
                    tl += cnt
                if Ys[val] > t + c:
                    tl += cnt
        slack21 = Fr(cenY - tl, totY)
        need(slack21 == slack9, "G2.1 identity", vec, slack21, slack9)
        A = smax(Surd(2, 0, D), v)
        B = smax(Surd(2, 0, D), v + Fr(1, 2))
        C = smax(B + 2, v * 2 + 1)
        T = [A, B, C, A + 2, B + 2, C + 2]
        true = [t2 - c - l, t3 - c - l, t4 - c - l, t2 + c - l, t3 + c - l, t4 + c - l]
        need(all(true[k] >= T[k] for k in range(6)), "G2.2 dominations", vec)

        def H(z):
            val = 1 if (z >= 0 and z <= 2) else 0
            for t in T:
                if z > t:
                    val -= 1
            return val

        EH = Fr(sum(cnt * H(Ys[val] - l) for val, cnt in Yl.items()), totY)
        need(EH <= slack21, "E H <= G2.1 slack", vec)
        need(EH >= 0, "E H >= 0", vec)
        hit = 0
        for row in rows1:
            N = row.N
            if not (v >= Fr(row.a0, N) and v <= Fr(row.b0, N) and w >= Fr(row.r, N) and w <= Fr(row.R, N)):
                continue
            hit += 1
            stats["rows1"].add((row.N, row.a0, row.b0, row.r, row.R))
            G = row.G()
            RN = Fr(row.R, N)
            if row.r == 0:
                Xw = small
                lam = l
            else:
                Xw = small[1:]
                lam = l + RN - w
            need(lam >= 0, "lambda >= 0", vec)
            Xl = law(Xw)
            totX = 2 ** len(Xw)
            varX = sum(t * t for t in Xw) * inv_h * inv_h
            need(varX <= Fr(row.V, N * N), "Var X <= V/N^2", vec)
            need(all(t * inv_h <= RN for t in Xw), "steps <= R/N", vec)
            sumJ = 0
            sumfS = Surd(0, 0, D)
            sum_yfS = Surd(0, 0, D)
            sum_XfS = Surd(0, 0, D)
            sumG = 0
            for val, cnt in Xl.items():
                Xs = val * inv_h
                y = Xs - lam
                Ny = y * N
                Jv = row.J(Ny)
                if row.r == 0:
                    need(Jv <= H(y), "J <= H pointwise", vec, val)
                else:
                    need(Jv <= H(y + RN) + H(y + RN - w * 2), "J <= H(z+)+H(z-) pointwise", vec, val)
                fS = row.f_times_S(Ny)
                if not isinstance(fS, Surd):
                    fS = Surd(fS, 0, D)
                need(fS >= 0, "f >= 0", vec)
                sumJ += cnt * Jv
                sumfS = sumfS + fS * cnt
                sum_yfS = sum_yfS + Ny * fS * cnt
                sum_XfS = sum_XfS + Xs * fS * cnt
                sumG += cnt * G[row.cell(Ny)]
            EJ = Fr(sumJ, totX)
            if row.r == 0:
                need(EJ <= EH, "E J <= E H", vec)
            else:
                need(EJ <= 2 * EH, "E J <= 2 E H", vec)
            # conclusion of the principle: E J >= lambda E f >= 0     (times S totX)
            need(Surd(sumJ * SCALE, 0, D) >= lam * sumfS, "E J >= lambda E f", vec, (row.N, row.a0, row.b0, row.r, row.R))
            need((lam * sumfS) >= 0, "lambda E f >= 0", vec)
            # integrated hypothesis 1:  E[Ny S f + N S J] >= E G_cell
            need(sum_yfS + sumJ * N * SCALE >= sumG, "integrated hyp 1", vec)
            # key lemma: E[X f(y)] <= Var X E g(y)  <=>  V E[X Sf] <= VarX N E[G]
            need(sum_XfS * row.V <= varX * (N * sumG), "E[X f] <= Var X E g", vec)
            stats["n1 row instances"] = stats.get("n1 row instances", 0) + 1
        need(hit >= 1, "no row contains (v,w)", vec)
        if EH == 0:
            stats["n1 EH=0"] = stats.get("n1 EH=0", 0) + 1
        return "n=1"
    # ---------------------------------------------------------------- n = 2
    c1 = bigw[0] * inv_h
    c2 = bigw[1] * inv_h
    x = c1 - c2
    L = c1 + c2
    Delta = c1 * c1 + c2 * c2 - L
    U = v + Delta
    need(t2 == L + U + (d - 1) * (d - 1) * Fr(1, 2) and t3 == L + U + (d + 1) * (d + 1) * Fr(1, 2) and t4 == L * 2 + U * 2 + d * d,
         "threshold identities n=2", vec)
    r_ = c2 - 1
    need(Delta == x + x * x + r_ * 2 * (one + x + r_), "Delta identity", vec)

    def Q(t):
        return sum(cnt for val, cnt in Yl.items() if Ys[val] > t)

    def P(zc):
        return sum(cnt for val, cnt in Yl.items() if Ys[val] - zc >= -1 and Ys[val] - zc <= 1)

    Px, PL = P(x), P(L)
    cuts_all = [t - z for t in (t2, t3, t4) for z in (L, x, -x, -L)]
    rhs = sum(Q(q) for q in cuts_all)
    need(Fr(Px + PL - rhs, totY) == 2 * slack9, "G2.6 identity", vec)
    if not small:
        need(rhs == 0, "v=0 case", vec)
        stats["n2 v=0"] = stats.get("n2 v=0", 0) + 1
        return "n=2"
    vx = v + x * x
    if vx <= 1:
        need(2 * Px >= totY, "P_x >= 1/2", vec)
        sc = sorted(cuts_all, key=float)
        for k in range(11):
            need(sc[k] <= sc[k + 1], "sort", vec)
        tot = 0
        for j in range(1, 13):
            need(sc[j - 1] > 0 and sc[j - 1] * sc[j - 1] >= v * j, "s_j >= sqrt(j v)", vec, j)
            tot += Q(sc[j - 1])
        need(2 * tot <= totY, "sum Q(s_j) <= 1/2", vec)
        need(tot == rhs, "same multiset", vec)
        stats["n2 small regime"] = stats.get("n2 small regime", 0) + 1
    if vx >= 1:
        w = smax(one, v)
        need(U - (L - 1) >= 0 and t2 - L >= L - 1 and U >= x + w, "G2.8 inequalities", vec)
        mx = smax(t2 - L, L + 1)
        need(Q(t2 - L) - PL <= Q(mx), "absorption", vec)
        cuts = [mx - x, t3 - L - x, t2 - x * 2, t2, t3 - x * 2, t3, t4 - L - x,
                t2 + L - x, t3 + L - x, t4 - x * 2, t4, t4 + L - x]
        Sw = S_tuple(w)
        need(all(cuts[k] >= Sw[k] for k in range(12)), "S(w) matched bounds", vec)
        ZY = {val: Ys[val] - x for val in Yl}                     # Y - x
        ENw = sum(cnt for val, cnt in Yl.items() for sv in Sw if ZY[val] > sv)
        Etrue = sum(cnt for val, cnt in Yl.items() for q in cuts if ZY[val] > q)
        need(Etrue <= ENw, "true count <= N_w", vec)
        need(Px + PL - rhs >= Px - Etrue, "after absorption", vec)
        need(ENw <= Px, "E N_w(Y-x) <= P_x", vec)
        hit = 0
        for row in rows2:
            if not (w >= Fr(row.l, 8) and w <= Fr(row.u, 8)):
                continue
            hit += 1
            stats["rows2"].add((row.l, row.u))
            need(v <= Fr(row.u, 8), "v <= u/8", vec)
            sumH = 0
            sumgB = Surd(0, 0, D)
            sumYgB = Surd(0, 0, D)
            sumZgB = Surd(0, 0, D)
            ENl = 0
            for val, cnt in Yl.items():
                tt = ZY[val]
                gB = row.g_times_B(tt)
                if not isinstance(gB, Surd):
                    gB = Surd(gB, 0, D)
                need(gB >= 0, "g >= 0", vec)
                Hv = row.H(tt)
                sumH += cnt * Hv
                ENl += cnt * sum(1 for sv in row.S if tt > sv)
                sumgB = sumgB + gB * cnt
                sumYgB = sumYgB + Ys[val] * gB * cnt
                sumZgB = sumZgB + tt * gB * cnt
            need(ENw <= ENl, "N_w <= N_{l/8}", vec)
            need(Px - ENl == sumH, "H_l bookkeeping", vec)
            # E H_l(Y-x) >= x E g(Y-x) >= 0        (times B totY)
            need(Surd(sumH * row.B, 0, D) >= x * sumgB, "E H_l >= x E g", vec, (row.l, row.u))
            need((x * sumgB) >= 0, "x E g >= 0", vec)
            # key lemma E[Y g] <= E[(Y-x) g + H_l]
            need(sumYgB <= sumZgB + sumH * row.B, "E[Y g] <= E[(Y-x)g + H_l]", vec)
            stats["n2 row instances"] = stats.get("n2 row instances", 0) + 1
        need(hit >= 1, "no n=2 row contains w", vec)
        stats["n2 large regime"] = stats.get("n2 large regime", 0) + 1
        if vx == 1:
            stats["n2 v+x^2=1 exactly"] = stats.get("n2 v+x^2=1 exactly", 0) + 1
    return "n=2"


def gen_square(rng):
    """integer vectors with 2*sum a_i^2 a perfect square, so that h is an integer and atoms of R, Y can sit
    exactly on the closed window endpoints and on the strict cutoffs."""
    from math import isqrt
    while True:
        k = rng.randint(1, 9)
        top = rng.choice([1, 2, 3, 4, 6])
        rest = sorted([rng.randint(1, top) for _ in range(k)], reverse=True)
        rest[0] = rng.randint(rest[0], 12)
        if rng.random() < 0.5 and k >= 2:
            rest[1] = rng.randint(rest[1], rest[0])
        rest.sort(reverse=True)
        a2 = rng.randint(rest[0], 40)
        a1 = a2 + rng.choice([0, 0, 1, 2, 3, rng.randint(0, 12)])
        K2 = 2 * (a1 * a1 + a2 * a2 + sum(t * t for t in rest))
        if isqrt(K2) ** 2 == K2:
            return [a1, a2] + rest



def gen_for_row(rng, row):
    """steer (floats) towards the rectangle of one n=1 row, then round to an integer vector."""
    N = row.N
    for _ in range(400):
        wlo = max(row.r / N, 0.03)
        w = rng.uniform(wlo, row.R / N)
        v = rng.uniform(row.a0 / N, row.b0 / N)
        rem = v - w * w
        if rem < 0:
            continue
        if rem < 1e-9:
            steps = [w]
        else:
            kmin = int(rem / (w * w)) + 1
            k = kmin + rng.choice([0, 0, 1, 2])
            if k > 60:
                continue
            # many steps only with equal sizes (the lattice law then stays small)
            raw = [rng.uniform(0.6, 1.0) for _ in range(k)] if (k <= 10 and rng.random() < 0.5) else [1.0] * k
            sc = (rem / sum(t * t for t in raw)) ** 0.5
            rest = [t * sc for t in raw]
            if max(rest) > w:
                continue
            steps = [w] + rest
        c = 1 + rng.choice([rng.uniform(0.001, 0.2), rng.uniform(0.001, 1.5)])
        d = rng.choice([0.0, rng.uniform(0, 1.5), rng.uniform(0, 4.5)])
        s_ = v + c * c - 0.5 + d * d / 2
        b = (s_ - d) / 2
        a = (s_ + d) / 2
        if b < c:
            continue
        lam = rng.choice([120, 200, 320])
        ints = [max(1, round(lam * t)) for t in [a, b, c] + steps]
        vec = sorted(ints, reverse=True)
        return vec
    return None


def rows_mode(per_row, seed):
    rng = random.Random(seed)
    rows1 = [Row1(hd, dt) for hd, dt in load_n1_rows()]
    rows2 = [Row2(r) for r in load_n2_rows()]
    hits = {}
    checked = 0
    stats = {"rows1": set(), "rows2": set()}
    for row in rows1:
        key = (row.N, row.a0, row.b0, row.r, row.R)
        tries = 0
        while hits.get(key, 0) < per_row and tries < 4000:
            tries += 1
            vec = gen_for_row(rng, row)
            if vec is None:
                continue
            stats["rows1"] = set()
            try:
                res = check_vector(vec, rows1, rows2, stats)
            except Fail as e:
                print("CHAIN FAILURE:", e.args)
                return 1
            if res == "n=1":
                checked += 1
                for k2 in stats["rows1"]:
                    hits[k2] = hits.get(k2, 0) + 1
    missing = [(r.N, r.a0, r.b0, r.r, r.R) for r in rows1 if hits.get((r.N, r.a0, r.b0, r.r, r.R), 0) == 0]
    low = min(hits.get((r.N, r.a0, r.b0, r.r, r.R), 0) for r in rows1)
    print(f"e2e rows: {checked} admissible n=1 integer vectors steered to the 84 rectangles; every chain inequality held; "
          f"minimum number of vectors per row {low}; rows never reached: {missing}")
    return 0



FIXTURES = [[1, 1, 1], [15, 15, 5, 2], [1, 1, 1, 1], [2, 2, 1, 1, 1, 1], [3, 3, 2, 1, 1], [5, 5, 3, 3, 1, 1, 1, 1]]


def main():
    want = int(sys.argv[1])
    seed = int(sys.argv[2])
    mode = sys.argv[3] if len(sys.argv) > 3 else "mixed"
    if mode == "rows":
        return rows_mode(want, seed)
    rng = random.Random(seed)
    rows1 = [Row1(hd, dt) for hd, dt in load_n1_rows()]
    rows2 = [Row2(r) for r in load_n2_rows()]
    stats = {"rows1": set(), "rows2": set()}
    counts = {}
    tried = 0
    done = 0
    seen = set()
    for vec in FIXTURES:
        res = check_vector(vec, rows1, rows2, stats)
        print("  fixture", vec, "->", res)
    while done < want:
        vec = gen_square(rng) if mode == "square" else gen(rng)
        tried += 1
        key = tuple(vec)
        if key in seen:
            continue
        seen.add(key)
        try:
            res = check_vector(vec, rows1, rows2, stats)
        except Fail as e:
            print("CHAIN FAILURE:", e.args)
            return 1
        counts[res] = counts.get(res, 0) + 1
        if res in ("n=1", "n=2"):
            done += 1
    r1 = stats.pop("rows1")
    r2 = stats.pop("rows2")
    print(f"e2e: {done} admissible vectors fully checked ({tried} generated); classification counts {counts}")
    print(f"  details: {dict(sorted(stats.items()))}")
    print(f"  distinct n=1 rows exercised: {len(r1)} of {len(rows1)}; distinct n=2 rows exercised: {len(r2)} of {len(rows2)}")
    print("  all chain inequalities held (0 failures)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
