"""Reviewer EC, Stage 2 (after the freeze): checks on memos/equality_E3_pass2.md.

    python3 -m src.r6EC_stage2

1. Interior test for G: evaluate the worker's own G-membership code (src.r6G_pert.inG) at perturbed
   vectors with a tie-detecting le_S.  Membership is decided only by comparisons "x <= S" / "x < S"
   (S = sqrt(2|a|^2), x an integer linear form) and by s3^2 > n2, hs^2 >= n2.  If the vector is in G
   (so the whole search tree is evaluated, no early exit except the c0 witness) and no comparison is
   an equality, every comparison keeps its value on a real neighbourhood: an interior point of G.
2. Denominators of the memo's "1799 of 1980": recount, for the logged command (6 12 1000 1 20),
   how many perturbed vectors have all entries distinct.
3. Tail count of the memo's worst example.
4. Sign-orientation instance for Corollary 4's last sentence.
"""
import itertools
import random
from src import r6G_heads as H
from src import r6G_pert as Pm
from src.r6EC_check import tailset

TIES = [0]
_le = H.le_S


def le_S_flag(x, n2):
    if x > 0 and x * x == n2:
        TIES[0] += 1
    return _le(x, n2)


H.le_S = le_S_flag


def interior_certified(b):
    TIES[0] = 0
    n2 = 2 * sum(v * v for v in b)
    r = Pm.inG(b)
    s3 = b[0] + b[1] + b[2]
    extra = (s3 * s3 == n2)
    return r, (r is True and TIES[0] == 0 and not extra and len(set(b)) == len(b))


def main():
    # 2. recount with the logged arguments, same RNG stream as r6G_pert.main
    N, M, SC, seed, reps = 6, 12, 1000, 1, 20
    rng = random.Random(seed)
    G = [list(t) for t in itertools.combinations_with_replacement(range(M, 0, -1), N) if Pm.inG(list(t))]
    w = max(1, SC // 50)
    tested = distinct = stillG = stillG_distinct = cert = 0
    first = None
    for a in G:
        for _ in range(reps):
            b = sorted((SC * v + rng.randint(-w, w) for v in a), reverse=True)
            tested += 1
            d = len(set(b)) == N
            distinct += d
            r, c = interior_certified(b)
            if r:
                stillG += 1
                stillG_distinct += d
                cert += c
                if c and first is None:
                    first = b
    print("G count", len(G), "perturbed", tested, "with distinct entries", distinct,
          "still in G", stillG, "still in G and distinct", stillG_distinct,
          "certified interior points of G (no tied comparison)", cert)
    print("first certified interior point", first)
    # 3. worst example
    b = [11988, 11016, 10996, 10984, 6987, 4011]
    print("worst example", b, "inG, interior-certified:", interior_certified(b), "|S| =", len(tailset(b)))
    # 4. orientation
    x = (-1, -1, -1)
    P = tailset(x)
    print("P = S((-1,-1,-1)) =", sorted(P), "|P| =", len(P), "inside some F_pq:",
          any(all(e[p] == 1 and e[q] == 1 for e in P) for p in range(3) for q in range(p + 1, 3)))


if __name__ == "__main__":
    main()
