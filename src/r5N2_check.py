"""Reviewer N2 (Stage 1, blind): exact tests of Statement N2(iii) and of each step of N2's own proof.

    python3 -m src.r5N2_check tail <seed> <samples> <Nmin> <Nmax> <maxint>
    python3 -m src.r5N2_check steps <seed> <samples> <Nmin> <Nmax> <maxint>

Numbers alpha + beta*sqrt(D) (alpha, beta rational, D = 2*Q, Q = sum a_i^2) are compared exactly.
Unnormalised integer/rational a; threshold T = sqrt(2Q).  Strict tail: S > T  <=>  S > 0 and S^2 > 2Q.
"""
import itertools
import random
import sys
from fractions import Fraction as F


def sgn(al, be, D):
    """sign of al + be*sqrt(D), D >= 0 rational, exact."""
    if be == 0 or D == 0:
        return (al > 0) - (al < 0)
    if al >= 0 and be >= 0:
        return 1
    if al <= 0 and be <= 0:
        return -1
    x, y = al * al, be * be * D
    if al > 0:          # be < 0
        return (x > y) - (x < y)
    return (y > x) - (y < x)


def dist(ws):
    d = {0: 1}
    for w in ws:
        nd = {}
        for s, c in d.items():
            nd[s + w] = nd.get(s + w, 0) + c
            nd[s - w] = nd.get(s - w, 0) + c
        d = nd
    return d


def tail_count(a):
    """number of sign vectors with a.eps > sqrt(2 Q)."""
    Q = sum(x * x for x in a)
    return sum(c for s, c in dist(a).items() if s > 0 and s * s > 2 * Q)


def in_region(a):
    s3 = a[0] + a[1] + a[2]
    return s3 >= 0 and s3 * s3 >= 2 * sum(x * x for x in a)


def sample(rng, Nmin, Nmax, M):
    while True:
        N = rng.randint(Nmin, Nmax)
        mode = rng.random()
        if mode < 0.3:   # near three-equal head
            h = rng.randint(M // 2, M)
            head = [h + rng.randint(-2, 2) for _ in range(3)]
            tail = [rng.randint(1, max(1, M // rng.randint(2, 8))) for _ in range(N - 3)]
        elif mode < 0.6:
            head = [rng.randint(1, M) for _ in range(3)]
            tail = [rng.randint(1, M) for _ in range(N - 3)]
        else:            # near boundary a1+a2+a3 = sqrt2 * norm: equal tail
            head = [rng.randint(M // 3, M) for _ in range(3)]
            t = rng.randint(1, max(1, M // 3))
            tail = [t] * (N - 3)
        a = sorted([x for x in head + tail if x > 0], reverse=True)
        if len(a) >= Nmin and in_region(a):
            return a


def run_tail(seed, n, Nmin, Nmax, M):
    rng = random.Random(seed)
    best = (F(0), None)
    hist = {}
    for _ in range(n):
        a = sample(rng, Nmin, Nmax, M)
        p = F(tail_count(a), 2 ** len(a))
        hist[len(a)] = hist.get(len(a), 0) + 1
        if p > best[0]:
            best = (p, a)
        if p > F(1, 8):
            print("REFUTES", a, p)
    # exhaustive small: N=4..6, entries 1..E
    exh = 0
    for N, E in ((4, 12), (5, 8), (6, 6)):
        for a in itertools.combinations_with_replacement(range(E, 0, -1), N):
            a = list(a)
            if in_region(a):
                exh += 1
                p = F(tail_count(a), 2 ** N)
                if p > best[0]:
                    best = (p, a)
                if p > F(1, 8):
                    print("REFUTES", a, p)
    print("random samples by N:", dict(sorted(hist.items())))
    print("exhaustive in-region vectors (N=4 E<=12, N=5 E<=8, N=6 E<=6):", exh)
    print("max tail:", best[0], "at", best[1])


def check_steps(a):
    """Verify every intermediate inequality of the N2 proof on sorted positive rational a (N>=4, in region).
    Returns number of stopping events checked; raises AssertionError on failure."""
    N = len(a)
    Q = sum(x * x for x in a)
    D = 2 * Q                               # T = sqrt(D)
    sig = a[0] + a[1] + a[2]
    # u = sig - T  -> (sig, -1)
    assert sgn(sig, -1, D) >= 0             # region
    assert sgn(a[2] - sig, 1, D) > 0        # a3 > u  (step: a1+a2 < T)
    head = a[:3]
    subsets = [I for k in range(1, 4) for I in itertools.combinations(range(3), k)]
    tl = a[3:]
    events = 0
    # enumerate all sign prefixes of the tail, find first nonempty prefix with value y >= u
    lhs_total = F(0)   # sum_{I nonempty} Pr(R > t_I)  (as exact prob over tail signs)
    for eps in itertools.product((1, -1), repeat=len(tl)):
        R = sum(e * w for e, w in zip(eps, tl))
        for I in subsets:
            AI = sum(head[i] for i in I)
            # t_I = 2A_I - u >= u : 2A_I - 2 sig + 2T >= 0
            assert sgn(2 * AI - 2 * sig, 2, D) >= 0
            if sgn(R - (2 * AI - sig), -1, D) > 0:   # R > 2A_I - sig + T
                lhs_total += F(1, 2 ** len(tl))
    p_ge_u = F(sum(1 for eps in itertools.product((1, -1), repeat=len(tl))
                   if sgn(sum(e * w for e, w in zip(eps, tl)) - sig, 1, D) >= 0), 2 ** len(tl))
    p_gt_minus_u = F(sum(1 for eps in itertools.product((1, -1), repeat=len(tl))
                         if sgn(sum(e * w for e, w in zip(eps, tl)) + sig, -1, D) > 0), 2 ** len(tl))
    assert p_gt_minus_u + p_ge_u == 1            # reflection of the empty row
    assert lhs_total <= p_ge_u                    # stopped bound, summed
    # per stopping event
    seen = set()
    for eps in itertools.product((1, -1), repeat=len(tl)):
        y = 0
        for m in range(len(tl)):
            y += eps[m] * tl[m]
            if sgn(y - sig, 1, D) >= 0:           # y >= u
                key = eps[:m + 1]
                if key in seen:
                    break
                seen.add(key)
                events += 1
                am = tl[m]
                # 0 <= y - u <= a_m
                assert sgn(y - sig, 1, D) >= 0 and sgn(am - y + sig, -1, D) >= 0
                s = sum(w * w for w in tl[:m + 1])
                assert s >= am * sum(tl[:m + 1]) >= am * y
                # a_m * y >= y (y - u) = y^2 - y sig + y T
                assert sgn(am * y - y * y + y * sig, -y, D) >= 0
                assert sgn(s - y * y + y * sig, -y, D) >= 0
                assert sgn(-2 * y, 1, D) > 0       # T - 2y > 0
                rest = tl[m + 1:]
                c = [h - y for h in head] + list(rest)
                rho2 = sum(x * x for x in c)
                # rho^2 <= (T-2y)^2/2 = Q + 2y^2 - 2yT ... note T^2/2 = Q
                assert sgn(Q + 2 * y * y - rho2, -2 * y, D) >= 0
                assert sum(1 for x in c if x != 0) <= N - 1
                # IH instance: Pr(c.eps > sqrt(2) rho) computed exactly, must be <= 1/8 (tested, not assumed)
                cnt = tail_count_general(c)
                assert F(cnt, 2 ** len(c)) <= F(1, 8), (a, c)
                # conditional 8-row inequality on R'
                Rd = dist(rest)
                tot = F(0)
                for r, cc in Rd.items():
                    if sgn(r - y + sig, -1, D) > 0:      # R' > y - u
                        tot += cc
                    for I in subsets:
                        AI = sum(head[i] for i in I)
                        if sgn(r - 2 * AI + sig + y, -1, D) > 0:   # R' > 2A_I - u - y
                            tot += cc
                    # row thresholds of the auxiliary list are <= needed thresholds
                for I in [()] + subsets:
                    k = len(I)
                    AI = sum(head[i] for i in I)
                    tau = (2 * AI - sig + (1 - 2 * k) * y, 1)     # = 2A_I - u + (1-2|I|) y
                    need = (y - sig, 1) if k == 0 else (2 * AI - sig - y, 1)
                    assert sgn(need[0] - tau[0], need[1] - tau[1], D) >= 0
                assert tot <= 2 ** len(rest), (a, eps[:m + 1])
                break
    return events


def tail_count_general(c):
    Q = sum(x * x for x in c)
    if Q == 0:
        return 0
    return sum(cnt for s, cnt in dist(c).items() if s > 0 and s * s > 2 * Q)


def run_steps(seed, n, Nmin, Nmax, M):
    rng = random.Random(seed)
    ev = 0
    for _ in range(n):
        a = sample(rng, Nmin, Nmax, M)
        # rationalise: random denominators on the tail to break integrality
        a = sorted([F(x) if rng.random() < 0.5 else F(x * 7 + rng.randint(0, 6), 7) for x in a], reverse=True)
        if not in_region(a):
            continue
        ev += check_steps(a)
    # boundary instances: u = 0 exactly; ties; c = 0; N = 4
    special = [
        [3, 3, 3, 1],                  # sigma=9, Q=28, 81>=56
        [2, 2, 2, 2],                  # 36 >= 32
        [5, 5, 4, 3],                  # 196 >= 150
        [F(1), F(1), F(1), F(1, 2)],
    ]
    # exact equality sigma^2 = 2Q: (x,x,x,t...) with 9x^2 = 2(3x^2 + k t^2) -> 3x^2 = 2k t^2; k=6,x=2,t=1
    special.append([2, 2, 2, 1, 1, 1, 1, 1, 1])
    special.append([4, 4, 4, 2, 2, 2, 2, 2, 2])
    for a in special:
        assert in_region(a)
        ev += check_steps(a)
    s3 = 6
    assert s3 * s3 == 2 * sum(x * x for x in [2, 2, 2, 1, 1, 1, 1, 1, 1])
    print("all proof steps hold; stopping events checked:", ev)


if __name__ == "__main__":
    mode = sys.argv[1]
    args = [int(x) for x in sys.argv[2:]]
    (run_tail if mode == "tail" else run_steps)(*args)
