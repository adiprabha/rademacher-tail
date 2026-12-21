"""Disproof search harness (fixture 6).

For an integer weight list w of length n let k = floor(2^n/8) + 1 and let y_k
be the k-th largest signed sum (with multiplicity).  More than 2^n/8 sign
patterns have sum >= y_k, so   y_k / |w| > sqrt 2   (exactly: y_k > 0 and
y_k^2 > 2*sum w_i^2)   is a disproof of TARGET.md, and conversely any integer
counterexample is detected this way.

Run:  python3 -m src.search --max-step 4 --max-len 10
"""
import argparse
import hashlib
from fractions import Fraction
from itertools import combinations_with_replacement

from src import poly


def margin(weights):
    """(y_k, 2*sum w^2, is_disproof) with k = floor(2^n/8)+1, exact ints."""
    n = len(weights)
    k = (2 ** n) // 8 + 1
    y = poly.kth_largest_sum([abs(int(w)) for w in weights], k)
    bound = 2 * sum(int(w) ** 2 for w in weights)
    return y, bound, (y > 0 and y * y > bound)


def ratio_sq(weights):
    """(y_k/|w|)^2 as an exact Fraction, signed by y_k; disproof iff > 2."""
    y, bound, _ = margin(weights)
    return Fraction((1 if y >= 0 else -1) * y * y * 2, bound)


def sorted_lists(max_step, max_len, min_len=1):
    """All nonincreasing positive integer lists, entries 1..max_step."""
    for n in range(min_len, max_len + 1):
        for combo in combinations_with_replacement(range(max_step, 0, -1), n):
            yield combo


def scan(max_step, max_len, min_len=1):
    """Scan the range; return (count, hits, best_ratio_sq, best_list, digest)."""
    h = hashlib.sha256()
    count, hits = 0, []
    best, best_w = None, None
    for w in sorted_lists(max_step, max_len, min_len):
        y, bound, bad = margin(w)
        count += 1
        h.update(("%s:%d:%d\n" % (",".join(map(str, w)), y, bound)).encode())
        if bad:
            hits.append(w)
        r = Fraction((1 if y >= 0 else -1) * y * y * 2, bound)
        if best is None or r > best:
            best, best_w = r, w
    return count, hits, best, best_w, h.hexdigest()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-step", type=int, default=4)
    ap.add_argument("--max-len", type=int, default=10)
    ap.add_argument("--min-len", type=int, default=1)
    a = ap.parse_args()
    count, hits, best, best_w, digest = scan(a.max_step, a.max_len, a.min_len)
    print("lists scanned:", count)
    print("disproofs:", hits)
    print("largest (y_k/|w|)^2 = %s at %s (disproof iff > 2)" % (best, list(best_w)))
    print("table sha256:", digest)
