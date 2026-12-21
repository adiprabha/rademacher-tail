"""Auditor I: independent exact checks of E3 (U1), T1 (U2), T2 packing (U3), Lemma C (U4).

Written without reusing src/three_e3.py or src/three_pack.py. Exact integers only; the
irrational t = sqrt(T2sq), T2sq = 2*sum w^2, is handled by sign tests of p - k*t.
Run from repo root: python3 -m src.audit_three
"""
import hashlib
import random
from itertools import combinations_with_replacement, product
from math import isqrt

from src import poly


def cmp_pt(p, k, T2sq):
    """sign of p - k*t for integers p, k >= 0."""
    if k == 0:
        return (p > 0) - (p < 0)
    if p <= 0:
        return -1 if (p < 0 or T2sq > 0) else 0
    d = p * p - k * k * T2sq
    return (d > 0) - (d < 0)


def law(ws):
    """dict value -> count for sum w e over ws (own convolution)."""
    d = {0: 1}
    for w in ws:
        nd = {}
        for v, c in d.items():
            nd[v + w] = nd.get(v + w, 0) + c
            nd[v - w] = nd.get(v - w, 0) + c
        d = nd
    return d


def brute_hits(ws, T2sq):
    h = 0
    for s in product((1, -1), repeat=len(ws)):
        y = sum(a * b for a, b in zip(s, ws))
        if cmp_pt(y, 1, T2sq) > 0:
            h += 1
    return h


def hits_of(ws):
    return poly.hit_counts([abs(w) for w in ws])[0]


def e3_parts(a, b, c, rest):
    """(LHS count, window count, six tail counts) for E3, a,b,c any reals(ints), R3 = rest."""
    ws = [a, b, c] + list(rest)
    T2sq = 2 * sum(w * w for w in ws)
    D = law(rest)
    # window: c - h <= v <= c + h, h = t - a - b  <=> a+b+c - v <= t  and  v + a + b - c <= t
    win = sum(n for v, n in D.items()
              if cmp_pt(a + b + c - v, 1, T2sq) <= 0 and cmp_pt(v + a + b - c, 1, T2sq) <= 0)
    # T_sigma = t - x, v > T <=> v + x > t
    xs = [a - b + c, -a + b + c, a - b - c, -a + b - c, -a - b + c, -a - b - c]
    tails = [sum(n for v, n in D.items() if cmp_pt(v + x, 1, T2sq) > 0) for x in xs]
    return T2sq, D, win, tails, xs


def check_U1(rng, N=2500):
    bad = 0
    for i in range(N):
        n = rng.randint(3, 13)
        ws = [rng.choice([0, 0, 1, 2, 3, 5, 7, rng.randint(0, 12)]) * rng.choice([1, -1]) for _ in range(n)]
        if i % 5 == 0:
            ws = ws[:3]                      # empty R3
        if i % 7 == 0 and n >= 4:
            ws[1] = ws[0]; ws[2] = ws[0]     # ties
        if sum(w * w for w in ws) == 0:
            ws[0] = 1
        a, b, c = ws[0], ws[1], ws[2]        # unsorted, signed allowed
        rest = ws[3:]
        T2sq, D, win, tails, _ = e3_parts(a, b, c, rest)
        H = brute_hits(ws, T2sq)
        assert H == hits_of(ws)
        lhs = 2 ** len(rest) - H              # 2^(n-3)(1 - 8 Pr)
        if lhs != win - sum(tails):
            bad += 1
            print("U1 VIOLATION", ws, lhs, win, tails)
    return N, bad


def hyp_T1(ws, T2sq):
    L = sum(ws); a2 = ws[1] if len(ws) > 1 else 0
    return cmp_pt(L - 2 * a2, 1, T2sq) <= 0


def hyp_C5(ws, T2sq):
    return cmp_pt(sum(ws) - 2 * ws[0], 1, T2sq) <= 0


def hyp_T2(ws, T2sq):
    """sorted nonincreasing ws, len >= 3: sum_A (L3 - T + 2 m3) <= 2h."""
    a, b, c = ws[:3]; rest = ws[3:]
    L3 = sum(rest); m3 = max(rest, default=0)
    xs = [a - b + c, -a + b + c, a - b - c, -a + b - c, -a - b + c, -a - b - c]
    A = [x for x in xs if cmp_pt(L3 + x, 1, T2sq) > 0]        # T < L3
    N = len(A)
    # N(L3 + 2m3) + sum x - N t <= 2t - 2a - 2b
    p = N * (L3 + 2 * m3) + sum(A) + 2 * (a + b)
    return cmp_pt(p, N + 2, T2sq) <= 0, A


def per_interval(ws, T2sq, A, order):
    """Lemma R0 per k: #{R3 > T_k} <= #{R3 in [alpha_k, alpha_{k+1})}. alpha_k = p_k - q_k t."""
    a, b, c = ws[:3]; rest = ws[3:]
    L3 = sum(rest); m3 = max(rest, default=0)
    D = law(rest)
    p, q = a + b + c, 1
    for x in (A if order == 0 else A[::-1]):
        tail = sum(n for v, n in D.items() if cmp_pt(v + x, 1, T2sq) > 0)
        p2, q2 = p + L3 + x + 2 * m3, q + 1          # alpha + L3 - (t - x) + 2 m3
        img = sum(n for v, n in D.items()
                  if cmp_pt(p - v, q, T2sq) <= 0 and cmp_pt(p2 - v, q2, T2sq) > 0)
        if tail > img:
            return False
        p, q = p2, q2
    return True


def target_ok(ws):
    return 8 * hits_of(ws) <= 2 ** len(ws)


def exhaust():
    st = dict(lists=0, T1=0, T2=0, C5=0, T2_notT1=0, T2_notT1_notC5=0, T2_A_nonempty=0, viol=0, perint_fail=0)
    ex_new = []
    for n in range(1, 10):
        for ws in combinations_with_replacement(range(7, 0, -1), n):
            ws = list(ws)
            st["lists"] += 1
            T2sq = 2 * sum(w * w for w in ws)
            t1 = hyp_T1(ws, T2sq); c5 = hyp_C5(ws, T2sq)
            t2, A = (False, [])
            if n >= 3:
                t2, A = hyp_T2(ws, T2sq)
            ok = target_ok(ws)
            st["T1"] += t1; st["C5"] += c5; st["T2"] += t2
            if (t1 or t2) and not ok:
                st["viol"] += 1; print("VIOLATION", ws, t1, t2)
            if t2:
                st["T2_A_nonempty"] += bool(A)
                if not t1:
                    st["T2_notT1"] += 1
                    if not c5:
                        st["T2_notT1_notC5"] += 1; ex_new.append(ws)
                if A:
                    for o in (0, 1):
                        if not per_interval(ws, T2sq, A, o):
                            st["perint_fail"] += 1; print("PER-INTERVAL FAIL", ws, o)
    return st, ex_new


def adversarial():
    """T2 members near the hypothesis boundary with long tails, n <= 40."""
    cnt = viol = pf = 0; worst = None; newc = [0]
    from fractions import Fraction
    for K in range(2, 16):
        for b in range(max(1, K - 2), K + 1):
            for c in range(max(1, b - 2), b + 1):
                for j in (1, 2):
                    if j > c:
                        continue
                    for k in range(1, 38):
                        for extra in ([], [1], [1, 1], [1] * 3):
                            if j == 1 and extra:
                                continue
                            ws = [K, b, c] + [j] * k + extra
                            if len(ws) > 40:
                                continue
                            T2sq = 2 * sum(w * w for w in ws)
                            t2, A = hyp_T2(ws, T2sq)
                            if not t2 or not A:
                                continue
                            # near boundary: one more tail step breaks hypothesis
                            ws2 = ws + [1]
                            if hyp_T2(ws2, 2 * sum(w * w for w in ws2))[0]:
                                continue
                            cnt += 1
                            if not hyp_T1(ws, T2sq) and not hyp_C5(ws, T2sq):
                                newc[0] += 1
                            H = hits_of(ws)
                            sl = Fraction(2 ** len(ws) - 8 * H, 2 ** len(ws))
                            if sl < 0:
                                viol += 1; print("ADV VIOLATION", ws)
                            if not all(per_interval(ws, T2sq, A, o) for o in (0, 1)):
                                pf += 1; print("ADV PER-INTERVAL FAIL", ws)
                            if worst is None or sl < worst[0]:
                                worst = (sl, ws)
    return cnt, viol, pf, worst, newc[0]


def family():
    """(K,K,K,1^k): T2 coverage vs the memo's 'iff (k+2) <= 2t - 3K' wording; examples."""
    from fractions import Fraction
    out = {}
    for ws in ([7, 7, 7] + [1] * 11, [14, 14, 14] + [1] * 21):
        H = hits_of(ws); assert H == poly.hit_counts(ws)[0]
        out[tuple(ws[:4]) + (len(ws) - 3,)] = (Fraction(2 ** len(ws) - 8 * H, 2 ** len(ws)),
                                               hyp_T2(ws, 2 * sum(w * w for w in ws))[0],
                                               hyp_T1(ws, 2 * sum(w * w for w in ws)))
    mism = []
    for K in range(1, 31):
        for d in range(1, K + 1):
            for k in range(1, 80):
                ws = [K, K, K] + [d] * k
                T2sq = 2 * sum(w * w for w in ws)
                if cmp_pt(3 * K, 1, T2sq) < 0:       # family requires 3c >= t (c >= sqrt2/3)
                    continue
                t2 = hyp_T2(ws, T2sq)[0]
                memo = cmp_pt((k + 2) * d + 3 * K, 2, T2sq) <= 0
                if t2 != memo:
                    t1 = hyp_T1(ws, T2sq)
                    assert t2 and t1 and not memo, ws      # only harmless direction
                    mism.append(ws)
    return out, mism


def lemmaC(rng, N=3000):
    bad = 0
    for _ in range(N):
        k = rng.randint(0, 10)
        rest = sorted([rng.randint(0, 6) for _ in range(k)], reverse=True)
        m3 = max(rest, default=0)
        c = rng.randint(0, 8); a = rng.randint(c, 12); b = rng.randint(c, a)
        ws = [a, b, c] + rest
        T2sq = 2 * sum(w * w for w in ws)
        if T2sq == 0:
            continue
        # m3 <= h <=> a+b+m3 <= t ; L3 >= c+h <=> L3 + a + b - c >= t
        if cmp_pt(a + b + m3, 1, T2sq) <= 0 and cmp_pt(sum(rest) + a + b - c, 1, T2sq) >= 0:
            _, _, win, _, _ = e3_parts(a, b, c, rest)
            if win == 0:
                bad += 1; print("LEMMA C FAIL", ws)
    return bad


def main():
    rng = random.Random(20261221)
    dig = hashlib.sha256()
    r = check_U1(rng); print("U1 identity: vectors", r[0], "violations", r[1]); dig.update(repr(r).encode())
    st, ex = exhaust(); print("U2/U3 exhaustive (entries 1..7, length 1..9):", st); dig.update(repr(st).encode())
    print("  first T2 members not T1 and not C-0005 hyp:", ex[:5])
    a = adversarial(); print("U3 adversarial boundary T2 members (n<=40): count", a[0], "violations", a[1],
                             "per-interval fails", a[2], "not T1/C-0005", a[4], "min slack", a[3][0], float(a[3][0]), a[3][1])
    dig.update(repr(a).encode())
    f, mism = family(); print("family examples (slack, T2hyp, T1hyp):", f)
    print("family 'iff' mismatches (K,K,K,d^k), K<=30:", len(mism), mism[:4])
    dig.update(repr((f, mism)).encode())
    w = [9, 9, 9, 7, 7]; T = 2 * sum(x * x for x in w)
    print("(9,9,9,7,7): T1", hyp_T1(w, T), "T2", hyp_T2(w, T)[0], "memo-cond", cmp_pt(4 * 7 + 27, 2, T) <= 0)
    print("Lemma C failures:", lemmaC(rng))
    print("digest", dig.hexdigest())


if __name__ == "__main__":
    main()
