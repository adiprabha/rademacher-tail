"""Referee's independent checker, written from TARGET.md alone.

TARGET: a = w/|w| (so sum a_i^2 = 1), eps uniform on {+1,-1}^n.
Strict hit:  sum a_i eps_i > sqrt 2
         <=> y := sum w_i eps_i satisfies y > 0 and y*y > 2*sum(w_i^2)   (|w| > 0).
Returns the exact fraction of the 2^n sign patterns that are strict hits.
Method: exact distribution of y as a dict {value: multiplicity}, built by
convolving one weight at a time (works for any sign of integer weights, zeros
included).  Exact Python ints only; no floats.  Imports nothing from src.

Use:  python3 -m src.referee_check 1 1 1      -> 1/8
"""
import sys
from fractions import Fraction


def sum_distribution(weights):
    dist = {0: 1}
    for w in weights:
        w = int(w)
        nxt = {}
        for y, c in dist.items():
            for s in (y + w, y - w):
                nxt[s] = nxt.get(s, 0) + c
        dist = nxt
    return dist


def _ints(weights):
    if any(int(w) != w for w in weights):
        raise ValueError("integer weights only")
    ws = [int(w) for w in weights]
    if sum(w * w for w in ws) == 0:
        raise ValueError("all-zero vector cannot be normalized")
    return ws


def strict_fraction(weights):
    ws = _ints(weights)
    norm2 = sum(w * w for w in ws)
    hits = sum(c for y, c in sum_distribution(ws).items() if y > 0 and y * y > 2 * norm2)
    return Fraction(hits, 2 ** len(ws))


def inclusive_fraction(weights):
    ws = _ints(weights)
    norm2 = sum(w * w for w in ws)
    hits = sum(c for y, c in sum_distribution(ws).items() if y > 0 and y * y >= 2 * norm2)
    return Fraction(hits, 2 ** len(ws))


def violates_target(weights):
    return strict_fraction(weights) > Fraction(1, 8)


if __name__ == "__main__":
    w = [int(x) for x in sys.argv[1:]]
    print("weights", w, "strict", strict_fraction(w), "inclusive", inclusive_fraction(w),
          "violates", violates_target(w))
