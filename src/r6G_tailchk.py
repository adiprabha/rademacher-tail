"""Round 6 geometry pass 2: exact tail count of perturbed generic G-vectors.

    python3 -m src.r6G_tailchk N M SCALE SEED REPS
Counts |S(b)| exactly over all 2^N signs; reports max |S| vs 2^(N-3)."""
import itertools
import random
import sys
from src.r6G_pert import inG
from src.r6G_cone import pats, tailset


def main():
    N, M, SC, seed, reps = map(int, sys.argv[1:6])
    rng = random.Random(seed)
    w = max(1, SC // 50)
    PP = pats(N)
    G = [list(t) for t in itertools.combinations_with_replacement(range(M, 0, -1), N) if inG(list(t))]
    tot = 0
    worst = (-1, None)
    hist = {}
    for a in G:
        for _ in range(reps):
            b = sorted((SC * v + rng.randint(-w, w) for v in a), reverse=True)
            if len(set(b)) < N or not inG(b):
                continue
            tot += 1
            k = len(tailset(b, PP))
            hist[k] = hist.get(k, 0) + 1
            if k > worst[0]:
                worst = (k, b)
    print("generic perturbed G vectors", tot, "tail-count histogram", sorted(hist.items()),
          "bound 2^(N-3) =", 2 ** (N - 3), "worst", worst)
    w0 = [11988, 11016, 10996, 10984, 6987, 4011]
    print("named example", w0, "tail count", len(tailset(w0, pats(6))))


if __name__ == "__main__":
    main()
