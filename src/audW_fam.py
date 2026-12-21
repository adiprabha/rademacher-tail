"""Auditor W (C-0048 replay, P9/P10): exact evaluator for heads + k ones.

X = sum_i H_i e_i + S_k, S_k = k - 2j w.p. C(k,j)/2^k.  N^2 = sum H_i^2 + k.
Strict hit iff y > 0 and y^2 > 2N^2; for N >= 1, 2N^2 is never a square so
y > sqrt2 N  <=>  y > M := isqrt(2N^2).  Count = sum over head sign patterns t of
#{j : t + k - 2j > M} = sum_t B_k(floor((k + t - M - 1)/2)),  B_k(J) = sum_{j<=J} C(k,j).
Pr = count / 2^(k+h).  Pr <= 1/8  <=>  8*count <= 2^(k+h).

usage: python3 -m src.audW_fam <mode>
"""
import itertools
import math
import random
import sys
from fractions import Fraction


def head_sums(H):
    out = []
    for sg in itertools.product((1, -1), repeat=len(H)):
        out.append(sum(s * h for s, h in zip(sg, H)))
    return out


def needed_J(H, k):
    N2 = sum(h * h for h in H) + k
    M = math.isqrt(2 * N2)
    # y integer: y > sqrt(2N^2) <=> y > isqrt(2N^2) whether or not 2N^2 is a square
    return [(k + t - M - 1) // 2 for t in head_sums(H)]


def prefix_at(k, Js):
    """dict J -> B_k(J) for the requested J (exact ints)."""
    want = sorted(set(J for J in Js if 0 <= J < k))
    res = {}
    for J in Js:
        if J < 0:
            res[J] = 0
        elif J >= k:
            res[J] = 1 << k
    if not want:
        return res
    c = 1
    s = 0
    wi = 0
    for j in range(0, want[-1] + 1):
        if j:
            c = c * (k - j + 1) // j
        s += c
        if j == want[wi]:
            res[j] = s
            wi += 1
    return res


def evaluate_many(k, Hs):
    """for a fixed k and list of head tuples -> list of (count, 2^(k+h))."""
    allJ = []
    per = []
    for H in Hs:
        Js = needed_J(H, k)
        per.append(Js)
        allJ.extend(Js)
    tab = prefix_at(k, allJ)
    return [(sum(tab[J] for J in Js), 1 << (k + len(H))) for H, Js in zip(Hs, per)]


def crit9(K1, K2, k):
    return k % 2 == 1 and (K1 - K2) ** 2 + 2 * k <= 2 * (K1 + K2)


def dist_set(K3, k):
    if K3 > k:
        return K3 - k
    return (K3 - k) % 2


def crit10(K1, K2, K3, k):
    N2 = K1 * K1 + K2 * K2 + K3 * K3 + k
    d = dist_set(K3, k)
    # s < d  <=>  sqrt2 N < K1+K2+d  <=>  2N^2 < (K1+K2+d)^2  (RHS base > 0)
    return 2 * N2 < (K1 + K2 + d) ** 2


def is_dneg(K1, K2, K3, k):
    # sqrt2 N - K1 - K2 < K3  <=>  2N^2 < (K1+K2+K3)^2
    N2 = K1 * K1 + K2 * K2 + K3 * K3 + k
    return 2 * N2 < (K1 + K2 + K3) ** 2


class Tally:
    def __init__(self, name):
        self.name = name
        self.n = 0
        self.viol = []
        self.eq = 0
        self.crit_mismatch = []
        self.minslack = None
        self.minloc = None
        self.dneg = 0
        self.dneg_eq = 0

    def add(self, key, cnt, tot, crit, dneg=False):
        self.n += 1
        lhs = 8 * cnt
        if lhs > tot:
            self.viol.append((key, Fraction(cnt, tot)))
        eq = lhs == tot
        self.eq += eq
        if dneg:
            self.dneg += 1
            self.dneg_eq += eq
        if eq != crit:
            self.crit_mismatch.append((key, eq, crit))
        if lhs < tot:
            sl = Fraction(1, 8) - Fraction(cnt, tot)
            if self.minslack is None or sl < self.minslack:
                self.minslack, self.minloc = sl, key

    def report(self):
        ms = "none" if self.minslack is None else f"{float(self.minslack):.6e} (={self.minslack if self.minslack.denominator < 10**30 else '...'}) at {self.minloc}"
        print(f"[{self.name}] cases={self.n} violations={len(self.viol)} equalities={self.eq} "
              f"criterion_mismatches={len(self.crit_mismatch)} dneg_cases={self.dneg} dneg_eq={self.dneg_eq}")
        print(f"   min positive slack {ms}")
        for v in self.viol[:5]:
            print("   VIOLATION", v)
        for v in self.crit_mismatch[:10]:
            print("   MISMATCH (key, exact_eq, criterion)", v)
        sys.stdout.flush()


def selftest():
    from src import poly
    from src import enum as sign_enum
    bad = 0
    n = 0
    for K1 in range(1, 7):
        for K2 in range(1, K1 + 1):
            for K3 in [None] + list(range(1, K2 + 1)):
                for k in range(0, 11):
                    H = [K1, K2] if K3 is None else [K1, K2, K3]
                    w = H + [1] * k
                    s, i, tot = poly.hit_counts(w)
                    cnt, tot2 = evaluate_many(k, [tuple(H)])[0]
                    if (s, tot) != (cnt, tot2):
                        bad += 1
                    if len(w) <= 10:
                        s2, i2, t2 = sign_enum.hit_counts(w)
                        bad += (s2, t2) != (cnt, tot2)
                    n += 1
    print(f"selftest vs src.poly/src.enum: {n} vectors, mismatches={bad}")


def p9():
    t = Tally("P9 box K2<=K1<=60, k<=400")
    for k in range(0, 401):
        Hs = [(K1, K2) for K1 in range(1, 61) for K2 in range(1, K1 + 1)]
        for H, (c, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add((H[0], H[1], k), c, tot, crit9(H[0], H[1], k))
    t.report()
    t = Tally("P9 large k: K2<=K1<=40, k in {K1^2-1..K1^2+1, 4K1, 2K1+1..2K1+3, (K1-K2)^2+..}, plus k in [49990,50000]")
    jobs = {}
    for K1 in range(1, 41):
        for K2 in range(1, K1 + 1):
            ks = {K1 * K1 - 1, K1 * K1, K1 * K1 + 1, 4 * K1, 4 * K1 + 1, 2 * K1 + 1, 2 * K1 + 2, 2 * K1 + 3,
                  K1 + K2 - ((K1 - K2) ** 2) // 2, K1 + K2 - ((K1 - K2) ** 2) // 2 + 1, 4999, 5000}
            for k in ks:
                if k >= 0:
                    jobs.setdefault(k, []).append((K1, K2))
    for K1 in [1, 2, 3, 5, 10, 50, 100, 200, 223, 224, 500]:
        for K2 in sorted({1, K1 // 2 or 1, max(1, K1 - 1), K1}):
            for k in (49999, 50000):
                jobs.setdefault(k, []).append((K1, K2))
    for k, Hs in sorted(jobs.items()):
        for H, (c, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add((H[0], H[1], k), c, tot, crit9(H[0], H[1], k))
    t.report()


def p10():
    t = Tally("P10 box K3<=K2<=K1<=25, k<=60")
    for k in range(0, 61):
        Hs = [(a, b, c) for a in range(1, 26) for b in range(1, a + 1) for c in range(1, b + 1)]
        for H, (cn, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add(H + (k,), cn, tot, crit10(*H, k), is_dneg(*H, k))
    t.report()
    t = Tally("P10 thin near-equal slices K1-K3<=2, K<=80, k<=300")
    for k in range(0, 301):
        Hs = [(a, b, c) for a in range(1, 81) for b in range(max(1, a - 2), a + 1) for c in range(max(1, a - 2), b + 1)]
        for H, (cn, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add(H + (k,), cn, tot, crit10(*H, k), is_dneg(*H, k))
    t.report()
    t = Tally("P10 K3>k: K3<=K2<=K1<=40, k<K3")
    for k in range(0, 40):
        Hs = [(a, b, c) for a in range(1, 41) for b in range(1, a + 1) for c in range(k + 1, b + 1)]
        for H, (cn, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add(H + (k,), cn, tot, crit10(*H, k), is_dneg(*H, k))
    t.report()
    t = Tally("P10 special k: K=K1>=K2>=K3 (K<=40, K2,K3 in {K,K-1,K/2,1}), k in {K^2+-1, 4K, 2K+2, 2K+1, 2K+3, 5000}")
    jobs = {}
    for K in range(1, 41):
        for b in sorted({K, max(1, K - 1), max(1, K // 2), 1}):
            for c in sorted({b, max(1, b - 1), max(1, b // 2), 1}):
                for k in {K * K - 1, K * K, K * K + 1, 4 * K, 2 * K + 1, 2 * K + 2, 2 * K + 3, 4999, 5000}:
                    jobs.setdefault(k, []).append((K, b, c))
    for K in [1, 2, 3, 7, 20, 100, 160, 223]:
        for k in (49999, 50000):
            jobs.setdefault(k, []).extend([(K, K, K), (K, K, 1), (K + 1, K, K)])
    for k, Hs in sorted(jobs.items()):
        for H, (cn, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add(H + (k,), cn, tot, crit10(*H, k), is_dneg(*H, k))
    t.report()
    t = Tally("P10 random: K1<=200, k<=2000, seed 20261221, 20000 cases")
    rng = random.Random(20261221)
    jobs = {}
    for _ in range(20000):
        H = tuple(sorted((rng.randint(1, 200) for _ in range(3)), reverse=True))
        k = rng.choice([rng.randint(0, 30), rng.randint(0, 2000), H[2] - 1 if H[2] > 1 else 0,
                        max(0, H[0] + H[1] - H[2])])
        jobs.setdefault(k, []).append(H)
    for k, Hs in sorted(jobs.items()):
        for H, (cn, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add(H + (k,), cn, tot, crit10(*H, k), is_dneg(*H, k))
    t.report()


def big():
    t = Tally("P9 big box K2<=K1<=120, k<=600")
    Hs = [(K1, K2) for K1 in range(1, 121) for K2 in range(1, K1 + 1)]
    for k in range(0, 601):
        for H, (c, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add((H[0], H[1], k), c, tot, crit9(H[0], H[1], k))
    t.report()
    t = Tally("P10 big box K3<=K2<=K1<=40, k<=120")
    Hs = [(a, b, c) for a in range(1, 41) for b in range(1, a + 1) for c in range(1, b + 1)]
    for k in range(0, 121):
        for H, (cn, tot) in zip(Hs, evaluate_many(k, Hs)):
            t.add(H + (k,), cn, tot, crit10(*H, k), is_dneg(*H, k))
    t.report()


if __name__ == "__main__":
    mode = sys.argv[1]
    {"selftest": selftest, "p9": p9, "p10": p10, "big": big}[mode]()
