"""Auditor R4-G1b, Stage 1 (blind): exact attack on the joint-counting caps G1.7 (a)-(d).

Written from memos/packet_round4.md sections 0 and G1 only (before reading the external document).
Exact rational arithmetic (fractions.Fraction); every comparison is exact.

Admissible configuration (scaled units, n = 0):
    p = (a, b, r_1..r_m),  a >= b >= r_1 >= ... >= r_m >= 0,  r_1 <= 1,
    T = 1 + a + b,  T^2 = 2(|p|^2 + w),  w = Var X >= 0.
Generation: pick r's, b >= r_1, d >= 0 rational; U = 1 + 2b - (d-1)^2/2; w = U - sum r^2; accept iff w >= 0.
Score of sign row eta: u = eta.p - T.  For y >= 0: count = #{u + y > 0} + #{u - y > 0} over the group.

    python3 -m src.r4G1b_caps <seed> <trials>
Modes exercised per trial: admissible (must respect the cap) and three negative controls
(drop the step cap r_1 <= 1 / drop T = 1+a+b but keep T = sqrt2*|p| (rational instances) / uniform weights),
to see which hypotheses each cap actually needs.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr


def groups():
    g = {}
    # (a) m=3: a positive, exactly one minus among (b, r1, r2, r3)
    rows = []
    for k in range(1, 5):
        e = [1] * 5
        e[k] = -1
        rows.append(tuple(e))
    g['a'] = (3, rows, 5)
    # (b) m=4: single minus among first four positions (a,b,r1,r2), or minuses exactly at (r3,r4)
    rows = []
    for k in range(4):
        e = [1] * 6
        e[k] = -1
        rows.append(tuple(e))
    rows.append((1, 1, 1, 1, -1, -1))
    g['b'] = (4, rows, 9)
    # (c) m=6: exactly two minuses among the eight positions
    rows = []
    for i, j in itertools.combinations(range(8), 2):
        e = [1] * 8
        e[i] = e[j] = -1
        rows.append(tuple(e))
    g['c'] = (6, rows, 42)
    # (d) m=8: a positive, exactly three minuses among the other nine
    rows = []
    for tr in itertools.combinations(range(1, 10), 3):
        e = [1] * 10
        for k in tr:
            e[k] = -1
        rows.append(tuple(e))
    g['d'] = (8, rows, 112)
    return g


def count_at(us, y):
    return sum(1 for u in us if u + y > 0) + sum(1 for u in us if u - y > 0)


def max_count(us):
    """exact maximum over y >= 0 of the joint count; count is piecewise constant with breaks at |u|."""
    pts = sorted(set([Fr(0)] + [abs(u) for u in us]))
    cand = set(pts)
    for i in range(len(pts) - 1):
        cand.add((pts[i] + pts[i + 1]) / 2)
    cand.add(pts[-1] + 1)
    best = (-1, None)
    for y in cand:
        c = count_at(us, y)
        if c > best[0]:
            best = (c, y)
    return best


def rnd_frac(rng, lo, hi, den):
    """random rational in [lo,hi] with denominator den (endpoints have positive probability)."""
    lo_n = -(-lo * den // 1)
    hi_n = hi * den // 1
    lo_n, hi_n = int(lo_n), int(hi_n)
    if hi_n < lo_n:
        return Fr(lo)
    return Fr(rng.randint(lo_n, hi_n), den)


def gen_admissible(rng, m, step_cap=True):
    """returns (p, T, w) or None."""
    den = rng.choice([1, 2, 3, 4, 6, 8, 12, 16, 60, 256])
    style = rng.randrange(8)
    top = Fr(1) if step_cap else Fr(3)
    r = []
    cur = top if rng.random() < 0.35 else rnd_frac(rng, Fr(0), top, den)
    for i in range(m):
        if style == 0:      # all equal
            pass
        elif style == 1:    # generic decreasing
            cur = rnd_frac(rng, Fr(0), cur, den)
        elif style == 2:    # zeros padding at random point
            if rng.random() < 0.3:
                cur = Fr(0)
        elif style == 3:    # two-valued
            if rng.random() < 0.25:
                cur = rnd_frac(rng, Fr(0), cur, den)
        else:
            if rng.random() < 0.5:
                cur = rnd_frac(rng, Fr(0), cur, den)
        r.append(cur)
    r1 = r[0]
    bstyle = rng.randrange(4)
    if bstyle == 0:
        b = r1
    elif bstyle == 1:
        b = r1 + rnd_frac(rng, Fr(0), Fr(1, 2), den)
    else:
        b = r1 + rnd_frac(rng, Fr(0), Fr(6), den)
    dstyle = rng.randrange(5)
    if dstyle == 0:
        d = Fr(0)
    elif dstyle == 1:
        d = rnd_frac(rng, Fr(0), Fr(1), den)
    elif dstyle == 2:
        d = rnd_frac(rng, Fr(0), Fr(2), den)
    elif dstyle == 3:
        d = Fr(1)
    else:
        d = rnd_frac(rng, Fr(2), Fr(8), den)
    U = 1 + 2 * b - (d - 1) ** 2 / 2
    w = U - sum(x * x for x in r)
    if w < 0:
        return None
    if rng.random() < 0.0:
        pass
    a = b + d
    p = [a, b] + r
    T = 1 + a + b
    assert T * T == 2 * (sum(x * x for x in p) + w)
    return p, T, w


def gen_boundary(rng, m):
    """w = 0 exactly (X empty): choose r's and d, solve b from 1+2b = sum r^2 + (d-1)^2/2; need b >= r_1."""
    for _ in range(50):
        den = rng.choice([1, 2, 3, 4, 8, 16])
        r = sorted([rnd_frac(rng, Fr(0), Fr(1), den) for _ in range(m)], reverse=True)
        if rng.random() < 0.3:
            r = [Fr(1)] * rng.randint(1, m) + [Fr(0)] * m
            r = r[:m]
        d = rnd_frac(rng, Fr(0), Fr(6), den)
        b = (sum(x * x for x in r) + (d - 1) ** 2 / 2 - 1) / 2
        if b >= r[0]:
            a = b + d
            p = [a, b] + r
            T = 1 + a + b
            assert T * T == 2 * sum(x * x for x in p)
            return p, T, Fr(0)
    return None


def scores(rows, p, T):
    return [sum(e * x for e, x in zip(row, p)) - T for row in rows]


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    rng = random.Random(seed)
    g = groups()
    print("seed", seed, "trials", trials)
    for name in 'abcd':
        m, rows, cap = g[name]
        # check the claimed mean-vector norms
        if name == 'b':
            wts = [Fr(1, 6)] * 4 + [Fr(1, 3)]
        else:
            wts = [Fr(1, len(rows))] * len(rows)
        mean = [sum(w * row[k] for w, row in zip(wts, rows)) for k in range(m + 2)]
        n2 = sum(x * x for x in mean)
        uni = [Fr(sum(row[k] for row in rows), len(rows)) for k in range(m + 2)]
        print("group", name, "rows", len(rows), "cap", cap, "weighted mean norm^2 =", n2,
              "| uniform mean norm^2 =", sum(x * x for x in uni))
        nt = trials if name in 'ab' else max(200, trials // (20 if name == 'c' else 60))
        worst = (-1, None)
        nadm = 0
        viol = 0
        hist = {}
        for t in range(nt):
            cfg = gen_boundary(rng, m) if t % 5 == 0 else gen_admissible(rng, m)
            if cfg is None:
                continue
            p, T, w = cfg
            nadm += 1
            us = scores(rows, p, T)
            # G1.6 check: weighted mean of scores <= 0
            assert sum(wt * u for wt, u in zip(wts, us)) <= 0, ("G1.6 violated", p, T)
            c, y = max_count(us)
            hist[c] = hist.get(c, 0) + 1
            if c > worst[0]:
                worst = (c, (p, T, w, y))
            if c > cap:
                viol += 1
                print("  VIOLATION", name, c, [str(x) for x in p], str(T), str(w), str(y))
        print("  admissible configs:", nadm, "max joint count found:", worst[0], "cap:", cap,
              "violations:", viol)
        print("  count histogram:", sorted(hist.items()))
        if worst[1]:
            p, T, w, y = worst[1]
            print("  extremal example p =", [str(x) for x in p], "T =", T, "VarX =", w, "y =", y)
        # negative control 1: drop the step cap (r_1 up to 3), keep everything else
        viol = 0
        best = -1
        ex = None
        for t in range(nt):
            cfg = gen_admissible(rng, m, step_cap=False)
            if cfg is None:
                continue
            p, T, w = cfg
            us = scores(rows, p, T)
            c, y = max_count(us)
            if c > best:
                best, ex = c, (p, T, w, y)
            if c > cap:
                viol += 1
        print("  control (no step cap r_1<=1; ordering, T=1+a+b kept): max count", best, "violations", viol)
        if viol and ex:
            p, T, w, y = ex
            print("    example p =", [str(x) for x in p], "T =", T, "VarX =", w, "y =", y)
    # negative control 2 for (a): G1.6 alone (T = sqrt2|p|, no relation T = 1+a+b): a=b=2, r=(1,1,1): compare squares
    p = [Fr(2), Fr(2), Fr(1), Fr(1), Fr(1)]
    m, rows, cap = g['a']
    T2 = 2 * sum(x * x for x in p)
    wins = 0
    for row in rows:
        s = sum(e * x for e, x in zip(row, p))
        if s > 0 and s * s > T2:
            wins += 1
    print("control (a) with G1.6 alone, p=(2,2,1,1,1), T^2=2|p|^2 =", T2, ": rows with u>0 at y=0:", wins,
          "-> joint count at y=0 =", 2 * wins, "(cap 5)")
    print("done")


if __name__ == '__main__':
    main()
