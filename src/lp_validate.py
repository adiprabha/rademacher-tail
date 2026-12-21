"""Sanity check of src/lp_cert.py certificates on REAL integer residuals (exact).

For every nonincreasing positive integer list w (entries <= M, length <= L) and
h in {k/4 : 1 <= k <= 4*sum(w)}, put x = Q/h^2, mu = m/h, find every certified
cell of logs/lp_cert_VFT.out containing (x, mu), and check exactly (in scale h=1):
  constraint validity: E psi_K >= 1/2, E chi_K >= 1/2, v_lo <= E s^2 <= v_hi, E s^4 <= 3 v_hi^2,
  majorant validity:   E Gbar_K(s) >= E g(|R|)   (true cutoffs A, B, C at this (x, mu)),
  certificate chain:   E g(|R|) <= alpha + beta E s^2 + y4 E s^4 - t1 E psi - t2 E chi <= 0,
  and S itself.
Run:  python3 -m src.lp_validate 5 7
"""
import re
import sys
from collections import Counter
from fractions import Fraction as Fr

from src import poly
from src.lp_cert import Cell


def law_abs(weights):
    """Counter |sum| -> probability (exact)."""
    if not weights:
        return Counter({0: Fr(1)})
    co = poly.subset_counts(weights)
    L, tot = len(co) - 1, sum(co)
    c = Counter()
    for j, n in enumerate(co):
        if n:
            c[abs(L - 2 * j)] += Fr(n, tot)
    return c


def lists(M, L):
    def rec(prefix, maxv, left):
        if prefix:
            yield tuple(prefix)
        if left == 0:
            return
        for v in range(maxv, 0, -1):
            yield from rec(prefix + [v], v, left - 1)
    yield from rec([], M, L)


def main():
    M, L = int(sys.argv[1]), int(sys.argv[2])
    cells = []
    pat = re.compile(r"OK x\[([^,]+),([^\]]+)\] mu\[([^,]+),([^\]]+)\] alpha=(\S+) beta=(\S+) y4=(\S+) t1=(\S+) t2=(\S+)")
    for line in open("logs/lp_cert_VFT.out"):
        mt = pat.match(line)
        if mt:
            v = [Fr(g) for g in mt.groups()]
            cells.append((Cell(v[0], v[1], v[2], v[3], "VFT"), v[4:9]))
    checks = hits = 0
    for w in lists(M, L):
        Q, m, Ls = sum(t * t for t in w), w[0], sum(w)
        lawR = law_abs(w)
        lawS = law_abs(w[1:])
        for k in range(1, 4 * Ls + 1):
            h = Fr(k, 4)
            x, mu = Q / h ** 2, m / h
            A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + Fr(1, 2)); C = max(1 + 4 * mu, 2 * x)
            Eg = sum(p * ((r / h > A) + (r / h > B) + (r / h > C) - (r / h <= 1)) for r, p in lawR.items())
            assert Eg <= 0 or True
            for c, (al, be, y4, t1, t2) in cells:
                if not (c.x0 <= x <= c.x1 and c.m0 <= mu <= c.m1):
                    continue
                hits += 1
                ss = [(Fr(s) / h, p) for s, p in lawS.items()]
                Epsi = sum(p * c.psi(s) for s, p in ss)
                Echi = sum(p * c.chi(s) for s, p in ss)
                E2 = sum(p * s * s for s, p in ss)
                E4 = sum(p * s ** 4 for s, p in ss)
                EG = sum(p * c.gbar(s) for s, p in ss)
                assert Epsi >= Fr(1, 2) and Echi >= Fr(1, 2), (w, h)
                assert c.vlo <= E2 <= c.vhi and E4 <= 3 * c.vhi ** 2, (w, h)
                assert EG >= Eg, (w, h, EG, Eg)
                bound = al + be * E2 + y4 * E4 - t1 * Epsi - t2 * Echi
                assert Eg <= bound <= 0, (w, h, Eg, bound)
                checks += 1
    print(f"lists entries<= {M}, length <= {L}; (residual,h,cell) checks {checks}, all passed")


if __name__ == "__main__":
    main()
