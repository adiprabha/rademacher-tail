"""Auditor T3-F1, Stage 1 (blind): rigorous constants for my own proof of the case n = 0, v >= 10.

Blind lemma (derived in memos/audit_T3_F1.md section 2; units h = 1, Y = sum w_i e_i, 0<=w_i<=1,
sum w_i^2 = v, closed window p(x) = Pr(|Y-x| <= 1)):
    for x >= 0 and v > x+1:   p(x) >= 1 / (4 v I(x+1, v)),   I(D,v) = int_0^inf e^{sD} cosh(s)^{-v} ds.
Hoeffding: Pr(|Y| > T) <= 2 exp(-T^2/(2v)).
Case n = 0: t2 >= v, t3 >= v + 1/2, t4 >= 2v, so (9) follows from
    1/(4 v I(1,v)) >= 2 e^{-v/2} (1 + e^{-1/2} + e^{-15})        for all v >= 10,
and since I(1,v) <= I(1,10) and e^{v/2}/v is increasing for v >= 2 it suffices to have
    e^5/10 >= 8 I(1,10) (1 + e^{-1/2} + e^{-15}).

Interval arithmetic only (src.audT3F1_iv); the decision is on interval endpoints.

    python3 -m src.audT3F1_blind
"""
from fractions import Fraction

from src.audT3F1_iv import IV, exp, cosh, integrate


def I_upper(D, v_int, A, pieces):
    """enclosure of int_0^A e^{sD} cosh(s)^{-v} ds plus the tail bound 2^v e^{-(v-D)A}/(v-D)."""
    def f(s):
        c = cosh(s)
        cp = IV.of(1)
        for _ in range(v_int):
            cp = cp * c
        return exp(s * D) / cp
    body = integrate(f, 0, A, pieces)
    tail = IV.of(2 ** v_int) * exp(IV.of(-(v_int - D) * A)) / (v_int - D)
    return body, IV(0, tail.hi)


def main():
    body, tail = I_upper(1, 10, Fraction(4), 4000)
    I = body + tail
    print("I(1,10) in [%.12f, %.12f]  (body %r, tail<= %.3e)" % (float(I.lower()), float(I.upper()), body, float(tail.upper())))
    lhs = exp(5) / 10
    rhs = I * 8 * (1 + exp(Fraction(-1, 2)) + exp(-15))
    print("e^5/10 in %r ;  8 I(1,10)(1+e^-1/2+e^-15) in %r ; certain inequality: %s" % (lhs, rhs, lhs.gt(rhs)))
    # the sharper form at v = 10 itself
    centre_lb = (IV.of(40) * I).inv()
    tails_ub = 2 * (exp(-5) + exp(-Fraction(441, 80)) + exp(-20))
    print("v=10: centre >= %.6f ; tails <= %.6f ; certain: %s" % (float(centre_lb.lower()), float(tails_ub.upper()), centre_lb.gt(tails_ub)))
    ok = lhs.gt(rhs) and centre_lb.gt(tails_ub)
    print("RESULT blind n=0 v>=10 constants certified: %s" % ok)
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
