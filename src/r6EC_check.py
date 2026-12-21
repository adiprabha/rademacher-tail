"""Reviewer EC, round 6: exact tests of the cone lemmas C1-C7 (own code, written blind).

    python3 -m src.r6EC_check eq  <seed> <min_vectors>      # C1, C2, C3, C5
    python3 -m src.r6EC_check c6  <seed> <instances>        # C6, every admissible k
    python3 -m src.r6EC_check c7  <seed> <sets>             # C7, exact min-norm point

Everything is integer / Fraction arithmetic.  x.e > sqrt2|x|  <=>  s > 0 and s*s > 2*|x|^2.
"""
import itertools
import random
import sys
from fractions import Fraction as F
from math import gcd

SIGNS = {}


def signs(n):
    if n not in SIGNS:
        SIGNS[n] = list(itertools.product((1, -1), repeat=n))
    return SIGNS[n]


def dot(x, e):
    return sum(a * b for a, b in zip(x, e))


def tailset(x):
    n2 = 2 * sum(v * v for v in x)
    out = set()
    for e in signs(len(x)):
        s = dot(x, e)
        if s > 0 and s * s > n2:
            out.add(e)
    return out


def boundary_count(x):
    n2 = 2 * sum(v * v for v in x)
    return sum(1 for e in signs(len(x)) if dot(x, e) > 0 and dot(x, e) ** 2 == n2)


def in_D(x, P):
    n2 = 2 * sum(v * v for v in x)
    for e in P:
        s = dot(x, e)
        if not (s > 0 and s * s > n2):
            return False
    return True


def sgn(v):
    return (v > 0) - (v < 0)


def sgn_pq(p, q, M):
    """sign of p + q*sqrt(M), integers (or Fractions), M >= 0."""
    if M == 0 or q == 0:
        return sgn(p)
    if p == 0:
        return sgn(q)
    if (p > 0) == (q > 0):
        return sgn(p)
    return sgn(p * p - q * q * M) * sgn(p)


def sgn_D_sqrtV_minus_sqrtU(D, V, U):
    """sign of D + sqrt(V) - sqrt(U), V, U >= 0."""
    sL = sgn_pq(D, 1, V)
    if sL < 0:
        return -1
    if sL == 0:
        return -1 if U > 0 else 0
    return sgn_pq(D * D + V - U, 2 * D, V)


def central_count(x, p, q):
    """#{signs of the other coords : |Z| <= sqrt2|x| - x_p - x_q}, needs x_p, x_q >= 0."""
    assert x[p] >= 0 and x[q] >= 0
    n2 = 2 * sum(v * v for v in x)
    rest = [x[i] for i in range(len(x)) if i not in (p, q)]
    c = 0
    for e in signs(len(rest)):
        z = abs(dot(rest, e)) + x[p] + x[q]
        if z * z <= n2:
            c += 1
    return c


def is_eq(x):
    return len(x) >= 3 and len(tailset(x)) == 2 ** (len(x) - 3)


# ---------------------------------------------------------------- equality vectors
def base_equality_vectors():
    out = []
    for k in (1, 3, 5, 7):
        for K1 in range(1, 14):
            for K2 in range(1, K1 + 1):
                if (K1 - K2) ** 2 + 2 * k <= 2 * (K1 + K2):
                    out.append(tuple([K1, K2] + [1] * k))
    for x in range(1, 13):
        for y in range(1, 13):
            if gcd(x, y) == 1:
                out.append(tuple(sorted((x, y, y), reverse=True)))
    out += [(15, 15, 5, 2), (7, 7, 3, 3, 3, 1), (313, 217, 104, 32, 32)]
    # a tiny extra coordinate: tail set P x {+,-}; D_P then crosses a coordinate hyperplane
    out += [(3, 3, 3, 1), (40, 40, 40, 1), (60, 40, 40, 1), (600, 600, 200, 80, 1),
            (80, 80, 40, 40, 40, 1), (120, 80, 40, 40, 40, 2), (70, 70, 30, 30, 30, 10, 1)]
    return out


def gen_equality(rng, want):
    cand = base_equality_vectors()
    fam_total = len(cand)
    eqs = []
    seen = set()
    fam_eq = 0
    for v in cand:
        if v not in seen and is_eq(v):
            seen.add(v)
            eqs.append(v)
            fam_eq += 1
    base = list(eqs)
    tries = 0
    while len(eqs) < want and tries < 200000:
        tries += 1
        b = rng.choice(base)
        if len(b) > 8:
            continue
        sc = rng.choice((2, 3, 5, 8, 20))
        r = rng.choice((1, 2, 3))
        v = tuple(sc * t + rng.randint(-r, r) for t in b)
        if v in seen or min(v) <= 0:
            continue
        if is_eq(v):
            seen.add(v)
            eqs.append(v)
    return eqs, fam_total, fam_eq


def cmd_eq(seed, want):
    rng = random.Random(seed)
    eqs, fam_total, fam_eq = gen_equality(rng, want)
    print(f"family candidates {fam_total}, equality among them {fam_eq}, total equality vectors {len(eqs)}")
    st = dict(c1_samples=0, c1_inD=0, c1_combo=0, c1_neg_or_zero_inD=0, c2_pairs=0, c2_c0zero=0,
              c2_variants=0, c2_zero_coord_pairs=0, c3_vec=0, c3_pairs_P_in_F=0, c3_x_pairs=0,
              c3_x_c0zero=0, c3_x_flipped_c0zero=0, c3_upset=0, c3_shift=0, c5_checks=0,
              o1_boundary=0, c0pos=0, c0zero=0, byN={})
    for a in eqs:
        N = len(a)
        st["byN"][N] = st["byN"].get(N, 0) + 1
        P = tailset(a)
        assert len(P) == 2 ** (N - 3)
        st["o1_boundary"] += boundary_count(a)
        srt = tuple(sorted(a, reverse=True))
        Ps = tailset(srt)
        c0top = central_count(srt, 0, 1)
        st["c0pos" if c0top else "c0zero"] += 1

        # ---- C1: points of D_P by perturbation and by positive combinations
        pts = [srt]
        for _ in range(14):
            sc = rng.choice((1, 2, 4, 10, 40))
            r = rng.choice((1, 2, 3, 6))
            x = tuple(sc * t + rng.randint(-r, r) for t in srt)
            st["c1_samples"] += 1
            if any(x) and in_D(x, Ps):
                st["c1_inD"] += 1
                if min(x) <= 0:
                    st["c1_neg_or_zero_inD"] += 1
                assert tailset(x) == Ps, ("C1 fails", srt, x)
                pts.append(x)
        for _ in range(6):
            x, y = rng.choice(pts), rng.choice(pts)
            lam, mu = rng.randint(1, 9), rng.randint(1, 9)
            # rational convex combination of x/|x|_1-scaled points == positive combination (cone)
            z = tuple(lam * sum(map(abs, y)) * u + mu * sum(map(abs, x)) * v for u, v in zip(x, y))
            assert in_D(z, Ps), ("C1 convexity fails", srt, x, y)
            assert tailset(z) == Ps, ("C1 S(x)=P fails on combination", srt, x, y)
            st["c1_combo"] += 1

        # ---- C2: every pair, on the vector and on variants (flips, zero appended, permuted)
        variants = [a, srt]
        fl = tuple(v * rng.choice((1, 1, -1)) for v in a)
        variants.append(fl)
        if N <= 8:
            z = list(fl) + [0]
            rng.shuffle(z)
            variants.append(tuple(z))
        for x in variants:
            n = len(x)
            S = tailset(x)
            assert len(S) == 2 ** (n - 3), ("variant not equality", x)
            st["c2_variants"] += 1
            for p in range(n):
                for q in range(p + 1, n):
                    if x[p] < 0 or x[q] < 0:
                        continue
                    cnt = central_count(x, p, q)
                    inF = sum(1 for e in S if e[p] == 1 and e[q] == 1)
                    assert 2 * inF + cnt == 2 ** (n - 2), ("C2 count identity fails", x, p, q)
                    assert (cnt == 0) == (inF == len(S)), ("C2 fails", x, p, q)
                    st["c2_pairs"] += 1
                    st["c2_c0zero"] += (cnt == 0)
                    if x[p] == 0 or x[q] == 0:
                        st["c2_zero_coord_pairs"] += 1
                        assert cnt > 0

        # ---- C3 on the sorted vector
        st["c3_vec"] += 1
        allplus = tuple([1] * N)
        assert allplus in Ps
        for e in Ps:
            for i in range(N):
                if e[i] == -1:
                    up = e[:i] + (1,) + e[i + 1:]
                    assert up in Ps
                    st["c3_upset"] += 1
                    for j in range(i + 1, N):
                        if e[j] == 1:
                            sw = list(up)
                            sw[j] = -1
                            assert tuple(sw) in Ps
                            st["c3_shift"] += 1
        top = all(e[0] == 1 and e[1] == 1 for e in Ps)
        assert top == (c0top == 0)
        for p in range(N):
            for q in range(p + 1, N):
                if all(e[p] == 1 and e[q] == 1 for e in Ps):
                    st["c3_pairs_P_in_F"] += 1
                    assert top and c0top == 0, ("C3 fails (set form)", srt, p, q)
        for x in pts[:6]:
            for p in range(N):
                for q in range(p + 1, N):
                    xf = list(x)
                    flipped = False
                    for t in (p, q):
                        if xf[t] < 0:
                            xf[t] = -xf[t]
                            flipped = True
                    cnt = central_count(xf, p, q)
                    st["c3_x_pairs"] += 1
                    if cnt == 0:
                        st["c3_x_c0zero"] += 1
                        st["c3_x_flipped_c0zero"] += flipped
                        assert not flipped, ("c0^pq = 0 at a flipped pair", srt, x, p, q)
                        assert all(e[p] == 1 and e[q] == 1 for e in Ps)
                        assert c0top == 0, ("C3 fails", srt, x, p, q)

        # ---- C5: ray monotonicity (three sign classes) and window, exact
        for x in (srt, fl):
            n = len(x)
            for p in range(n):
                for q in range(p + 1, n):
                    if x[p] < 0 or x[q] < 0:
                        continue
                    if not any(x[i] for i in range(n) if i not in (p, q)):
                        continue
                    ts = [F(0), F(1, 7), F(1), F(5, 2), F(9), F(100)]
                    for t1, t2 in zip(ts, ts[1:]):
                        def nrm2(t):
                            return 2 * sum((F(x[i]) + (t if i in (p, q) else 0)) ** 2 for i in range(n))
                        V, U = nrm2(t1), nrm2(t2)
                        dlt = t2 - t1
                        assert sgn_D_sqrtV_minus_sqrtU(2 * dlt, V, U) > 0, ("C5 F_pq fails", x, p, q)
                        assert sgn_D_sqrtV_minus_sqrtU(F(0), V, U) < 0, ("C5 mixed fails", x, p, q)
                        assert sgn_D_sqrtV_minus_sqrtU(-2 * dlt, V, U) < 0, ("C5 -- fails", x, p, q)
                        st["c5_checks"] += 3
    # ---- C3 combinatorial core on arbitrary sorted positive vectors (not only equality vectors):
    #      tail set P nonempty, P inside {e_p = s_p, e_q = s_q}  =>  s = (+,+) and P inside F_12
    core = dict(vectors=0, nonempty=0, pairs_in_face=0, pairs_in_signed_face=0)
    for _ in range(3000):
        N = rng.randint(3, 8)
        mode = rng.randint(0, 2)
        if mode == 0:
            v = [rng.randint(1, 30) for _ in range(N)]
        elif mode == 1:
            v = [rng.randint(20, 40), rng.randint(20, 40)] + [rng.randint(1, 8) for _ in range(N - 2)]
        else:
            v = [rng.randint(10, 14) for _ in range(3)] + [rng.randint(1, 3) for _ in range(N - 3)]
        v = tuple(sorted(v, reverse=True))
        Pv = tailset(v)
        core["vectors"] += 1
        if not Pv:
            continue
        core["nonempty"] += 1
        top = all(e[0] == 1 and e[1] == 1 for e in Pv)
        for p in range(N):
            for q in range(p + 1, N):
                for sp in (1, -1):
                    for sq in (1, -1):
                        if all(e[p] == sp and e[q] == sq for e in Pv):
                            core["pairs_in_signed_face"] += 1
                            assert sp == 1 and sq == 1 and top, ("C3 core fails", v, p, q)
                            core["pairs_in_face"] += 1
    print("c3_core", core)
    for k, v in st.items():
        print(k, v)
    print("ALL C1 C2 C3 C5 CHECKS PASSED")


# ---------------------------------------------------------------- C6
MUT = False


def all_sums(w):
    s = [0]
    for v in w:
        s = [t + v for t in s] + [t - v for t in s]
    return s


def c6_instance(a, st):
    N = len(a)
    n2 = sum(v * v for v in a)
    M = 2 * n2
    assert all(a[i] >= a[i + 1] for i in range(N - 1)) and a[-1] > 0 and N >= 4
    tail_cnt = sum(1 for s in all_sums(a) if s > 0 and s * s > M)
    tail = F(tail_cnt, 2 ** N)
    assert tail <= F(1, 8)
    c0_cnt = sum(1 for z in all_sums(a[2:]) if (abs(z) + a[0] + a[1]) ** 2 <= M)
    c0 = F(c0_cnt, 2 ** (N - 2))
    nk = 0
    for k in range(2, N):
        sig = a[0] + a[1] + a[k]
        if sig * sig < M:
            continue
        nk += 1
        st["k_cases"] += 1
        st["k_gt3"] += (k > 2)
        st["u_zero"] += (sig * sig == M)
        ak = a[k]
        # u = sig - sqrtM.  numbers are p + q*sqrtM.
        assert sgn_pq(sig, -1, M) >= 0                      # u >= 0
        assert sgn_pq(ak - sig, 1, M) > 0                   # u < a_k
        head = (a[0], a[1], ak)
        subsets = [I for r in range(4) for I in itertools.combinations(range(3), r)]
        AI = {I: sum(head[i] for i in I) for I in subsets}
        for I in subsets:
            if I:
                assert sgn_pq(2 * AI[I] - 2 * sig, 2, M) > 0        # t_I > u
                assert sgn_pq(2 * AI[I] - 2 * ak, 0, M) >= 0        # t_I >= 2a_k - u
        J = [a[i] for i in range(2, N) if i != k]
        if MUT:
            J = J[::-1]                      # mutation: expose in INCREASING order
        st["first_exposed_gt_ak"] += (J[0] > ak)
        Ys = all_sums(J)
        nY = len(Ys)
        # tail = (1/8) sum_I Pr(Y > t_I),  t_I = 2A_I - sig + sqrtM
        cntI = {I: sum(1 for y in Ys if sgn_pq(y - 2 * AI[I] + sig, -1, M) > 0) for I in subsets}
        assert sum(cntI.values()) == tail_cnt
        ge_u = sum(1 for y in Ys if sgn_pq(y - sig, 1, M) >= 0)           # Y >= u
        assert cntI[()] == nY - ge_u                                        # reflection
        c0Y = sum(1 for y in Ys if sgn_pq(y - sig, 1, M) >= 0 and sgn_pq(2 * ak - sig - y, 1, M) >= 0)
        assert F(c0Y, nY) == c0, ("c0 changed", a, k)                      # B1 with head {1,2,k}
        S6 = F(sum(cntI[I] for I in subsets if I not in ((), (2,))), nY)
        assert 1 - 8 * tail == c0 - S6
        star_l = sum(cntI[I] for I in subsets if I)
        assert star_l <= ge_u                                               # (star)
        tot = {"def": F(0), "c0": F(0), "stopped": F(0), "geu": F(0)}

        def event(m, y, sumabs, sumsq, prob):
            st["events"] += 1
            st["events_depth_ge2"] += (m >= 1)
            st["max_depth"] = max(st["max_depth"], m + 1)
            am = J[m]
            assert y >= 0
            assert sgn_pq(y - sig, 1, M) >= 0                  # y - u >= 0
            assert sgn_pq(am - y + sig, -1, M) >= 0            # y - u <= a_m
            assert sumsq >= am * sumabs >= am * y
            assert sgn_pq(y * (am - y + sig), -y, M) >= 0      # a_m y >= y (y - u)
            assert sgn_pq(sumsq - y * (y - sig), -y, M) >= 0   # s >= y (y - u)
            assert sgn_pq(-2 * y, 1, M) > 0                    # theta_E > 0
            rest = J[m + 1:]
            c = [a[0] - y, a[1] - y, ak - y] + rest
            assert sum(1 for v in c if v != 0) <= N - 1
            c2 = sum(v * v for v in c)
            assert sgn_pq(M + 4 * y * y - 2 * c2, -4 * y, M) >= 0     # 2|c|^2 <= theta^2
            st["norm_tight"] += (sgn_pq(M + 4 * y * y - 2 * c2, -4 * y, M) == 0)
            st["ak_minus_y_neg"] += (ak - y < 0)
            Yp = all_sums(rest)
            nP = len(Yp)
            # direct count of p_E
            pd = 0
            for e in signs(3):
                hs = dot(c[:3], e)
                pd += sum(1 for z in Yp if sgn_pq(hs + z + 2 * y, -1, M) > 0)
            # tau form
            tau = {I: 2 * AI[I] - sig + (1 - 2 * len(I)) * y for I in subsets}   # + sqrtM
            pt = {I: sum(1 for z in Yp if sgn_pq(z - tau[I], -1, M) > 0) for I in subsets}
            assert sum(pt.values()) == pd
            assert pd <= nP                                     # p_E <= 1/8
            st["pE_eq_eighth"] += (pd == nP)
            L = 0
            sh = {}
            for I in subsets:
                tIy = 2 * AI[I] - sig - y                        # (t_I - y) = tIy + sqrtM
                sh[I] = sum(1 for z in Yp if sgn_pq(z - tIy, -1, M) > 0)
                if len(I) == 1:
                    assert tau[I] == tIy
                if len(I) >= 2:
                    assert tau[I] <= tIy
                    L += sum(1 for z in Yp if sgn_pq(z - tau[I], -1, M) > 0 and sgn_pq(z - tIy, -1, M) <= 0)
                    assert pt[I] - sh[I] == sum(1 for z in Yp if sgn_pq(z - tau[I], -1, M) > 0 and sgn_pq(z - tIy, -1, M) <= 0)
            geu = sum(1 for z in Yp if sgn_pq(z + y - sig, 1, M) >= 0)       # y + Y' >= u
            assert geu == nP - pt[()]                                         # symmetry step
            per = (nP - pd) + L
            assert per == geu - sum(sh[I] for I in subsets if I)
            assert sum(sh[I] for I in subsets if I) <= geu                    # per-event inequality
            c0E = sum(1 for z in Yp if sgn_pq(z + y - sig, 1, M) >= 0 and sgn_pq(2 * ak - sig - y - z, 1, M) >= 0)
            st["L_pos"] += (L > 0)
            tot["def"] += prob * F(per, nP)
            tot["c0"] += prob * F(c0E, nP)
            tot["stopped"] += prob
            tot["geu"] += prob * F(geu, nP)

        def rec(j, y, sumabs, sumsq, prob):
            for e in (1, -1):
                y2 = y + e * J[j]
                if sgn_pq(y2 - sig, 1, M) >= 0:
                    assert e == 1
                    event(j, y2, sumabs + J[j], sumsq + J[j] ** 2, prob / 2)
                elif j + 1 < len(J):
                    rec(j + 1, y2, sumabs + J[j], sumsq + J[j] ** 2, prob / 2)

        rec(0, 0, 0, 0, F(1))
        assert tot["def"] == 1 - 8 * tail, ("defect identity fails", a, k)
        assert tot["c0"] == c0, ("c0 decomposition fails", a, k)
        assert tot["geu"] == F(ge_u, nY)
        st["tail_eq_eighth"] += (tail == F(1, 8))
        st["c0pos_cases"] += (c0 > 0)
    return nk


def gen_region(rng):
    while True:
        N = rng.randint(4, 10)
        mode = rng.randint(0, 7)
        if mode >= 6:                          # deep stopping: three near-equal heads, many small
            N = rng.randint(6, 12)
            b = rng.randint(8, 30)
            h = [b + rng.randint(0, 4), b + rng.randint(0, 2), b]
            r = [rng.randint(1, 3 if mode == 6 else max(2, b // 3)) for _ in range(N - 3)]
        elif mode == 0:
            h = sorted((rng.randint(20, 60) for _ in range(3)), reverse=True)
            r = [rng.randint(1, 9) for _ in range(N - 3)]
        elif mode == 1:
            h = sorted((rng.randint(20, 40) for _ in range(3)), reverse=True)
            r = [h[2] - rng.randint(0, 3)] + [rng.randint(1, 6) for _ in range(N - 4)]
        elif mode == 2:
            b = rng.randint(4, 12)
            h = [b + rng.randint(0, 3), b + rng.randint(0, 2), b]
            r = [b - rng.randint(0, 1) for _ in range(rng.randint(1, 2))]
            r += [rng.randint(1, 3) for _ in range(N - 3 - len(r))]
            r = r[:N - 3]
        elif mode == 3:
            h = sorted((rng.randint(3, 12) for _ in range(3)), reverse=True)
            r = [rng.randint(1, 3) for _ in range(N - 3)]
        elif mode == 4:
            b = rng.randint(2, 30)
            h = [2 * b, b, b]
            r = [b] * rng.randint(1, 2) + [rng.randint(1, max(1, b // 4)) for _ in range(N - 5)]
            r = r[:N - 3]
        else:
            h = sorted((rng.randint(100, 400) for _ in range(3)), reverse=True)
            r = [rng.randint(1, 120) for _ in range(N - 3)]
        a = sorted([v for v in h + r if v > 0], reverse=True)
        if len(a) < 4:
            continue
        if (a[0] + a[1] + a[2]) ** 2 >= 2 * sum(v * v for v in a):
            return a


def cmd_c6(seed, want):
    rng = random.Random(seed)
    st = dict(instances=0, k_cases=0, k_gt3=0, multi_k=0, u_zero=0, events=0, norm_tight=0,
              pE_eq_eighth=0, tail_eq_eighth=0, first_exposed_gt_ak=0, ak_minus_y_neg=0,
              events_depth_ge2=0, max_depth=0, L_pos=0, c0pos_cases=0)
    fixed = [[2, 2, 2, 1, 1, 1, 1, 1, 1], [4, 4, 4, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2], [1, 1, 1, 1],
             [2, 2, 1, 1, 1], [46, 27, 26, 5], [15, 15, 5, 2], [313, 217, 104, 32, 32],
             [7, 7, 3, 3, 3, 1], [3, 3, 3, 1], [5, 5, 5, 5, 1], [6, 6, 5, 5, 1, 1], [3, 2, 2, 2, 1]]
    fixed = [a for a in fixed if (a[0] + a[1] + a[2]) ** 2 >= 2 * sum(v * v for v in a)]
    seen = set()
    for a in fixed:
        seen.add(tuple(a))
    todo = list(fixed)
    while len(todo) < want + len(fixed):
        a = gen_region(rng)
        if tuple(a) in seen:
            continue
        seen.add(tuple(a))
        todo.append(a)
    for a in todo:
        nk = c6_instance(a, st)
        assert nk >= 1
        st["instances"] += 1
        st["multi_k"] += (nk > 1)
    for k, v in st.items():
        print(k, v)
    print("ALL C6 CHECKS PASSED")


# ---------------------------------------------------------------- C7
def solve(A, b):
    n = len(A)
    Mx = [list(map(F, A[i])) + [F(b[i])] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if Mx[r][c] != 0), None)
        if piv is None:
            return None
        Mx[c], Mx[piv] = Mx[piv], Mx[c]
        pv = Mx[c][c]
        Mx[c] = [v / pv for v in Mx[c]]
        for r in range(n):
            if r != c and Mx[r][c] != 0:
                f = Mx[r][c]
                Mx[r] = [v - f * w for v, w in zip(Mx[r], Mx[c])]
    return [Mx[i][n] for i in range(n)]


def affine_min(pts):
    k = len(pts)
    A = [[dot(pts[i], pts[j]) for j in range(k)] + [1] for i in range(k)]
    A.append([1] * k + [0])
    sol = solve(A, [0] * k + [1])
    return None if sol is None else sol[:k]


def min_norm_point(P):
    """Wolfe's algorithm in exact rational arithmetic.  Returns (w, support, lambda)."""
    P = list(P)
    S = [P[0]]
    lam = [F(1)]
    for _ in range(10000):
        w = [sum(l * p[i] for l, p in zip(lam, S)) for i in range(len(P[0]))]
        ww = dot(w, w)
        j = min(P, key=lambda p: dot(w, p))
        if dot(w, j) >= ww:
            return w, S, lam
        assert j not in S
        S.append(j)
        lam.append(F(0))
        while True:
            mu = affine_min(S)
            assert mu is not None
            if all(m > 0 for m in mu):
                lam = mu
                break
            th = min(l / (l - m) for l, m in zip(lam, mu) if m <= 0)
            lam = [l + th * (m - l) for l, m in zip(lam, mu)]
            keep = [i for i, l in enumerate(lam) if l > 0]
            S = [S[i] for i in keep]
            lam = [lam[i] for i in keep]
    raise RuntimeError("no convergence")


def cmd_c7(seed, want):
    rng = random.Random(seed)
    st = dict(sets=0, dist_gt=0, dist_eq=0, dist_lt=0, cert_x=0, cert_comb=0, uncertified=0,
              big_sets=0, big_sets_comb=0, tailsets=0, byN={}, bykind={})
    done = 0
    seen = set()
    while done < want:
        N = rng.randint(2, 7)
        allv = signs(N)
        kind = rng.randint(0, 5)
        if kind == 0:
            P = rng.sample(allv, rng.randint(1, min(len(allv), 12)))
        elif kind == 1:                       # tail set of a random vector
            x = [rng.randint(-9, 9) for _ in range(N)]
            P = list(tailset(x))
        elif kind == 2:                       # tail set plus one pattern
            x = [rng.randint(0, 9) for _ in range(N)]
            P = list(tailset(x) | {rng.choice(allv)})
        elif kind == 3:                       # closed half-space cut at a random level
            x = [rng.randint(1, 9) for _ in range(N)]
            vals = sorted({dot(x, e) for e in allv if dot(x, e) > 0})
            c = rng.choice(vals)
            P = [e for e in allv if dot(x, e) >= c]
        elif kind == 4:                       # subset of a face F_pq (+ optional extra)
            p, q = rng.sample(range(N), 2)
            face = [e for e in allv if e[p] == 1 and e[q] == 1]
            P = rng.sample(face, rng.randint(1, len(face)))
            if rng.random() < 0.3:
                P = list(set(P) | {rng.choice(allv)})
        else:                                 # more than 2^(N-3) patterns near one direction
            x = [rng.randint(1, 9) for _ in range(N)]
            order = sorted(allv, key=lambda e: -dot(x, e))
            P = order[:max(1, int(2 ** (N - 3)) + rng.randint(0, 2))]
        if not P:
            continue
        key = (N, frozenset(P))
        if key in seen:
            continue
        seen.add(key)
        w, S, lam = min_norm_point(P)
        ww = dot(w, w)
        # exact optimality certificate of the nearest point
        assert sum(lam) == 1 and all(l > 0 for l in lam)
        assert w == [sum(l * p[i] for l, p in zip(lam, S)) for i in range(N)]
        assert all(dot(w, e) >= ww for e in P)
        nonempty = None
        if ww > 2:
            # certificate x = w:  x.e >= |w|^2 > sqrt2 |w|   (exact:  s > 0 and s^2 > 2|w|^2)
            assert all(dot(w, e) > 0 and dot(w, e) ** 2 > 2 * ww for e in P)
            st["cert_x"] += 1
            st["dist_gt"] += 1
            nonempty = True
        else:
            # certificate: rational convex combination w with |w|^2 <= 2  => D_P empty
            st["cert_comb"] += 1
            st["dist_eq" if ww == 2 else "dist_lt"] += 1
            nonempty = False
        # cross-check D_P against tail sets: P subset of S(x) for some integer x found by search
        if kind == 1:
            st["tailsets"] += 1
            assert nonempty, ("tail set with dist <= sqrt2", N, P)
        if len(P) * 8 > 2 ** N:
            st["big_sets"] += 1
            assert not nonempty, ("more than 2^(N-3) patterns but D_P nonempty", N, P)
            st["big_sets_comb"] += 1
        if nonempty:
            assert len(P) * 8 <= 2 ** N
        st["sets"] += 1
        st["byN"][N] = st["byN"].get(N, 0) + 1
        st["bykind"][kind] = st["bykind"].get(kind, 0) + 1
        done += 1
    for k, v in st.items():
        print(k, v)
    print("ALL C7 CHECKS PASSED")


def cmd_c6mut(seed, want):
    """Mutation check: exposure in increasing order.  Counts instances where an assertion fails."""
    import traceback
    global MUT
    MUT = True
    rng = random.Random(seed)
    fails = {}
    n = 0
    for _ in range(want):
        a = gen_region(rng)
        st = dict(instances=0, k_cases=0, k_gt3=0, multi_k=0, u_zero=0, events=0, norm_tight=0,
                  pE_eq_eighth=0, tail_eq_eighth=0, first_exposed_gt_ak=0, ak_minus_y_neg=0,
                  events_depth_ge2=0, max_depth=0, L_pos=0, c0pos_cases=0)
        n += 1
        try:
            c6_instance(a, st)
        except AssertionError:
            tb = traceback.extract_tb(sys.exc_info()[2])[-1]
            fails[tb.line] = fails.get(tb.line, 0) + 1
    print("mutated instances", n, "failing", sum(fails.values()))
    for k, v in sorted(fails.items(), key=lambda t: -t[1]):
        print(v, "|", k)


if __name__ == "__main__":
    if sys.argv[1] == "c6mut":
        cmd_c6mut(int(sys.argv[2]), int(sys.argv[3]))
        sys.exit(0)
    mode = sys.argv[1]
    seed = int(sys.argv[2])
    cnt = int(sys.argv[3])
    {"eq": cmd_eq, "c6": cmd_c6, "c7": cmd_c7}[mode](seed, cnt)
