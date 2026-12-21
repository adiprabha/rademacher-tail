"""Auditor T3-F1, Stage 2: recompute EVERY numerical constant of external Theorem 3
(memos/external_round3.md lines 2249-2431) with own code.

Exact Fractions for rational statements; outward-rounded interval arithmetic
(src.audT3F1_iv) for everything involving exp / sqrt / integrals.  A check
passes only if it is CERTAIN on interval endpoints.  No float decides anything.

    python3 -m src.audT3F1_consts
"""
import sys
from fractions import Fraction as Fr
from math import comb

from src.audT3F1_iv import IV, exp, integrate

FAILS = []


def check(name, ok, detail=""):
    print("%-4s %s %s" % ("ok" if ok else "FAIL", name, detail))
    if not ok:
        FAILS.append(name)


def fl(x):
    """float for printing only."""
    if isinstance(x, IV):
        return "[%.9f, %.9f]" % (float(x.lower()), float(x.upper()))
    return "%.9f" % float(x)


def taylor_enclosure(t):
    """The document's own rational enclosure (lines 2398-2406), for Fraction 0 <= t <= 8."""
    assert 0 <= t <= 8
    s = Fr(0)
    term = Fr(1)
    for i in range(21):
        if i:
            term = term * t / i
        s += term
    rem = term * t / 21 / (1 - t / 22)
    return s, s + rem


def B(n):
    r = (n + 1) // 2
    return comb(2 * r, r)


def I_eta(eta, v, upto, pieces=1500):
    """enclosure of int_0^upto exp((1+eta)t - v t^2/2) dt (v, upto Fractions)."""
    return integrate(lambda t: exp(t * (1 + eta) - t.sq() * (v / 2)), 0, upto, pieces)


def main():
    # ---------------------------------------------------------------- B_n
    print("== B_n and balanced counts ==")
    from itertools import product
    for n in range(0, 13):
        cnt = 0
        for signs in product((1, -1), repeat=n):
            plus = signs.count(1)
            if abs(plus - (n - plus)) == n % 2:
                cnt += 1
        check("B_%d = #balanced assignments" % n, cnt == B(n), "count=%d C(2r,r)=%d" % (cnt, B(n)))
    check("B_n >= 2^(n/2), n<=400 (B_n^2 >= 2^n)", all(B(n) ** 2 >= 2 ** n for n in range(0, 401)))
    check("B_(n+2) >= 2 B_n, n<=400", all(B(n + 2) >= 2 * B(n) for n in range(0, 401)))
    check("B_3=B_4=6, B_5=B_6=20", B(3) == 6 and B(4) == 6 and B(5) == 20 and B(6) == 20)

    # ---------------------------------------------------------------- case v >= 10
    print("== case v >= 10 (lines 2249-2271) ==")
    e5 = exp(5)
    check("e^5 > 141", e5.gt(141), fl(e5))
    lo, hi = taylor_enclosure(Fr(5))
    check("e^5 > 141 via document's Taylor enclosure", lo > 141, "lower=%s" % fl(lo))
    check("e^(2/v) <= 5/4 for v>=10  (e^(1/5) <= 5/4)", exp(Fr(1, 5)).le(Fr(5, 4)), fl(exp(Fr(1, 5))))
    c10 = (IV.of(1) + Fr(9 * 10, 4)) / e5
    check("e^(-5)(1+90/4) < 1/6", c10.lt(Fr(1, 6)), fl(c10))
    check("exact: (1+9*10/4)/141 == 1/6 (so e^5>141 is exactly what is needed)", (1 + Fr(90, 4)) / 141 == Fr(1, 6))
    # monotonicity of e^{-v/2}(1+9v/4): derivative sign = 9/4 - (1+9v/4)/2 = (14-9v)/8 < 0 for v>14/9
    check("d/dv[e^(-v/2)(1+9v/4)] < 0 at v>=10: (14-9v)/8 < 0", (14 - 9 * 10) < 0)
    # true C_eta(1,10) for the record
    for eta in (0, 1):
        c = exp(Fr(-5)) * (IV.of(11) + 10 * I_eta(eta, Fr(10), 1))
        print("     true C_%d(1,10) in %s  (document bound 1/6 = 0.1667)" % (eta, fl(c)))
    em12 = exp(Fr(-1, 2))
    fac = (IV.of(2) + em12) * Fr(1, 3)        # 2*C*(1+e^-1/2+e^-n) with C<1/6, n>=0 (e^-n<=1)
    check("2*(1/6)*(1+e^-1/2+1) < 1  (so tail total <= (1+e^-2)^n p)", fac.lt(1), fl(fac))
    one_q = IV.of(1) + exp(-2)
    check("1+e^-2 < sqrt 2  ((1+e^-2)^2 < 2)", one_q.sq().lt(2), fl(one_q))

    # ---------------------------------------------------------------- second row D = 3/2
    print("== table row v >= 7/2, D = 3/2 (lines 2345-2351) ==")
    check("e^(4/7) < 9/5", exp(Fr(4, 7)).lt(Fr(9, 5)), fl(exp(Fr(4, 7))))
    check("e^(1/7) < 7/6", exp(Fr(1, 7)).lt(Fr(7, 6)), fl(exp(Fr(1, 7))))
    em = exp(Fr(-21, 16))                        # e^{(D^2/2-D)v} = e^{-3v/8} at v=7/2
    b0 = em * (Fr(9, 2) + Fr(21, 4) * Fr(7, 6))
    b1 = em * (Fr(9, 2) + Fr(21, 4) * Fr(9, 5))
    check("C_0(3/2,7/2) bound e^(-21/16)(1+7/2+(3/2)(7/2)(7/6)) <= 3", b0.le(3), fl(b0))
    check("C_1(3/2,7/2) bound e^(-21/16)(1+7/2+(3/2)(7/2)(9/5)) <= 31/8", b1.le(Fr(31, 8)), fl(b1))
    # monotone decrease of phi(v)=e^{-3v/8}(1+v+(3/2)v e^{k/v}) for v>=7/2:
    # phi' e^{3v/8} = (5/8 - 3v/8) + e^{k/v}[(3/2)(1-k/v) - (9/16)v]; both brackets <0 when v>=7/2 (k>0)
    check("monotonicity brackets at v>=7/2: 5/8-3v/8<0 and 3/2-(9/16)v<0", Fr(5, 8) - Fr(3, 8) * Fr(7, 2) < 0 and Fr(3, 2) - Fr(9, 16) * Fr(7, 2) < 0)
    # independent direct check: true C_eta(3/2,v) on a grid v in [7/2, 40], and tail bound beyond
    for eta, bound in ((0, Fr(3)), (1, Fr(31, 8))):
        worst = None
        v = Fr(7, 2)
        step = Fr(1, 8)
        ok = True
        while v < 40:
            v2 = v + step
            # on [v, v2]: e^{-3u/8} <= e^{-3v/8}; 1+u+u I(u) <= 1+v2+v2 I(v)  (I decreasing in v)
            val = exp(-Fr(3, 8) * v) * (IV.of(1) + v2 + v2 * I_eta(eta, v, Fr(3, 2), 300))
            if worst is None or val.hi > worst.hi:
                worst = val
            ok = ok and val.le(bound)
            v = v2
        # v >= 40: C <= e^{-3v/8}(1+v+(3/2)v e^{2/v}) <= e^{-15}(1+40+60 e^{1/20}) (decreasing)
        tailb = exp(-15) * (IV.of(41) + 60 * exp(Fr(1, 20)))
        ok = ok and tailb.le(bound)
        check("direct: sup_{v>=7/2} C_%d(3/2,v) <= %s (grid step 1/8 to 40 + tail)" % (eta, bound), ok,
              "sup enclosure upper %s ; tail %s" % (fl(worst.upper()), fl(tailb)))

    # ---------------------------------------------------------------- first row D = 2: I table
    print("== I_eta(i/2) table (lines 2359-2380) ==")
    M = {0: [Fr(13, 2), Fr(41, 10), Fr(29, 10), Fr(11, 5), Fr(9, 5), Fr(3, 2), Fr(13, 10), Fr(6, 5)],
         1: [Fr(28), Fr(151, 10), Fr(9), Fr(59, 10), Fr(21, 5), Fr(16, 5), Fr(13, 5), Fr(11, 5)]}
    for eta in (0, 1):
        for i in range(8):
            v = Fr(i, 2)
            true = I_eta(eta, v, 2, 1500)
            fj = [exp(Fr((1 + eta) * j, 3) - v * Fr(j * j, 18)) for j in range(7)]
            trap = exp(v / 72) * Fr(1, 6) * (fj[0] + 2 * (fj[1] + fj[2] + fj[3] + fj[4] + fj[5]) + fj[6])
            # the document's chain: I <= trap <= M
            check("I_%d(%s): true <= doc trapezoid bound <= table %s" % (eta, v, M[eta][i]),
                  true.hi <= trap.hi and trap.le(M[eta][i]) and true.le(M[eta][i]),
                  "true %s trap %s table %s" % (fl(true), fl(trap), fl(M[eta][i])))
            # same with the document's Taylor enclosure instead of my exp (rational, exact)
            tr_hi = Fr(0)
            for j in range(7):
                arg = Fr((1 + eta) * j, 3) - v * Fr(j * j, 18)
                if arg >= 0:
                    up = taylor_enclosure(arg)[1]
                else:
                    up = 1 / taylor_enclosure(-arg)[0]
                tr_hi += up * (1 if j in (0, 6) else 2)
            tr_hi = tr_hi * taylor_enclosure(v / 72)[1] / 6
            check("   same via document's Taylor enclosure (exact rational)", tr_hi <= M[eta][i], fl(tr_hi))
    check("exact closed forms: I_0(0)=e^2-1<=13/2, I_1(0)=(e^4-1)/2<=28",
          (exp(2) - 1).le(Fr(13, 2)) and ((exp(4) - 1) * Fr(1, 2)).le(28),
          "%s %s" % (fl(exp(2) - 1), fl((exp(4) - 1) * Fr(1, 2))))

    # ---------------------------------------------------------------- Bernstein
    print("== Bernstein coefficients (lines 2382-2396) ==")
    for eta, stated in ((0, Fr(9)), (1, Fr(61, 5))):
        mx = None
        for i in range(7):
            Mi, Mj = M[eta][i], M[eta][i + 1]
            b0 = 1 + Fr(i) * (1 + Mi) / 2
            b1 = 1 + ((i + 1) * (1 + Mi) + i * (1 + Mj)) / 4
            b2 = 1 + Fr(i + 1) * (1 + Mj) / 2
            # own derivation check: quadratic Qs = 1 + ((i+s)/2)(1 + Mi + s(Mj-Mi)); Bernstein b0,b1,b2
            for s in (Fr(0), Fr(1, 3), Fr(1, 2), Fr(7, 9), Fr(1)):
                q = 1 + (i + s) / 2 * (1 + Mi + s * (Mj - Mi))
                bern = b0 * (1 - s) ** 2 + 2 * b1 * s * (1 - s) + b2 * s ** 2
                assert q == bern, (eta, i, s)
            for bb in (b0, b1, b2):
                if mx is None or bb > mx[0]:
                    mx = (bb, i)
        check("max Bernstein coefficient, eta=%d: %s <= stated %s" % (eta, mx[0], stated), mx[0] <= stated,
              "attained on interval i=%d" % mx[1])
    # independent direct check of the uniform constants: sup_{0<=v<=7/2} 1+v+v I_eta(v)
    for eta, stated in ((0, Fr(9)), (1, Fr(61, 5))):
        worst = None
        ok = True
        steps = 140
        for k in range(steps):
            v = Fr(7, 2) * k / steps
            v2 = Fr(7, 2) * (k + 1) / steps
            val = IV.of(1) + v2 + v2 * I_eta(eta, v, 2, 400)     # I decreasing in v
            if worst is None or val.hi > worst.hi:
                worst = val
            ok = ok and val.le(stated)
        check("direct: sup_{0<=v<=7/2} C_%d(2,v) <= %s (grid 140, monotone bound)" % (eta, stated), ok,
              "sup upper enclosure %s" % fl(worst.upper()))
        endv = IV.of(1) + Fr(7, 2) + Fr(7, 2) * I_eta(eta, Fr(7, 2), 2, 1500)
        print("     true C_%d(2,7/2) in %s" % (eta, fl(endv)))

    # ---------------------------------------------------------------- final table (lines 2410-2419)
    print("== final brackets (lines 2410-2431) ==")
    e = exp(1)
    check("1+e^-4 <= 55/54  (e^4 >= 54)", exp(4).ge(54), fl(exp(4)))
    check("1+e^-1 <= 11/8   (e >= 8/3)", e.ge(Fr(8, 3)), fl(e))
    check("e^-6 <= 1/400    (n=3,D=2 and n=4,D=3/2)", exp(6).ge(400), fl(exp(6)))
    check("1+e^-3 <= 21/20  (e^3 >= 20)", exp(3).ge(20), fl(exp(3)))
    check("1+e^-3/4 <= 3/2  (e^(3/4) >= 2)", exp(Fr(3, 4)).ge(2), fl(exp(Fr(3, 4))))
    check("e^-9/2 <= 1/80   (n=3,D=3/2)", exp(Fr(9, 2)).ge(80), fl(exp(Fr(9, 2))))
    check("e^-8 <= 1/2000   (n=4,D=2)", exp(8).ge(2000), fl(exp(8)))
    rows = [
        ("n=3,D=2", 4 + Fr(122, 5) * (Fr(11, 8) * (Fr(55, 54) ** 3 - 1) + Fr(55, 54) ** 3 / 400), 2 * Fr(61, 5), Fr(122, 5)),
        ("n=3,D=3/2", 4 + Fr(31, 4) * (Fr(3, 2) * (Fr(21, 20) ** 3 - 1) + Fr(21, 20) ** 3 / 80), 2 * Fr(31, 8), Fr(31, 4)),
        ("n=4,D=2", 4 + 18 * (Fr(11, 8) * (Fr(55, 54) ** 4 - 1) + Fr(55, 54) ** 4 / 2000), 2 * Fr(9), Fr(18)),
        ("n=4,D=3/2", 4 + 6 * (Fr(3, 2) * (Fr(21, 20) ** 4 - 1) + Fr(21, 20) ** 4 / 400), 2 * Fr(3), Fr(6)),
    ]
    for name, val, twoC, stated2C in rows:
        check("%s: rational bound < 6 and prefactor 2C matches table" % name, val < 6 and twoC == stated2C,
              "value %s = %s" % (val, fl(val)))
    # own direct evaluation of the (28) bracket with the table constants but exact exponentials
    for n, D, C in ((3, Fr(2), Fr(61, 5)), (3, Fr(3, 2), Fr(31, 8)), (4, Fr(2), Fr(9)), (4, Fr(3, 2), Fr(3))):
        q = exp(-2 * D)
        opq = IV.of(1)
        for _ in range(n):
            opq = opq * (1 + q)
        br = 4 + 2 * C * ((opq - 1) * (1 + exp(-D / 2)) + opq * exp(-n * D))
        check("direct (28) bracket n=%d D=%s with table C=%s < B_n=%d" % (n, D, C, B(n)), br.lt(B(n)), fl(br))

    # n >= 5
    def G(n):
        return 4 + Fr(122, 5) * (Fr(3, 2) * (Fr(21, 20) ** n - 1) + Fr(21, 20) ** n / 1000)
    check("G_n dominates: 2C<=122/5 for all four table constants", max(2 * Fr(61, 5), 2 * Fr(31, 8), Fr(18), Fr(6)) <= Fr(122, 5))
    check("G_n dominates: 55/54 <= 21/20 and 11/8 <= 3/2", Fr(55, 54) <= Fr(21, 20) and Fr(11, 8) <= Fr(3, 2))
    check("G_n dominates: e^(-nD) <= 1/1000 for n>=5, D in {3/2,2}  (e^(15/2) >= 1000)", exp(Fr(15, 2)).ge(1000), fl(exp(Fr(15, 2))))
    check("G_5 < G_6 < 20", G(5) < G(6) < 20, "G_5=%s G_6=%s" % (fl(G(5)), fl(G(6))))
    # G_n = A + Bc r^n ; 2G_n - G_{n+2} = A + Bc r^n (2 - r^2) > 0 for n >= 0 iff Bc(2-r^2) > -A (r^n>=1)
    A = 4 - Fr(122, 5) * Fr(3, 2)
    Bc = Fr(122, 5) * (Fr(3, 2) + Fr(1, 1000))
    r = Fr(21, 20)
    check("G_(n+2) < 2 G_n for all n>=0: Bc(2-r^2) > -A", Bc * (2 - r * r) > -A, "%s > %s" % (fl(Bc * (2 - r * r)), fl(-A)))
    check("G_(n+2) < 2 G_n and G_n < B_n numerically for 5<=n<=300",
          all(G(n + 2) < 2 * G(n) for n in range(5, 301)) and all(G(n) < B(n) for n in range(5, 301)))
    # independent: direct bracket with table constants and exact exponentials for 5<=n<=60, all four combos
    ok = True
    worst = None
    for n in range(5, 61):
        for D, C in ((Fr(2), Fr(61, 5) if n % 2 else Fr(9)), (Fr(3, 2), Fr(31, 8) if n % 2 else Fr(3))):
            q = exp(-2 * D)
            opq = IV.of(1)
            for _ in range(n):
                opq = opq * (1 + q)
            br = 4 + 2 * C * ((opq - 1) * (1 + exp(-D / 2)) + opq * exp(-n * D))
            ok = ok and br.lt(B(n))
            ratio = float(br.upper()) / B(n)
            if worst is None or ratio > worst[0]:
                worst = (ratio, n, str(D))
    check("direct (28) bracket < B_n for 5<=n<=60, both rows", ok, "largest bracket/B_n ~%.4f at n=%d D=%s" % worst)

    # ---------------------------------------------------------------- Taylor enclosure itself
    print("== document's Taylor enclosure (lines 2398-2408) ==")
    ok = True
    for t in [Fr(k, 8) for k in range(0, 65)]:
        lo, hi = taylor_enclosure(t)
        ex = exp(t)
        ok = ok and lo <= ex.upper() and hi >= ex.lower() and IV.of(lo).le(IV(ex.hi, ex.hi)) and IV.of(hi).ge(IV(ex.lo, ex.lo))
    check("sum_{i<=20} t^i/i! <= e^t <= sum + t^21/(21!(1-t/22)) on t=k/8, 0<=t<=8 (vs own interval exp)", ok)

    print("RESULT failed checks: %d %s" % (len(FAILS), FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
