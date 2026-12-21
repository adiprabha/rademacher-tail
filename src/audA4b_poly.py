"""Auditor A4b: generic exact verification of a Chebyshev-form minorant  P <= 1[z >= 0]
(and the stronger  P <= 1[z > 0]) on [-1, 1].  Written BEFORE the external document was
opened; used in Stage 2 on the document's coefficients.

Methods (all exact rationals):
  M1  Sturm: number of distinct real roots of P in (-1, 0) and of P - 1 in (0, 1), plus the
      exact values at -1, 0, 1 and exact handling of a root at an endpoint;
  M2  critical points: isolate all roots of P' in (-1, 1), enclose P there -> enclosures of
      max_[-1,0] P and max_[0,1] P;
  M3  adaptive Bernstein subdivision (independent of Sturm);
  M4  the eight quarter-interval Bernstein maxima (the document's method), reported exactly.
"""
from fractions import Fraction as F
from src.audA4b_lib import (cheb_to_mono, peval, sturm_chain, sturm_count, isolate_roots,
                            max_on_interval, bernstein_coeffs, bern_certify, padd, pder, dec)


def verify(C, scale, label):
    P = [F(c, scale) for c in cheb_to_mono(C)]
    P = [F(x) for x in P]
    Q = padd(P, [F(-1)])
    out = {}
    print(f"[{label}] degree {len(P) - 1}; Chebyshev coefficients (x{scale}): {C}")
    vm1, v0, v1 = peval(P, F(-1)), peval(P, F(0)), peval(P, F(1))
    print(f"  P(-1) = {vm1} = {dec(vm1, 10)};  P(0) = {v0} = {dec(v0, 10)};  P(1) = {v1} = {dec(v1, 10)}")
    out["P(0)"] = v0
    # M1 Sturm
    chP, chQ = sturm_chain(P), sturm_chain(Q)
    assert vm1 != 0
    if v0 != 0:
        nneg = sturm_count(chP, F(-1), F(0))
        print(f"  M1: distinct roots of P in (-1,0): {nneg}; sign P(-1) {'<0' if vm1 < 0 else '>0'}, "
              f"P(0) {'<0' if v0 < 0 else '>0'}")
        out["P<0 on [-1,0]"] = (nneg == 0 and vm1 < 0 and v0 < 0)
    else:
        # P(0) = 0: count roots in (-1, -e) for all small e by counting in (-1, 0] minus the root 0
        # (sturm_count needs a non-root endpoint; use a tiny rational e and shrink until stable)
        e = F(1, 10 ** 6)
        while peval(P, -e) == 0:
            e /= 10
        nneg = sturm_count(chP, F(-1), -e)
        nloc = sturm_count(chP, -e, e)
        print(f"  M1: P(0) = 0 exactly; roots in (-1,-{e}): {nneg}; roots in (-{e},{e}): {nloc}")
        out["P<0 on [-1,0)"] = (nneg == 0 and nloc == 1 and vm1 < 0)
    qv0, qv1 = peval(Q, F(0)), peval(Q, F(1))
    assert qv0 != 0
    if qv1 != 0:
        npos = sturm_count(chQ, F(0), F(1))
        print(f"  M1: distinct roots of P-1 in (0,1): {npos}; (P-1)(0) {'<0' if qv0 < 0 else '>0'}, "
              f"(P-1)(1) {'<0' if qv1 < 0 else '>0'}")
        out["P<1 on [0,1]"] = (npos == 0 and qv0 < 0 and qv1 < 0)
    else:
        e = F(1, 10 ** 6)
        while peval(Q, 1 - e) == 0:
            e /= 10
        npos = sturm_count(chQ, F(0), 1 - e)
        print(f"  M1: P(1) = 1 exactly; roots of P-1 in (0,1-{e}): {npos}")
        out["P<=1 on [0,1]"] = (npos == 0 and qv0 < 0 and peval(Q, 1 - e) < 0)
    # M2 critical points
    dP = pder(P)
    crit = isolate_roots(dP, F(-1) - F(1, 10 ** 9), F(1) + F(1, 10 ** 9), F(1, 10 ** 30))
    print(f"  M2: P' has {len(crit)} distinct real roots in [-1,1]; P at them:")
    for (l, r) in crit:
        m = (l + r) / 2
        print(f"       z = {dec(m, 12)}   P = {dec(peval(P, m), 12)}")
    L1, U1, x1 = max_on_interval(P, F(-1), F(0))
    L2, U2, x2 = max_on_interval(P, F(0), F(1))
    print(f"  M2: max_[-1,0] P in [{dec(L1, 12)}, {dec(U1, 12)}] at z ~ {dec(x1, 10)}")
    print(f"  M2: max_[0,1]  P in [{dec(L2, 12)}, {dec(U2, 12)}] at z ~ {dec(x2, 10)}")
    out["max_neg"] = (L1, U1, x1)
    out["max_pos"] = (L2, U2, x2)
    # M3 adaptive Bernstein (strict versions; skipped where the maximum equals the bound)
    try:
        n1 = bern_certify(P, F(-1), F(0), F(0), max_depth=30)
        print(f"  M3: P < 0 on [-1,0] by adaptive Bernstein, {n1} pieces")
        out["M3 neg"] = True
    except AssertionError as ex:
        print(f"  M3: strict P < 0 on [-1,0] NOT provable by subdivision (undecided piece {ex.args[0][1:]})")
        out["M3 neg"] = False
    try:
        n2 = bern_certify(P, F(0), F(1), F(1), max_depth=30)
        print(f"  M3: P < 1 on [0,1] by adaptive Bernstein, {n2} pieces")
        out["M3 pos"] = True
    except AssertionError as ex:
        print(f"  M3: strict P < 1 on [0,1] NOT provable by subdivision (undecided piece {ex.args[0][1:]})")
        out["M3 pos"] = False
    # M4 quarter-interval Bernstein maxima
    q = []
    for k in range(8):
        a, b = F(-1) + F(k, 4), F(-1) + F(k + 1, 4)
        mb = max(bernstein_coeffs(P, a, b))
        q.append(mb)
        bound = 0 if k < 4 else 1
        print(f"  M4: [{a}, {b}]  max Bernstein coeff = {mb} = {dec(mb, 12)}   (need <= {bound}: "
              f"{'ok' if mb <= bound else 'FAIL'})")
    out["quarter"] = q
    return out


if __name__ == "__main__":
    from src.audA4b_own import C, SCALE
    verify(C, SCALE, "own")
