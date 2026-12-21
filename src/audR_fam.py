"""Auditor R: independent exact check of Theorem F on the family (K1, K2, 1^k).

Written from the statement only (does not import src/fam_*.py).
Event: K1 e1 + K2 e2 + B > t, t = sqrt(2N), N = K1^2 + K2^2 + k.
Conditioning on (e1, e2) gives shifts c in {s, d, -d, -s}; with B = 2j - k
(j = number of +1 signs) the event B + c > t is, with m = isqrt(2N),
B + c >= m + 1 (pure integers; exact also when 2N is a square).
Pr <= 1/8  <=>  2 * sum_c #{patterns} <= 2^k.

    python3 -m src.audR_fam box
    python3 -m src.audR_fam wide K1MAX KMAX
    python3 -m src.audR_fam cover K1MAX
    python3 -m src.audR_fam region2 COUNT SEED
    python3 -m src.audR_fam phi
"""
import sys
import random
from fractions import Fraction
from math import isqrt, comb

_SUF = {}


def suffix(k):
    """suf[j] = sum_{i >= j} C(k, i), j = 0..k+1 (exact)."""
    if k in _SUF:
        return _SUF[k]
    row = [comb(k, i) for i in range(k + 1)]
    suf = [0] * (k + 2)
    acc = 0
    for i in range(k, -1, -1):
        acc += row[i]
        suf[i] = acc
    _SUF[k] = suf
    return suf


def count(K1, K2, k):
    """Return (numerator count over 4*2^k sample space, 2^k)."""
    s, d = K1 + K2, K1 - K2
    N2 = 2 * (K1 * K1 + K2 * K2 + k)
    m = isqrt(N2)
    suf = suffix(k)
    tot = 0
    for c in (s, d, -d, -s):
        # need 2j - k + c >= m + 1  ->  j >= ceil((m + 1 - c + k) / 2)
        num = m + 1 - c + k
        j0 = -((-num) // 2)
        if j0 < 0:
            j0 = 0
        if j0 <= k:
            tot += suf[j0]
    return tot, 1 << k


def regions(K1, K2, k):
    s, d = K1 + K2, K1 - K2
    N2 = 2 * (K1 * K1 + K2 * K2 + k)
    I = (k + d) ** 2 <= N2
    II = 25 * N2 >= (5 * s + 32) ** 2          # h >= 32/5
    return I, II


def claimed_eq(K1, K2, k):
    s, d = K1 + K2, K1 - K2
    return k % 2 == 1 and d * d + 2 * k <= 2 * s


def box():
    n = viol = eq = eqmis = 0
    best = Fraction(0)
    arg = None
    outside_IV = 0
    for K2 in range(1, 40):
        for K1 in range(K2, K2 + 40):
            for k in range(0, 541):
                n += 1
                tot, P = count(K1, K2, k)
                if 2 * tot > P:
                    viol += 1
                    print("VIOLATION", K1, K2, k)
                if 2 * tot == P:
                    eq += 1
                if (2 * tot == P) != claimed_eq(K1, K2, k):
                    eqmis += 1
                    print("EQ-MISMATCH", K1, K2, k, 2 * tot == P)
                if 2 * tot < P:
                    f = Fraction(tot, 4 * P)
                    if f > best:
                        best, arg = f, (K1, K2, k)
    print("box triples", n, "violations", viol, "equalities", eq,
          "eq-char mismatches", eqmis)
    print("max non-equality Pr", float(best), "at", arg)


def wide(K1max, kmax):
    n = viol = eq = eqmis = 0
    best = Fraction(0)
    arg = None
    for K1 in range(1, K1max + 1):
        for K2 in range(1, K1 + 1):
            for k in range(0, kmax + 1):
                n += 1
                tot, P = count(K1, K2, k)
                if 2 * tot > P:
                    viol += 1
                    print("VIOLATION", K1, K2, k)
                if 2 * tot == P:
                    eq += 1
                if (2 * tot == P) != claimed_eq(K1, K2, k):
                    eqmis += 1
                    print("EQ-MISMATCH", K1, K2, k, 2 * tot == P)
                if 2 * tot < P:
                    f = Fraction(tot, 4 * P)
                    if f > best:
                        best, arg = f, (K1, K2, k)
    print("wide K1<=%d k<=%d triples" % (K1max, kmax), n, "violations", viol,
          "equalities", eq, "eq-char mismatches", eqmis)
    print("max non-equality Pr", float(best), "at", arg)


def cover(K1max):
    """Classify every triple with K1<=K1max, k<=20*K1+2000 (exact int64 via numpy;
    all quantities < 2^40 here). K2>=40 triples are I/II/III by definition and
    are only counted; the real test is K2<=39 outside I and II => d<=39, k<=540."""
    import numpy as np
    n = 0
    c = {"I": 0, "II": 0, "III": 0, "IVbox": 0, "NONE": 0}
    for K1 in range(1, K1max + 1):
        ks = np.arange(0, 20 * K1 + 2001, dtype=np.int64)
        for K2 in range(1, K1 + 1):
            s, d = K1 + K2, K1 - K2
            N2 = 2 * (K1 * K1 + K2 * K2 + ks)
            I = (ks + d) ** 2 <= N2
            II = (25 * N2 >= (5 * s + 32) ** 2) & ~I
            rest = ~I & ~II
            n += len(ks)
            c["I"] += int(I.sum()); c["II"] += int(II.sum())
            if K2 >= 40:
                c["III"] += int(rest.sum())
                continue
            inbox = rest & (ks <= 540) & (d <= 39)
            c["IVbox"] += int(inbox.sum())
            bad = rest & ~inbox
            if bad.any():
                c["NONE"] += int(bad.sum())
                for k in ks[bad][:5]:
                    print("UNCOVERED", K1, K2, int(k))
    print("cover triples", n, c)


def region2(cnt, seed):
    rng = random.Random(seed)
    trip = []
    while len(trip) < cnt:
        K1 = rng.randint(1, 250)
        K2 = rng.randint(1, K1)
        s, d = K1 + K2, K1 - K2
        mode = rng.random()
        if mode < 0.5:
            # near h = 32/5: k ~ (12.8 s + 40.96 - d^2)/2
            base = (Fraction(64, 5) * s + Fraction(4096, 100) - d * d) / 2
            if base < 0:
                continue
            k = int(base) + rng.randint(-3, 3)
        else:
            k = rng.randint(0, 1500)
        if k < 0 or k > 1600:
            continue
        trip.append((K1, K2, k))
    trip.sort(key=lambda x: x[2])
    nII = nnear_out = viol = 0
    best = Fraction(0)
    arg = None
    lastk = None
    for (K1, K2, k) in trip:
        if lastk is not None and k != lastk:
            _SUF.pop(lastk, None)
        lastk = k
        I, II = regions(K1, K2, k)
        tot, P = count(K1, K2, k)
        if 2 * tot > P:
            viol += 1
            print("VIOLATION", K1, K2, k, "I", I, "II", II)
        if II:
            nII += 1
            f = Fraction(tot, 4 * P)
            if f > best:
                best, arg = f, (K1, K2, k)
        else:
            nnear_out += 1
    print("region2 sample", len(trip), "in II", nII, "not in II", nnear_out,
          "violations (all)", viol)
    print("max Pr inside II", float(best), "at", arg)


def ln_bounds(x, terms=60):
    """Rigorous rational bounds on ln(x), x >= 1 rational: x = 2^n r, r in [1,2),
    ln x = n ln2 + ln r, each by atanh series with geometric tail bound."""
    x = Fraction(x)
    n = 0
    while x >= 2:
        x /= 2
        n += 1
    if n:
        a = _ln_small(x, terms)
        b = _ln_small(Fraction(2), terms)
        return a[0] + n * b[0], a[1] + n * b[1]
    return _ln_small(x, terms)


def _ln_small(x, terms):
    y = (x - 1) / (x + 1)
    s = Fraction(0)
    p = y
    y2 = y * y
    for i in range(terms):
        s += p / (2 * i + 1)
        p *= y2
    # remainder |sum_{i>=terms} y^(2i+1)/(2i+1)| <= |y|^(2terms+1)/(1-y^2)
    r = abs(y) ** (2 * terms + 1) / (1 - y2)
    lo, hi = 2 * s - 2 * r, 2 * s + 2 * r
    return lo, hi


def phi():
    c = Fraction(27648, 1000)
    l6 = ln_bounds(6)
    lc = ln_bounds(c)
    # phi(K) = 4K - c(ln6 + ln(c)/2) - (c/2) ln K, increasing for K > c/8
    C_hi = c * (l6[1] + lc[1] / 2)
    for K in (40, 41, 50, 100):
        lK = ln_bounds(K)
        val_lo = 4 * K - C_hi - (c / 2) * lK[1]
        print("phi(%d) >= %s ~ %.6f" % (K, val_lo, float(val_lo)))
    print("phi'(K)=4 - c/(2K) > 0 for K > c/8 =", float(c / 8))
    # direct check of the target inequality chain at K = 40..2000 exactly:
    # (2K+1)^2 >= 2k ln(6 sqrt(2k)) with k = floor(12.8K + 40.96)
    bad = 0
    for K in range(40, 2001):
        k = (1280 * K + 4096) // 100
        L = ln_bounds(72 * k)          # ln(36*2k) = 2 ln(6 sqrt(2k))
        rhs_hi = 2 * k * L[1] / 2
        if (2 * K + 1) ** 2 < rhs_hi:
            bad += 1
            print("chain fails at K", K)
    print("direct chain check K=40..2000 failures:", bad)
    # where would the chain first hold if K2 were smaller?
    for K in range(1, 40):
        k = (1280 * K + 4096) // 100
        L = ln_bounds(72 * k)
        if (2 * K + 1) ** 2 >= 2 * k * L[1] / 2:
            print("chain already holds at K =", K)
            break


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "box":
        box()
    elif cmd == "wide":
        wide(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "cover":
        cover(int(sys.argv[2]))
    elif cmd == "region2":
        region2(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "phi":
        phi()
