"""Auditor K: independent exact verifier for route lp2 certificates (memos/route_lp2.md).

    python3 -m src.audit_lp2            # verify every certificate + cell coverage

Imports nothing from src.lp2_* / src.lp_cert.  Mesh-free: every row is replaced by the
POINTWISE function f_r(s) whose expectation it bounds (E f_r(s) <= b_r for every residual in
the cell), and the dual bound  sum y_r b_r + sup_{s>=0} (Gbar(s) - sum y_r f_r(s))  is computed
exactly (piecewise: indicators constant between breakpoints, polynomial in u = s^2 of degree 2).
"""
import json
import re
import sys
from fractions import Fraction as Fr

H = Fr(1, 2)
Q4 = Fr(1, 4)


def exp_neg_upper(y, K=80):
    """rational >= exp(-y), y >= 0 rational: 1 / (partial Taylor sum of e^y), rounded up."""
    s, t = Fr(1), Fr(1)
    for k in range(1, K):
        t = t * y / k
        s += t
    v = 1 / s
    den = 10 ** 18
    r = Fr(-((-v.numerator * den) // v.denominator), den)
    assert r >= v
    return r


def sqrt_ceil(q, den=10 ** 9):
    """rational r >= sqrt(q)."""
    q = Fr(q)
    n = q.numerator * den * den
    d = q.denominator
    # r = ceil(sqrt(n/d)) / den
    import math
    k = math.isqrt(n // d)
    while Fr(k * k) < Fr(n, d):
        k += 1
    r = Fr(k, den)
    assert r * r >= q
    return r


def minmax_lin(a1, b1, a2, m0, m1):
    """min over m in [m0,m1] of max(a1 + b1 m, a2 - m) (evaluate at candidates)."""
    f = lambda m: max(a1 + b1 * m, a2 - m)
    cands = [m0, m1]
    mc = Fr(a2 - a1) / (b1 + 1)
    if m0 <= mc <= m1:
        cands.append(mc)
    return min(f(m) for m in cands)


# indicator: (lo, lo_closed, hi, hi_closed); lo None = -oo, hi None = +oo
def ind(iv, s):
    lo, lc, hi, hc = iv
    if lo is not None and (s < lo or (s == lo and not lc)):
        return 0
    if hi is not None and (s > hi or (s == hi and not hc)):
        return 0
    return 1


class Fn:
    """sum of coef*indicator + (a2 s^2 + a4 s^4) globally + (t2 s^2 + t4 s^4 + t0) on (tN, oo)."""

    def __init__(self):
        self.inds = []  # (coef, iv)
        self.a2 = self.a4 = Fr(0)
        self.t0 = self.t2 = self.t4 = Fr(0)

    def add(self, other, c):
        self.inds += [(c * k, iv) for k, iv in other.inds]
        self.a2 += c * other.a2; self.a4 += c * other.a4
        self.t0 += c * other.t0; self.t2 += c * other.t2; self.t4 += c * other.t4

    def bps(self):
        out = set()
        for _, (lo, lc, hi, hc) in self.inds:
            for b in (lo, hi):
                if b is not None and b >= 0:
                    out.add(b)
        return out


def gbar_lp2(x0, x1, m0, m1):
    g = Fn()
    th = [minmax_lin(1, 1, x0, m0, m1), minmax_lin(1, 1, x0 + H, m0, m1), minmax_lin(1, 3, 2 * x0, m0, m1)]
    A = max(1 + 2 * m0, x0); B = max(1 + 2 * m0, x0 + H); C = max(1 + 4 * m0, 2 * x0)
    ph = [A + m0, B + m0, C + m0]
    for t in th + ph:
        g.inds.append((H, (t, False, None, False)))
    g.inds.append((-H, (None, False, 1 - m1, True)))
    g.inds.append((-H, (m1 - 1, True, m0 + 1, True)))
    return g


def gbar_lp3(x0, x1, m0, m1, n0, n1):
    g = Fn()
    th = [minmax_lin(1, 1, x0, m0, m1), minmax_lin(1, 1, x0 + H, m0, m1), minmax_lin(1, 3, 2 * x0, m0, m1)]
    A = max(1 + 2 * m0, x0); B = max(1 + 2 * m0, x0 + H); C = max(1 + 4 * m0, 2 * x0)
    ph = [A + m0, B + m0, C + m0]
    for t in th + ph:
        g.inds.append((Q4, (t - n1, False, None, False)))
        g.inds.append((Q4, (t + n0, False, None, False)))
    emin, emax = max(Fr(0), m0 - n1), m1 - n0
    fmin, fmax = m0 + n0, m1 + n1
    g.inds.append((-Q4, (None, False, 1 - fmax, True)))
    g.inds.append((-Q4, (None, False, 1 - emax, True)))
    g.inds.append((-Q4, (emax - 1, True, emin + 1, True)))
    g.inds.append((-Q4, (fmax - 1, True, fmin + 1, True)))
    return g


def psi_lp2(x1, m0, m1):
    r = sqrt_ceil(x1)
    f = Fn()  # upper envelope of (1{s+m<=sqrt x} + 1{|s-m|<=sqrt x})/2
    f.inds.append((H, (None, False, r - m0, True)))
    f.inds.append((H, (m0 - r, True, m1 + r, True)))
    return f


def psi_lp3(x1, m0, m1, n0, n1):
    r = sqrt_ceil(x1)
    emin, emax = max(Fr(0), m0 - n1), m1 - n0
    fmin, fmax = m0 + n0, m1 + n1
    f = Fn()
    for lo, hi in ((-r - fmax, r - fmin), (-r - emax, r - emin), (-r + emin, r + emax), (-r + fmin, r + fmax)):
        f.inds.append((Q4, (lo, True, hi, True)))
    return f


def row_fn(name, ctx):
    """pointwise f_r and rhs b_r with E f_r(s) <= b_r (s = |variable|)."""
    vlo, vhi, wm, tN = ctx["vlo"], ctx["vhi"], ctx["wm"], ctx["tN"]
    f = Fn()
    if name == "V-":
        f.a2 = Fr(1); return f, vhi
    if name == "V+":
        f.a2 = Fr(-1); return f, -vlo
    if name == "ST2":
        f.t0 = tN * tN; f.t2 = Fr(-1); return f, Fr(0)
    if name == "ST4":
        f.t2 = tN * tN; f.t4 = Fr(-1); return f, Fr(0)
    if name == "F+":
        f.a4 = Fr(1); return f, 3 * vhi * vhi
    if name == "F-":
        qc = wm * wm / 3
        q = min(max(qc, vlo), vhi)
        L4 = min(3 * v * v - 2 * wm * wm * v for v in (vlo, vhi, q))
        f.a4 = Fr(-1); return f, -L4
    if name == "HT2":
        assert vhi > 0
        e = 2 * exp_neg_upper(tN * tN / (2 * vhi))
        f.t2 = Fr(1); return f, e * (tN * tN + 2 * vhi)
    if name == "HT4":
        assert vhi > 0
        e = 2 * exp_neg_upper(tN * tN / (2 * vhi))
        f.t4 = Fr(1); return f, e * (tN ** 4 + 4 * vhi * tN * tN + 8 * vhi * vhi)
    if name == "ZERO":
        assert vhi == 0
        f.inds.append((Fr(1), (Fr(0), False, None, False))); return f, Fr(0)
    if name == "T1":
        ctx["T"] = True
        p = ctx["psi"]
        f.add(p, Fr(-1)); return f, -H
    if name in ("T2", "T2''"):
        ctx["T"] = True
        f.inds.append((Fr(-1), (None, False, sqrt_ceil(vhi), True))); return f, -H
    mt = re.fullmatch(r"HO v=(\S+)", name)
    if mt:
        v = Fr(mt.group(1)); assert v > 0 and vhi > 0
        f.inds.append((Fr(1), (v, True, None, False)))
        return f, 2 * exp_neg_upper(v * v / (2 * vhi))
    mt = re.fullmatch(r"WIN a=(\S+) b=(\S+) u=(\S+)", name)
    if mt:
        a, b, u = (Fr(v) for v in mt.groups())
        w = b - a - 2 * wm
        # Lemma R' hypotheses (l = b - a >= 2 wm, far start u >= alpha + l - 2wm, alpha+u+l > 0), u >= 0
        assert w >= 0 and u >= b - 2 * wm and u + b > 0 and u >= 0, ("WIN hyp", name)
        f.inds.append((H, (u, True, u + w, True)))
        if b > 0:
            f.inds.append((-H, (max(a, Fr(0)), True, b, False)))
        if a <= 0:  # (-b, -a] cap [0, oo)
            if b > 0:
                f.inds.append((-H, (Fr(0), True, -a, True)))
            else:
                f.inds.append((-H, (-b, False, -a, True)))
        return f, Fr(0)
    raise ValueError(name)


def poly_min(b2, b4, u0, u1):
    """min over u in [u0,u1] (u1 None = oo) of b2 u + b4 u^2; None if -oo."""
    f = lambda u: b2 * u + b4 * u * u
    if u1 is None:
        if b4 < 0 or (b4 == 0 and b2 < 0):
            return None
        c = [u0]
    else:
        c = [u0, u1]
    if b4 > 0:
        uv = -b2 / (2 * b4)
        if uv >= u0 and (u1 is None or uv <= u1):
            c.append(uv)
    return min(f(u) for u in c)


def sup_diff(G, F, tN):
    """sup_{s>=0} G(s) - F(s); None if +oo."""
    bps = sorted({Fr(0), tN} | G.bps() | F.bps())
    def ind_part(fn, s):
        return sum(c * ind(iv, s) for c, iv in fn.inds)
    def coeffs(s_tail):
        k0 = F.t0 if s_tail else Fr(0)
        b2 = F.a2 + (F.t2 if s_tail else 0)
        b4 = F.a4 + (F.t4 if s_tail else 0)
        return k0, b2, b4
    best = None
    for p in bps:
        k0, b2, b4 = coeffs(p > tN)
        v = ind_part(G, p) - ind_part(F, p) - k0 - (b2 * p * p + b4 * p ** 4)
        best = v if best is None or v > best else best
    for i, p in enumerate(bps):
        q = bps[i + 1] if i + 1 < len(bps) else None
        mid = (p + q) / 2 if q is not None else p + 1
        k0, b2, b4 = coeffs(mid > tN)
        mn = poly_min(b2, b4, p * p, None if q is None else q * q)
        if mn is None:
            return None
        v = ind_part(G, mid) - ind_part(F, mid) - k0 - mn
        best = v if v > best else best
    return best


TAG = re.compile(r"x\[([^,]+),([^\]]+)\] mu\[([^,]+),([^\]]+)\] (LP2|LP3)(?: nu\[([^,]+),([^\]]+)\])? (\S+)")


def params(x1):
    return (Fr(1, 16), Fr(8)) if x1 <= 4 else (Fr(1, 8), Fr(14))


def verify_cert(c):
    mt = TAG.fullmatch(c["tag"])
    x0, x1, m0, m1 = (Fr(v) for v in mt.group(1, 2, 3, 4))
    kind, cons = mt.group(5), mt.group(8)
    _, tN = params(x1)
    ctx = {"tN": tN, "T": False}
    if kind == "LP2":
        ctx.update(vlo=max(Fr(0), x0 - m1 * m1), vhi=x1 - m0 * m0, wm=m1, psi=psi_lp2(x1, m0, m1))
        G = gbar_lp2(x0, x1, m0, m1)
        piece = None
    else:
        n0, n1 = Fr(mt.group(6)), min(Fr(mt.group(7)), m1)
        ctx.update(vlo=max(Fr(0), x0 - m1 * m1 - n1 * n1), vhi=x1 - m0 * m0 - n0 * n0, wm=n1,
                   psi=psi_lp3(x1, m0, m1, n0, n1))
        G = gbar_lp3(x0, x1, m0, m1, n0, n1)
        piece = (n0, n1)
    assert ctx["vhi"] >= 0
    F = Fn()
    by = Fr(0)
    for name, ys in c["duals"]:
        y = Fr(ys)
        assert y >= 0, ("negative dual", name)
        f, b = row_fn(name, ctx)
        F.add(f, y)
        by += y * b
    sd = sup_diff(G, F, tN)
    bound = None if sd is None else by + sd
    return (x0, x1, m0, m1), piece, bound, ctx["T"], kind


def main():
    certs = []
    for fn, run in (("logs/lp2_certs.jsonl", 1), ("logs/lp2_certs_run2.jsonl", 2)):
        for line in open(fn):
            certs.append((run, json.loads(line)))
    res = {}
    nok = nbad = 0
    worst = None
    for run, c in certs:
        cell, piece, bound, T, kind = verify_cert(c)
        ok = bound is not None and bound <= 0
        nok += ok; nbad += not ok
        if not ok:
            print("CERT-FAIL", c["tag"], bound, "worker:", c["bound"], flush=True)
        else:
            if worst is None or bound > worst[0]:
                worst = (bound, c["tag"])
        res.setdefault(cell, []).append((kind, piece, ok, T, run, c["hits"], bound))
    print("certificates verified", nok, "failed", nbad)
    print("least negative verified bound", float(worst[0]), worst[1])
    cells = json.load(open("logs/lp2_cells.json"))["cells"]
    tally = {}
    for c in cells:
        st = c["status"]
        if st not in ("new-uncond", "new-T"):
            continue
        key = tuple(Fr(c[k]) for k in ("x0", "x1", "mu0", "mu1"))
        x0, x1, m0, m1 = key
        lst = res.get(key, [])
        verdict, usedT = None, False
        lp2 = [r for r in lst if r[0] == "LP2" and r[2]]
        if lp2:
            unc = [r for r in lp2 if not r[3]]
            verdict, usedT = "ok-LP2", not unc
        else:
            pcs = sorted((r[1], r[3]) for r in lst if r[0] == "LP3" and r[2])
            # cover [0, m1] by verified pieces; gaps allowed only where x1 - m0^2 - g0^2 < 0
            cur, good = Fr(0), True
            for (a, b), T in pcs:
                if a > cur:
                    if not (x1 - m0 * m0 - cur * cur < 0):
                        good = False
                        break
                if b > cur:
                    cur = b
                    usedT |= T
            if good and cur < m1 and not (x1 - m0 * m0 - cur * cur < 0):
                good = False
            verdict = "ok-LP3" if good else "NOT-COVERED"
        hits = sum(r[5] for r in lst if r[2])
        lab = f"{verdict}{'-T' if usedT else ''}"
        tally[(st, lab)] = tally.get((st, lab), 0) + 1
        if verdict == "NOT-COVERED" or (st == "new-uncond") == usedT or hits == 0:
            print("CELL", st, lab, "hits", hits, [str(v) for v in key], "runs", sorted({r[4] for r in lst}))
    for k, v in sorted(tally.items()):
        print("tally", k, v)


if __name__ == "__main__":
    main()
