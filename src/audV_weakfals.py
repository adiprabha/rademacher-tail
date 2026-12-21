"""Auditor V: exact falsifier for (B3) weak inequality q1+2q2+2q3+2q4<=1 on
two-component lattice-unimodal laws (delta=1 <= b): mixture of uniform{-m1..m1} and
uniform{-m2..m2} (same parity), weight p=k/20 on the first; a>=b integers, b>=1.
Also records the max of the strong sum q1+..+q4 (expected to exceed 1/2 sometimes)."""
from fractions import Fraction as F
from src.audV_blind import tail_gt
best_w = (F(0), None); best_s = (F(0), None)
for par in (0, 1):
    for m1 in range(par, 31, 2):
        for m2 in range(m1, 41, 2):
            for k in range(0, 21):
                p = F(k, 20)
                law = {}
                for (mm, wt) in ((m1, p), (m2, 1 - p)):
                    for v in range(-mm, mm + 1, 2):
                        law[v] = law.get(v, 0) + wt / (mm + 1)
                var = sum(w * v * v for v, w in law.items())
                for a in range(1, 5):
                    for b in range(1, a + 1):
                        S2 = 2 * (a * a + b * b + var)
                        q = [tail_gt(law, c, S2) for c in (a + b, a - b, b - a, -a - b)]
                        w = q[0] + 2 * (q[1] + q[2] + q[3]); s = sum(q)
                        if w > best_w[0]: best_w = (w, (par, m1, m2, k, a, b))
                        if s > best_s[0]: best_s = (s, (par, m1, m2, k, a, b))
print("max weak LHS =", best_w[0], float(best_w[0]), "at (par,m1,m2,20p,a,b) =", best_w[1], " violates:", best_w[0] > 1)
print("max strong sum =", best_s[0], float(best_s[0]), "at", best_s[1], " >1/2:", best_s[0] > F(1, 2))
