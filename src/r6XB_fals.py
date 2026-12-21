"""Reviewer XB: falsification tests for Theorem X (conclusion only), exact integers.

  python3 -m src.r6XB_fals rand <n> <count> <seed>   random integer vectors, length 4..12
  python3 -m src.r6XB_fals exh <N> <maxentry>        all sorted integer vectors
  python3 -m src.r6XB_fals named                     the three named vectors

Theorem X: h > 0, n in {1,2}, v < 10, SumT > 0  =>  c0 > SumT.
Also recorded: c0 >= SumT always; c0 > 0 and c0 = SumT never; minimal centres
(exactly 2 central residual patterns, c0 = 2^(3-N)); ties a3 = a4; and the
identity 8*tail = 1 - c0 + SumT by full enumeration (exhaustive mode + named).
"""
import random
import sys

from src.r6XB_lib import classify, counts, tail_count


def check(vec, stats, full_identity=False):
    cl = classify(vec)
    if cl is None or cl["n"] not in (1, 2) or not cl["vlt10"]:
        return None
    c0, t2, t3, t4, tot = counts(vec)
    sT = t2 + t3 + t4
    stats["tested"] += 1
    if sT > 0:
        stats["sumT>0"] += 1
        if not c0 > sT:
            stats["VIOL"] += 1
            print("VIOLATION (SumT>0, c0<=SumT):", vec, c0, t2, t3, t4, tot)
    if c0 < sT:
        stats["VIOL_weak"] += 1
        print("VIOLATION c0<SumT:", vec, c0, sT, tot)
    if c0 > 0 and c0 == sT:
        stats["EQ_c0>0"] += 1
        print("EQUALITY with c0>0:", vec, c0, sT, tot)
    if c0 == 0:
        stats["c0=0"] += 1
        if sT:
            print("c0=0 but SumT>0:", vec)
            stats["VIOL"] += 1
    if c0 == 2:
        stats["minimal_centre"] += 1
        if sT:
            stats["minimal_centre_sumT>0"] += 1
    if cl["n"] == 2 and cl["big"][0] == cl["big"][1]:
        stats["tie_a3=a4"] += 1
        if sT > 0:
            stats["tie_a3=a4_sumT>0"] += 1
    if full_identity:
        N = len(vec)
        # 8*tail = 1 - c0 + SumT  <=>  8*tc/2^N = 1 - (c0 - sT)/2^(N-2)
        if 8 * tail_count(vec) != 2 ** N - 4 * (c0 - sT):
            stats["IDENTITY_FAIL"] += 1
            print("identity C-0013 fails:", vec)
        else:
            stats["identity_ok"] += 1
    return cl["n"], sT, c0


def gen(n, rng, maxlen=12, lattice=False):
    """Design in h-units (floats used only to PROPOSE integer vectors)."""
    ms = maxlen - 2 - n              # max number of small entries
    while True:
        mode = rng.random()
        x = None
        if lattice:                  # one or two distinct small values, any length
            e0 = rng.uniform(0.08, 1.0)
            m = rng.randint(1, max(1, min(40, int(9.99 / (e0 * e0)))))
            e = [e0] * m
            if rng.random() < 0.3 and m >= 2:
                e1 = rng.uniform(0.05, e0)
                k = rng.randint(1, m - 1)
                e = [e0] * k + [e1] * (m - k)
            d = rng.uniform(0, 2.5) if rng.random() < 0.4 else 1 + rng.uniform(-0.5, 0.5)
            if n == 1:
                bigs = [1 + rng.random() ** 2 * 1.5]
            else:
                c2 = 1 + rng.random() ** 2 * 0.8
                x = 0.0 if rng.random() < 0.35 else rng.random() ** 2 * 1.2
                bigs = [c2 + x, c2]
        elif n == 1:
            m = rng.randint(1, ms)
            if mode < 0.6:           # aim at SumT > 0: many smalls, d near 1
                m = rng.randint(min(5, ms), ms)
                e = [rng.uniform(0.35, 1.0) for _ in range(m)]
                c = 1 + rng.random() ** 2 * 0.8
                d = 1 + rng.uniform(-0.6, 0.6)
            else:
                e = [rng.uniform(0.05, 1.0) for _ in range(m)]
                c = 1 + rng.random() * 2.0
                d = rng.uniform(0, 3)
            bigs = [c]
        else:
            m = rng.randint(0, ms)
            if mode < 0.6:
                m = rng.randint(min(4, ms), ms)
                lo = rng.choice([0.2, 0.3, 0.5])
                e = [rng.uniform(lo, min(1.0, lo + 0.5)) for _ in range(m)]
                c2 = 1 + rng.random() ** 2 * 0.4
                x = 0.0 if rng.random() < 0.4 else rng.random() ** 2 * 0.5
                d = 1 + rng.uniform(-0.5, 0.5)
            else:
                e = [rng.uniform(0.05, 1.0) for _ in range(m)]
                c2 = 1 + rng.random() * 1.5
                x = 0.0 if rng.random() < 0.25 else rng.random() * 1.5
                d = rng.uniform(0, 3)
            bigs = [c2 + x, c2]
        v = sum(t * t for t in e)
        if v >= 10:
            continue
        b = (sum(t * t for t in bigs) + v + (d - 1) ** 2 / 2 - 1) / 2
        if b < bigs[0]:
            continue
        a = b + d
        K = rng.choice([12, 30, 100, 400, 2000])
        vec = [a, b] + bigs + e
        iv = sorted((max(1, round(K * t)) for t in vec), reverse=True)
        if n == 2 and x == 0.0:
            iv[3] = iv[2]
            iv.sort(reverse=True)
        cl = classify(iv)
        if cl and cl["n"] == n and cl["vlt10"]:
            return iv


def new_stats():
    keys = ["tested", "sumT>0", "VIOL", "VIOL_weak", "EQ_c0>0", "c0=0",
            "minimal_centre", "minimal_centre_sumT>0", "tie_a3=a4",
            "tie_a3=a4_sumT>0", "identity_ok", "IDENTITY_FAIL"]
    return {k: 0 for k in keys}


def sorted_vectors(N, mx):
    def rec(prefix, top, left):
        if left == 0:
            yield prefix
            return
        for t in range(top, 0, -1):
            yield from rec(prefix + [t], t, left - 1)
    yield from rec([], mx, N)


def main():
    mode = sys.argv[1]
    stats = new_stats()
    if mode == "rand":
        n, count, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(seed)
        lens = {}
        for _ in range(count):
            vec = gen(n, rng)
            check(vec, stats, full_identity=(len(vec) <= 10))
            lens[len(vec)] = lens.get(len(vec), 0) + 1
        print(f"rand n={n} count={count} seed={seed} lengths={sorted(lens.items())}")
    elif mode == "exh":
        N, mx = int(sys.argv[2]), int(sys.argv[3])
        per_n = {1: 0, 2: 0}
        total = 0
        for vec in sorted_vectors(N, mx):
            total += 1
            out = check(vec, stats, full_identity=True)
            if out:
                per_n[out[0]] += 1
        print(f"exh N={N} max={mx} vectors={total} in-region n=1:{per_n[1]} n=2:{per_n[2]}")
    elif mode == "named":
        for vec in ([11, 11, 11, 10, 8, 4], [91, 55, 55, 55, 41, 9],
                    [11988, 11016, 10996, 10984, 6987, 4011]):
            cl = classify(vec)
            c0, t2, t3, t4, tot = counts(vec)
            print(vec, "n=", cl["n"], "v<10:", cl["vlt10"], "big=", cl["big"],
                  "small=", cl["small"], "counts c0,T2,T3,T4,total =",
                  c0, t2, t3, t4, tot, "tail_count=", tail_count(vec),
                  "of", 2 ** len(vec))
            check(vec, stats, full_identity=True)
    print("stats:", stats)
    bad = stats["VIOL"] + stats["VIOL_weak"] + stats["EQ_c0>0"] + stats["IDENTITY_FAIL"]
    print("RESULT:", "PASS" if bad == 0 else "FAIL")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
