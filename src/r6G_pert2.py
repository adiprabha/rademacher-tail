"""Round 6 geometry pass 2: do alternative heads {1,2,k} (k>=4) rescue perturbed G-vectors?

    python3 -m src.r6G_pert2 N M SCALE SEED REPS
"""
import itertools
import random
import sys
from src.r6G_heads import head_ok
from src.r6G_pert import inG


def main():
    N, M, SC, seed, reps = map(int, sys.argv[1:6])
    rng = random.Random(seed)
    w = max(1, SC // 50)
    G = [list(t) for t in itertools.combinations_with_replacement(range(M, 0, -1), N) if inG(list(t))]
    tot = resc = 0
    by = {}
    ex = []
    for a in G:
        for _ in range(reps):
            b = sorted((SC * v + rng.randint(-w, w) for v in a), reverse=True)
            if len(set(b)) < N or not inG(b):
                continue
            tot += 1
            n2 = 2 * sum(v * v for v in b)
            ks = [k for k in range(3, N) if head_ok(b, k, n2)]
            if ks:
                resc += 1
                by[ks[0]] = by.get(ks[0], 0) + 1
            elif len(ex) < 8:
                ex.append(b)
    print("generic perturbed G vectors", tot, "rescued by some head k>=4", resc, "first head (0-based)", by)
    print("unrescued examples", ex)


if __name__ == "__main__":
    main()
