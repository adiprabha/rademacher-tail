"""Computation (3): exact test of sufficient condition S on integer residuals.

Residual R = sum w_i eps_i (positive integer weights w), Q = sum w_i^2,
m = max w_i, L = sum w_i, H(x) = Pr(|R| > x), p(h) = Pr(|R| <= h).

  (S)  p(h) >= H(A) + H(B) + H(C)   for every real h > 0, where
       A = max(h + 2m, Q/h),  B = max(h + 2m, Q/h + h/2),  C = max(h + 4m, 2Q/h).

|R| is an integer with the parity of L, so p is constant on the cells
[0, s0), [s0, s0+2), ... (s0 = 2 if L even, 1 if L odd).  On a cell [l, r):
  * p(h) >= p(l)                                (p nondecreasing)
  * A >= max(l + 2m, Q/r)                       (increasing term at l, decreasing at r)
  * B >= max(l + 2m, min_{[l,r]} (Q/h + h/2))   (minimum at sqrt(2Q) clamped to [l, r])
  * C >= max(l + 4m, 2Q/r)
and H(x) = G[floor(x)] with G[k] = #{|R| > k} (strict tail via integer floor;
floor(sqrt(2Q)) = isqrt(2Q)).  H is nonincreasing, so
    p(l) >= G[..] + G[..] + G[..]   implies S on the whole cell   (PASS).
A cell that does not pass is bisected (same bounds on sub-cells) and S is
evaluated EXACTLY at the rational endpoints/midpoints; an exact violation
is an S-FAIL with an explicit rational h.  Cells still undecided at the
depth limit are UNRESOLVED.  For h >= L: p = 1 and A > L, so S is trivial.

All arithmetic is exact (ints / Fractions).

Run:  python3 -m src.s_test --max-step 8 --max-len 14 --workers 2
"""
import argparse
import hashlib
import heapq
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt

from src import poly


class Residual:
    def __init__(self, weights):
        self.w = tuple(int(x) for x in weights)
        self.Q = sum(x * x for x in self.w)
        self.m = max(self.w) if self.w else 0
        self.L = sum(self.w)
        coeffs = poly.subset_counts(self.w)          # subset weight j -> R = L - 2j
        self.total = sum(coeffs)
        absc = [0] * (self.L + 1)
        for j, c in enumerate(coeffs):
            absc[abs(self.L - 2 * j)] += c
        # G[k] = #{|R| > k} for k = 0..L  (G[L] = 0)
        self.G = [0] * (self.L + 1)
        run = 0
        for v in range(self.L, 0, -1):
            self.G[v - 1] = run + absc[v]
            run += absc[v]

    def tail(self, k):
        """#{|R| > k} for an integer k >= 0."""
        return self.G[k] if k < self.L else 0

    def tail_at(self, x):
        """#{|R| > x} for a rational x >= 0."""
        return self.tail(x.numerator // x.denominator)

    def p_count(self, h):
        """#{|R| <= h} for a rational h >= 0."""
        return self.total - self.tail(h.numerator // h.denominator)

    # ---- exact evaluation of S at one rational h > 0 -----------------------
    def s_slack_at(self, h):
        Q, m = self.Q, self.m
        a = max(h + 2 * m, F(Q) / h)
        b = max(h + 2 * m, F(Q) / h + h / 2)
        c = max(h + 4 * m, 2 * F(Q) / h)
        return self.p_count(h) - self.tail_at(a) - self.tail_at(b) - self.tail_at(c)

    # ---- conservative bound on a cell [l, r), 0 <= l < r, rationals ---------
    def cell_slack(self, l, r):
        Q, m = self.Q, self.m
        fl = l.numerator // l.denominator
        qr = (Q * r.denominator) // r.numerator                  # floor(Q/r)
        fa = max(fl + 2 * m, qr)
        if 2 * Q >= r * r:                                       # sqrt(2Q) >= r
            x = F(Q) / r + r / 2
            fmin = x.numerator // x.denominator
        elif l > 0 and 2 * Q <= l * l:                           # sqrt(2Q) <= l
            x = F(Q) / l + l / 2
            fmin = x.numerator // x.denominator
        else:
            fmin = isqrt(2 * Q)                                  # floor(sqrt(2Q))
        fb = max(fl + 2 * m, fmin)
        fc = max(fl + 4 * m, (2 * Q * r.denominator) // r.numerator)
        return (self.total - self.tail(fl)) - self.tail(fa) - self.tail(fb) - self.tail(fc)

    def cells(self):
        if self.L == 0:
            return
        s0 = 2 if self.L % 2 == 0 else 1
        yield F(0), F(s0)
        s = s0
        while s < self.L:
            yield F(s), F(s + 2)
            s += 2

    def check_cell(self, l, r, depth=20):
        """('PASS', slack) | ('FAIL', h, slack) | ('UNRESOLVED', l, r).

        slack for PASS is the conservative cell slack (in sign patterns).
        """
        slack = self.cell_slack(l, r)
        if slack >= 0:
            return ("PASS", slack)
        mid = (l + r) / 2
        for h in ((l, mid) if l > 0 else (mid,)):
            sl = self.s_slack_at(h)
            if sl < 0:
                return ("FAIL", h, sl)
        if depth == 0:
            return ("UNRESOLVED", l, r)
        worst = None
        for lo, hi in ((l, mid), (mid, r)):
            res = self.check_cell(lo, hi, depth - 1)
            if res[0] != "PASS":
                return res
            worst = res[1] if worst is None else min(worst, res[1])
        return ("PASS", worst)


def sorted_lists(max_step, max_len, min_len=1):
    for n in range(min_len, max_len + 1):
        for combo in combinations_with_replacement(range(max_step, 0, -1), n):
            yield combo


def scan_chunk(args):
    max_step, length, first = args
    out = {"lists": 0, "cells": 0, "refined": 0, "fails": [], "unresolved": [], "tight": 0, "trivial": 0,
           "worst": [], "digest": hashlib.sha256()}
    worst = []                                       # heap of (-relslack, w, l)
    for rest in combinations_with_replacement(range(first, 0, -1), length - 1):
        w = (first,) + rest
        res = Residual(w)
        out["lists"] += 1
        for l, r in res.cells():
            out["cells"] += 1
            first_try = res.cell_slack(l, r)
            if first_try >= 0:
                result = ("PASS", first_try)
            else:
                out["refined"] += 1
                result = res.check_cell(l, r)
            if result[0] == "FAIL":
                out["fails"].append((w, str(result[1]), result[2], res.total))
            elif result[0] == "UNRESOLVED":
                out["unresolved"].append((w, str(result[1]), str(result[2])))
            else:
                slack = result[1]
                p_l = res.p_count(l)
                if slack == p_l:                    # all three tails vanish: trivial cell
                    out["trivial"] += 1
                    out["digest"].update(("%s|%s|%s\n" % (w, l, result[0])).encode())
                    continue
                if slack == 0:
                    out["tight"] += 1
                rel = F(slack, res.total)
                item = (-rel, w, int(l))
                if len(worst) < 15:
                    heapq.heappush(worst, item)
                elif item > worst[0]:
                    heapq.heapreplace(worst, item)
            out["digest"].update(("%s|%s|%s\n" % (w, l, result[0])).encode())
    out["worst"] = sorted(((-neg, w, l) for neg, w, l in worst))
    out["digest"] = out["digest"].hexdigest()
    return out


def scan(max_step, max_len, min_len=1, workers=1):
    jobs = [(max_step, n, first) for n in range(min_len, max_len + 1)
            for first in range(1, max_step + 1)]
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers) as pool:
            results = pool.map(scan_chunk, jobs, chunksize=1)
    else:
        results = [scan_chunk(j) for j in jobs]
    tot = {"lists": 0, "cells": 0, "refined": 0, "tight": 0, "trivial": 0, "fails": [], "unresolved": [], "worst": []}
    h = hashlib.sha256()
    for res in results:
        for key in ("lists", "cells", "refined", "tight", "trivial"):
            tot[key] += res[key]
        tot["fails"].extend(res["fails"])
        tot["unresolved"].extend(res["unresolved"])
        tot["worst"].extend(res["worst"])
        h.update(res["digest"].encode())
    tot["worst"] = sorted(tot["worst"])[:40]
    tot["digest"] = h.hexdigest()
    return tot


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-step", type=int, default=6)
    ap.add_argument("--max-len", type=int, default=10)
    ap.add_argument("--min-len", type=int, default=1)
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args()
    t = scan(a.max_step, a.max_len, a.min_len, a.workers)
    print("residual lists: %d  cells: %d  trivial cells (all three tails zero): %d  "
          "cells needing refinement: %d  zero-slack nontrivial cells: %d"
          % (t["lists"], t["cells"], t["trivial"], t["refined"], t["tight"]))
    print("S-FAIL (exact rational witness h): %d" % len(t["fails"]))
    for w, h, sl, total in sorted(t["fails"], key=lambda x: (len(x[0]), x[0]))[:60]:
        print("  FAIL w=%s h=%s slack=%d/%d" % (list(w), h, sl, total))
    print("UNRESOLVED cells: %d" % len(t["unresolved"]))
    for w, l, r in t["unresolved"][:40]:
        print("  UNRESOLVED w=%s cell=[%s,%s)" % (list(w), l, r))
    print("smallest conservative slacks among passing NONTRIVIAL cells (slack/2^k, w, cell start):")
    for rel, w, l in t["worst"][:25]:
        print("  %s  w=%s  l=%d" % (rel, list(w), l))
    print("digest:", t["digest"])
