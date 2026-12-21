"""Round 6 probability worker: exact tests of (E3) and of the intermediate lemmas in memos/equality_E3.md.

    python3 -m src.r6P_e3 exh N M          # all sorted integer N-vectors with entries in 1..M
    python3 -m src.r6P_e3 lemmas seed n     # random instances: lemmas L1..L5
    python3 -m src.r6P_e3 near seed n       # perturbations of equality families (scale 1000)

Unnormalised integer weights a (sorted decreasing), Q = sum a_i^2, threshold sqrt(2Q).  All decisions exact:
  region  a3 >= h      <=>  (a1+a2+a3)^2 >= 2Q            (a1+a2+a3 > 0)
  c0 > 0               <=>  exists pattern of R=sum_{i>=3} with (|R|+a1+a2)^2 <= 2Q
  tail                 =  #{eps : S > 0 and S^2 > 2Q} / 2^N
Numbers x + y*sqrt(2Q) with x, y rational are compared by sign() below.
"""
import itertools
import random
import sys
from fractions import Fraction as F


def dist(ws):
    d = {0: 1}
    for w in ws:
        nd = {}
        for s, c in d.items():
            nd[s + w] = nd.get(s + w, 0) + c
            nd[s - w] = nd.get(s - w, 0) + c
        d = nd
    return d


def sign(x, y, D):
    """sign of x + y*sqrt(D), exact (D >= 0)."""
    if y == 0 or D == 0:
        return (x > 0) - (x < 0)
    if x >= 0 and y >= 0:
        return 1 if (x > 0 or y > 0) else 0
    if x <= 0 and y <= 0:
        return -1
    X, Y = x * x, y * y * D
    if x > 0:
        return (X > Y) - (X < Y)
    return (Y > X) - (Y < X)


def Q(a):
    return sum(x * x for x in a)


def in_region(a):
    s = a[0] + a[1] + a[2]
    return s * s >= 2 * Q(a)


def c0_count(a):
    q2 = 2 * Q(a)
    return sum(c for r, c in dist(a[2:]).items() if (abs(r) + a[0] + a[1]) ** 2 <= q2)


def tail_count(a):
    q2 = 2 * Q(a)
    return sum(c for s, c in dist(a).items() if s > 0 and s * s > q2)


def exh(N, M):
    tot = reg = pos = eq0 = 0
    best = (F(-1), None)
    worst_gap = None
    for a in itertools.combinations_with_replacement(range(M, 0, -1), N):
        a = list(a)
        tot += 1
        if not in_region(a):
            continue
        reg += 1
        t = F(tail_count(a), 2 ** N)
        assert t <= F(1, 8), ("THEOREM VIOLATED", a)
        if c0_count(a) > 0:
            pos += 1
            if t >= F(1, 8):
                print("COUNTEREXAMPLE to E3", a, t, flush=True)
            if t > best[0]:
                best = (t, a)
        else:
            if t == F(1, 8):
                eq0 += 1
    print(f"N={N} M={M} vectors={tot} region={reg} region&c0>0={pos} region&c0=0&tail=1/8={eq0}")
    if best[1] is not None:
        print(f"  max tail with c0>0: {best[0]} at {best[1]}; 1/8 - max = {F(1,8)-best[0]} = {(F(1,8)-best[0])*2**N} * 2^-N")
    print("RESULT", "E3 holds on this range" if best[0] < F(1, 8) else "E3 FAILS")


# ---------- lemmas ----------
def rows(a):
    """for head (a1,a2,a3), Y = sum_{i>=4}: returns dict I -> count of Y-patterns with Y > t_I, where
    t_I = 2A_I - u (u = s - sqrt(2Q)); thresholds as (rational part, sqrt part)."""
    pass


def gt(Yval, x, y, D):
    """Yval > x + y sqrt(D)"""
    return sign(Yval - x, -y, D) > 0


def ge(Yval, x, y, D):
    return sign(Yval - x, -y, D) >= 0


def lemma_check(a):
    """L1: c0 = Pr(u <= Y <= 2a3-u), Y = sum_{i>=4} (both counted on the 2^(N-3) patterns of Y, times 8 vs 2^(N-2)).
    L2: 8*tail = 1 - Pr(Y>=u) + sum_{I nonempty} Pr(Y > t_I)   (exact reflection identity).
    L3: tail = 1/8  <=>  sum_{I not in {emptyset,{3}}} Pr(Y > t_I) = c0.
    L4: (N=3) c0>0 <=> u=0, and then tail = 0.   (N=4) c0>0 => tail = 1/16.
    L5: min nonempty threshold is t_{3} = 2a3 - u > u.
    Returns dict of facts."""
    N = len(a)
    D = 2 * Q(a)
    s = a[0] + a[1] + a[2]
    # u = s - sqrt(D): number (s, -1)
    dY = dist(a[3:])
    nY = 2 ** (N - 3)
    # L1
    c0n = c0_count(a)                       # out of 2^(N-2)
    cY = sum(c for v, c in dY.items() if ge(v, s, -1, D) and not gt(v, 2 * a[2] - s, 1, D))  # u<=Y<=2a3-u
    assert F(c0n, 2 ** (N - 2)) == F(cY, nY), ("L1", a)
    # L2
    heads = []
    for I in itertools.product([0, 1], repeat=3):
        A = sum(a[i] for i in range(3) if I[i])
        heads.append((I, A))
    rowcnt = {}
    for I, A in heads:
        # t_I = 2A - u = 2A - s + sqrt(D)
        rowcnt[I] = sum(c for v, c in dY.items() if gt(v, 2 * A - s, 1, D))
    geu = sum(c for v, c in dY.items() if ge(v, s, -1, D))
    lhs = F(8 * tail_count(a), 2 ** N)
    rhs = 1 - F(geu, nY) + F(sum(rowcnt[I] for I, _ in heads if any(I)), nY)
    assert lhs == rhs, ("L2", a)
    assert rowcnt[(0, 0, 0)] == nY - geu, ("reflection", a)
    # L3
    six = sum(rowcnt[I] for I, _ in heads if any(I) and I != (0, 0, 1))
    assert (lhs == 1) == (six == cY), ("L3", a)
    assert six <= cY, ("theorem form", a)
    # L5
    if N >= 4 or True:
        assert sign(2 * a[2] - 2 * s, 2, D) > 0, ("L5: 2a3-u > u  i.e. a3 > u", a)
    # L4
    if N == 3:
        assert (c0n > 0) == (s * s == D), ("L4 N=3", a)
        if c0n > 0:
            assert lhs == 0
    if N == 4 and c0n > 0:
        assert lhs == F(1, 2), ("L4 N=4", a)
    return dict(tail=lhs / 8, c0=F(cY, nY), six=F(six, nY))


def rand_vec(rng):
    while True:
        N = rng.randint(3, 12)
        mode = rng.random()
        M = rng.choice([5, 10, 30, 100])
        if mode < 0.25:
            h = rng.randint(M // 2 + 1, M)
            v = [h + rng.randint(-2, 0) for _ in range(3)] + [rng.randint(1, max(1, M // 4)) for _ in range(N - 3)]
        elif mode < 0.5:
            v = [rng.randint(1, M) for _ in range(N)]
        elif mode < 0.75:
            t = rng.randint(1, max(1, M // 3))
            v = [rng.randint(M // 3 + 1, M) for _ in range(3)] + [t] * (N - 3)
        else:
            v = rng.choice(EQ)[:]
            v = [x + rng.randint(-1, 1) * rng.randint(0, 1) for x in v]
            v = [x for x in v if x > 0]
            if len(v) < 3:
                continue
        a = sorted(v, reverse=True)
        if in_region(a):
            return a


EQ = [[91, 55, 55, 55, 41, 9], [1, 1, 1], [3, 2, 2], [5, 3, 3], [15, 15, 5, 2], [313, 217, 104, 32, 32], [7, 7, 3, 3, 3, 1],
      [160, 158] + [18] + [1] * 15, [1, 1, 1, 1, 1, 1, 1, 1, 1][:3] + [], [2, 1, 1, 1, 1],
      [10, 9, 1, 1, 1], [20, 18, 1, 1, 1, 1, 1], [100, 100, 100, 1, 1]]


def lemmas(seed, n):
    rng = random.Random(seed)
    cnt = {"eq": 0, "c0pos": 0, "N3": 0, "N4": 0}
    fixed = [a for a in EQ if in_region(sorted(a, reverse=True))]
    insts = [sorted(a, reverse=True) for a in fixed] + [rand_vec(rng) for _ in range(n)]
    for a in insts:
        r = lemma_check(a)
        cnt["eq"] += r["tail"] == F(1, 8)
        cnt["c0pos"] += r["c0"] > 0
        cnt["N3"] += len(a) == 3
        cnt["N4"] += len(a) == 4
        if r["c0"] > 0:
            assert r["tail"] < F(1, 8), ("E3 FAILS", a)
        if r["tail"] == F(1, 8):
            assert r["c0"] == 0
    print(f"instances={len(insts)} {cnt} ; all of L1-L5 held; E3 held on all")


def near(seed, n):
    rng = random.Random(seed)
    base = [[1, 1, 1], [3, 2, 2], [15, 15, 5, 2], [313, 217, 104, 32, 32], [7, 7, 3, 3, 3, 1],
            [160, 158, 18] + [1] * 6, [5, 3, 1, 1, 1], [2, 1, 1, 1, 1], [1, 1, 1, 1], [10, 10, 10, 1, 1, 1]]
    best = {}
    tried = 0
    for _ in range(n):
        b = rng.choice(base)
        k = rng.choice([1, 2, 5, 20])
        v = [1000 * x + rng.randint(-k, k) for x in b]
        if rng.random() < 0.3:
            v.append(rng.randint(1, 60))
        a = sorted([x for x in v if x > 0], reverse=True)
        if len(a) < 3 or not in_region(a):
            continue
        tried += 1
        N = len(a)
        if c0_count(a) == 0:
            continue
        t = F(tail_count(a), 2 ** N)
        assert t <= F(1, 8)
        if t == F(1, 8):
            print("COUNTEREXAMPLE", a)
        key = N
        if key not in best or t > best[key][0]:
            best[key] = (t, a)
    print(f"tried(in region)={tried}")
    for N in sorted(best):
        t, a = best[N]
        print(f"N={N}: max tail with c0>0 = {t} at {a}; gap = {(F(1,8)-t)*2**N} * 2^-N")


# ---------- per-stopping-event analysis (memos/equality_E3.md, Lemma P and Lemma T) ----------
def stop_events(a):
    """yield (m, prefix_count_weight, y) for the stopping events of Y = sum_{i>=4} a_i eps_i at level
    u = s - sqrt(D): first m >= 4 (1-based) with prefix y >= u.  y is an integer (exact)."""
    N = len(a)
    D = 2 * Q(a)
    s = a[0] + a[1] + a[2]
    out = []

    def rec(i, y, depth):  # i = 0-based next index
        if i > 3 and sign(y - s, 1, D) >= 0:
            out.append((i, depth, y))   # stopped after index i-1 (0-based); m = i (1-based)
            return
        if i == N:
            return
        rec(i + 1, y + a[i], depth + 1)
        rec(i + 1, y - a[i], depth + 1)

    rec(3, 0, 0)
    return out


BADLOG = []
NOSTRICT = []
STATS = {'events': 0, 'L>0': 0, 'corC_events': 0, 'c0event_tight': 0}


def event_check(a):
    """For each stopping event: c = (a1-y, a2-y, a3-y, a_{m+1..N}), theta = sqrt(D) - 2y.
    Checks  (P)  c0(E) - S6(E) >= 1 - 8 Pr(c.eps > theta)   [exact, per event]
            (T)  c0(E) > 0 and (a1-y, a2-y) top pair of c in |.|  and Pr(c.eps>theta) = 1/8  never happens
                 is reported (would contradict E for fewer coordinates).
    Returns (c0>0, n_events_c0pos, n_good_c0pos, n_bad_c0pos, bad_tail_eq, any_event_strict)."""
    N = len(a)
    D = 2 * Q(a)
    s = a[0] + a[1] + a[2]
    ev = stop_events(a)
    tot_c0pos = good = bad = bad_eq = strict = 0
    heads = []
    for I in itertools.product([0, 1], repeat=3):
        heads.append((I, sum(a[i] for i in range(3) if I[i])))
    for (i, depth, y) in ev:
        rest = a[i:]
        dYp = dist(rest)
        nYp = 2 ** len(rest)
        # c0(E) = Pr(u - y <= Y' <= 2a3 - u - y);  u = s - sqrt(D)
        c0E = sum(c for v, c in dYp.items() if sign(v - s + y, 1, D) >= 0 and sign(2 * a[2] - s - y - v, 1, D) >= 0)
        # S6(E) = sum_{I not in {0,{3}}} Pr(Y' > t_I - y), t_I = 2A - s + sqrt(D)
        S6 = 0
        for I, A in heads:
            if any(I) and I != (0, 0, 1):
                S6 += sum(c for v, c in dYp.items() if sign(v - 2 * A + s + y, -1, D) > 0)
        cvec = [a[0] - y, a[1] - y, a[2] - y] + rest
        tc = sum(c for v, c in dist(cvec).items() if sign(v + 2 * y, -1, D) > 0)   # c.eps > sqrt(D) - 2y
        ncv = 2 ** len(cvec)
        # (P) exact per-event identity  c0(E) - S6(E) = (1 - 8 p_E) + L_E,
        #     L_E = sum_{|I|>=2} Pr(tau_I < Y' <= t_I - y),  tau_I = 2A - u + (1-2|I|) y
        LE = 0
        for I, A in heads:
            if sum(I) >= 2:
                k = sum(I)
                # tau_I = 2A - s + sqrt(D) + (1-2k) y ;  t_I - y = 2A - s + sqrt(D) - y
                LE += sum(c for v, c in dYp.items()
                          if sign(v - 2 * A + s - (1 - 2 * k) * y, -1, D) > 0 and sign(v - 2 * A + s + y, -1, D) <= 0)
        assert F(c0E - S6, nYp) == 1 - F(8 * tc, ncv) + F(LE, nYp), ("P identity", a, y)
        assert 8 * tc <= ncv and LE >= 0
        STATS["events"] += 1
        STATS["L>0"] += LE > 0
        # norm bound sqrt2 ||c|| <= theta (unnormalised: 2||c||^2 <= (sqrt(D)-2y)^2, with sqrt(D)-2y>0)
        assert sign(-2 * y, 1, D) > 0
        lhsn = 2 * sum(x * x for x in cvec)
        # (sqrt D - 2y)^2 = D + 4y^2 - 4y sqrt D ; need D + 4y^2 - lhsn - 4y sqrtD >= 0
        assert sign(D + 4 * y * y - lhsn, -4 * y, D) >= 0, ("norm", a, y)
        if c0E > 0:
            tot_c0pos += 1
            absrest = sorted([abs(cvec[2])] + rest, reverse=True)
            top = (a[1] - y) >= (absrest[0] if absrest else 0) and a[1] - y >= 0
            if top:
                good += 1
            else:
                bad += 1
                if 8 * tc == ncv:
                    bad_eq += 1
                # transfer data: central mass of c at theta for c's TRUE top pair, and nnz(c)
                ab = sorted([abs(x) for x in cvec], reverse=True)
                p1, p2, others = ab[0], ab[1], ab[2:]
                ctop = sum(c for v, c in dist(others).items() if sign(-abs(v) - p1 - p2 - 2 * y, 1, D) >= 0)
                nnz = sum(1 for x in cvec if x != 0)
                BADLOG.append((ctop > 0, nnz, 8 * tc == ncv))
            if 8 * tc < ncv:
                strict += 1
            if top:
                assert 8 * tc < ncv, ("T: E fails for the smaller vector c?", a, y, cvec)
            # Corollary C: a2 >= u + 2 a4 forces every event to be top-pair
            if sign(a[1] - 2 * a[3] - s, 1, D) >= 0:
                assert top, ("Corollary C", a, y)
                STATS["corC_events"] += 1
            if 8 * tc == ncv and LE == 0:
                STATS["c0event_tight"] += 1
    return tot_c0pos, good, bad, bad_eq, strict


def events(seed, n):
    rng = random.Random(seed)
    nvec = nc0 = ngood_vec = nbadonly = nev = nbad = nbad_eq = 0
    fixed = [sorted(a, reverse=True) for a in EQ if in_region(sorted(a, reverse=True))]
    insts = fixed + [rand_vec(rng) for _ in range(n)]
    badonly_ex = []
    for a in insts:
        if len(a) < 4:
            continue
        nvec += 1
        tot, good, bad, bad_eq, strict = event_check(a)
        nev += tot
        nbad += bad
        nbad_eq += bad_eq
        if c0_count(a) > 0:
            nc0 += 1
            assert tot > 0, ("c0>0 but no stopping event carries it", a)
            if good > 0:
                ngood_vec += 1
            else:
                nbadonly += 1
                if len(badonly_ex) < 5:
                    badonly_ex.append(a)
            if strict == 0:
                NOSTRICT.append(a)
    print(f"vectors(N>=4)={nvec} with c0>0: {nc0}; of these with a top-pair c0-event: {ngood_vec}; only non-top-pair c0-events: {nbadonly} e.g. {badonly_ex}")
    print(f"c0-carrying events={nev}; non-top-pair events={nbad}; of these with Pr(c>theta)=1/8: {nbad_eq}")
    print("(P) identity held on every event; (T) held on every top-pair event; Corollary C held;", STATS)
    print(f"c0>0 vectors with p_E=1/8 on every c0-event (strictness only via L_E or other events): {len(NOSTRICT)} e.g. {NOSTRICT[:6]}")
    import collections
    print("non-top-pair events by (true-top-pair central mass>0, nnz(c), Pr(c>theta)=1/8):", dict(collections.Counter(BADLOG)))


def evexh(N, M):
    insts = [list(a) for a in itertools.combinations_with_replacement(range(M, 0, -1), N) if in_region(list(a))]
    global EQ
    nc0 = good = badonly = 0
    ex = []
    for a in insts:
        tot, g, b, beq, strict = event_check(a)
        if c0_count(a) > 0:
            nc0 += 1
            if strict == 0:
                NOSTRICT.append(a)
            if g > 0:
                good += 1
            else:
                badonly += 1
                if len(ex) < 8:
                    ex.append(a)
    import collections
    print(f"N={N} M={M} region vectors={len(insts)} c0>0={nc0} with top-pair c0-event={good} only-non-top={badonly} e.g. {ex}")
    print("non-top-pair events by (true-top central mass>0, nnz(c), Pr(c>theta)=1/8):", dict(collections.Counter(BADLOG)))
    print("(P) identity,(T),Corollary C held on every event;", STATS)
    print(f"c0>0 vectors with p_E=1/8 on every c0-event: {len(NOSTRICT)} e.g. {NOSTRICT[:6]}")


def cover_vec(a):
    """Classify a region vector with c0>0 by which sufficient condition of Theorem A' certifies strictness:
       'A'  some stopping event E has C_top(c_E, theta_E) > 0  (then p_E < 1/8, conditional on E for < N coords)
       'L'  else some event has L_E > 0 (unconditional)
       'P'  else some event has p_E < 1/8 found only by direct count (gap: no argument)
       'X'  none: tail would be 1/8 (counterexample)."""
    N = len(a)
    D = 2 * Q(a)
    s = a[0] + a[1] + a[2]
    heads = [(I, sum(a[i] for i in range(3) if I[i])) for I in itertools.product([0, 1], repeat=3)]
    anyA = anyL = anyP = False
    for (i, depth, y) in stop_events(a):
        rest = a[i:]
        dYp = dist(rest)
        cvec = [a[0] - y, a[1] - y, a[2] - y] + rest
        ab = sorted([abs(x) for x in cvec], reverse=True)
        ctop = sum(c for v, c in dist(ab[2:]).items() if sign(-abs(v) - ab[0] - ab[1] - 2 * y, 1, D) >= 0)
        tc = sum(c for v, c in dist(cvec).items() if sign(v + 2 * y, -1, D) > 0)
        LE = 0
        for I, A in heads:
            if sum(I) >= 2:
                k = sum(I)
                LE += sum(c for v, c in dYp.items()
                          if sign(v - 2 * A + s - (1 - 2 * k) * y, -1, D) > 0 and sign(v - 2 * A + s + y, -1, D) <= 0)
        if ctop > 0:
            assert 8 * tc < 2 ** len(cvec), ("Lemma T violated", a, y)
            anyA = True
        if LE > 0:
            anyL = True
        if 8 * tc < 2 ** len(cvec):
            anyP = True
    if anyA:
        return 'A'
    if anyL:
        return 'L'
    if anyP:
        return 'P'
    return 'X'


def covexh(N, M):
    import collections
    cnt = collections.Counter()
    ex = collections.defaultdict(list)
    for a in itertools.combinations_with_replacement(range(M, 0, -1), N):
        a = list(a)
        if not in_region(a) or c0_count(a) == 0:
            continue
        k = cover_vec(a)
        cnt[k] += 1
        if len(ex[k]) < 6:
            ex[k].append(a)
    print(f"N={N} M={M} region&c0>0 classified: {dict(cnt)}")
    for k in ('L', 'P', 'X'):
        if ex[k]:
            print(f"  {k} examples: {ex[k]}")
    assert cnt['X'] == 0


def boundary(Nmax, M):
    """all sorted integer vectors with 4 <= N <= Nmax, entries 1..M, and a3 = h exactly ((a1+a2+a3)^2 = 2Q)."""
    import collections
    cnt = collections.Counter()
    ex = []
    for N in range(3, Nmax + 1):
        for a in itertools.combinations_with_replacement(range(M, 0, -1), N):
            a = list(a)
            s = a[0] + a[1] + a[2]
            if s * s != 2 * Q(a):
                continue
            c0 = c0_count(a)
            t = F(tail_count(a), 2 ** N)
            assert c0 > 0 and t < F(1, 8), ("boundary", a)
            k = cover_vec(a) if N >= 4 else '-'
            cnt[(N, k)] += 1
            if len(ex) < 10:
                ex.append((a, t))
    print(f"u=0 boundary vectors, N<= {Nmax}, entries<= {M}: {dict(cnt)} ; all had c0>0 and tail<1/8; e.g. {ex}")


if __name__ == "__main__":
    m = sys.argv[1]
    if m == "exh":
        exh(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "lemmas":
        lemmas(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "events":
        events(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "evexh":
        evexh(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "covexh":
        covexh(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "boundary":
        boundary(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "near":
        near(int(sys.argv[2]), int(sys.argv[3]))

