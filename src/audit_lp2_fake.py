"""Auditor K: exact check of the route-lp2 point fake at (x, mu) = (2, 3/4).

    python3 -m src.audit_lp2_fake
"""
from fractions import Fraction as Fr

from src.audit_lp2 import exp_neg_upper

H = Fr(1, 2)
x, mu = Fr(2), Fr(3, 4)
q = x - mu * mu
atoms = [(Fr(251, 1000), Fr(824826677641, 1496693698500)),
         (Fr(1751, 1000), Fr(666586245359, 1496693698500)),
         (Fr(13, 4), Fr(3517, 996799))]


def exp_neg_lower(y, K=80):
    """rational <= exp(-y) for 0 <= y <= 10: 1/(partial sum + remainder bound)."""
    s, t = Fr(1), Fr(1)
    for k in range(1, K):
        t = t * y / k
        s += t
    rem = t * y / K * 30000  # y^K/K! * e^y, e^10 < 30000
    return 1 / (s + rem)


def main():
    tot = sum(p for _, p in atoms)
    print("sum masses", tot, "all >= 0", all(p >= 0 for _, p in atoms))
    E2 = sum(p * s * s for s, p in atoms); E4 = sum(p * s ** 4 for s, p in atoms)
    print("q", q, "E s^2", E2, "== q", E2 == q)
    print("F+ E s^4 <= 3q^2:", E4 <= 3 * q * q, "| F- E s^4 >= 3q^2 - 2mu^2 q:", E4 >= 3 * q * q - 2 * mu * mu * q,
          float(3 * q * q - 2 * mu * mu * q), float(E4), float(3 * q * q))
    # Hoeffding: Pr(s >= v) <= 2 exp(-v^2/2q); worst v are the atoms
    ok = True
    for i, (s, _) in enumerate(atoms):
        tail = sum(p for _, p in atoms[i:])
        lb = 2 * exp_neg_lower(s * s / (2 * q))
        ok &= tail <= lb
        print(f"  HO at v={s}: Pr(s>=v)={float(tail):.6f} <= 2exp lower bound {float(lb):.6f}: {tail <= lb}")
    print("Hoeffding exact at all v:", ok)
    # law of R' signed, law of |R|
    sgn = {}
    for s, p in atoms:
        sgn[s] = sgn.get(s, 0) + p / 2; sgn[-s] = sgn.get(-s, 0) + p / 2
    absR = {}
    for s, p in atoms:
        for r in (s + mu, abs(s - mu)):
            absR[r] = absR.get(r, 0) + p / 2
    A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + H); C = max(1 + 4 * mu, 2 * x)
    Eg = sum(p * ((r > A) + (r > B) + (r > C) - (r <= 1)) for r, p in absR.items())
    print("cuts A,B,C", A, B, C, "| E g(|R|) =", Eg, float(Eg), "== memo value", Eg == Fr(172969121359, 997795799000))
    T1 = sum(p for r, p in absR.items() if r * r <= x)
    T2 = sum(p for s, p in atoms if s * s <= q)
    print("T1 Pr(|R|<=sqrt x) =", T1, float(T1), T1 >= H, "| T2 Pr(|R'|<=sqrt q) =", T2, float(T2), T2 >= H)
    # Lemma R' (step bound mu): for d = l - 2mu >= 0, alpha, u: u >= alpha + d, alpha+u+d+2mu > 0:
    #   P(R' in [u, u+d]) <= P(R' in [alpha, alpha+d+2mu)).
    # Exact over the arrangement: far set F = signed atoms a_i..a_j; feasible iff d >= a_j - a_i and
    # alpha in (-a_i - d - 2mu, a_i - d]  (take u = a_i).  Check near mass >= mass(F) on all faces.
    pts = sorted(sgn)
    mass = lambda lo, hi: sum(p for v, p in sgn.items() if lo <= v < hi)
    L = 2 * mu
    worst = None
    nfaces = 0
    for i in range(len(pts)):
        for j in range(i, len(pts)):
            ai, aj = pts[i], pts[j]
            mF = sum(sgn[v] for v in pts[i:j + 1])
            if not (ai > -mu):
                continue  # alpha-interval empty: need -a_i - d - 2mu < a_i - d
            # critical d: differences between alpha-events (alpha = atom) and alpha+d events
            right = [a - L for a in pts] + [ai, -ai - L]
            dcrit = {aj - ai} | {c2 - c1 for c1 in pts for c2 in right if c2 - c1 >= aj - ai}
            dc = sorted(dcrit)
            ds = list(dc) + [(a + b) / 2 for a, b in zip(dc, dc[1:])] + [dc[-1] + 1]
            for d in ds:
                lo, hi = -ai - d - L, ai - d  # alpha in (lo, hi]
                ev = sorted({v for v in pts if lo < v <= hi} | {v - d - L for v in pts if lo < v - d - L <= hi} | {hi})
                cand = list(ev) + [(a + b) / 2 for a, b in zip([lo] + ev, ev)]
                for al in cand:
                    if not (lo < al <= hi):
                        continue
                    nfaces += 1
                    diff = mF - mass(al, al + d + L)
                    worst = diff if worst is None or diff > worst else worst
    print("Lemma R' faces checked", nfaces, "max(far - near) =", worst, "-> satisfied:", worst <= 0)
    # not a Rademacher law: masses of a Rademacher sum are dyadic
    dy = lambda f: (f.denominator & (f.denominator - 1)) == 0
    print("signed masses dyadic:", [dy(p) for p in sgn.values()])
    # steps <= mu: number of nonzero steps n <= (#signed support) - 1 = 5, so P(R'=max) = 2^-n >= 1/32
    print("P(R' = max) =", sgn[pts[-1]], float(sgn[pts[-1]]), ">= 1/32 ?", sgn[pts[-1]] >= Fr(1, 32))


if __name__ == "__main__":
    main()
