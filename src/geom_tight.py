"""Tight families: shifted up-sets F, |F| = 2^(n-3)+1, with dist(0,conv F)^2 == 2 exactly.
For each, p = min-norm point; a = p/|p| has a.e >= sqrt2  <=>  p.e >= |p|^2 = 2 (exact).
Print the inclusive hit count of a, and confirm the strict hit count of a is <= 2^(n-3).

Run:  python3 -m src.geom_tight 8
"""
import sys
from fractions import Fraction
from src.geom_upsets import upsets_of_size, vec, min_norm, dot


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for n in range(3, nmax + 1):
        N = 2 ** (n - 3) + 1
        cube = [vec(m, n) for m in range(1 << n)]
        seen = {}
        for F in upsets_of_size(n, N):
            d2, cert = min_norm([vec(m, n) for m in sorted(F)])
            if d2 != 2:
                continue
            p = tuple(sum(w * q[i] for q, w in cert.items()) for i in range(n))
            incl = sum(1 for e in cube if dot(p, e) >= 2)
            strict = sum(1 for e in cube if dot(p, e) > 2)
            seen[p] = (incl, strict)
        for p,(i,st) in sorted(seen.items()):
            print('   p=%s incl=%d strict=%d' % ([str(x) for x in p], i, st))
        worst = max(seen.items(), key=lambda kv: kv[1][0])
        print("n=%d distinct tight directions=%d  max inclusive frac=%s at p=%s ; max strict frac over them=%s (<=1/8: %s)"
              % (n, len(seen), Fraction(worst[1][0], 2 ** n), [str(x) for x in worst[0]],
                 max(Fraction(s, 2 ** n) for _, s in seen.values()),
                 all(s <= 2 ** (n - 3) for _, s in seen.values())))


if __name__ == "__main__":
    main()
