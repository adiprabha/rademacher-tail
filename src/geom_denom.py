"""Test of the denominator lemma: if every w in W has sum(w) >= T and p is an average of a
multiset of D members of W, then |p|^2 >= T/D (exact; uses c_i^2 >= |c_i| for odd/nonzero
integer column sums, and c^2 >= 2|c| for even nonzero c).
W = uniform cap {e : sum e >= T}, T the least value with |W| > 2^(n-3).

Run: python3 -m src.geom_denom
"""
from fractions import Fraction
from itertools import combinations_with_replacement


def main():
    for n, Dmax in ((6, 4), (8, 4), (10, 3)):
        cube = [tuple(1 if (m >> i) & 1 else -1 for i in range(n)) for m in range(1 << n)]
        T = n
        while sum(1 for e in cube if sum(e) >= T) <= 2 ** (n - 3):
            T -= 2
        W = [e for e in cube if sum(e) >= T]
        for D in range(1, Dmax + 1):
            best = None
            for ms in combinations_with_replacement(range(len(W)), D):
                c = [sum(W[j][i] for j in ms) for i in range(n)]
                v = Fraction(sum(x * x for x in c), D * D)
                best = v if best is None or v < best else best
            bound = Fraction(T, D) if D % 2 else Fraction(2 * T, D)
            print("n=%d T=%d |W|=%d D=%d min|p|^2=%s lemma bound=%s ok=%s"
                  % (n, T, len(W), D, best, bound, best >= bound))


if __name__ == "__main__":
    main()
