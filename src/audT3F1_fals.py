"""Auditor T3-F1: exact falsifier for external Theorem 3 (Stage 1, written blind).

Statement under attack.  Integer weights, sorted by magnitude, a >= b the two
largest, residual weights c_i (i >= 3), R = sum c_i e_i, S = a^2+b^2+V,
H = sqrt(2S), h = H-a-b, d = a-b.
  (9)  Pr(|R| <= h) >= Pr(|R| > H-d) + Pr(|R| > H+d) + Pr(|R| > H+a+b).
  small: |c_i| <= h ; large: |c_i| > h ; v = (sum small c_i^2)/h^2 ; n = #large.
  THEOREM 3: (9) holds if v >= 10 or n >= 3.

Every decision is an integer comparison (squares against 2S); no floats decide
anything.  Floats appear only in printed diagnostics, labelled "~".

    python3 -m src.audT3F1_fals mandatory
    python3 -m src.audT3F1_fals exh LEN MAXW
    python3 -m src.audT3F1_fals rand SEED COUNT
    python3 -m src.audT3F1_fals boundary SEED COUNT
"""
import random
import sys
import time
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, isqrt

from src import enum as sign_enum


def residual_law(res):
    """dict r -> count over the 2^m sign patterns, r = sum +-res_i (own code)."""
    law = {0: 1}
    for c in res:
        if c == 0:
            law = {r: 2 * k for r, k in law.items()}
            continue
        new = {}
        for r, k in law.items():
            new[r + c] = new.get(r + c, 0) + k
            new[r - c] = new.get(r - c, 0) + k
        law = new
    return law


def analyse(w):
    """w: nonnegative ints, any order.  Returns a dict of exact quantities."""
    w = sorted((abs(int(x)) for x in w), reverse=True)
    a, b, res = w[0], w[1], w[2:]
    s = a + b
    d = a - b
    V = sum(c * c for c in res)
    twoS = 2 * (a * a + b * b + V)
    # h = H - s >= 0 always since H^2 = 2(a^2+b^2+V) >= (a+b)^2.
    small = [c for c in res if (c + s) ** 2 <= twoS]      # c <= h
    large = [c for c in res if (c + s) ** 2 > twoS]       # c >  h
    eq_h = [c for c in res if (c + s) ** 2 == twoS]       # c == h exactly
    n = len(large)
    ssq = sum(c * c for c in small)
    # v >= 10  <=>  ssq >= 10 (H-s)^2 = 10 twoS + 10 s^2 - 20 s H
    #          <=>  20 s H >= Q := 10 twoS + 10 s^2 - ssq
    Q = 10 * twoS + 10 * s * s - ssq
    lhs2 = 400 * s * s * twoS
    if twoS == s * s:               # h == 0: then V = 0 and a = b; v undefined
        v_ge10 = False
        v_eq10 = False
        h_zero = True
    else:
        h_zero = False
        v_ge10 = (Q <= 0) or (lhs2 >= Q * Q)
        v_eq10 = (Q >= 0) and (lhs2 == Q * Q)
    law = residual_law(res)
    centre = t2 = t3 = t4 = 0
    for r, k in law.items():
        r = abs(r)
        if (r + s) ** 2 <= twoS:
            centre += k
        if (r + d) ** 2 > twoS:
            t2 += k
        if r > d and (r - d) ** 2 > twoS:
            t3 += k
        if r > s and (r - s) ** 2 > twoS:
            t4 += k
    total = 2 ** len(res)
    return dict(w=w, n=n, v_ge10=v_ge10, v_eq10=v_eq10, h_zero=h_zero,
                eq_h=len(eq_h), centre=centre, t2=t2, t3=t3, t4=t4, total=total,
                slack=centre - t2 - t3 - t4, ssq=ssq, twoS=twoS, s=s, d=d, V=V,
                M=sum(res))


def approx(info):
    """float diagnostics only (never used for a decision)."""
    H = info["twoS"] ** 0.5
    h = H - info["s"]
    v = info["ssq"] / (h * h) if h > 0 else float("nan")
    return "h~%.4f v~%.4f" % (h, v)


def admissible(info):
    return info["n"] >= 3 or info["v_ge10"]


def cross_check(w, info):
    """(9) <=> strict hit count * 8 <= 2^N  (uses the repo's independent enumerator)."""
    strict, _incl, tot = sign_enum.hit_counts(w)
    lhs = 8 * strict <= tot
    rhs = info["slack"] >= 0
    # sharper: 8*strict = 2^2 * ( (total-centre) + t2 + t3 + t4 )   [per residual pattern]
    want = 4 * ((info["total"] - info["centre"]) + info["t2"] + info["t3"] + info["t4"])
    return lhs == rhs and 8 * strict == want, strict, tot


def report(tag, info, extra=""):
    print("%s w=%s n=%d v>=10:%s v==10:%s eq_h=%d centre=%d t2=%d t3=%d t4=%d /%d slack=%d %s %s"
          % (tag, info["w"] if len(info["w"]) <= 24 else str(info["w"][:24]) + "...",
             info["n"], info["v_ge10"], info["v_eq10"], info["eq_h"], info["centre"],
             info["t2"], info["t3"], info["t4"], info["total"], info["slack"],
             approx(info), extra))


def mode_mandatory():
    bad = 0
    vecs = [
        ("mandatory", [10, 10, 3, 3, 3]),
        ("mandatory", [7, 7, 3, 3, 3, 1]),
        # v = 10 exactly, h rational: (11,9,2^10): H=22,h=2 ; (11,9,1^40) ; (17,11,2^10): H=30
        ("v=10 exact, weights == h", [11, 9] + [2] * 10),
        ("v=10 exact, unit small", [22, 18] + [2] * 40),
        ("v=10 exact, d=6", [17, 11] + [2] * 10),
        ("three equal", [1, 1, 1]),
        ("five equal", [1, 1, 1, 1, 1]),
    ]
    for tag, w in vecs:
        info = analyse(w)
        ok = True
        extra = ""
        if len(w) <= 22:
            ok, strict, tot = cross_check(w, info)
            extra = "enum strict=%d/%d (=1/8: %s) xcheck=%s" % (strict, tot, 8 * strict == tot, ok)
        report(tag + (" ADMISSIBLE" if admissible(info) else " not-admissible"), info, extra)
        if admissible(info) and info["slack"] < 0:
            bad += 1
            print("VIOLATION", w)
        if not ok:
            bad += 1
            print("XCHECK FAILURE", w)
    print("mandatory: violations+xcheck failures =", bad)
    return bad


def mode_exh(length, maxw):
    """all non-increasing integer vectors of the given length with entries 1..maxw, gcd 1."""
    t0 = time.time()
    tested = adm = viol = eq = adm_n3 = adm_v10 = 0
    minslack = None
    eqs = []
    for combo in combinations_with_replacement(range(maxw, 0, -1), length):
        g = 0
        for x in combo:
            g = gcd(g, x)
        if g != 1:
            continue
        tested += 1
        info = analyse(combo)
        if not admissible(info):
            continue
        adm += 1
        adm_n3 += info["n"] >= 3
        adm_v10 += info["v_ge10"]
        fr = Fraction(info["slack"], info["total"])
        if minslack is None or fr < minslack[0]:
            minslack = (fr, list(combo))
        if info["slack"] < 0:
            viol += 1
            report("VIOLATION", info)
        elif info["slack"] == 0:
            eq += 1
            if info["t2"] + info["t3"] + info["t4"] > 0:
                eqs.append(list(combo))      # equality with nonzero tails: interesting
    print("exh len=%d maxw=%d tested=%d admissible=%d (n>=3:%d, v>=10:%d) violations=%d "
          "equalities=%d equalities_with_nonzero_tail=%d min_slack=%s wall=%.1fs"
          % (length, maxw, tested, adm, adm_n3, adm_v10, viol, eq, len(eqs), minslack,
             time.time() - t0))
    for e in eqs[:20]:
        print("  nonzero-tail equality:", e)
    return viol


def from_params(hn, dn, res, scale):
    """Rational-h construction: units h = hn, gap d = dn, residual res (ints).
    a+b = (d^2 + 2V - h^2)/(2h).  Returns integer vector scaled by 4*hn, or None."""
    V = sum(c * c for c in res)
    num = dn * dn + 2 * V - hn * hn
    if num <= 0:
        return None
    # times 4h:  a = (num/(2h) + d)/2 -> a*4h = num + 2 h d ; b*4h = num - 2 h d
    A = num + 2 * hn * dn
    B = num - 2 * hn * dn
    if B <= 0:
        return None
    sc = [4 * hn * c for c in res]
    if sc and B < max(sc):
        return None
    return [A, B] + sc


def mode_boundary(seed, count):
    """h rational: weights exactly h, v exactly 10, n exactly 3 with v=0, tiny/huge large weights."""
    rng = random.Random(seed)
    t0 = time.time()
    tested = adm = viol = eq = v10 = eqh = 0
    minslack = None
    kinds = {}
    while tested < count:
        hn = rng.choice([1, 1, 2, 2, 3, 4, 5, 6])
        dn = rng.choice([0, 0, 1, 1, 2, 3, hn, hn + 1, rng.randint(0, 12)])
        kind = rng.choice(["v10", "v10+large", "n3", "n3+small", "eq_h", "justbelow10", "n2+v10"])
        res = []
        if kind in ("v10", "v10+large", "n2+v10"):
            # small weights with sum of squares exactly 10 h^2
            target = 10 * hn * hn
            while target > 0:
                c = rng.randint(1, hn)
                while c * c > target:
                    c -= 1
                res.append(c)
                target -= c * c
            if kind == "v10+large":
                res += [rng.randint(hn + 1, 4 * hn + 3) for _ in range(rng.randint(1, 5))]
            if kind == "n2+v10":
                res += [rng.randint(hn + 1, 3 * hn + 2) for _ in range(2)]
        elif kind == "justbelow10":
            target = 10 * hn * hn - 1
            while target > 0:
                c = rng.randint(1, hn)
                while c * c > target:
                    c -= 1
                res.append(c)
                target -= c * c
            res += [rng.randint(hn + 1, 3 * hn + 2) for _ in range(rng.randint(0, 2))]
        elif kind == "n3":
            res = [hn + rng.randint(1, 2 * hn + 2) for _ in range(rng.randint(3, 6))]
        elif kind == "n3+small":
            res = [hn + rng.randint(1, hn + 2) for _ in range(rng.randint(3, 5))]
            res += [rng.randint(1, hn) for _ in range(rng.randint(1, 14))]
        elif kind == "eq_h":
            res = [hn] * rng.randint(1, 12) + [hn + rng.randint(1, 3) for _ in range(rng.randint(0, 4))]
            res += [rng.randint(1, hn) for _ in range(rng.randint(0, 6))]
        if len(res) > 44:
            continue
        w = from_params(hn, dn, res, None)
        if w is None:
            continue
        tested += 1
        info = analyse(w)
        kinds[kind] = kinds.get(kind, 0) + 1
        v10 += info["v_eq10"]
        eqh += info["eq_h"] > 0
        if not admissible(info):
            # sanity: the "justbelow10" family with n<=2 must be inadmissible; anything else is fine
            continue
        adm += 1
        fr = Fraction(info["slack"], info["total"])
        if minslack is None or fr < minslack[0]:
            minslack = (fr, w)
        if info["slack"] < 0:
            viol += 1
            report("VIOLATION", info)
        elif info["slack"] == 0:
            eq += 1
    print("boundary seed=%d tested=%d admissible=%d with_v==10:%d with_weight==h:%d violations=%d "
          "equalities=%d min_slack=%s kinds=%s wall=%.1fs"
          % (seed, tested, adm, v10, eqh, viol, eq, minslack, sorted(kinds.items()),
             time.time() - t0))
    return viol


def mode_rand(seed, count):
    rng = random.Random(seed)
    t0 = time.time()
    tested = adm = viol = eq = adm_n3 = adm_v10 = eq_nz = 0
    minslack = None
    minpos = None
    while tested < count:
        style = rng.randint(0, 5)
        if style == 0:      # generic
            m = rng.randint(5, 26)
            w = [rng.randint(1, 60) for _ in range(m)]
        elif style == 1:    # two big + many small  (v >= 10 region)
            m = rng.randint(12, 40)
            w = [rng.randint(1, 6) for _ in range(m)] + [rng.randint(6, 80), rng.randint(6, 80)]
        elif style == 2:    # a few large residual weights, few small
            big = rng.randint(20, 200)
            w = [big, rng.randint(big // 2, big)]
            w += [rng.randint(max(1, big // 8), w[1]) for _ in range(rng.randint(3, 7))]
            w += [rng.randint(1, max(1, big // 10)) for _ in range(rng.randint(0, 10))]
        elif style == 3:    # near-equal blocks
            base = rng.randint(2, 40)
            w = [base + rng.randint(-1, 1) for _ in range(rng.randint(5, 30))]
            w = [max(1, x) for x in w]
        elif style == 4:    # perturbations of the equality vectors
            base = rng.choice([[10, 10, 3, 3, 3], [7, 7, 3, 3, 3, 1]])
            k = rng.choice([10, 100, 1000])
            w = [k * x + rng.randint(-k // 5, k // 5) for x in base]
            w += [rng.randint(1, k) for _ in range(rng.randint(0, 6))]
            w = [max(1, x) for x in w]
        else:               # rational-h construction with random data
            hn = rng.randint(1, 6)
            res = [rng.randint(1, hn) for _ in range(rng.randint(0, 30))]
            res += [rng.randint(hn + 1, 5 * hn) for _ in range(rng.randint(0, 6))]
            w = from_params(hn, rng.randint(0, 10), res, None)
            if w is None:
                continue
        tested += 1
        info = analyse(w)
        if not admissible(info):
            continue
        adm += 1
        adm_n3 += info["n"] >= 3
        adm_v10 += info["v_ge10"]
        fr = Fraction(info["slack"], info["total"])
        if minslack is None or fr < minslack[0]:
            minslack = (fr, info["w"])
        tails = info["t2"] + info["t3"] + info["t4"]
        if tails > 0 and (minpos is None or fr < minpos[0]):
            minpos = (fr, info["w"], tails, info["total"])
        if info["slack"] < 0:
            viol += 1
            report("VIOLATION", info)
        elif info["slack"] == 0:
            eq += 1
            eq_nz += tails > 0
    print("rand seed=%d tested=%d admissible=%d (n>=3:%d, v>=10:%d) violations=%d equalities=%d "
          "(with nonzero tails:%d) min_slack=%s min_slack_among_nonzero_tails=%s wall=%.1fs"
          % (seed, tested, adm, adm_n3, adm_v10, viol, eq, eq_nz, minslack, minpos,
             time.time() - t0))
    return viol


def main(argv):
    mode = argv[1]
    if mode == "mandatory":
        bad = mode_mandatory()
    elif mode == "exh":
        bad = mode_exh(int(argv[2]), int(argv[3]))
    elif mode == "rand":
        bad = mode_rand(int(argv[2]), int(argv[3]))
    elif mode == "boundary":
        bad = mode_boundary(int(argv[2]), int(argv[3]))
    else:
        raise SystemExit("unknown mode")
    print("RESULT violations=%d" % bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv)
