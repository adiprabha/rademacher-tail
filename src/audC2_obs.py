"""Auditor C2 blind formalisation of the peel/uniform-mixture certificate (OBS).
Vector (a,b;R), S = a^2+b^2+sum R^2, tau = sqrt(2S).  Target <=> F := sum_c Pr(R > tau-c) <= 1/2,
c in {a+b, a-b, b-a, -a-b}.  Peel a sub-multiset P of R; U = sum of the rest, required lattice-unimodal
(support a full symmetric arithmetic progression of spacing h, pmf unimodal).  Certificate class K(U):
symmetric unimodal laws on the same AP coset with Var = Var U = mixtures of uniforms on W centred
atoms (W same parity as #atoms of U), constraint E[h^2 (W^2-1)/12] = Var U  <=>  E W^2 = M.
Certificate succeeds iff sup_{K} avg_sigma sum_c Pr(s_sigma + U' > tau - c) <= 1/2; linear in the
mixing law, one moment constraint -> sup is the upper concave envelope of g(W) in the variable W^2 at M.
Variant 'bounded': W <= #atoms(U).  All comparisons exact (integers / Fractions)."""
import math, sys, itertools
from fractions import Fraction
from collections import Counter

def law(ws):
    d = Counter({0: 1})
    for w in ws:
        nd = Counter()
        for s, c in d.items(): nd[s + w] += c; nd[s - w] += c
        d = nd
    return d

def lattice_unimodal(ws):
    d = law(ws); xs = sorted(d)
    if len(xs) == 1: return (0, 1)              # point mass: W = 1, h irrelevant
    h = xs[1] - xs[0]
    if any(xs[i + 1] - xs[i] != h for i in range(len(xs) - 1)): return None
    p = [d[x] for x in xs]; i = p.index(max(p))
    if any(p[j + 1] > p[j] for j in range(i, len(p) - 1)) or any(p[j - 1] > p[j] for j in range(1, i + 1)):
        return None
    return (h, len(xs))

def g(W, h, shifts, cs, S8):
    """avg over peeled sign patterns of sum_c #{atoms v: v + c + s > tau}/W  (Fraction)."""
    r = math.isqrt(S8)
    tot = 0
    for s in shifts:                 # shifts with multiplicity
        for c in cs:
            D = 2 * (c + s)
            if h == 0:
                cnt = 1 if D >= r + 1 else 0
            else:
                need = -((-(r + 1 - D + h * (W - 1))) // (2 * h))
                cnt = W - max(0, min(W, need))
            tot += Fraction(cnt, W)
    return tot / len(shifts)

def certificate(a, b, R, peel, Wcap=4000):
    rest = list(R)
    for x in peel: rest.remove(x)
    lu = lattice_unimodal(rest)
    if lu is None: return None
    h, natoms = lu
    S = a * a + b * b + sum(x * x for x in R); S8 = 8 * S
    cs = (a + b, a - b, b - a, -a - b)
    shifts = [sum(e * x for e, x in zip(sg, peel)) for sg in itertools.product((1, -1), repeat=len(peel))]
    varU = sum(x * x for x in rest)
    if h == 0:
        val = g(1, 0, shifts, cs, S8); return dict(h=0, M=1, exact=val, sup=val, supB=val, law=((1, 1),))
    M = Fraction(12 * varU, h * h) + 1
    par = natoms % 2
    Ws = [W for W in range(1, Wcap + 1) if W % 2 == par]
    gv = {W: g(W, h, shifts, cs, S8) for W in Ws}
    def best(maxW):
        top = (None, None)
        lo = [W for W in Ws if W * W <= M and W <= maxW]; hi = [W for W in Ws if W * W >= M and W <= maxW]
        bestv = None; arg = None
        for W1 in lo:
            for W2 in hi:
                if W1 == W2: v = gv[W1]; lw = ((W1, Fraction(1)),)
                else:
                    p2 = (M - W1 * W1) / (W2 * W2 - W1 * W1); v = (1 - p2) * gv[W1] + p2 * gv[W2]
                    lw = ((W1, 1 - p2), (W2, p2))
                if bestv is None or v > bestv: bestv, arg = v, lw
        return bestv, arg
    sup, lw = best(Wcap); supB, lwB = best(natoms)
    return dict(h=h, natoms=natoms, M=M, exact=None, sup=sup, law=lw, supB=supB, lawB=lwB)

def exactF(a, b, R):
    d = law(R); S8 = 8 * (a * a + b * b + sum(x * x for x in R)); r = math.isqrt(S8); n = 2 ** len(R)
    tot = 0
    for c in (a + b, a - b, b - a, -a - b):
        tot += sum(cnt for x, cnt in d.items() if 2 * (x + c) >= r + 1)
    return Fraction(tot, n)

if __name__ == "__main__":
    Wcap = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    for (a, b, R) in [(11, 11, (11, 5, 5, 5, 5)), (4, 4, (4,) + (1,) * 9), (7, 7, (3, 3, 3, 1))]:
        print("VECTOR", (a, b) + R, "exact F =", exactF(a, b, R), "(target F<=1/2; Pr=F/4 =", exactF(a, b, R) / 4, ")")
        seen = set()
        for r in range(0, len(R) + 1):
            for peel in itertools.combinations(R, r):
                if peel in seen: continue
                seen.add(peel)
                res = certificate(a, b, R, peel, Wcap)
                if res is None: print("  peel", peel, ": remainder not lattice-unimodal"); continue
                fmt = lambda lw: "[" + ", ".join("W=%d w.p. %s" % (W, p) for W, p in lw) + "]"
                print("  peel", peel, "h=%s atoms=%s M=%s" % (res['h'], res.get('natoms'), res['M']),
                      "sup=%s (%.5f) %s" % (res['sup'], float(res['sup']), "FAIL" if res['sup'] > Fraction(1, 2) else "ok"),
                      "law", fmt(res['law']), "| bounded-support sup=%s (%.5f) %s %s" % (res['supB'], float(res['supB']),
                      "FAIL" if res['supB'] > Fraction(1, 2) else "ok", fmt(res.get('lawB', res['law']))))
