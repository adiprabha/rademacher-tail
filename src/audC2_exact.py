"""Auditor C2 blind exact values (own code: direct sign-sum DP, not src.poly)."""
from fractions import Fraction
from collections import Counter

def pr_strict(w):
    dist = Counter({0: 1})
    for x in w:
        nd = Counter()
        for s, c in dist.items():
            nd[s + x] += c; nd[s - x] += c
        dist = nd
    S2 = 2 * sum(x * x for x in w)
    hit = sum(c for s, c in dist.items() if s > 0 and s * s > S2)
    return Fraction(hit, 2 ** len(w))

if __name__ == "__main__":
    for w in [(11,11,11,5,5,5,5), (4,4,4)+(1,)*9, (7,7,3,3,3,1), (1,1,1)]:
        print(w, pr_strict(w))
