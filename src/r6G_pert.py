"""Round 6 geometry pass 2: tie structure of G and perturbation test.

    python3 -m src.r6G_pert N M SCALE SEED REPS

For every G-vector (head {1,2,3} Theorem-A criterion fails, a3>h, c0>0) with entries <= M:
record which equalities a_i = a_{i+1} hold; then REPS times replace a by SCALE*a + noise
(noise uniform in [-SCALE//50, SCALE//50]), re-sort, and if the result is in region with
c0 > 0, test the criterion again. Prints counts of perturbed vectors still in G
(split by whether all entries are distinct)."""
import itertools
import random
import sys
from src.r6G_heads import c0_pos, head_ok


def inG(a):
    n2 = 2 * sum(v * v for v in a)
    s3 = a[0] + a[1] + a[2]
    if not (s3 > 0 and s3 * s3 > n2):
        return None
    if not c0_pos(a, n2):
        return None
    return not head_ok(a, 2, n2)


def main():
    N, M, SC, seed, reps = map(int, sys.argv[1:6])
    rng = random.Random(seed)
    ties = {}
    G = []
    for t in itertools.combinations_with_replacement(range(M, 0, -1), N):
        a = list(t)
        if inG(a):
            G.append(a)
            key = tuple(i + 1 for i in range(N - 1) if a[i] == a[i + 1])
            ties[key] = ties.get(key, 0) + 1
    print("G count", len(G), "tie patterns (i means a_i = a_{i+1}):", sorted(ties.items()))
    tested = inreg = stillG = stillG_distinct = 0
    ex = []
    w = max(1, SC // 50)
    for a in G:
        for _ in range(reps):
            b = sorted((SC * v + rng.randint(-w, w) for v in a), reverse=True)
            tested += 1
            r = inG(b)
            if r is None:
                continue
            inreg += 1
            if r:
                stillG += 1
                if len(set(b)) == N:
                    stillG_distinct += 1
                    if len(ex) < 10:
                        ex.append((a, b))
    print("perturbed", tested, "in region c0>0", inreg, "still in G", stillG,
          "still in G with distinct entries", stillG_distinct)
    print("examples", ex)


if __name__ == "__main__":
    main()
