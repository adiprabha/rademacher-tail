"""Independent re-verification of shortlisted lists.
n <= 22: src.enum.hit_counts (direct sign enumeration, repo code independent of poly).
larger : cons_lib.count_dist (dict DP on the signed sum) vs cons_lib.count_blocks.
Prints list, strict count by each method, 8c - 2^n."""
from src import cons_lib as L
from src import enum as sign_enum
from src import search

SHORT = [
    ([1, 1, 1], None), ([4, 4] + [1] * 7, None), ([5, 5, 2] + [1] * 5, None),
    ([8, 8] + [1] * 15, None), ([10, 10, 2] + [1] * 13, None), ([12, 12, 3, 2] + [1] * 10, None),
    ([12, 11, 2] + [1] * 17, None), ([20, 19] + [1] * 19, None),
    ([361, 299, 32, 32, 32, 31, 31, 30, 30, 29, 29, 29, 28], None),
    ([132, 110, 11, 11, 11, 11, 11, 10, 10, 10, 10, 10, 10], None),
    ([12, 12, 12] + [1] * 8, None), ([10, 10, 10] + [1] * 7, None), ([8, 8, 8] + [1] * 6, None),
    ([35933, 35930, 17, 16], None), ([16508, 16506, 23, 22, 14, 14, 1, 1], None),
]
BIG = [  # block lists beyond direct enumeration
    [(60, 2), (1, 119)], [(60, 2), (1, 121)], [(60, 2), (1, 81)], [(20, 1), (19, 1), (1, 37)],
    [(20, 1), (19, 1), (1, 39)], [(12, 1), (11, 1), (2, 1), (1, 17)], [(12, 1), (11, 1), (2, 1), (1, 19)],
]


def main():
    for w, _ in SHORT:
        n = len(w)
        if n <= 22:
            s, inc, tot = sign_enum.hit_counts(w)
        else:
            s = None
        c1 = L.count_np(w)
        y, b, bad = search.margin(w)
        print("n=%d w=%s enum=%s np=%d 8c-2^n=%d margin_disproof=%s" % (n, w, s, c1, L.excess(c1, n), bad))
        assert s is None or s == c1
    for bl in BIG:
        c, n = L.count_blocks(bl)
        d = L.count_dist(L.expand(bl))
        print("blocks=%s n=%d blocks=%d dist=%d 8c-2^n=%d" % (bl, n, c, d, L.excess(c, n)))
        assert c == d


if __name__ == "__main__":
    main()
