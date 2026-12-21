"""Auditor R4-G3a, Stage 3: independent re-verification of the Section 6 certificates.

Written from the TEXT of memos/external_round4.md (lines 415-552). Nothing is imported from src/ext_round4;
only the coefficient DATA (the CERTS list) is parsed out of the two scripts with ast.literal_eval.
The traversal order of the bisection tree (which the text does not specify) is taken from the scripts
(stack order, split rule); everything else is recomputed:

  * thresholds, c, skip rule                               (text 6.1 / 6.2)
  * x_i = cos(omega t_i) rounded up to the 10^-6 grid       (own 1e-40 enclosures, src.r4G3a_iv)
  * P >= step function on [-1,1]                            (own method: exact STURM root count, not Bernstein)
  * enclosures of phi(j omega), all rows of 6.2             (own formulas from the text, own interval code)
  * final bound <= 1

    python3 -m src.r4G3a_verify 61      # conditional.py           (omega 7/10)
    python3 -m src.r4G3a_verify 62      # conditional_extension.py (omega 151/200)
"""
import ast
import sys
import time
from fractions import Fraction as F

from src.r4G3a_iv import PI_LO, PI_HI, dn, up, sqrt_iv, cos_pt, cos_iv, exp_neg

DEG = 15
HH = 10 ** 9


def load_certs(path):
    src = open(path).read()
    i = src.index("CERTS = [")
    j = src.index("\n]\n", i)
    certs = ast.literal_eval(src[i + len("CERTS = "): j + 2])
    return certs


# ------------------------------------------------------------------ regions (text 6.1 / 6.2)
def cbound(l, p):
    return (1 / l + l * ((1 - p) ** 2 / 2 - 1)) / 2


def setup61(l, u, p, q, far):
    c0 = F(3, 10) if far else min(F(3, 10), cbound(l, p))
    if c0 <= 0:
        return None
    c = F(-((-c0.numerator * 1000) // c0.denominator), 1000)
    c = max(c, F(1, 5))
    z = max(l, 1 / u + l * (1 - q) ** 2 / 2)
    y = max(z + 2 * l * p, 1 / u + l * (1 + p) ** 2 / 2)
    w = max(y, 2 / u + l * p * p)
    return c, (l, z, y, w)


def setup62(l, u, p, q, far):
    c0 = F(347, 1000) if far else min(F(347, 1000), cbound(l, p))
    if c0 <= F(3, 10):
        return None
    c = min(F(i, 1000) for i in (310, 320, 330, 340, 347) if F(i, 1000) >= c0)
    z = max(l + F(3, 5), 1 / u + l * (1 - q) ** 2 / 2)
    y = max(z + 2 * l * p, 1 / u + l * (1 + p) ** 2 / 2)
    w = max(y + F(3, 5), 2 / u + l * p * p)
    return c, (l, z, y, w)


def walk(certs, s0, setup):
    """Own traversal. Returns (certified leaves, skipped leaves). Checks exact coverage by measure."""
    leaves, skipped = [], []
    i = 0
    todo = [(s0, F(2), F(0), F(1), False), (s0, F(2), F(1), F(1), True)]
    while todo:
        l, u, p, q, far = todo.pop()
        st = setup(l, u, p, q, far)
        if st is None:
            skipped.append((l, u, p, q, far))
            continue
        C = certs[i]
        i += 1
        if C is not None:
            assert isinstance(C, list) and len(C) == DEG + 1 and all(type(a) is int for a in C)
            leaves.append(((l, u, p, q, far), st, C))
            continue
        assert max(u - l, q - p) > 0
        if (u - l) * 2 >= q - p:
            m = (l + u) / 2
            todo.extend([(l, m, p, q, far), (m, u, p, q, far)])
        else:
            m = (p + q) / 2
            todo.extend([(l, u, p, m, far), (l, u, m, q, far)])
    assert i == len(certs), "list not consumed"
    area = sum((u - l) * (q - p) for (l, u, p, q, far) in [x[0] for x in leaves] + skipped if not far)
    length = sum((u - l) for (l, u, p, q, far) in [x[0] for x in leaves] + skipped if far)
    assert area == (2 - s0) * 1 and length == (2 - s0), (area, length)
    return leaves, skipped


# ------------------------------------------------------------------ polynomial >= step, by Sturm
def cheb_to_power(C):
    T0 = [1] + [0] * DEG
    T1 = [0, 1] + [0] * (DEG - 1)
    T = [T0, T1]
    for j in range(2, DEG + 1):
        T.append([(2 * T[-1][i - 1] if i else 0) - T[-2][i] for i in range(DEG + 1)])
    return [sum(C[j] * T[j][i] for j in range(DEG + 1)) for i in range(DEG + 1)]


def ptrim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def peval(p, x):
    r = F(0)
    for a in reversed(p):
        r = r * x + a
    return r


def pderiv(p):
    return [i * p[i] for i in range(1, len(p))]


def prem(a, b):
    """remainder of a mod b over Q (lists low->high, exact Fractions)."""
    a = [F(x) for x in a]
    b = [F(x) for x in b]
    while len(a) >= len(b) and a:
        f = a[-1] / b[-1]
        sh = len(a) - len(b)
        for i in range(len(b)):
            a[i + sh] -= f * b[i]
        assert a[-1] == 0
        a = ptrim(a)
    return a


def primitive(p):
    """scale by a positive rational to small integers (keeps signs)."""
    from math import gcd
    den = 1
    for x in p:
        den = den * x.denominator // gcd(den, x.denominator)
    ints = [int(x * den) for x in p]
    g = 0
    for x in ints:
        g = gcd(g, abs(x))
    return [F(x // g) for x in ints] if g else p


def sturm_chain(p):
    p0 = ptrim([F(x) for x in p])
    p1 = ptrim([F(x) for x in pderiv(p0)])
    chain = [primitive(p0), primitive(p1)]
    while True:
        r = prem(chain[-2], chain[-1])
        r = ptrim(r)
        if not r:
            break
        chain.append(primitive([-x for x in r]))
    return chain


def variations(chain, x):
    s = [peval(p, x) for p in chain]
    s = [v for v in s if v != 0]
    return sum(1 for a, b in zip(s, s[1:]) if (a > 0) != (b > 0))


def positive_on(p, a, b):
    """True iff polynomial p (ints, low->high) is > 0 on [a,b]; rigorous (Sturm). Also returns min of endpoint values."""
    va, vb = peval(p, a), peval(p, b)
    if va <= 0 or vb <= 0:
        return False, min(va, vb)
    ch = sturm_chain(p)
    nroots = variations(ch, a) - variations(ch, b)
    return nroots == 0, min(va, vb)


def check_poly(C, xs):
    """P = 1e-9 sum C_j T_j >= sum_i 1{x <= x_i} on [-1,1]; xs descending rationals in (-1,1)."""
    P = cheb_to_power(C)
    cuts = [F(1)] + list(xs) + [F(-1)]
    assert all(a >= b for a, b in zip(cuts, cuts[1:])) and cuts[1] < 1 and cuts[-2] > -1
    worst = None
    for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
        if a == b:
            continue
        Qp = [P[0] - j * HH] + P[1:]
        okk, m = positive_on(Qp, b, a)
        if not okk:
            return False, (j, float(b), float(a), float(m) / HH)
        worst = m if worst is None else min(worst, m)
    return True, float(worst) / HH


# ------------------------------------------------------------------ characteristic-function enclosures
def low_enclosure(t, c):
    assert 2 * t * c < PI_LO
    m = int(1 / (c * c))
    rem = 1 - m * c * c
    assert 0 <= rem < c * c or (rem == 0)
    a = max(F(0), cos_pt(t * c)[0])
    b = max(F(0), cos_pt(t * sqrt_iv(rem)[1])[0])
    return dn(a ** m * b), exp_neg(t * t / 2)[1]


def Bup(t, q, U):
    e = (t * t + q * PI_LO ** 2 - 2 * PI_HI * t * U) / 2
    if e <= 0:
        return F(1)
    return exp_neg(e)[1]


def rows61(omega, c):
    row = []
    for j in range(DEG + 1):
        t = omega * j
        if j == 0:
            row.append((F(1), F(1)))
        elif 2 * t * c < PI_LO:
            row.append(low_enclosure(t, c))
        else:
            assert 2 * t * c < 3 * PI_LO
            Bs = [Bup(t, k, min(k * c, sqrt_iv(F(k))[1])) for k in range(0, 45)]     # k <= 44 (own proof)
            row.append((-max(Bs[1::2]), max(Bs[0::2])))
    return [row]


def U_first(q, c, dlo):
    if q > 16:
        v = sqrt_iv(F(q))[1]
    else:
        v = max(sqrt_iv(F(q))[1] - F(35, 1000), sqrt_iv(q * (1 - dlo * dlo))[1])
    return min(q * c, v)


def first_row_high(t, c, dlo, qmax=52):
    Bs = [Bup(t, q, U_first(q, c, dlo)) for q in range(0, qmax + 1)]
    return Bs


def rows62(omega, c, stats=None):
    tmax = DEG * omega
    dlo, dhi = PI_LO / (2 * tmax), PI_HI / (2 * tmax)
    assert 2 * tmax * c < 3 * PI_LO
    # first row
    first = []
    highB = {}
    for j in range(DEG + 1):
        t = omega * j
        if j == 0:
            first.append((F(1), F(1)))
        elif 2 * t * c < PI_LO:
            first.append(low_enclosure(t, c))
        else:
            Bs = first_row_high(t, c, dlo)
            highB[j] = Bs
            first.append((-max(Bs[1::2]), max(Bs[0::2])))
    rows = [first]
    labels = [("first", None, None)]
    for k in range(1, 17):
        slo, shi = sqrt_iv(F(k))
        for f in range(35):
            S = slo - F(f + 1, 1000)
            T = min(k * c, shi - F(f, 1000))
            if S > T:
                continue
            G = sqrt_iv(1 - S * S / k)[1]
            m0 = max(S / k - G, dlo)
            m1 = min(T / k + G, c)
            gO = min(G, dhi)
            Vmax = 1 - S * S / k
            Vmin = max(F(0), 1 - T * T / k)
            row = [(F(1), F(1))]
            for j in range(1, DEG + 1):
                t = omega * j
                lobe = None
                if 2 * t * m1 < PI_LO:
                    lobe = 0
                elif 2 * t * m0 > PI_HI and 2 * t * m1 < 3 * PI_LO:
                    lobe = 1
                b = F(0)
                if lobe is not None and 2 * t * gO < PI_LO and m0 <= m1:
                    e1 = cos_pt(t * m0)
                    e2 = cos_pt(t * m1)
                    if lobe == 0:
                        bI = min(e1[0], e2[0])
                    else:
                        bI = min(-e1[1], -e2[1])
                    b = min(bI, cos_pt(t * gO)[0])
                if b > 0:
                    cm = cos_iv(t * S / k, t * T / k)
                    if lobe == 0:
                        alo, ahi = cm[0], cm[1]
                    else:
                        alo, ahi = -cm[1], -cm[0]
                    assert alo > 0
                    lower = dn(alo ** k * exp_neg(t * t * Vmax / (2 * b * b))[0])
                    upper = up(min(ahi, F(1)) ** k * exp_neg(t * t * Vmin / 2)[1])
                    if lobe == 1 and k % 2 == 1:
                        row.append((-upper, -lower))
                    else:
                        row.append((lower, upper))
                    if stats is not None:
                        stats["single"] = stats.get("single", 0) + 1
                elif 2 * t * c < PI_LO:
                    lo = low_enclosure(t, c)[0]
                    hi = up(cos_pt(t * S / k)[1] ** k * exp_neg(t * t * (1 - S * S / k) / 2)[1])
                    row.append((lo, hi))
                    if stats is not None:
                        stats["lowfb"] = stats.get("lowfb", 0) + 1
                else:
                    Bs = list(highB[j][:k])                 # first row's rule for q < k
                    Bs.append(Bup(t, k, T))                 # q = k with U = T
                    odd = [x for q, x in enumerate(Bs) if q % 2 == 1]
                    even = [x for q, x in enumerate(Bs) if q % 2 == 0]
                    row.append((-max(odd) if odd else F(0), max(even)))
                    if stats is not None:
                        stats["highfb"] = stats.get("highfb", 0) + 1
            rows.append(row)
            labels.append((k, f, (S, T)))
    return rows, labels


def region_bound(C, rows, t4, omega):
    best = None
    arg = None
    for idx, row in enumerate(rows):
        v = sum(Cj * (lo if Cj < 0 else hi) for Cj, (lo, hi) in zip(C, row))
        if best is None or v > best:
            best, arg = v, idx
    alias = sum(2 * exp_neg((2 * PI_LO / omega - t) ** 2 / 2)[1] for t in t4)
    return F(best, HH) + alias, arg, alias


def main():
    which = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    t0 = time.time()
    if which == "61":
        path, omega, s0, setup = "src/ext_round4/conditional.py", F(7, 10), F(3, 10), setup61
    else:
        path, omega, s0, setup = "src/ext_round4/conditional_extension.py", F(151, 200), F(7, 20), setup62
    certs = load_certs(path)
    leaves, skipped = walk(certs, s0, setup)
    print("script", path, "entries", len(certs), "certified leaves", len(leaves), "skipped (no vector) leaves", len(skipped))
    print("coverage by exact measure: rectangle [%s,2]x[0,1] and line [%s,2] fully tiled by leaves" % (s0, s0))
    print("line leaves:", sum(1 for x in leaves if x[0][4]), " rectangle leaves:", sum(1 for x in leaves if not x[0][4]))
    cs = sorted(set(st[0] for _, st, _ in leaves))
    print("distinct c:", [str(c) for c in cs])
    rowcache = {}
    for c in cs:
        if which == "61":
            rowcache[c] = (rows61(omega, c), [("only", None, None)])
        else:
            st = {}
            rowcache[c] = rows62(omega, c, st)
            print("  c=%s rows=%d  (row,j) cells: %s  [%.0fs]" % (c, len(rowcache[c][0]), st, time.time() - t0), flush=True)
    worst = None
    npoly = 0
    nfail = 0
    for n, (reg, (c, th), C) in enumerate(leaves):
        if limit is not None and n >= limit:
            break
        t4 = [min(t, F(4)) for t in th]
        assert t4 == sorted(t4)
        xs = []
        for t in t4:
            ch = cos_pt(omega * t)[1]
            xs.append(F(-((-ch.numerator * 10 ** 6) // ch.denominator), 10 ** 6))
        okp, info = check_poly(C, xs)
        rows, labels = rowcache[c]
        bound, arg, alias = region_bound(C, rows, t4, omega)
        okb = bound <= 1
        npoly += 1
        if worst is None or bound > worst[0]:
            worst = (bound, reg, c, labels[arg])
        if not (okp and okb):
            nfail += 1
            print("FAIL region", [str(x) for x in reg[:4]], reg[4], "c", c, "poly", okp, info, "bound", float(bound))
        elif n % 10 == 0 or which == "61" and False:
            print("  ok region #%d s[%s,%s] r[%s,%s]%s c=%s  min(P-step) at cut endpoints=%.3e  bound=1-%.3e  alias=%.2e  worst row=%s"
                  % (n, reg[0], reg[1], reg[2], reg[3], " LINE" if reg[4] else "", c, info, float(1 - bound), float(alias),
                     labels[arg][:2]), flush=True)
    print("regions re-verified:", npoly, "of", len(leaves))
    print("largest own upper bound: %s = 1 - %.6e  at region %s c=%s row=%s" % (
        dn(worst[0]), float(1 - worst[0]), [str(x) for x in worst[1][:4]], worst[2], worst[3][:2]))
    # skipped leaves: no admissible vector there
    for (l, u, p, q, far) in skipped:
        assert not far
        if which == "61":
            assert cbound(l, p) <= 0
        else:
            assert cbound(l, p) <= F(3, 10)
    print("skipped leaves all satisfy the text's emptiness criterion (c-bound <= %s)" % ("0" if which == "61" else "3/10"))
    print("wall %.1fs" % (time.time() - t0))
    print("RESULT", "ALL %d REGIONS OK (own Sturm test of P >= step, own enclosures, bound <= 1)" % npoly if nfail == 0 else "FAILURES: %d" % nfail)


if __name__ == "__main__":
    main()
