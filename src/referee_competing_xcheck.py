# Own exact checker (written from statements only). Strict event: s > t*||w||, t^2 = T2 rational.
from fractions import Fraction as Fr
from itertools import product
from collections import Counter
def strict_tail(w, T2):
    # distribution of signed sums via convolution (exact integers)
    dist = Counter({0: 1})
    for x in w:
        nd = Counter()
        for s, c in dist.items():
            nd[s + x] += c; nd[s - x] += c
        dist = nd
    N2 = sum(x * x for x in w)
    wins = sum(c for s, c in dist.items() if s > 0 and Fr(s * s) > T2 * N2)
    return Fr(wins, 2 ** len(w)), wins
cases = [("3 equal, sqrt2", [1]*3, Fr(2)), ("4 equal, sqrt3", [1]*4, Fr(3)), ("7 equal, sqrt3", [1]*7, Fr(3)),
         ("8 equal, t=2", [1]*8, Fr(4)), ("8 equal, t=3/sqrt2 (ties)", [1]*8, Fr(9,2)),
         ("11 equal, sqrt3", [1]*11, Fr(3)), ("11 equal, t=2", [1]*11, Fr(4)),
         ("(7,7,3,3,3,1) sqrt2", [7,7,3,3,3,1], Fr(2)), ("(5,5,3,1) sqrt2", [5,5,3,1], Fr(2)), ("(10,10,3,1) sqrt2", [10,10,3,1], Fr(2)),
         ("(11,11,11,5,5,5,5) sqrt2", [11,11,11,5,5,5,5], Fr(2)), ("(4,4,4,1^9) sqrt2", [4,4,4]+[1]*9, Fr(2)),
         ("(15,15,5,2) sqrt2", [15,15,5,2], Fr(2)), ("(313,217,104,32,32) sqrt2", [313,217,104,32,32], Fr(2)),
         ("(160,158,18,1^15) sqrt2", [160,158,18]+[1]*15, Fr(2)), ("(1,1) inclusive check: strict at sqrt2", [1,1], Fr(2))]
for name, w, T2 in cases:
    p, k = strict_tail(w, T2); print(f"{name}: {k}/{2**len(w)} = {p}")
# equal weights e(n): strict tail at sqrt3 and at 2, n<=200: max and argmax (their bounds 1/16, 9/256)
for T2, C in [(Fr(3), Fr(1,16)), (Fr(4), Fr(9,256))]:
    best = max(((strict_tail([1]*n, T2)[0], n) for n in range(1, 201)))
    eq = [n for n in range(1, 201) if strict_tail([1]*n, T2)[0] == C]
    print("t^2=", T2, "max over equal n<=200:", best, "equality n:", eq, "exceeds bound:", best[0] > C)
