"""Referee (Phase 5 Task 0): region-membership checker for the novelty table.

Written from TARGET.md, the C-0037 statement-only packet (memos/packet_C-0037.md)
and the Barritz region statements read in the Zenodo PDF (record 23287043,
sha256 1cb65af8...f7ac11, pp. 2, 5-7, 9, 11, 13).  Imports nothing from src.

Every vector is an integer list w (sorted, nonnegative); a = w/|w|.
All quantities are computed in Decimal with 90 significant digits
(sqrt is correctly rounded); a comparison is DECIDED only if its slack exceeds
1e-60 in absolute value, otherwise it is reported as TIE and the vector is
rejected as a witness.  Exact integer probability (strict and inclusive) is
computed by dictionary convolution for each witness as a sanity check.

Usage: python3 -m src.referee_novelty
"""
from decimal import Decimal, getcontext
import hashlib
import json

getcontext().prec = 90
EPS = Decimal(10) ** -60
R2 = Decimal(2).sqrt()


class Tie(Exception):
    pass


def le(x, y):
    d = y - x
    if abs(d) <= EPS:
        raise Tie((x, y))
    return d > 0


def lt(x, y):
    return le(x, y)


def ge(x, y):
    return le(y, x)


def gt(x, y):
    return le(y, x)


def norm(w):
    w = sorted((abs(int(x)) for x in w), reverse=True)
    w = w + [0] * max(0, 8 - len(w))
    N = Decimal(sum(x * x for x in w)).sqrt()
    a = [Decimal(x) / N for x in w]
    return w, a


def feats(a):
    a1, a2, a3, a4 = a[0], a[1], a[2], a[3]
    h = R2 - a1 - a2
    Q = 1 - a1 * a1 - a2 * a2
    Q3 = Q - a3 * a3
    L3 = sum(a[3:])
    return a1, a2, a3, a4, h, Q, Q3, L3


def P1(a):
    return ge(a[0], 2 * R2 / 3)


def P2(a):
    a1, a2, a3, a4, h, Q, Q3, L3 = feats(a)
    m = min(h * h, (h + 2 * a2) ** 2 / 2, (h + 2 * a1) ** 2 / 3, (h + 2 * a1 + 2 * a2) ** 2 / 4)
    return le(Q, m)


def P3(a):
    a1, a2, a3, a4, h, Q, Q3, L3 = feats(a)
    if Q <= 0:
        return False
    return le(a3, h / 2) and ge(Q.sqrt(), 3 * h)


def P4(a):
    a1, a2, a3, a4, h, Q, Q3, L3 = feats(a)
    return le(sum(a), R2 + 2 * a2)


def levels(a):
    a1, a2, a3, a4, h, Q, Q3, L3 = feats(a)
    return [h + 2 * a2 - a3, h + 2 * a1 - a3, h + 2 * a2 + a3, h + 2 * a1 + a3,
            h + 2 * a1 + 2 * a2 - a3, h + 2 * a1 + 2 * a2 + a3]


def P5(a):
    a1, a2, a3, a4, h, Q, Q3, L3 = feats(a)
    s = Decimal(0)
    for T in levels(a):
        if lt(T, L3):
            s += L3 - T + 2 * a4
    return le(s, 2 * h)


def P6(a):
    a1, a2, a3, a4, h, Q, Q3, L3 = feats(a)
    return le(a3, Decimal(5) / 32 * h)


def P7(a):
    a1, a2, a3, a4, h, Q, Q3, L3 = feats(a)
    if not ge(Q3, Decimal(1) / 4):
        return False
    return le(a4, Decimal(151) / 4096 * Q3.sqrt())


def u_of(a):
    return a[0] + a[1] + a[2] - a[3] - R2


def Bz21(a):
    return ge(a[2], Decimal(41) / 100)


def Bz22(a):
    return ge(a[2], Decimal(2) / 5) and ge(u_of(a), 0)


def Bz41(a):
    nz = sum(1 for x in a if x > 0)
    return nz <= 6 and lt(u_of(a), 0)


def Bz51(a):
    if not a[2] > 0:
        return False
    S = a[0] + a[1] + a[2]
    al = S - R2
    dq, dc = 2 * a[1] - al, 2 * a[2] - al
    L = sum(a[3:])
    return le(dc, L) and lt(L, dq)


def Bz52(a):
    T = sum(a[:6])
    R = sum(a[6:])
    return lt(T - 2 * a[0] + R, R2) and lt(T - 2 * (a[4] + a[5]) + R, R2) and gt(T - 2 * a[2] - R, R2)


def Bz81(a):
    return a[7] > 0 and ge(a[7] * a[7], Decimal(43) / 400)


def Bz10(a):
    return ge(a[7], Decimal(3) / 10)


def Bz91(a):
    return le(a[0], Decimal(6) / 25)


def rho(a):
    return sum(x ** 3 for x in a)


def C0006(a):           # a_max <= 413/5000 OR sum|a|^3 <= 0.0826
    return le(a[0], Decimal(413) / 5000) or le(rho(a), Decimal("0.0826"))


def C0006_amax(a):
    return le(a[0], Decimal(413) / 5000)


def C0011(a):
    return le(a[0], Decimal(283) / 50000)


OURS = dict(P1=P1, P2=P2, P3=P3, P4=P4, P5=P5, P6=P6, P7=P7, C0006=C0006,
            C0006_amax=C0006_amax, C0011=C0011)
BZ = dict(Bz21=Bz21, Bz22=Bz22, Bz41=Bz41, Bz51=Bz51, Bz52=Bz52, Bz81=Bz81, Bz10=Bz10, Bz91=Bz91)


def exact_prob(w):
    """Exact (strict, inclusive) Pr counts for integer w: y > 0 and y^2 > 2|w|^2."""
    w = [x for x in w if x]
    dist = {0: 1}
    for x in w:
        nd = {}
        for s, c in dist.items():
            nd[s + x] = nd.get(s + x, 0) + c
            nd[s - x] = nd.get(s - x, 0) + c
        dist = nd
    n2 = 2 * sum(x * x for x in w)
    st = sum(c for s, c in dist.items() if s > 0 and s * s > n2)
    inc = sum(c for s, c in dist.items() if s > 0 and s * s >= n2)
    return st, inc, 2 ** len(w)


def rep(n, x):
    return [x] * n


# Witness candidates: (label, ours, bz, integer vector)
WIT = [
    ("P1&Bz41", "P1", "Bz41", [1]),
    ("P1&Bz51", "P1", "Bz51", [950, 200, 100] + rep(5, 97)),
    ("P2&Bz41", "P2", "Bz41", [1]),
    ("P2&Bz51", "P2", "Bz51", [950, 250, 100] + rep(5, 70)),
    ("P3&Bz51", "P3", "Bz51", [83125, 53295] + rep(41, 2468)),
    ("P4&Bz21", "P4", "Bz21", [1, 1, 1]),
    ("P4&Bz22", "P4", "Bz22", [1, 1, 1]),
    ("P4&Bz41", "P4", "Bz41", [1]),
    ("P4&Bz51", "P4", "Bz51", [950, 200, 100] + rep(5, 97)),
    ("P4&Bz52", "P4", "Bz52", [6787, 4500, 3800, 3000, 2500, 2000]),
    ("P5&Bz21", "P5", "Bz21", [1, 1, 1]),
    ("P5&Bz22", "P5", "Bz22", [1, 1, 1]),
    ("P5&Bz41", "P5", "Bz41", [1]),
    ("P5&Bz51", "P5", "Bz51", [950, 200, 100] + rep(5, 97)),
    ("P5&Bz52", "P5", "Bz52", [6787, 4500, 3800, 3000, 2500, 2000]),
    ("P6&Bz41", "P6", "Bz41", [1]),
    ("P6&Bz51", "P6", "Bz51", [9900, 1000, 500] + rep(24, 176)),
    ("P6&Bz91", "P6", "Bz91", rep(100, 1)),
    ("P7&Bz21", "P7", "Bz21", [30, 30, 30] + rep(1000, 1)),
    ("P7&Bz22", "P7", "Bz22", [30, 30, 30] + rep(1000, 1)),
    ("P7&Bz91", "P7", "Bz91", rep(1000, 1)),
    ("C0006rho&notBz91", "C0006", "notBz91", [30] + rep(9100, 1)),
    ("C0011 in Bz91 (sample)", "C0011", "Bz91", rep(40000, 1)),
]

# non-coverage witnesses: vectors in ours but NOT in the Bz region
NONCOV = {
    "P1": [1, 0], "P2": [1, 0], "P3": [700, 700] + rep(20000, 1), "P4": [1, 0],
    "P5": [1, 0], "P6": [1, 0], "P7": rep(1000, 1), "P7b": [30, 30, 30] + rep(1000, 1),
    "P1b": [950, 200, 100] + rep(5, 97), "P6b": [9900, 1000, 500] + rep(24, 176),
}


NOVEL = {   # vectors in P_j but in NO Barritz region (searched list below for P4, P5)
    "P1": [95] + rep(1000, 1), "P2": [95] + rep(1000, 1), "P3": [700, 700] + rep(20000, 1),
    "P6": [700, 700] + rep(20000, 1), "P7": [10, 10, 10] + rep(1000, 1),
}


def novel_search():
    """Deterministic scan of small integer vectors for P4/P5 members outside every Bz region."""
    import itertools
    found = {}
    for n in range(4, 9):
        for w in itertools.combinations_with_replacement(range(6, 0, -1), n):
            w = list(w)
            ws, a = norm(w)
            try:
                if any(f(a) for f in BZ.values()):
                    continue
                for k in ("P4", "P5"):
                    if k not in found and OURS[k](a) and sum(1 for x in ws if x) >= 7:
                        found[k] = ws
            except Tie:
                continue
        if len(found) == 2:
            break
    return found


def main():
    out = []
    NOVEL.update(novel_search())
    for o, w in NOVEL.items():
        ws, a = norm(w)
        memb = {k: f(a) for k, f in list(OURS.items()) + list(BZ.items())}
        rec = dict(label=f"novel {o}", head=[x for x in ws if x][:8], n_nonzero=sum(1 for x in ws if x),
                   in_ours=memb[o], in_any_bz=any(memb[k] for k in BZ), memberships=sorted(k for k, v in memb.items() if v))
        if rec["n_nonzero"] <= 1100:
            st, inc, tot = exact_prob(ws)
            rec["pr_strict_float"] = st / tot
        out.append(rec)
    for label, o, b, w in WIT:
        ws, a = norm(w)
        try:
            in_o = OURS[o](a)
            if b == "notBz91":
                in_b = not Bz91(a)
            else:
                in_b = BZ[b](a)
            memb = {k: f(a) for k, f in list(OURS.items()) + list(BZ.items())}
        except Tie as e:
            out.append(dict(label=label, result="TIE", detail=str(e)[:80]))
            continue
        rec = dict(label=label, n_nonzero=sum(1 for x in ws if x), in_ours=in_o, in_bz=in_b,
                   witness_ok=bool(in_o and in_b),
                   memberships=sorted(k for k, v in memb.items() if v))
        if sum(1 for x in ws if x) <= 1100:
            st, inc, tot = exact_prob(ws)
            rec["pr_strict"] = f"{st}/{tot}"
            rec["pr_strict_le_1/8"] = 8 * st <= tot
            rec["pr_incl_le_1/8"] = 8 * inc <= tot
        out.append(rec)
    for o, w in NONCOV.items():  # P1b/P6b: >6 nonzero (not Bz41); P7b: not Bz91
        ws, a = norm(w)
        memb = {k: f(a) for k, f in list(OURS.items()) + list(BZ.items())}
        out.append(dict(label=f"noncover {o}", vector_head=ws[:4], len=len(ws),
                        memberships=sorted(k for k, v in memb.items() if v)))
    s = json.dumps(out, indent=1, default=str)
    print(s)
    print("sha256", hashlib.sha256(s.encode()).hexdigest())


if __name__ == "__main__":
    main()
