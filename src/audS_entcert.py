"""Auditor S: independent semi-infinite verifier of the 3 ENT certificates.

    python3 -m src.audS_entcert

Uses ONLY the dual multipliers (V-, HO v=8, ENT) from logs/lp3_entropy_certs.json and the
cell box.  No mesh: proves, for every s >= 0,
    cbar(s) - yV s^2 - yH 1{s>=8} - yE s^2 log s^2 <= Mx
where cbar(s) >= sup_{(x,mu) in cell} (1/2)[g(s+mu) + g(|s-mu|)], and then
    E g(|R|) <= Mx + yV vhi + yH * 2exp(-32/vhi) + yE * max_q (q log q + c q) = bound.
Everything exact (Fractions; logs and exps bracketed by rational series bounds).
"""
import json
from fractions import Fraction as F

from src.audS_blind import log_bounds, CONST


def exp_neg_hi(z, K=80):
    """rational upper bound of e^{-z}, z >= 0: 1 / sum_{k<=K} z^k/k!."""
    s, t = F(0), F(1)
    for k in range(K + 1):
        s += t
        t = t * z / (k + 1)
    return 1 / s


def thresholds(x0, m0, m1):
    """envelope thresholds (strict 's > theta' for positive terms)."""
    def minmax(f1, f2):  # min over mu in [m0,m1] of max(f1(mu), f2(mu)); f1 incr, f2 decr linear
        # crossing: evaluate at endpoints and at crossing if inside
        cands = [m0, m1]
        # solve f1 = f2 by bisection-free: both linear -> use two-point form
        a1, b1 = f1(F(0)), f1(F(1)) - f1(F(0))
        a2, b2 = f2(F(0)), f2(F(1)) - f2(F(0))
        if b1 != b2:
            mu = (a2 - a1) / (b1 - b2)
            if m0 <= mu <= m1:
                cands.append(mu)
        return min(max(f1(u), f2(u)) for u in cands)
    near = [minmax(lambda u: 1 + u, lambda u: x0 - u),            # A - mu
            minmax(lambda u: 1 + u, lambda u: x0 + F(1, 2) - u),  # B - mu
            minmax(lambda u: 1 + 3 * u, lambda u: 2 * x0 - u)]    # C - mu
    A0 = max(x0, 1 + 2 * m0)
    B0 = max(x0 + F(1, 2), 1 + 2 * m0)
    C0 = max(2 * x0, 1 + 4 * m0)
    far = [A0 + m0, B0 + m0, C0 + m0]
    return near, far


def cbar(s, near, far, m0, m1):
    v = F(0)
    v += sum(F(1, 2) for th in near if s > th)
    v += sum(F(1, 2) for th in far if s > th)
    if s + m1 <= 1:                       # -1{s+mu<=1} for all mu in the cell
        v -= F(1, 2)
    if m1 - 1 <= s <= m0 + 1:             # -1{|s-mu|<=1} for all mu in the cell
        v -= F(1, 2)
    return v


def u_hi(s, yV, yE):
    """upper bound of -yV s^2 - yE s^2 log s^2."""
    if s == 0:
        return F(0)
    lo, _ = log_bounds(s * s)
    return -yV * s * s - yE * s * s * lo


def verify(cell, duals):
    x0, x1, m0, m1 = map(F, cell)
    vlo, vhi = x0 - m1 * m1, x1 - m0 * m0
    d = dict((k, F(v)) for k, v in duals)
    hk = [k for k in d if k.startswith("HO v=")]
    assert len(hk) == 1 and set(d) == {"V-", "ENT", hk[0]}, d
    v = F(hk[0].split("=")[1])
    yV, yH, yE = d["V-"], d[hk[0]], d["ENT"]
    assert yV >= 0 and yH >= 0 and yE > 0
    near, far = thresholds(x0, m0, m1)
    bps = sorted(set(near + far + [1 - m1, m1 - 1, m0 + 1, v] + [F(0)]))
    bps = [b for b in bps if b >= 0]
    # unconstrained max of u: s*^2 = exp(-1 - yV/yE), u(s*) = yE s*^2
    z = 1 + yV / yE
    sstar2_hi = exp_neg_hi(z)
    # s*^2 lower bound for location: e^{-z} >= T_K(-z)?  use bracket via log: compare s^2 with
    # bounds: s^2 < s*^2 iff log s^2 < -z.  We only need: on an interval [a,b], sup u <=
    #   u(b) if log b^2 <= -z (u increasing), u(a) if log a^2 >= -z, else yE*sstar2_hi.
    def sup_u(a, b):  # b None = infinity
        if b is not None and b > 0 and log_bounds(b * b)[1] <= -z:
            return u_hi(b, yV, yE)
        if a > 0 and log_bounds(a * a)[0] >= -z:
            return u_hi(a, yV, yE)
        return yE * sstar2_hi
    Mx = None
    pieces = []
    for i, b in enumerate(bps):  # point pieces
        val = cbar(b, near, far, m0, m1) + u_hi(b, yV, yE) - (yH if b >= v else 0)
        pieces.append(("pt", b, val))
        nb = bps[i + 1] if i + 1 < len(bps) else None
        mid = (b + nb) / 2 if nb is not None else b + 1
        val = cbar(mid, near, far, m0, m1) + sup_u(b, nb) - (yH if mid >= v else 0)
        pieces.append(("gap", (b, nb), val))
    Mx = max(p[2] for p in pieces)
    arg = max(pieces, key=lambda p: p[2])
    ho = 2 * exp_neg_hi(v * v / (2 * vhi))
    ent = max(q * log_bounds(q)[1] + CONST[1] * q for q in (vlo, vhi))
    bound = Mx + yV * vhi + yH * ho + yE * ent
    print(f"cell {cell}: HO level v={v}, vlo={vlo} vhi={vhi} yV={float(yV):.6g} yH={float(yH):.6g} yE={float(yE):.6g}")
    print(f"  near thresholds {[str(t) for t in near]}, far {[str(t) for t in far]}")
    print(f"  sup_s G(s) <= {float(Mx):.10f} attained on {arg[0]} {arg[1]}")
    print(f"  HO rhs {float(ho):.3e}, ENT rhs {float(ent):.10f}")
    print(f"  independent bound = {float(bound):.10f}  ({'NEGATIVE: certifies S on cell' if bound < 0 else 'NOT negative'})")
    return bound


def main():
    dd = json.load(open("logs/lp3_entropy_certs.json"))
    for c in dd["certs"]:
        cell = c["tag"].split("[", 1)[1].rstrip("]").replace("'", "").split(", ")
        b = verify(cell, c["duals"])
        print(f"  worker bound {float(F(c['bound'])):.10f}; mine {'<=' if b <= F(c['bound']) else '>'} worker's")


if __name__ == "__main__":
    main()
