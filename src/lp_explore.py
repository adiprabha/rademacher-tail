"""Float exploration (NOT evidence): primal LP over a fine atom grid for |R|.

Scale h = 1.  Parameters x = Q/h^2, mu = m/h.  Maximise
    Phi = H(A) + H(B) + H(C) - p,   p = Pr(|R| <= 1),
    A = max(1+2mu, x), B = max(1+2mu, x+1/2), C = max(1+4mu, 2x),
over laws of |R| (atoms on a grid, plus points just above every cut) subject to
the constraint families selected by --cons (letters):
  V  E R^2 = x
  F  E R^4 <= 3x^2 - 2mu^4                        (Rademacher: 3Q^2 - 2 sum w^4)
  T  Pr(|R| <= sqrt x) >= 1/2                     (Tomaszewski; Keller-Klein)
  W  Pr(|R| in [u, u+2-2mu]) <= 2p, u >= max(0+,1-2mu)   (reflection, mu < 1)
  M  Pr(|R| in [u, u+l-2mu]) <= Pr(|R| in [al, al+l)), al > 0, l > 2mu,
     u >= al + l - 2mu                             (reflection, any mu)
  Z  Pr(|R| in [u, u+l-2mu]) <= Pr(|R| in [0,l)) + Pr(R=0), u >= l-2mu
  G  Pr(|R| >= s) <= 2 exp(-s^2/(2x))              (Hoeffding)
Prints the LP value on a grid of (x, mu).  Value <= 0 means S would follow
from these constraints at that point (up to discretisation).
"""
import argparse
import math

import numpy as np
from scipy.optimize import linprog


def build(x, mu, cons, step=0.02, wstep=0.1):
    A = max(1 + 2 * mu, x)
    B = max(1 + 2 * mu, x + 0.5)
    C = max(1 + 4 * mu, 2 * x)
    rmax = max(C, math.sqrt(x)) * 1.6 + 3
    eps = 1e-7
    pts = set(np.round(np.arange(0, rmax, step), 9))
    cuts = [1.0, A, B, C, math.sqrt(x)]
    for c in cuts:
        pts.add(c)
        pts.add(c + eps)
    pts = np.array(sorted(pts))
    g = (pts > A + 1e-12).astype(float) + (pts > B + 1e-12) + (pts > C + 1e-12) - (pts <= 1 + 1e-12)
    Aeq = [np.ones_like(pts)]
    beq = [1.0]
    Aub, bub = [], []
    if "V" in cons:
        Aeq.append(pts ** 2)
        beq.append(x)
    if "F" in cons:
        Aub.append(pts ** 4)
        bub.append(3 * x * x - 2 * mu ** 4)
    if "T" in cons:
        Aub.append(-(pts <= math.sqrt(x) + 1e-12).astype(float))
        bub.append(-0.5)
    central = (pts <= 1 + 1e-12).astype(float)
    if "W" in cons and mu < 1:
        w = 2 - 2 * mu
        u = max(1e-6, 1 - 2 * mu)
        while u < rmax:
            ind = ((pts >= u - 1e-12) & (pts <= u + w + 1e-12)).astype(float)
            Aub.append(ind - 2 * central)
            bub.append(0.0)
            u += wstep
    if "M" in cons or "Z" in cons:
        for l in np.arange(2 * mu + 0.25, 2 * mu + 3.0, 0.25):
            for al in ([0.0] if "Z" in cons else []) + (list(np.arange(0.25, rmax, 0.25)) if "M" in cons else []):
                inner = ((pts >= al - 1e-12) & (pts < al + l - 1e-12)).astype(float)
                if al == 0.0:
                    inner = inner + (pts <= 1e-12)
                u = al + l - 2 * mu
                if u <= 0:
                    u = 1e-6
                while u < rmax:
                    ind = ((pts >= u - 1e-12) & (pts <= u + l - 2 * mu + 1e-12)).astype(float)
                    Aub.append(ind - inner)
                    bub.append(0.0)
                    u += wstep * 2
    if "G" in cons:
        for s in list(np.arange(0.5, rmax, 0.25)) + [A, B, C]:
            Aub.append((pts >= s - 1e-12).astype(float))
            bub.append(min(1.0, 2 * math.exp(-s * s / (2 * x))))
    return pts, g, Aeq, beq, Aub, bub


def solve(x, mu, cons, **kw):
    pts, g, Aeq, beq, Aub, bub = build(x, mu, cons, **kw)
    res = linprog(-g, A_ub=np.array(Aub) if Aub else None, b_ub=bub if Aub else None,
                  A_eq=np.array(Aeq), b_eq=beq, bounds=(0, None), method="highs")
    if res.status != 0:
        return None, None, None
    return -res.fun, pts, res.x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cons", default="VFTWMZ")
    ap.add_argument("--xs", default="0.25,0.5,0.75,1,1.5,2,3,4,6,9")
    ap.add_argument("--mus", default="0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.75,0.9,1,1.25,1.5,2")
    ap.add_argument("--show", default="")
    a = ap.parse_args()
    xs = [float(v) for v in a.xs.split(",")]
    mus = [float(v) for v in a.mus.split(",")]
    print("cons", a.cons, " rows mu, cols x; entries = LP max of H(A)+H(B)+H(C)-p")
    print("mu\\x  " + " ".join(f"{x:7.3g}" for x in xs))
    for mu in mus:
        row = []
        for x in xs:
            v, _, _ = solve(x, mu, a.cons)
            row.append("   inf " if v is None else f"{v:7.3f}")
        print(f"{mu:5.3g} " + " ".join(row))
    if a.show:
        x, mu = (float(v) for v in a.show.split(","))
        v, pts, sol = solve(x, mu, a.cons)
        print("fake law at x=%g mu=%g value %.5f" % (x, mu, v))
        for p_, s_ in zip(pts, sol):
            if s_ > 1e-9:
                print(f"  |R|={p_:.6f} mass {s_:.6f}")


if __name__ == "__main__":
    main()
