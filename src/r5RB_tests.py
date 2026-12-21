"""Reviewer RB blind tests (exact integer arithmetic only).
Weights are integers w; W = sum w^2; "sqrt2*||a||" corresponds to sqrt(2W).
x > sqrt(2W)  <=>  x > 0 and x*x > 2W.
"""
import random, sys
from collections import Counter
from math import isqrt


def gt_s2(x, W):          # x > sqrt(2W)
    return x > 0 and x * x > 2 * W


def ge_s2(x, W):          # x >= sqrt(2W)
    return x >= 0 and x * x >= 2 * W


def dist(ws):
    c = Counter({0: 1})
    for w in ws:
        d = Counter()
        for s, m in c.items():
            d[s + w] += m
            d[s - w] += m
        c = d
    return c


def tail_count(ws):
    W = sum(w * w for w in ws)
    return sum(m for s, m in dist(ws).items() if gt_s2(s, W)), 2 ** len(ws)


def canon(v):
    return sorted((abs(x) for x in v if x != 0), reverse=True)


# ---------- X partial-progress checks ----------
def check_X(a):
    """a sorted desc positive ints, N>=4, (a1+a2+a3)^2 >= 2W.  Returns dict of booleans."""
    N = len(a); W = sum(x * x for x in a)
    a1, a2, a3 = a[0], a[1], a[2]
    out = {}
    # L1: a1+a2 < sqrt(2W)  (h > 0)
    out["L1_h_pos"] = not ge_s2(a1 + a2, W)
    # L2: a3 >= h  <=> a1+a2+a3 >= sqrt(2W)
    out["L2_a3_ge_h"] = ge_s2(a1 + a2 + a3, W)
    # orbit decomposition: R = sum_{i>=4}
    R = dist(a[3:])
    Qs = [s1 * a1 + s2 * a2 + s3 * a3 for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    Qs.sort(reverse=True)
    total = 0; orbit_ok = True
    for rho, m in R.items():
        hits = sum(1 for q in Qs if gt_s2(q + rho, W))
        total += hits * m
        if rho >= 0:
            k2 = sum(1 for q in Qs if gt_s2(q + rho, W)) + sum(1 for q in Qs if gt_s2(q - rho, W))
            # L3: if rho <= c2 (i.e. Q_2nd... second-largest value a1+a2-a3 ... third Q is a1-a2+a3)
            # rho <= c2 = sqrt(2W) - (a1-a2+a3)  <=> not (a1-a2+a3+rho > sqrt(2W))
            if not gt_s2(a1 - a2 + a3 + rho, W):
                if k2 > 2:
                    orbit_ok = False
    direct, tot = tail_count(a)
    out["L4_orbit_identity"] = (total == direct)
    out["L3_orbit_le2_when_rho_le_c2"] = orbit_ok
    # L5: (h+2a2)^2 > 2u^2 , h+2a2 = sqrt(2W)-a1+a2, u^2 = W-a1^2-a2^2 (scaled):
    #     sqrt(2W) - a1 + a2 > sqrt(2(W - a1^2 - a2^2))
    lhs_c = a2 - a1; U2 = 2 * (W - a1 * a1 - a2 * a2)
    # sqrt(2W) + lhs_c > sqrt(U2): both sides; sqrt(2W) > sqrt(U2) - lhs_c ; square carefully
    # define F = 2W + lhs_c^2 - U2 + 2*lhs_c*sqrt(2W) > 0 ? (given sqrt(2W)+lhs_c > 0)
    base = 2 * W + lhs_c * lhs_c - U2
    pos = ge_s2(a1 - a2, W) is False  # sqrt(2W) > a1-a2
    if lhs_c >= 0:
        L5 = pos and base > 0 or (base > 0)
    else:
        # base + 2*lhs_c*sqrt(2W) > 0  <=> base > 2|lhs_c| sqrt(2W) <=> base>0 and base^2 > 8 lhs_c^2 W
        L5 = pos and base > 0 and base * base > 8 * lhs_c * lhs_c * W
    out["L5_h2a2_gt_sqrt2u"] = L5
    # L6: sufficient condition  a1-a2+a3+sum_{i>=4} a_i <= sqrt(2W)  ==> no p>=2 terms
    out["L6_cond"] = not gt_s2(a1 - a2 + a3 + sum(a[3:]), W)
    # final
    out["tail_le_1_8"] = 8 * direct <= tot
    out["tail"] = (direct, tot)
    return out


def gen_X(rng):
    while True:
        N = rng.randint(4, 14)
        big = rng.randint(3, 40)
        top = sorted([rng.randint(max(1, big - rng.randint(0, big // 2 + 1)), big) for _ in range(3)], reverse=True)
        lim = max(1, top[2] // rng.choice([1, 2, 3, 4, 6]))
        rest = sorted([rng.randint(1, min(lim, top[2])) for _ in range(N - 3)], reverse=True)
        a = top + rest
        W = sum(x * x for x in a)
        if ge_s2(sum(top), W):
            return a


def boundary_X():
    L = []
    for k in range(1, 6):
        L.append([2 * k] * 3 + [k] * 6)       # a1+a2+a3 = sqrt2 exactly
        L.append([2 * k] + [k] * 4)           # (2,1,1,1,1): sum = sqrt2, a3 = h
        L.append([k] * 4)
        L.append([k] * 3 + [k] * 1)
    L += [[1, 1, 1, 1], [2, 2, 2, 1], [3, 3, 3, 1, 1, 1], [5, 5, 5, 1, 1, 1, 1, 1, 1, 1, 1],
          [4, 4, 4, 2, 2, 2, 2, 2, 1, 1]]
    return [sorted(x, reverse=True) for x in L]


def run_X(n, seed):
    rng = random.Random(seed)
    inst = boundary_X()
    inst = [a for a in inst if ge_s2(sum(a[:3]), sum(x * x for x in a))]
    nb = len(inst)
    while len(inst) < n + nb:
        inst.append(gen_X(rng))
    keys = ["L1_h_pos", "L2_a3_ge_h", "L4_orbit_identity", "L3_orbit_le2_when_rho_le_c2",
            "L5_h2a2_gt_sqrt2u", "tail_le_1_8"]
    fails = Counter(); l6 = 0; eqb = 0; worst = (0, 1, None)
    for a in inst:
        o = check_X(a)
        W = sum(x * x for x in a)
        if sum(a[:3]) ** 2 == 2 * W:
            eqb += 1
        for k in keys:
            if not o[k]:
                fails[k] += 1
        l6 += o["L6_cond"]
        d, t = o["tail"]
        if d * worst[1] > worst[0] * t:
            worst = (d, t, a)
    print("X instances", len(inst), "boundary-built", nb, "with (a1+a2+a3)^2==2W:", eqb)
    print("failures", dict(fails))
    print("L6 sufficient condition holds on", l6)
    print("worst tail", worst[0], "/", worst[1], "vector", worst[2])


# ---------- Y case split ----------
def classify(v):
    a = canon(v)
    N = len(a)
    if N == 0:
        return a, ["zero"]
    if N <= 3:
        return a, ["direct_N<=3"]
    W = sum(x * x for x in a)
    a1, a2, a3 = a[0], a[1], a[2]
    cases = []
    if ge_s2(a1 + a2 + a3, W):
        cases.append("X")
    hpos = not ge_s2(a1 + a2, W)
    a_le_h = hpos and all(not gt_s2(a1 + a2 + x, W) for x in a[2:])
    if hpos and a_le_h:
        s = a1 + a2; T = W - a1 * a1 - a2 * a2
        # 10 h^2 - T = A - B sqrt(2W), A = 10(2W+s^2)-T, B = 20 s
        A = 10 * (2 * W + s * s) - T; B = 20 * s
        if A <= 0:
            sgn = -1
        else:
            d = A * A - B * B * 2 * W
            sgn = (d > 0) - (d < 0)
        # v >= 10 <=> T >= 10h^2 <=> sgn <= 0
        if sgn <= 0:
            cases.append("A")
        if sgn >= 0:
            cases.append("B")
        if sgn == 0:
            cases.append("v=10")
    return a, cases


def v10_vectors():
    out = []
    for k in range(1, 200):
        for a1 in range(1, 2 * k):
            for a2 in range(1, a1 + 1):
                h = 2 * k - a1 - a2
                if h <= 0 or h > a2:
                    continue
                if a1 * a1 + a2 * a2 + 10 * h * h == 2 * k * k:
                    out.append([a1, a2] + [h] * 10)
    return out


def run_Y(n, seed):
    rng = random.Random(seed)
    vecs = []
    for k in range(1, 8):
        vecs.append([2 * k] * 3 + [k] * 6)
        vecs.append([k, -2 * k, k, 0, k, k])
        vecs.append([0] * rng.randint(0, 5) + [k] * rng.randint(1, 9))
    v10 = v10_vectors()
    vecs += v10[:50]
    for base in v10[:60]:          # perturbations around v = 10 to populate case (A)
        for _ in range(20):
            vecs.append([10 * x + rng.randint(-3, 3) for x in base])
    nb = len(vecs)
    while len(vecs) < n + nb:
        L = rng.randint(1, 14)
        mode = rng.random()
        if mode < 0.3:
            v = [rng.randint(-3, 3) for _ in range(L)]
        elif mode < 0.6:
            v = [rng.randint(-20, 20) for _ in range(L)]
        else:
            m = rng.randint(1, 30)
            v = [rng.choice((-1, 1)) * rng.randint(0, m) for _ in range(L)]
            if L >= 3:
                b = rng.randint(m, 3 * m + 1)
                v[0] = b; v[1] = -b if rng.random() < .5 else b
        vecs.append(v)
    cnt = Counter(); bad = 0; bad_tail = 0; worst = (0, 1, None)
    for v in vecs:
        a, cases = classify(v)
        key = "+".join(cases)
        cnt[key] += 1
        main = [c for c in cases if c in ("zero", "direct_N<=3", "X", "A", "B")]
        if not main:
            bad += 1; print("UNCOVERED", v)
        # exactness of the claimed split: A and B both only when v=10; X and A/B both only when a3=h
        if "A" in cases and "B" in cases and "v=10" not in cases:
            bad += 1; print("SPLIT ERR", v)
        if "X" in cases and ("A" in cases or "B" in cases):
            W = sum(x * x for x in a)
            if sum(a[:3]) ** 2 != 2 * W:
                bad += 1; print("SPLIT ERR2", v)
        if a:
            d, t = tail_count(a)
            if 8 * d > t:
                bad_tail += 1; print("TAIL>1/8", v, d, t)
            if d * worst[1] > worst[0] * t:
                worst = (d, t, v)
    print("Y vectors", len(vecs), "boundary-built", nb, "v=10 vectors found", len(v10))
    print("case counts", dict(cnt))
    print("uncovered/split errors", bad, "tail>1/8", bad_tail)
    print("worst tail", worst[0], "/", worst[1], worst[2])


if __name__ == "__main__":
    which = sys.argv[1]; n = int(sys.argv[2]); seed = int(sys.argv[3])
    (run_X if which == "X" else run_Y)(n, seed)
