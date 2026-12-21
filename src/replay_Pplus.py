"""Blind replay of Theorem P+ parts P4-P7 (packet C-0037): exact refutation search.

All hypothesis decisions are exact: every quantity, scaled by s = sqrt(N2) with
N2 = sum w_i^2, is of the form  c0 + c1*sqrt(x) + c2*sqrt(y)  with rational c's
and integer x, y; its sign is decided by repeated squaring (sign3 below).
Pr(X > sqrt2) is the exact strict count from src.poly (cross-checked against
src.enum for n <= 16).  Floats appear only in the printed margins used to rank
"nearest to boundary" instances, never in a decision.

Usage: python3 -m src.replay_Pplus [seed] [budget_seconds]
"""
import random
import sys
import time
from fractions import Fraction as F

from src import poly
from src import enum as sign_enum


def _sg(v):
    return (v > 0) - (v < 0)


def sign2(p, q, x):
    """sign(p + q*sqrt(x)), x >= 0 integer."""
    p, q = F(p), F(q)
    sq = _sg(q) if x > 0 else 0
    sp = _sg(p)
    if sq == 0:
        return sp
    if sp == 0 or sp == sq:
        return sq
    return sp * _sg(p * p - q * q * x)


def sign3(c0, c1, x, c2, y):
    """sign(c0 + c1*sqrt(x) + c2*sqrt(y))."""
    c0, c1, c2 = F(c0), F(c1), F(c2)
    sa = sign2(c0, c1, x)
    sb = _sg(c2) if y > 0 else 0
    if sb == 0:
        return sa
    if sa == 0 or sa == sb:
        return sb
    # sign(A+B) = sA * sign(A^2 - B^2), A = c0 + c1 sqrt x, B = c2 sqrt y
    return sa * sign2(c0 * c0 + c1 * c1 * x - c2 * c2 * y, 2 * c0 * c1, x)


def isqrt_le(a, x):
    """a <= sqrt(x) exactly (a rational)."""
    return sign2(-F(a), 1, x) >= 0


def hyps(w):
    """Exact truth values of P1..P7 for sorted (desc) positive integer weights w."""
    w = sorted((abs(int(v)) for v in w), reverse=True)
    w = w + [0] * max(0, 4 - len(w))
    w1, w2, w3, w4 = w[0], w[1], w[2], w[3]
    N2 = sum(v * v for v in w)
    R2 = 2 * N2                       # r = sqrt(2 N2) is sqrt2 scaled
    q = N2 - w1 * w1 - w2 * w2        # Q scaled by N2
    q3 = q - w3 * w3
    L3 = sum(w[3:])
    tot = sum(w)
    out = {}
    out["P1"] = 9 * w1 * w1 >= 8 * N2
    # P2: k*q <= (r + c)^2, r + c >= 0 always; <=> sqrt(kq) <= r + c
    conds = [(1, -w1 - w2), (2, -w1 + w2), (3, w1 - w2), (4, w1 + w2)]
    out["P2"] = all(sign3(c, 1, R2, -1, k * q) >= 0 for k, c in conds)
    # P3: q > 0, w3 <= h/2, sqrt q >= 3h ; h = r - w1 - w2
    out["P3"] = (q > 0 and sign2(-w1 - w2 - 2 * w3, 1, R2) >= 0
                 and sign3(3 * (w1 + w2), -3, R2, 1, q) >= 0)
    # P4: tot <= r + 2 w2
    out["P4"] = sign2(2 * w2 - tot, 1, R2) >= 0
    # P5: levels T = r + d_k
    ds = [-w1 + w2 - w3, w1 - w2 - w3, -w1 + w2 + w3, w1 - w2 + w3,
          w1 + w2 - w3, w1 + w2 + w3]
    act = [d for d in ds if sign2(d - L3, 1, R2) < 0]   # T < L3
    # sum (L3 - r - d + 2 w4) <= 2 (r - w1 - w2)
    m = len(act)
    const = sum(L3 - d + 2 * w4 for d in act) + 2 * (w1 + w2)
    out["P5"] = sign2(-const, 2 + m, R2) >= 0
    # P6: w3 <= (5/32)(r - w1 - w2)  <=> 32 w3 + 5(w1+w2) <= 5 r
    out["P6"] = sign2(-(32 * w3 + 5 * (w1 + w2)), 5, R2) >= 0
    # P7: 4 q3 >= N2 and 4096 w4 <= 151 sqrt(q3)
    out["P7"] = 4 * q3 >= N2 and (4096 * w4) ** 2 <= 151 * 151 * q3
    return out


def margins(w):
    """Float margins (positive = hypothesis holds); for ranking/printing only."""
    import math
    w = sorted((abs(int(v)) for v in w), reverse=True) + [0, 0, 0, 0]
    w1, w2, w3, w4 = w[:4]
    N2 = sum(v * v for v in w)
    s = math.sqrt(N2)
    a = [v / s for v in w]
    h = math.sqrt(2) - a[0] - a[1]
    L3 = sum(a[3:])
    Q3 = 1 - a[0] ** 2 - a[1] ** 2 - a[2] ** 2
    ds = [-a[0] + a[1] - a[2], a[0] - a[1] - a[2], -a[0] + a[1] + a[2],
          a[0] - a[1] + a[2], a[0] + a[1] - a[2], a[0] + a[1] + a[2]]
    lv = [h + 2 * a[1] + d - (a[1] - a[0]) * 0 for d in ds]
    lv = [math.sqrt(2) + d for d in ds]
    p5 = 2 * h - sum(L3 - T + 2 * a[3] for T in lv if T < L3)
    return {
        "P4": math.sqrt(2) + 2 * a[1] - sum(a),
        "P5": p5,
        "P6": 5 * h / 32 - a[2],
        "P7": min(Q3 - 0.25, 151 / 4096 * math.sqrt(max(Q3, 0)) - a[3]),
    }


def prob(w):
    s, _, tot = poly.hit_counts([abs(int(v)) for v in w])
    return F(s, tot)


# ---------------------------------------------------------------- generators
def gen_structured():
    for k in range(1, 41):
        yield [1] * k
    for A in range(1, 25):
        for B in range(1, A + 1):
            for k in range(0, 30):
                yield [A, B] + [1] * k
    for K in range(1, 16):
        for k in range(0, 40):
            yield [K, K, K] + [1] * k
    for A in range(1, 13):
        for B in range(1, A + 1):
            for C in range(1, B + 1):
                for d in range(1, C + 1):
                    for k in range(1, 18):
                        yield [A, B, C] + [d] * k


def gen_random(rng, budget_s, t0):
    while time.time() - t0 < budget_s:
        shape = rng.randrange(6)
        if shape == 0:       # (A,B,C,d^k)
            A = rng.randint(1, 60); B = rng.randint(1, A); C = rng.randint(1, B)
            d = rng.randint(1, max(1, C)); k = rng.randint(1, 25)
            yield [A, B, C] + [d] * k
        elif shape == 1:     # two-scale tail
            A = rng.randint(1, 60); B = rng.randint(1, A); C = rng.randint(1, B)
            d = rng.randint(1, C); e = rng.randint(1, d)
            yield [A, B, C] + [d] * rng.randint(1, 12) + [e] * rng.randint(1, 15)
        elif shape == 2:     # three-scale tail
            A = rng.randint(1, 60); B = rng.randint(1, A); C = rng.randint(1, B)
            d = rng.randint(1, C); e = rng.randint(1, d); f = rng.randint(1, e)
            yield ([A, B, C] + [d] * rng.randint(1, 8) + [e] * rng.randint(1, 8)
                   + [f] * rng.randint(1, 10))
        elif shape == 3:     # fully random
            n = rng.randint(3, 22); M = rng.choice([5, 20, 100])
            yield [rng.randint(1, M) for _ in range(n)]
        elif shape == 4:     # near (1,1,1) plus small tail
            K = rng.randint(5, 80)
            yield ([K + rng.randint(-3, 3), K + rng.randint(-3, 3), K + rng.randint(-3, 3)]
                   + [rng.randint(1, max(1, K // 4)) for _ in range(rng.randint(1, 12))])
        else:                # large pair + diffuse tail (near h ~ 0)
            A = rng.randint(10, 200); B = rng.randint(max(1, A // 2), A)
            yield [A, B] + [rng.randint(1, max(1, A // 8)) for _ in range(rng.randint(1, 20))]


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 600
    rng = random.Random(seed)
    t0 = time.time()
    parts = ["P4", "P5", "P6", "P7"]
    stats = {p: {"n": 0, "only": 0, "maxpr": F(0), "arg": None, "near": None,
                 "nearm": None, "viol": []} for p in parts}
    uncovered = []
    seen = set()
    total = 0
    xchecked = 0

    def handle(w):
        nonlocal total, xchecked
        w = sorted((abs(int(v)) for v in w if v), reverse=True)
        if not w:
            return
        key = tuple(w)
        if key in seen:
            return
        seen.add(key)
        if sum(w) > 4000:
            return
        total += 1
        H = hyps(w)
        pr = prob(w)
        if len(w) <= 14 and rng.random() < 0.05:
            s2, _, t2 = sign_enum.hit_counts(w)
            assert F(s2, t2) == pr, w
            xchecked += 1
        mg = None
        for p in parts:
            if H[p]:
                st = stats[p]
                st["n"] += 1
                others = [o for o in H if o != p and H[o]]
                if not others:
                    st["only"] += 1
                if pr > F(1, 8):
                    st["viol"].append((key, pr))
                    print("VIOLATION", p, key, pr, flush=True)
                if pr > st["maxpr"]:
                    st["maxpr"], st["arg"] = pr, key
                if not others:
                    mg = mg or margins(w)
                    # nearest = smallest nonneg margin among "only p" vectors with pr >= 0.09
                    if pr >= F(9, 100) and (st["nearm"] is None or mg[p] < st["nearm"]):
                        st["nearm"], st["near"] = mg[p], (key, pr)
        if not any(H.values()) and pr > F(11, 100):
            uncovered.append((pr, key))

    for w in gen_structured():
        handle(w)
    t_struct = time.time() - t0
    for w in gen_random(rng, budget, t0):
        handle(w)
    print(f"seed={seed} vectors={total} enum_crosschecks={xchecked} "
          f"structured_s={t_struct:.1f} total_s={time.time()-t0:.1f}")
    for p in parts:
        st = stats[p]
        print(f"{p}: hyp_true={st['n']} only_this_part={st['only']} "
              f"max_pr={st['maxpr']} ({float(st['maxpr']):.6f}) at {st['arg']}")
        if st["near"]:
            print(f"   nearest-boundary only-{p} with pr>=0.09: margin~{st['nearm']:.3e} "
                  f"w={st['near'][0]} pr={st['near'][1]} ({float(st['near'][1]):.6f})")
        print(f"   violations: {len(st['viol'])} {st['viol'][:5]}")
    uncovered.sort(reverse=True)
    print(f"uncovered (no P1..P7) with pr>0.11: {len(uncovered)}")
    for pr, key in uncovered[:25]:
        print(f"   pr={pr} ({float(pr):.6f}) w={key}")




def lemma_m_check(seed=7, nrand=3000):
    """Exhaustive check of Lemma M on a half-integer grid (exact, via subset counts).

    Lemma M: b_j >= 0 integers, m = max b, L = sum b, 0 < d, 0 <= u <= L - d - m:
      #{A: b(A) < d} <= #{A: u <= b(A) < u+d+m}  and  <= #{A: u < b(A) <= u+d+m}.
    With integer subset sums, u, d ranging over (1/2)Z cover every order type.
    """
    import itertools
    rng = random.Random(seed)
    vecs = []
    for k in range(1, 8):
        vecs.extend(itertools.combinations_with_replacement(range(0, 6), k))
    for _ in range(nrand):
        vecs.append(tuple(rng.randint(0, 12) for _ in range(rng.randint(2, 14))))
    bad = cnt = 0
    for b in vecs:
        L, m = sum(b), max(b)
        c = poly.subset_counts(list(b))
        pre = [0]
        for x in c:
            pre.append(pre[-1] + x)            # pre[j] = #{sum < j}, j integer
        def lt(x2):   # #{sum < x2/2}
            j = -(-x2 // 2)                    # ceil(x2/2): sums < x2/2 <=> sum <= ceil-1
            j = max(0, min(j, L + 1))
            return pre[j]
        def le(x2):   # #{sum <= x2/2}
            j = x2 // 2 + 1
            j = max(0, min(j, L + 1))
            return pre[j]
        for d2 in range(1, 2 * L + 1):
            lhs = lt(d2)
            u2 = 0
            while u2 <= 2 * L - d2 - 2 * m:
                top = u2 + d2 + 2 * m
                A = lt(top) - lt(u2)
                B = le(top) - le(u2)
                cnt += 1
                if lhs > A or lhs > B:
                    bad += 1
                    print("LEMMA-M FAIL", b, F(d2, 2), F(u2, 2), lhs, A, B, flush=True)
                u2 += 1
    print(f"lemma M: vectors={len(vecs)} (u,d) pairs={cnt} failures={bad}")


# ------------------------------------------------------------ phase 2 (large n)
from math import isqrt as _isqrt


def prob_fast(w, _cache={}):
    """Exact Pr(X > sqrt2) via top-3 signs x tail subset counts (independent of poly.hit_counts)."""
    w = sorted((abs(int(v)) for v in w), reverse=True)
    top, tail = w[:3], tuple(w[3:])
    if tail not in _cache:
        if len(_cache) > 64:
            _cache.clear()
        c = poly.subset_counts(list(tail))
        pre = [0]
        for x in c:
            pre.append(pre[-1] + x)
        _cache[tail] = pre
    pre = _cache[tail]
    Lt = sum(tail)
    N2 = sum(v * v for v in w)
    ythr = _isqrt(2 * N2) + 1           # y > sqrt(2 N2)  <=>  y >= ythr  (y integer, ythr >= 1)
    hits = 0
    from itertools import product as _prod
    for sg in _prod((1, -1), repeat=len(top)):
        sv = sum(a * b for a, b in zip(sg, top))
        # tail value Lt - 2j ; need sv + Lt - 2j >= ythr  <=>  j <= (sv + Lt - ythr)/2
        jm = (sv + Lt - ythr)
        if jm < 0:
            continue
        jm //= 2
        jm = min(jm, Lt)
        hits += pre[jm + 1]
    return F(hits, 2 ** len(w))


def dmargins(w):
    """Decimal (60 digit) margins for ranking only."""
    from decimal import Decimal as D, getcontext
    getcontext().prec = 60
    w = sorted((abs(int(v)) for v in w), reverse=True) + [0, 0, 0, 0]
    N2 = sum(v * v for v in w)
    sN = D(N2).sqrt()
    a = [D(v) / sN for v in w]
    r2 = D(2).sqrt()
    h = r2 - a[0] - a[1]
    L3 = sum(a[3:])
    Q3 = 1 - a[0] ** 2 - a[1] ** 2 - a[2] ** 2
    ds = [-a[0] + a[1] - a[2], a[0] - a[1] - a[2], -a[0] + a[1] + a[2],
          a[0] - a[1] + a[2], a[0] + a[1] - a[2], a[0] + a[1] + a[2]]
    lv = [r2 + d for d in ds]
    return {
        "P4": r2 + 2 * a[1] - sum(a),
        "P5": 2 * h - sum(L3 - T + 2 * a[3] for T in lv if T < L3),
        "P6": D(5) * h / 32 - a[2],
        "P7": min(Q3 - D(1) / 4, D(151) / 4096 * (Q3.sqrt() if Q3 > 0 else D(0)) - a[3]),
    }


def gen_large(rng):
    """Shapes reaching P6/P7: long tails of 1s (and 2s), top three free."""
    # P7 boundary: tail 1^k, need k >= 736 and 3k >= A^2+B^2+C^2.
    for k in (736, 737, 740, 760, 800, 900, 1100, 1500):
        for _ in range(60):
            lim = _isqrt(3 * k)
            A = rng.randint(1, lim)
            B = rng.randint(1, A)
            C = rng.randint(1, B)
            yield [A, B, C] + [1] * k
        # near-(1,1,1) top, with Q3 as small as allowed (4 q3 = N2 boundary)
        for A in range(max(1, _isqrt(k) - 2), _isqrt(k) + 3):
            yield [A, A, A] + [1] * k
        t = _isqrt(3 * k)
        for (A, B, C) in [(t // 2, t // 2, t // 2), (_isqrt(k), _isqrt(k), _isqrt(k))]:
            for dA in range(-2, 3):
                yield [A + dA, B, C] + [1] * k
    # P7 with two-scale tail: 2^k1 1^k2 (w4 = 2 needs q3 >= (8192/151)^2 ~ 2943)
    for _ in range(40):
        k1 = rng.randint(1, 400); k2 = rng.randint(1, 1500)
        q3 = 4 * k1 + k2
        lim = _isqrt(3 * q3)
        A = rng.randint(1, lim); B = rng.randint(1, A); C = rng.randint(1, B)
        yield [A, B, C] + [2] * k1 + [1] * k2
    # P6: a3 <= 5h/32. (A, B, 1^k) with h moderate; also (A, 1^k); also equal weights
    for n in range(30, 200, 3):
        yield [1] * n
    for _ in range(600):
        k = rng.randint(20, 1500)
        A = rng.randint(1, 6 * _isqrt(k) + 6)
        B = rng.randint(0, A)
        C = rng.choice([1, 1, 1, 2])
        yield [A, B] + [C] + [1] * k
    for _ in range(300):
        k = rng.randint(50, 1500)
        A = rng.randint(1, 4 * _isqrt(k) + 4)
        yield [A] + [1] * k
    # mixed: top 3 + tail of two/three scales, random sizes
    for _ in range(600):
        k = rng.randint(30, 900)
        A = rng.randint(2, 4 * _isqrt(k) + 4); B = rng.randint(1, A); C = rng.randint(1, B)
        d = rng.randint(1, max(1, min(C, 4)))
        tail = [d] * rng.randint(1, 40) + [1] * k
        yield [A, B, C] + tail


def main2():
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    rng = random.Random(seed)
    t0 = time.time()
    parts = ["P4", "P5", "P6", "P7"]
    st = {p: {"n": 0, "only": 0, "maxpr": F(0), "arg": None, "near": None, "nm": None,
              "maxonly": F(0), "argonly": None, "viol": []} for p in parts}
    unc = []
    tot = xc = 0
    for w in gen_large(rng):
        w = sorted((v for v in w if v > 0), reverse=True)
        tot += 1
        H = hyps(w)
        pr = prob_fast(w)
        if sum(w) <= 600 and rng.random() < 0.2:
            assert pr == prob(w), w
            xc += 1
        for p in parts:
            if not H[p]:
                continue
            s = st[p]
            s["n"] += 1
            ign = {p, "P5"} if p == "P4" else {p}
            others = [o for o in H if o not in ign and H[o]]
            if pr > F(1, 8):
                s["viol"].append((tuple(w), pr)); print("VIOLATION", p, w, pr, flush=True)
            if pr > s["maxpr"]:
                s["maxpr"], s["arg"] = pr, tuple(w)
            if not others:
                s["only"] += 1
                if pr > s["maxonly"]:
                    s["maxonly"], s["argonly"] = pr, tuple(w)
                m = dmargins(w)[p]
                if s["nm"] is None or m < s["nm"]:
                    s["nm"], s["near"] = m, (tuple(w), pr)
        if not any(H.values()) and pr > F(11, 100):
            unc.append((pr, tuple(w)))

    def short(t):
        if t is None:
            return None
        out, i = [], 0
        while i < len(t):
            j = i
            while j < len(t) and t[j] == t[i]:
                j += 1
            out.append(f"{t[i]}^{j-i}" if j - i > 1 else str(t[i]))
            i = j
        return "(" + ",".join(out) + ")"
    print(f"phase2 seed={seed} vectors={tot} crosschecks_vs_poly={xc} wall={time.time()-t0:.1f}s")
    for p in parts:
        s = st[p]
        print(f"{p}: hyp_true={s['n']} only={s['only']} max_pr={float(s['maxpr']):.6f} at {short(s['arg'])}")
        print(f"   only-{p}: max_pr={float(s['maxonly']):.6f} at {short(s['argonly'])}")
        if s["near"]:
            print(f"   only-{p} smallest margin={float(s['nm']):.3e} at {short(s['near'][0])} pr={float(s['near'][1]):.6f}")
        print(f"   violations={len(s['viol'])}")
    unc.sort(reverse=True)
    print(f"uncovered pr>0.11: {len(unc)}")
    for pr, t in unc[:15]:
        print(f"   pr={float(pr):.6f} = {pr} w={short(t)}")


def climb():
    """Local search: maximize exact Pr subject to the exact hypothesis of one part (P6 or P7)."""
    part = sys.argv[2]
    seed = int(sys.argv[3]); budget = float(sys.argv[4])
    rng = random.Random(seed)
    t0 = time.time()
    def vec(x):
        A, B, C, k1, k2 = x
        return sorted([A, B, C] + [2] * k1 + [1] * k2, reverse=True)
    def ok(x):
        A, B, C, k1, k2 = x
        return min(x[:3]) >= 1 and k1 >= 0 and k2 >= 1 and k1 + k2 <= 1600 and hyps(vec(x))[part]
    best_all = (F(0), None)
    restarts = 0
    while time.time() - t0 < budget:
        restarts += 1
        k2 = rng.randint(40 if part == "P6" else 736, 1500)
        x = None
        for _ in range(400):
            t = _isqrt(3 * k2)
            c = (rng.randint(1, t), rng.randint(1, t), rng.randint(1, t), 0, k2)
            if ok(c):
                x = c; break
        if x is None:
            continue
        cur = prob_fast(vec(x))
        for _ in range(150):
            if time.time() - t0 > budget:
                break
            y = list(x)
            i = rng.randrange(5)
            y[i] += rng.choice([-1, 1]) * rng.choice([1, 1, 2, 5, 20])
            y = tuple(y)
            if not ok(y):
                continue
            py = prob_fast(vec(y))
            if py >= cur:
                x, cur = y, py
        if cur > best_all[0]:
            best_all = (cur, x)
            print(f"  restart {restarts}: pr={float(cur):.6f} x(A,B,C,#2s,#1s)={x}", flush=True)
        if cur > F(1, 8):
            print("VIOLATION", part, x, cur, flush=True)
    print(f"climb {part} seed={seed} restarts={restarts} best pr={best_all[0]} ({float(best_all[0]):.6f}) "
          f"at (A,B,C,#2s,#1s)={best_all[1]} hyps={hyps(vec(best_all[1])) if best_all[1] else None}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "lemma":
        lemma_m_check()
    elif len(sys.argv) > 1 and sys.argv[1] == "climb":
        climb()
    elif len(sys.argv) > 1 and sys.argv[1] == "large":
        main2()
    else:
        main()
