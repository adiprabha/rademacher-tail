"""Auditor B3: NUMERICAL (50-digit Decimal) test of the tilt inequality (23)
   F'(t) - v t F(t) <= v e^{t(x+1)} p_x,   F(t) = E[e^{tY} f(Y)],
   f(y) = min(1, max(0, (y-x+1)/2)),  p_x = Pr(|Y-x| <= 1),  v = sum w_i^2,
for Y = sum w_i e_i with rational weights 0 < w_i <= 1, t >= 0, x >= 0.
Also tests the integrated form and Q_Y(x+1) <= v p_x/(x+1), F(0) <= (1+v) p_x.
The law of Y is computed exactly (Fractions); only exp is evaluated in Decimal.
Deterministic pseudo-random grid (seed fixed). Label: NUMERICAL.
"""
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 50


def law(ws):
    d = {Fr(0): 1}
    for w in ws:
        nd = {}
        for y, c in d.items():
            nd[y + w] = nd.get(y + w, 0) + c
            nd[y - w] = nd.get(y - w, 0) + c
        d = nd
    tot = 2 ** len(ws)
    return [(y, Fr(c, tot)) for y, c in d.items()]


def D(q):
    return Decimal(q.numerator) / Decimal(q.denominator)


def f(y, x):
    return min(Fr(1), max(Fr(0), (y - x + 1) / 2))


def test(ws, x, t, L):
    v = sum(w * w for w in ws)
    px = sum(p for y, p in L if abs(y - x) <= 1)
    F = sum(D(p * f(y, x)) * (D(t * y)).exp() for y, p in L)
    Fp = sum(D(p * f(y, x) * y) * (D(t * y)).exp() for y, p in L)
    lhs = Fp - D(v * t) * F
    rhs = D(v * px) * (D(t * (x + 1))).exp()
    return lhs, rhs, px, v


def main():
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    worst = None
    cnt = viol = 0
    for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 400):
        k = rnd.randint(1, 9)
        mode = rnd.random()
        if mode < 0.3:
            w0 = Fr(rnd.randint(1, 8), 8)
            ws = [w0] * k
        else:
            ws = [Fr(rnd.randint(1, 12), 12) for _ in range(k)]
        L = law(ws)
        v = sum(w * w for w in ws)
        for x in [Fr(0), Fr(1, 4), Fr(1, 2), Fr(1), Fr(3, 2), Fr(rnd.randint(0, 40), 10)]:
            px = sum(p for y, p in L if abs(y - x) <= 1)
            if px == 0:
                continue
            # corollaries (exact)
            Q = sum(p for y, p in L if y >= x + 1)
            F0 = sum(p * f(y, x) for y, p in L)
            assert Q <= v * px / (x + 1), (ws, x)
            assert F0 <= (1 + v) * px, (ws, x)
            for t in [Fr(0), Fr(1, 10), Fr(1, 2), Fr(1), Fr(3, 2), Fr(2), Fr(3), Fr(5)]:
                lhs, rhs, _, _ = test(ws, x, t, L)
                cnt += 1
                r = lhs / rhs
                if worst is None or r > worst[0]:
                    worst = (r, [str(w) for w in ws], str(x), str(t))
                if lhs > rhs:
                    viol += 1
                    print("VIOLATION (23)", ws, x, t, lhs, rhs)
    print("tests", cnt, "violations", viol)
    print("max lhs/rhs ratio", worst)
    # adversarial: single weight w, x placed so window catches one atom
    worst2 = None
    for w in [Fr(1), Fr(1, 2), Fr(9, 10)]:
        for k in [1, 2, 3]:
            L = law([w] * k)
            for xn in range(0, 61):
                x = Fr(xn, 20)
                px = sum(p for y, p in L if abs(y - x) <= 1)
                if px == 0:
                    continue
                for t in [Fr(j, 4) for j in range(0, 41)]:
                    lhs, rhs, _, _ = test([w] * k, x, t, L)
                    r = lhs / rhs
                    if worst2 is None or r > worst2[0]:
                        worst2 = (r, str(w), k, str(x), str(t))
                    if lhs > rhs:
                        print("VIOLATION (23) adv", w, k, x, t)
    print("adversarial grid max ratio", worst2)


if __name__ == "__main__":
    main()
