"""Fake laws for the lp2 constraint set (exact).  python3 -m src.lp2_fake

1-peel fake: a REAL integer list W (sorted desc, w1 > w2), scale h, but peel m := w2 (pretend w2 is
the largest step).  Then R = m eps + R' with R' = W minus one copy of w2, which has a step w1 > m.
V, F+, Hoeffding, T1, T2 hold automatically (R, R' are real Rademacher sums); we check exactly
F- (E R'^4 >= 3q^2 - 2m^2 q) and Lemma R with step bound m for R' on the (1/2)Z window grid,
and report E g(|R|) with the cuts of S computed from mu = m/h.  Positive value = the LP cannot
exclude this law; the only violated property is 'R' has steps <= m'.
"""
from fractions import Fraction as Fr

import numpy as np

from src import poly
from src.lp_validate import law_abs, lists


def lemmaR_ok(ws, m):
    co = poly.subset_counts(ws) if ws else [1]
    L = len(co) - 1
    off = 2 * L + 4
    cnt = np.zeros(2 * off + 2, dtype=np.int64)
    for j, n in enumerate(co):
        cnt[2 * (L - 2 * j) + off] += n
    cum = np.concatenate([[0], np.cumsum(cnt)])
    def mass(lo, hi):
        lo = max(lo, -off); hi = min(hi, off)
        return 0 if hi < lo else int(cum[hi + off + 1] - cum[lo + off])
    for a in range(-2 * L - 2, 2 * L + 3):
        for l in range(4 * m, 4 * L + 5):
            near = mass(a, a + l - 1)
            for u in range(max(a + l - 4 * m, -a - l + 1), 2 * L + 3):
                if mass(u, u + l - 4 * m) > near:
                    return False
    return True


def main():
    best = []
    for W in lists(6, 5):
        W = list(W)
        if len(W) < 2 or W[0] == W[1]:
            continue
        m = W[1]
        Rp = [W[0]] + W[2:]
        q = sum(v * v for v in Rp)
        E4 = sum(n * (len(poly.subset_counts(Rp)) - 1 - 2 * j) ** 4 for j, n in enumerate(poly.subset_counts(Rp))) / Fr(2 ** len(Rp))
        if E4 < 3 * q * q - 2 * m * m * q:
            continue
        lawR = law_abs(W)
        Q = sum(v * v for v in W)
        for k in range(1, 4 * sum(W) + 1):
            h = Fr(k, 4)
            x, mu = Fr(Q) / (h * h), Fr(m) / h
            A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + Fr(1, 2)); C = max(1 + 4 * mu, 2 * x)
            val = sum(p * ((Fr(v) / h > A) + (Fr(v) / h > B) + (Fr(v) / h > C) - (Fr(v) / h <= 1)) for v, p in lawR.items())
            if val > 0:
                best.append((val, W, h, x, mu))
    best.sort(key=lambda t: (-t[0]))
    shown = 0
    for val, W, h, x, mu in best:
        if not lemmaR_ok([W[0]] + W[2:], W[1]):
            continue
        print(f"FAKE W={W} h={h} m=w2={W[1]} x={x} ({float(x):.4f}) mu={mu} ({float(mu):.4f}) E g = {val} ({float(val):.4f})")
        shown += 1
        if shown >= 12:
            break
    print("candidates with positive value before Lemma-R filter:", len(best))




def point_fake():
    """Exact fake law at (x, mu) = (2, 3/4), h = 1:  |R'| in {1/4+e, 7/4+e, far atoms}, e = 1/1000.
    Masses from a small float LP, rationalised, then V fixed exactly; every check exact."""
    from scipy.optimize import linprog
    import math
    e = Fr(1, 1000)
    x, mu = Fr(2), Fr(3, 4)
    q = x - mu * mu
    at = [Fr(1, 4) + e, Fr(7, 4) + e] + [Fr(k, 8) for k in range(15, 27)]   # far atoms 15/8..13/4
    A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + Fr(1, 2)); C = max(1 + 4 * mu, 2 * x)
    g = lambda r: (r > A) + (r > B) + (r > C) - (r <= 1)
    G = [Fr(g(s + mu) + g(abs(s - mu)), 2) for s in at]
    L4 = 3 * q * q - 2 * mu * mu * q
    n = len(at)
    Aub = [[-float(s ** 4) for s in at], [float(s ** 4) for s in at]]
    bub = [-float(L4) * 1.0001, float(3 * q * q)]
    for i, s in enumerate(at):   # Hoeffding at each atom (worst v = atom)
        Aub.append([1.0 if t >= s else 0.0 for t in at]); bub.append(2 * math.exp(-float(s * s) / (2 * float(q))) * 0.999)
    r = linprog([-float(v) for v in G], A_ub=Aub, b_ub=bub, A_eq=[[1.0] * n, [float(s * s) for s in at]],
                b_eq=[1.0, float(q)], bounds=[(0, None)] * n, method="highs")
    p = [Fr(v).limit_denominator(10 ** 6) if v > 1e-9 else Fr(0) for v in r.x]
    # fix V and total mass exactly using the two main atoms
    S0 = sum(p[2:]); S2 = sum(pi * s * s for pi, s in zip(p[2:], at[2:]))
    a2, b2 = at[0] ** 2, at[1] ** 2
    p[1] = (q - S2 - (1 - S0) * a2) / (b2 - a2); p[0] = 1 - S0 - p[1]
    law = [(s, pi) for s, pi in zip(at, p) if pi > 0]
    E2 = sum(pi * s * s for s, pi in law); E4 = sum(pi * s ** 4 for s, pi in law)
    val = sum(pi * Fr(g(s + mu) + g(abs(s - mu)), 2) for s, pi in law)
    ok = all(pi >= 0 for _, pi in law) and sum(pi for _, pi in law) == 1 and E2 == q
    print("POINT FAKE (x, mu) = (2, 3/4), law of |R'|:", [(str(s), str(pi)) for s, pi in law])
    print(" masses>=0, sum 1, E s^2 = q exactly:", ok, "| E s^4 =", float(E4), "in [", float(L4), ",", float(3 * q * q), "]:", L4 <= E4 <= 3 * q * q)
    hoef = all(sum(pi for t, pi in law if t >= s) <= 2 * math.exp(-float(s * s) / (2 * float(q))) for s, _ in law)
    print(" Hoeffding at every atom (float, margin 0.1%):", hoef)
    T2 = sum(pi for s, pi in law if s * s <= q)
    T1 = sum(pi * Fr((((s + mu) ** 2 <= x) + ((s - mu) ** 2 <= x)), 2) for s, pi in law)
    print(" T1 Pr(|R|<=sqrt x) =", T1, ">= 1/2:", T1 >= Fr(1, 2), "| T2 Pr(|R'|<=sqrt q) =", T2, ">= 1/2:", T2 >= Fr(1, 2))
    # Lemma R with bound mu on the signed symmetric law, on the grid (1/D)Z, D = 8000
    D = 8000
    pts = {}
    for s, pi in law:
        for sg in ((1, -1) if s > 0 else (1,)):
            k = int(sg * s * D); assert Fr(k, D) == sg * s
            pts[k] = pts.get(k, Fr(0)) + (pi / 2 if s > 0 else pi)
    keys = sorted(pts)
    crit = sorted({k + d for k in keys for d in (-1, 0, 1)} | {k + d - int(2 * mu * D) for k in keys for d in (-1, 0, 1)}
                  | {-k + d for k in keys for d in (-1, 0, 1)})
    def mass(lo, hi, closed_hi):
        return sum(v for k, v in pts.items() if lo <= k and (k <= hi if closed_hi else k < hi))
    M2 = int(2 * mu * D)
    worst = None
    for a in crit:
        for b in crit:
            l = b - a
            if l < M2:
                continue
            near = mass(a, b, False)
            for u in crit:
                if u >= b - M2 and u + b > 0:
                    far = mass(u, u + l - M2, True)
                    d = far - near
                    worst = d if worst is None or d > worst else worst
    print(" Lemma R (bound mu) over all windows with endpoints in the critical set (atoms, atoms-2mu, -atoms, +-1/D): max(far-near) =", worst)
    print(" E g(|R|) =", val, "=", float(val))


if __name__ == "__main__":
    import sys as _s
    if len(_s.argv) > 1 and _s.argv[1] == "point":
        point_fake()
    else:
        main()
