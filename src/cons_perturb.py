"""Neighbourhoods of equality cases. For each seed list w (from files + known):
  P1 scale by k in {2,3,5,10,30}, add random integer perturbation in [-r, r] per coord (N_RAND each)
  P2 append one weight t in 1..max(w) (and two copies)
  P3 split: scale by 2, replace one weight 2a by (a,a); also by 4 -> (a,a,a,a)
  P4 block scaling: multiply the first j weights by p/q for p/q in {9/10,11/10,5/4,4/5,3/2,2/3}
     (whole list scaled by q first)
Counts with cons_lib.count_np. Usage: python3 -m src.cons_perturb SEED N_RAND MAXSEEDS FILE..."""
import random
import sys
from fractions import Fraction

from src import cons_lib as L


def main():
    seed, nrand, maxseeds = map(int, sys.argv[1:4])
    rng = random.Random(seed)
    seeds = [[1, 1, 1], [4, 4, 1, 1, 1, 1, 1, 1, 1], [5, 5, 2, 1, 1, 1, 1, 1]]
    seen = set(map(tuple, seeds))
    pool = []
    for fn in sys.argv[4:]:
        for line in open(fn):
            w = tuple(int(x) for x in line.split()[0].split(","))
            if w not in seen and len(w) >= 4:
                seen.add(w)
                pool.append(list(w))
    rng.shuffle(pool)
    seeds += pool[:maxseeds]
    tested = hits = eqs = 0
    best = []
    hitlist, eqlist = [], []

    def test(v, tag):
        nonlocal tested, hits, eqs
        v = [x for x in v if x > 0]
        if not v or len(v) > 40:
            return
        tested += 1
        c = L.count_np(v)
        ex = L.excess(c, len(v))
        if ex > 0:
            hits += 1
            hitlist.append((v, c, tag))
        elif ex == 0:
            eqs += 1
            if len(eqlist) < 30 and len(v) >= 10:
                eqlist.append((sorted(v, reverse=True), c, tag))
        else:
            best.append((Fraction(8 * c, 1 << len(v)), sorted(v, reverse=True), c, tag))
            if len(best) > 200:
                best.sort(reverse=True)
                del best[20:]

    for w in seeds:
        for k in (2, 3, 5, 10, 30):
            for _ in range(nrand):
                r = rng.choice((1, 1, 2, k // 2 or 1))
                test([k * a + rng.randint(-r, r) for a in w], "P1k%d" % k)
        for t in range(1, max(w) + 1):
            test(w + [t], "P2")
            test(w + [t, t], "P2x2")
        for i in range(len(w)):
            test([2 * a for j, a in enumerate(w) if j != i] + [w[i], w[i]], "P3s2")
            test([4 * a for j, a in enumerate(w) if j != i] + [w[i]] * 4, "P3s4")
        ws = sorted(w, reverse=True)
        for p, q in ((9, 10), (11, 10), (5, 4), (4, 5), (3, 2), (2, 3)):
            for j in range(1, len(ws)):
                test([p * a for a in ws[:j]] + [q * a for a in ws[j:]], "P4")
    best.sort(reverse=True)
    print("seed=%d nrand=%d seeds=%d tested=%d" % (seed, nrand, len(seeds), tested))
    print("DISPROOFS:", hits)
    for h in hitlist:
        print("  HIT", h)
    print("equalities hit:", eqs, "(sample n>=10 below)")
    for e in eqlist:
        print("  EQ", e)
    print("top near misses:")
    for b in best[:15]:
        print("  %s %s c=%d %s" % (b[0], b[1], b[2], b[3]))


if __name__ == "__main__":
    main()
