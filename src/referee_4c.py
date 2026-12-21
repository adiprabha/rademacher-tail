"""Referee, Phase 5 Task 4c: coverage of external claims (A), (B) vs P++ (C-0048).

Written from TARGET.md, memos/packet_C-0037.md, memos/packet_C-0048.md and the
hypothesis statements (only) of memos/external_proof_3weights.md.

Definitions (integer weights, exact arithmetic only):
  lattice-unimodal residual r (multiset of positive ints): divide by g = gcd(r);
  let c[t] = #subsets of total weight t (sum S).  The signed sum is S - 2t, so
  every point of the centered grid S + 2Z in [-S, S] is some t.  Masses
  nonincreasing away from 0 on that grid  <=>  c[0] <= c[1] <= ... <= c[floor(S/2)].
  (A finer grid delta = g/j, j >= 2, has empty points between support points,
  so g is the only candidate grid; |r| <= 1 is trivially unimodal.)
  A-form: sorted w, w[3:] all equal to c (or empty) and c | w1, w2, w3.
  P9-form: w[2:] all equal to c (or empty) and c | w1, w2.
  (B): residual w[2:] lattice-unimodal.
P1..P7: src.replay_Pplus.hyps (exact), cross-checked against
src.referee_novelty P1..P7 (Decimal, 90 digits) in `xcheck`.
P8: 10^10 w1^2 <= 24711^2 * sum w^2.

Usage: python3 -m src.referee_4c {xcheck|uni|fam|uncov N WMAX|converse|witness SEED|ex}
"""
import sys
import random
from math import gcd, isqrt
from functools import reduce
from itertools import combinations_with_replacement as cwr

from src import poly
from src import replay_Pplus as RP
from src import referee_novelty as RN


def subset_counts(ws):
    B = len(ws) + 2
    P = 1
    for w in ws:
        P = P + (P << (B * w))
    S = sum(ws)
    mask = (1 << B) - 1
    return [(P >> (B * t)) & mask for t in range(S + 1)]


def lat_unimodal(ws):
    ws = [abs(int(w)) for w in ws if w]
    if len(ws) <= 1:
        return True
    g = reduce(gcd, ws)
    ws = [w // g for w in ws]
    c = subset_counts(ws)
    S = len(c) - 1
    return all(c[i] <= c[i + 1] for i in range(S // 2))


def srt(w):
    return sorted((abs(int(v)) for v in w if v), reverse=True)


def A_form(w):
    w = srt(w)
    if len(w) < 3:
        return False
    rest = w[3:]
    if not rest:
        return True
    c = rest[0]
    return all(x == c for x in rest) and all(x % c == 0 for x in w[:3])


def P9_form(w):
    w = srt(w)
    if len(w) < 2:
        return False
    rest = w[2:]
    if not rest:
        return True
    c = rest[0]
    return all(x == c for x in rest) and w[0] % c == 0 and w[1] % c == 0


def B_form(w):
    w = srt(w)
    return lat_unimodal(w[2:])


def P8(w):
    w = srt(w)
    N2 = sum(x * x for x in w)
    return 10 ** 10 * w[0] ** 2 <= 24711 ** 2 * N2


def regions(w):
    w = srt(w)
    h = RP.hyps(w)
    h["P8"] = P8(w)
    h["P9"] = P9_form(w)
    return h


def prob(w):
    s, i, t = poly.hit_counts(srt(w))
    return s, t


def xcheck(seed=4):
    rng = random.Random(seed)
    bad = 0
    nt = 0
    for _ in range(3000):
        m = rng.randint(1, 14)
        ws = [rng.randint(1, rng.choice([2, 3, 5, 9])) for _ in range(m)]
        c1 = subset_counts(ws)
        c2 = poly.subset_counts(ws)
        if c1 != c2:
            bad += 1
            print("subset mismatch", ws)
        # brute-force lattice-unimodality from the signed-sum law itself
        g = reduce(gcd, ws)
        dist = {}
        for t, c in enumerate(poly.subset_counts([x // g for x in ws])):
            dist[sum(ws) // g - 2 * t] = c
        S = sum(ws) // g
        grid = list(range(S % 2, S + 1, 2))
        ok = all(dist.get(grid[i], 0) >= dist.get(grid[i + 1], 0) for i in range(len(grid) - 1))
        if len(ws) <= 1:
            ok = True
        if ok != lat_unimodal(ws):
            bad += 1
            print("unimodal mismatch", ws)
        nt += 1
    # hyps vs referee_novelty on random vectors (ties skipped)
    nh = 0
    for _ in range(1500):
        n = rng.randint(1, 30)
        M = rng.choice([3, 10, 60])
        w = srt([rng.randint(1, M) for _ in range(n)])
        if rng.random() < 0.3:
            K = rng.randint(2, 40)
            w = srt([K, K, K] + [1] * rng.randint(0, 200))
        hh = RP.hyps(w)
        _, a = RN.norm(w)
        try:
            ref = {f"P{j}": getattr(RN, f"P{j}")(a) for j in range(1, 8)}
        except RN.Tie:
            continue
        nh += 1
        for k in ref:
            if ref[k] != hh[k]:
                bad += 1
                print("region mismatch", k, w)
    # known examples
    for r, exp in [((3, 1), False), ((3, 1, 1), False), ((1, 1, 1), True), ((4, 2, 1), True),
                   ((2, 2, 1), True), ((3, 2, 2), False), ((6, 2), False), ((4, 2), True)]:
        if lat_unimodal(r) != exp:
            bad += 1
            print("example mismatch", r)
    print(f"xcheck subset/unimodal tests {nt}, region tests {nh}, mismatches {bad}")


def uni(WMAX=8, LMAX=12):
    """Task 2: fraction of lattice-unimodal multisets, weights 1..WMAX, length 1..LMAX."""
    print(f"multisets of weights 1..{WMAX}, length 1..{LMAX}")
    print("len  all  unimodal  | gcd1: all unimodal | gcd1 with >=2 parts and no 1: unimodal")
    tot = [0, 0, 0, 0]
    # conjecture checks
    c_ones = [0, 0]  # 'ones >= max-1' : (holds, holds&unimodal)
    viol_nec = []
    viol_suf = []
    for L in range(1, LMAX + 1):
        a = u = a1 = u1 = no1 = no1u = 0
        for ms in cwr(range(1, WMAX + 1), L):
            ok = lat_unimodal(ms)
            a += 1
            u += ok
            if reduce(gcd, ms) == 1:
                a1 += 1
                u1 += ok
                if L >= 2 and 1 not in ms:
                    no1 += 1
                    no1u += ok
                ones = ms.count(1)
                M = max(ms)
                if ones >= M - 1:
                    c_ones[0] += 1
                    c_ones[1] += ok
                    if not ok and len(viol_suf) < 6:
                        viol_suf.append(ms)
                elif ok and len(viol_nec) < 6:
                    viol_nec.append(ms)
        print(f"{L:3d} {a:6d} {u:6d} | {a1:6d} {u1:6d} | {no1:6d} {no1u:3d}")
        tot = [tot[0] + a, tot[1] + u, tot[2] + a1, tot[3] + u1]
    print("total", tot, "fraction all", tot[1] / tot[0], "fraction gcd1", tot[3] / tot[2])
    print("'#ones >= max-1' (gcd1): holds", c_ones[0], "of which unimodal", c_ones[1])
    print("  not sufficient, e.g.", viol_suf)
    print("  not necessary, e.g.", viol_nec)


def first_unimodal_i(prefix, IMAX):
    """i0 = 1 + max{i <= IMAX : prefix + 1^i NOT unimodal} (0 if none), and the
    list of i < i0 where it IS unimodal (exceptions to upward-closedness)."""
    oks = [lat_unimodal(list(prefix) + [1] * i) for i in range(IMAX + 1)]
    bad = [i for i, o in enumerate(oks) if not o]
    i0 = (max(bad) + 1) if bad else 0
    exc = [i for i in range(i0) if oks[i]]
    return i0, (exc if exc else None)


def fam():
    print("(c,1^i): least i0 with unimodal; monotone up to 3c^2+40")
    for c in range(1, 31):
        i0, br = first_unimodal_i([c], 3 * c * c + 40)
        print(f"c={c:2d} i0={i0} c^2-3={c*c-3} exceptions_below_i0={br}")
    print("(c^j,1^i), c=2..8, j=1..8: least i0, monotone up to 3*j*c^2+40")
    for c in range(2, 9):
        row = []
        for j in range(1, 9):
            i0, br = first_unimodal_i([c] * j, 3 * j * c * c + 40)
            row.append((j, i0, br))
        print(f"c={c}:", " ".join(f"j{j}:{i0}{'' if br is None else '!' + str(br)}" for j, i0, br in row))
    print("(3,2^j,1^i) and (c,d,1^i) samples: least i0")
    for j in range(0, 7):
        i0, br = first_unimodal_i([3] + [2] * j, 120)
        print(f"(3,2^{j},1^i) i0={i0} exc={br}")
    for c in range(2, 9):
        for d in range(2, c + 1):
            i0, br = first_unimodal_i([c, d], 3 * (c * c + d * d) + 40)
            print(f"({c},{d},1^i) i0={i0} exc={br} c^2+d^2-6={c*c+d*d-6}")


def uncov(N, WMAX):
    """smallest integer vectors of length N (all nonzero) covered by none of
    P1..P9, (A), (B); also the list without P8 (conditional)."""
    for W in range(1, WMAX + 1):
        nall = nunc = nunc_noP8 = 0
        lst = []
        lst8 = []
        for ms in cwr(range(1, W + 1), N):
            if max(ms) != W:
                continue
            w = srt(ms)
            if reduce(gcd, w) != 1:
                continue
            nall += 1
            if A_form(w) or B_form(w):
                continue
            r = regions(w)
            if any(r[k] for k in r if k != "P8"):
                continue
            nunc_noP8 += 1
            lst8.append(w)
            if r["P8"]:
                continue
            nunc += 1
            lst.append(w)
        print(f"N={N} max={W}: gcd1 vectors {nall}, uncovered(no P8) {nunc_noP8}, uncovered(with P8) {nunc}")
        for w in lst[:12]:
            s, t = prob(w)
            print("   uncovered", w, "Pr", f"{s}/{t}", float(s) / t)
        if not lst:
            for w in lst8[:6]:
                s, t = prob(w)
                print("   uncovered-except-P8", w, "Pr", f"{s}/{t}", float(s) / t)
        if lst:
            return


def show(w, tag=""):
    w = srt(w)
    r = regions(w)
    s, t = prob(w)
    inr = [k for k in sorted(r) if r[k]]
    short = w if len(w) <= 16 else f"{w[:6]}..(n={len(w)})"
    print(f"{tag} {short} regions={inr} A={A_form(w)} B={B_form(w)} n={len(w)} Pr={s}/{t}={s/t:.6f}")
    return r


def converse():
    """vectors covered by (A) or (B) but by no region P1..P9, with n >= 12."""
    print("-- (K,K,K,1^k) gap examples from C-0036 boundaries")
    for w in ([60] * 3 + [1] * 114, [40] * 3 + [1] * 76, [60] * 3 + [1] * 1071, [15] * 3 + [1] * 434):
        show(w, "fam")
    print("-- scan (K1,K2,K3,1^k), K1<=12, k<=60, n>=12: A-covered, outside P1..P9")
    cnt = 0
    ex = []
    for K1 in range(1, 13):
        for K2 in range(1, K1 + 1):
            for K3 in range(1, K2 + 1):
                for k in range(max(0, 9), 61):
                    w = [K1, K2, K3] + [1] * k
                    r = regions(w)
                    if any(r.values()):
                        continue
                    cnt += 1
                    if len(ex) < 8 or (not B_form(w) and len(ex) < 12):
                        ex.append((w, B_form(w)))
    print("count", cnt)
    for w, b in ex[:12]:
        show(w, "A-only" if not b else "A&B")
    print("-- scan B-covered, not A-form: heads w1>=w2<=30, residual unimodal from shapes (c^j,1^i),(c,d,1^i),(2^j,1^i)")
    cnt = 0
    ex = []
    shapes = []
    for c in range(2, 6):
        for j in range(1, 4):
            for i in range(0, 40):
                shapes.append([c] * j + [1] * i)
    for c in range(2, 6):
        for j in range(2, 12):
            shapes.append([c] * j)
    for res in shapes:
        if not lat_unimodal(res):
            continue
        for w1 in range(1, 31):
            for w2 in range(max(res), w1 + 1):
                w = [w1, w2] + res
                if len(w) < 12 or A_form(w):
                    continue
                r = regions(w)
                if any(r.values()):
                    continue
                cnt += 1
                if len(ex) < 10:
                    ex.append(w)
    print("count", cnt)
    for w in ex:
        show(w, "B-only")


def witness(seed=7):
    """for each region P1..P8: smallest-found integer vector (n>=12, outside C-0001)
    inside the region, neither A-form nor B."""
    rng = random.Random(seed)
    need = {f"P{j}" for j in range(1, 9)}
    found = {}
    tries = 0
    while need and tries < 400000:
        tries += 1
        shape = rng.randrange(5)
        if shape == 0:
            w = [rng.randint(1, 400), rng.randint(1, 60), 3] + [2] * rng.randint(0, 3) + [1] * rng.randint(9, 30)
        elif shape == 1:
            w = [rng.randint(1, 60) for _ in range(3)] + [3, 2] + [1] * rng.randint(7, 40)
        elif shape == 2:
            w = [rng.randint(1, 30) for _ in range(rng.randint(12, 40))]
        elif shape == 3:
            K = rng.randint(1, 80)
            w = [K, K, rng.randint(1, K), 3] + [1] * rng.randint(8, 120)
        else:
            w = [rng.randint(5, 9) for _ in range(rng.randint(12, 40))] + [rng.randint(1, 4) for _ in range(rng.randint(0, 5))]
        w = srt(w)
        if len(w) < 12 or A_form(w) or B_form(w):
            continue
        r = regions(w)
        for k in list(need):
            if r[k]:
                found[k] = w
                need.discard(k)
    for k in sorted(found):
        show(found[k], f"witness {k}:")
    print("not found:", sorted(need), "tries", tries)


def ex():
    for w in ([3, 3, 3, 1], [3, 3, 3, 1, 1], [100, 3, 1], [5, 4, 3, 1, 1], [1, 1, 1], [2, 1, 1],
              [5, 5, 2, 2, 1] + [1] * 7, [7, 5] + [2] * 10):
        show(w, "ex")
    # equality-criterion consistency (A) at K3=1 vs C-0040, exact
    bad = 0
    for K1 in range(1, 40):
        for K2 in range(1, K1 + 1):
            for k in range(1, 80):
                kp = k - 1
                N = K1 * K1 + K2 * K2 + k
                # (A): s < dist(1, {-kp,...,kp}); s = sqrt(2N) - K1 - K2
                dist = 0 if (kp % 2 == 1) else 1
                # s < dist  <=>  sqrt(2N) < K1+K2+dist  (exact)
                eqA = dist > 0 and 2 * N < (K1 + K2 + dist) ** 2
                eqC = (k % 2 == 1) and ((K1 - K2) ** 2 + 2 * k <= 2 * (K1 + K2))
                bad += eqA != eqC
    print("equality criterion (A, K3=1) vs C-0040 on K1<40,k<80: mismatches", bad)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "xcheck":
        xcheck()
    elif cmd == "uni":
        uni(*(int(x) for x in sys.argv[2:4]))
    elif cmd == "fam":
        fam()
    elif cmd == "uncov":
        uncov(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "converse":
        converse()
    elif cmd == "witness":
        witness(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
    elif cmd == "ex":
        ex()
