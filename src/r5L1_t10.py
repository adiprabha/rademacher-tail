"""Reviewer L1 (round 5): rigorous certificates for T10(a), T10(b), T7.

C_eta(D,v) = e^{(D^2/2-D)v} (1 + v + v I(v)),  I(v) = int_0^D e^{(1+eta)t - v t^2/2} dt.
On a cell v in [va, vb]:  I is decreasing in v (integrand decreasing in v for t>0),
so C <= E_up(va) * (1 + vb + vb * Iup(va)), where E = e^{(D^2/2-D)v} (=1 for D=2,
decreasing for D=3/2), and Iup(va) = sum_k h * e^{(1+eta) t_{k+1} - va t_k^2/2}
(on [t_k, t_{k+1}] the exponent is <= that value).  All exps via exp_hi (rigorous).
Tail (D=3/2, v >= VT): I(v) <= K := int_0^D e^{(1+eta)t} dt = (e^{(1+eta)D}-1)/(1+eta),
and e^{-3v/8}(1+v(1+K)) is decreasing for v >= 8/3, so sup_{v>=VT} <= e^{-3VT/8}(1+VT(1+K)).
"""
import sys
from fractions import Fraction as Fr
from math import comb
from src.r5L1_iv import exp_hi, exp_lo, sqrt_hi

H = Fr(1, 2)


def I_up(D, eta, va, nt):
    h = Fr(D) / nt
    s = Fr(0)
    for k in range(nt):
        tk, tk1 = k * h, (k + 1) * h
        s += h * exp_hi((1 + eta) * tk1 - va * tk * tk / 2)
    return s


def C_up_cell(D, eta, va, vb, nt):
    D = Fr(D)
    E = exp_hi((D * D / 2 - D) * va)
    return E * (1 + vb + vb * I_up(D, eta, va, nt))


def sup_bound(D, eta, v0, v1, nv, nt):
    worst = Fr(0)
    arg = None
    step = (Fr(v1) - Fr(v0)) / nv
    for i in range(nv):
        va, vb = v0 + i * step, v0 + (i + 1) * step
        c = C_up_cell(D, eta, va, vb, nt)
        if c > worst:
            worst, arg = c, (va, vb)
    return worst, arg


def t10a():
    ok = True
    rows = [  # (D, eta, v0, v1, target)
        (Fr(2), 0, Fr(0), Fr(7, 2), Fr(9)),
        (Fr(2), 1, Fr(0), Fr(7, 2), Fr(61, 5)),
        (Fr(3, 2), 0, Fr(7, 2), Fr(10), Fr(3)),
        (Fr(3, 2), 1, Fr(7, 2), Fr(10), Fr(31, 8)),
    ]
    for D, eta, v0, v1, tgt in rows:
        nv = int((v1 - v0) * 40)
        w, arg = sup_bound(D, eta, v0, v1, nv, 200)
        good = w <= tgt
        ok &= good
        print(f"T10a D={D} eta={eta} v in [{v0},{v1}] cells={nv} nt=200: sup C <= {float(w):.6f} "
              f"(worst cell [{arg[0]},{arg[1]}]) target {tgt}={float(tgt)} -> {'OK' if good else 'FAIL'}")
    VT = Fr(10)
    for eta, tgt in ((0, Fr(3)), (1, Fr(31, 8))):
        D = Fr(3, 2)
        K = (exp_hi((1 + eta) * D) - 1) / (1 + eta)
        tail = exp_hi(-3 * VT / 8) * (1 + VT * (1 + K))
        good = tail <= tgt
        ok &= good
        print(f"T10a tail D=3/2 eta={eta} v>=10: C <= {float(tail):.6f} target {float(tgt)} -> {'OK' if good else 'FAIL'}")
    return ok


def B(n):
    if n == 0:
        return 1
    r = (n + 1) // 2
    return comb(2 * r, r)


def t10b():
    ok = True
    consts = {(Fr(2), 0): Fr(9), (Fr(2), 1): Fr(61, 5), (Fr(3, 2), 0): Fr(3), (Fr(3, 2), 1): Fr(31, 8)}
    worst_ratio = 0.0
    for n in range(3, 41):
        eta = n % 2
        for D in (Fr(2), Fr(3, 2)):
            C = consts[(D, eta)]
            q = exp_hi(-2 * D)
            br = 4 + 2 * C * (((1 + q) ** n - 1) * (1 + exp_hi(-D / 2)) + (1 + q) ** n * exp_hi(-n * D))
            good = br < B(n)
            ok &= good
            worst_ratio = max(worst_ratio, float(br / B(n)))
            if n <= 6:
                print(f"T10b n={n} D={D} eta={eta} C={C}: bracket <= {float(br):.6f} < B_n={B(n)} -> {'OK' if good else 'FAIL'}")
    print(f"T10b n=3..40 all rows: max bracket/B_n = {worst_ratio:.6f}; ok={ok}")
    # tail n >= 20: bracket <= 4 + 2*(61/5)*(1.05)^n*1.5 <= 40.6*1.05^n ; B_n >= 2^n/sqrt(2n+2)
    assert exp_hi(-3) < Fr(5, 100) and exp_hi(Fr(-3, 4)) < Fr(48, 100) and exp_hi(Fr(-9, 2)) < Fr(2, 100)
    lhs = Fr(40, 21) ** 40
    rhs = Fr(406, 10) ** 2 * 42
    good = lhs > rhs
    ok &= good
    print(f"T10b tail: e^-3<0.05, e^-3/4<0.48, e^-9/2<0.02 verified; (40/21)^40={float(lhs):.4e} > 40.6^2*42={float(rhs):.4e} -> {'OK' if good else 'FAIL'}")
    # check C(2r,r) >= 4^r/(2 sqrt r) numerically-exactly for r<=40 (proved by induction in memo)
    for r in range(1, 41):
        assert comb(2 * r, r) ** 2 * 4 * r >= 16 ** r
    return ok


def t7():
    ok = True
    # C_1(1,v) <= e^{-v/2}(1+v) + e^{-v/2} e^{2/v} sqrt(2 pi v), each term decreasing for v>=10 (memo).
    v = Fr(10)
    pi_hi = Fr(355, 113)
    bnd = exp_hi(-v / 2) * (1 + v + exp_hi(2 / v) * sqrt_hi(2 * pi_hi * v))
    good = bnd < Fr(1, 6)
    ok &= good
    print(f"T7a: C_eta(1,v) <= {float(bnd):.6f} for v>=10 (eta in {{0,1}}) ; < 1/6 -> {'OK' if good else 'FAIL'}")
    # cross-check with the grid bound at a few v (eta=1 is the larger)
    for va in (Fr(10), Fr(12), Fr(20)):
        c = C_up_cell(Fr(1), 1, va, va, 400)
        print(f"   grid upper bound C_1(1,{va}) <= {float(c):.6f}")
    # (1+e^-2)^n <= B_n: proof in memo; exact check n<=60 with upper bound of e^-2
    e2 = exp_hi(-2)
    for n in range(0, 61):
        assert (1 + e2) ** n <= B(n), n
    print("T7b: (1+e^-2)^n <= B_n verified exactly for n=0..60 (all n by proof in memo)")
    return ok


if __name__ == "__main__":
    a = t10a()
    b = t10b()
    c = t7()
    print("ALL OK" if (a and b and c) else "SOMETHING FAILED")
    sys.exit(0 if (a and b and c) else 1)
