"""Auditor R4-G1b: negative controls for src/r4G1b_check.py (shows the checker can fail and what is load-bearing).

    python3 -m src.r4G1b_ctrl <tree_all.out> <mod> <res>
Controls, each on the certificates with id % mod == res:
  nocap   : joint-counting caps removed (cap = number of wins possible)   -> counts how many certificates NEED the caps, per depth m
  cap-1   : caps lowered by one (5,9,42,112 -> 4,8,41,111)                 -> must all still pass (monotone sanity)
  tau-1   : every threshold lower bound decreased by 1/W                   -> weaker premises, expect failures
  Bplus   : B replaced by 2B (V* doubled)                                  -> expect failures
  Fpert   : piecewise-linear certificates with F_j doubled at one node     -> expect failures
"""
import sys
from fractions import Fraction as Fr

from src import r4G1b_check as ck


def run(path, mod, res):
    nodes, fs = ck.parse(path)
    items = []
    for nid, (par, act, ex, box) in nodes.items():
        if nid % mod != res:
            continue
        if act in ('DQ', 'DL'):
            items.append((box, ex[0], 1 if act == 'DQ' else 2, ex[1], ex[2], fs.get(nid)))
        elif act == 'PE' and ex[0] > 0:
            items.append((box, ex[0], ex[2] // 100, ex[2] % 100, ex[3], fs.get(-nid)))
    print("certificates in sample:", len(items))

    def tally(label, fn):
        cnt = {}
        for it in items:
            m = len(it[0][4])
            r = fn(it)
            cnt[(m, r)] = cnt.get((m, r), 0) + 1
        fails = sum(v for (m, r), v in cnt.items() if r == 'bad')
        print(label, "-> fail", fails, "of", len(items), "| per depth m (bad):",
              sorted((m, v) for (m, r), v in cnt.items() if r == 'bad'))

    base = lambda it: ck.check_cert(*it)
    tally("baseline", base)

    orig_caps = dict(ck.CAPS)
    ck.CAPS.update({3: 10 ** 6, 4: 10 ** 6, 6: 10 ** 6, 8: 10 ** 6})
    tally("nocap   ", base)
    ck.CAPS.update({3: 4, 4: 8, 6: 41, 8: 111})
    tally("cap-1   ", base)
    ck.CAPS.update(orig_caps)

    orig_bounds = ck.my_bounds

    def weak_bounds(box):
        mb = orig_bounds(box)
        mb['tau'] = tuple(t - Fr(1, ck.W) for t in mb['tau'])
        return mb
    ck.my_bounds = weak_bounds
    tally("tau-1/W ", base)
    ck.my_bounds = orig_bounds

    def bplus(it):
        box, cap, kind, J, tval, Frec = it
        mb = ck.my_bounds(box)
        N, M, B = ck.cert_params(mb, cap, J)
        H = ck.my_H(mb, J, N)
        if kind == 1:
            return 'ok' if ck.my_quadratic(H, N, 2 * B, tval) else 'bad'
        return 'ok' if ck.my_pl(H, N, M, 2 * B, Frec[5]) else 'bad'
    tally("B -> 2B ", bplus)

    def fpert(it):
        box, cap, kind, J, tval, Frec = it
        if kind == 1:
            return 'skip'
        mb = ck.my_bounds(box)
        N, M, B = ck.cert_params(mb, cap, J)
        H = ck.my_H(mb, J, N)
        F = list(Frec[5])
        j = max(1, N // 3)
        for i in range(j, N + 1):
            F[i] = F[i] * 2 + 1
        return 'ok' if ck.my_pl(H, N, M, B, F) else 'bad'
    tally("F pert  ", fpert)


if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
