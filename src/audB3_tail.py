"""Auditor B3: rigorous exact test of the tail lemma (25)
  Q_Y(T) <= C_eta(D,v) e^{-D z} p_x   whenever  T >= x+1, T >= v + Delta + z, x <= Delta + eta,
(Q_Y(T) = Pr(Y >= T), p_x = Pr(|Y-x| <= 1), weights in (0,1], v = sum w^2,
Delta, eta, z >= 0, D > 0) on explicit Y. For each instance we take the extremal
T = max(x+1, v+Delta+z), Delta = max(0, x - eta). The right side is bounded BELOW
rigorously (C_lower, exp lower enclosure), so 'ok' is a rigorous verification of the
instance; we also report the tightest ratio Q / RHS_lower.
"""
from fractions import Fraction as Fr
from src.audB3_ineq import law
from src.audB3_exact import C_lower, exp_enc


def main():
    worst = (Fr(0), None)
    n = viol = 0
    Ys = [[Fr(1)] * k for k in (1, 2, 3, 4, 6, 10)] + [[Fr(1, 2)] * k for k in (2, 4, 8, 12)] + \
         [[Fr(1), Fr(1, 2), Fr(1, 3)], [Fr(3, 4)] * 5 + [Fr(1)] * 3]
    for ws in Ys:
        L = law(ws)
        v = sum(w * w for w in ws)
        for eta in (Fr(0), Fr(1)):
            for D in (Fr(1), Fr(3, 2), Fr(2)):
                for x in [Fr(j, 2) for j in range(0, 9)]:
                    px = sum(p for y, p in L if abs(y - x) <= 1)
                    if px == 0:
                        continue
                    Delta = max(Fr(0), x - eta)
                    Clo = C_lower(eta, D, v, 60)
                    for z in (Fr(0), Fr(1, 2), Fr(1), Fr(2), Fr(4)):
                        T = max(x + 1, v + Delta + z)
                        Q = sum(p for y, p in L if y >= T)
                        rhs = Clo * exp_enc(-D * z)[0] * px
                        n += 1
                        if Q > rhs:
                            viol += 1
                            print("not verified", ws, eta, D, x, z, float(Q), float(rhs))
                        r = Q / rhs
                        if r > worst[0]:
                            worst = (r, (len(ws), str(ws[0]), str(eta), str(D), str(x), str(z)))
    print("instances", n, "unverified", viol, "max Q/RHS_lower", float(worst[0]), worst[1])


if __name__ == "__main__":
    main()
