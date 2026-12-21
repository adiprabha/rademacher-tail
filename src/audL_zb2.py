"""Auditor L, Step B: exact tests of Lemma ZB2 (L1), (L2), (L3) on Rademacher laws.

Work in R-units with integer weights: R = sum w_i eps_i, Q = sum w_i^2, level T >= 0 rational,
t = T/sqrt(Q).  P(W* <= t) = P(R* <= T) is rational; only Phi(t) is irrational (enclosed).
  (L1) D(t) >= -m'^2 [eta(t)/3 + (t/2) M(t)],   eta = 6 Phi(t)/(t^4+6t^2+3)   [variant: Phibar]
  (L2) D(t) <= m'^2 (2+t^2)/3
  (L3) density of R* is E[R; R>s]/Q (checked by exact integration), M nonincreasing on [0,inf),
       M <= 1/2 (4 E[R;R>s]^2 <= Q), averaging inequality.
"""
import itertools
import random
import sys
from fractions import Fraction as F
from src.audL_phi import phi_iv, sqrt_iv


def dist(ws):
    d = {0: F(1)}
    for w in ws:
        nd = {}
        for s, p in d.items():
            nd[s + w] = nd.get(s + w, 0) + p / 2
            nd[s - w] = nd.get(s - w, 0) + p / 2
        d = nd
    return d


class Law:
    def __init__(self, ws):
        self.ws = [w for w in ws if w]
        self.Q = sum(w * w for w in self.ws)
        self.m = max(self.ws)
        self.R = dist(self.ws)
        self.atoms = sorted(self.R)
        self.Y = [dist(self.ws[:i] + self.ws[i + 1:]) for i in range(len(self.ws))]

    def Fstar(self, T):
        """P(R* <= T), R* = Y_I + U_I, U_I uniform[-w_I, w_I], P(I=i) = w_i^2/Q."""
        tot = F(0)
        for w, Y in zip(self.ws, self.Y):
            acc = F(0)
            for y, p in Y.items():
                c = (T - y + w) / (2 * w)
                acc += p * min(F(1), max(F(0), c))
            tot += F(w * w, self.Q) * acc
        return tot

    def MR(self, T):
        """E[R; R > T]."""
        return sum((s * p for s, p in self.R.items() if s > T), F(0))

    def Fstar_by_density(self, T):
        """integral_{-inf}^T E[R;R>s]/Q ds, exact (piecewise constant integrand)."""
        lo = -sum(self.ws)
        pts = [a for a in self.atoms if lo < a < T] + [T]
        tot, prev = F(0), F(lo)
        for b in pts:
            if b <= prev:
                continue
            mid = (prev + b) / 2
            tot += self.MR(mid) * (b - prev) / self.Q
            prev = F(b)
        return tot


def check_level(L, T, out):
    Q = L.Q
    sl, sh = sqrt_iv(Q)
    t_lo, t_hi = F(T) / sh, F(T) / sl
    plo, phi_hi = phi_iv(t_lo, t_hi)
    Fs = L.Fstar(T)
    Dlo, Dhi = Fs - phi_hi, Fs - plo
    t2 = F(T) ** 2 / Q
    mp2 = F(L.m ** 2, Q)
    MR = L.MR(T)
    atom = F(T) * MR / (2 * Q)                           # (t/2) M(t), exact
    den = t2 * t2 + 6 * t2 + 3
    eta_hi = 6 * phi_hi / den                            # eta with Phi
    eta_lo = 6 * plo / den
    etab_hi = 6 * (1 - plo) / den                        # eta with Phibar
    etab_lo = 6 * (1 - phi_hi) / den
    # L1 (Phi): pass if Dlo + mp2*(eta_lo/3 + atom) >= 0 ; definite fail if Dhi + mp2*(eta_hi/3+atom) < 0
    r = {}
    r["L1"] = ("ok" if Dlo + mp2 * (eta_lo / 3 + atom) >= 0 else
               "FAIL" if Dhi + mp2 * (eta_hi / 3 + atom) < 0 else "undecided")
    r["L1bar"] = ("ok" if Dlo + mp2 * (etab_lo / 3 + atom) >= 0 else
                  "FAIL" if Dhi + mp2 * (etab_hi / 3 + atom) < 0 else "undecided")
    r["L1noatom"] = ("ok" if Dlo + mp2 * (eta_lo / 3) >= 0 else
                     "FAIL" if Dhi + mp2 * (eta_hi / 3) < 0 else "undecided")
    ub = mp2 * (2 + t2) / 3
    r["L2"] = "ok" if Dhi <= ub else ("FAIL" if Dlo > ub else "undecided")
    r["L3half"] = "ok" if 4 * MR * MR <= Q else "FAIL"
    # tightness ratios (floats, reporting only)
    l1den = float(mp2 * (eta_lo / 3 + atom))
    r["l1ratio"] = (-float(Dlo) / l1den) if l1den > 0 else 0.0
    r["l2ratio"] = float(Dhi / ub)
    for k, v in r.items():
        if isinstance(v, str):
            out.setdefault(k, {}).setdefault(v, 0)
            out[k][v] += 1
            if v != "ok" and k in ("L1", "L2", "L3half"):
                print("  VIOLATION?", k, v, L.ws, "T=", T, flush=True)
    for k in ("l1ratio", "l2ratio"):
        if r[k] > out.get(k, (-1e9,))[0]:
            out[k] = (r[k], tuple(L.ws), str(T))
    if r["L1bar"] != "ok" and "L1bar_ex" not in out:
        out["L1bar_ex"] = (tuple(L.ws), str(T), float(Dlo), float(mp2 * (etab_hi / 3 + atom)))
    if r["L1noatom"] != "ok" and "noatom_ex" not in out:
        out["noatom_ex"] = (tuple(L.ws), str(T))


def levels(L):
    pos = [a for a in L.atoms if a >= 0]
    top = max(L.atoms)
    T = set([F(0), F(top + 1), F(top) + F(1, 10**6)])
    for a in pos:
        for d in (F(0), F(1, 10**6), -F(1, 10**6), F(1, 1000), -F(1, 1000), F(1, 7)):
            if a + d >= 0:
                T.add(F(a) + d)
    for a, b in zip(pos, pos[1:]):
        T.add(F(a + b, 2)); T.add(F(3 * a + b, 4))
    for w in L.ws:                    # breakpoints of F* (y +- w)
        for y in L.atoms:
            for s in (y - w, y + w):
                pass
    return sorted(T)


def check_L3(L, out):
    # density identity at a few levels, monotonicity of MR on [0,inf), averaging inequality
    pos = [a for a in L.atoms if a >= 0]
    for T in [F(0)] + [F(a) + d for a in pos[:6] for d in (F(0), F(1, 3))]:
        a, b = L.Fstar(T), L.Fstar_by_density(T)
        key = "density_ok" if a == b else "density_FAIL"
        out[key] = out.get(key, 0) + 1
        if a != b:
            print("  DENSITY MISMATCH", L.ws, T, a, b)
    prev = None
    for T in sorted(set([F(0)] + [F(a) for a in pos] + [F(a) + F(1, 2) for a in pos])):
        v = L.MR(T)
        if prev is not None and v > prev:
            print("  MONOTONE FAIL", L.ws, T); out["mono_FAIL"] = out.get("mono_FAIL", 0) + 1
        prev = v
    for T in [F(a) + d for a in pos[:5] for d in (F(0), F(1, 5))]:
        for dl in (F(1, 1000), F(1, 2), T):
            if 0 < dl <= T:
                ok = L.MR(T) * dl / L.Q <= L.Fstar(T) - L.Fstar(T - dl)
                k = "avg_ok" if ok else "avg_FAIL"
                out[k] = out.get(k, 0) + 1


def laws(seed):
    rnd = random.Random(seed)
    L = [[1], [1, 1], [1, 2], [1, 3], [2, 3], [1, 1, 1], [1, 1, 2], [1, 2, 3], [1, 2, 2], [3, 4, 12]]
    L += [[1] * n for n in range(4, 13)]
    L += [[1] * k + [s] * j for (k, j, s) in [(6, 1, 3), (8, 2, 3), (4, 4, 2), (9, 1, 2), (3, 3, 5),
                                               (10, 1, 4), (5, 2, 7), (7, 3, 2), (2, 1, 10)]]
    for _ in range(25):
        n = rnd.randint(2, 9)
        L.append([rnd.randint(1, 9) for _ in range(n)])
    return L


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    out = {}
    nl = 0
    for ws in laws(seed):
        L = Law(ws)
        for T in levels(L):
            check_level(L, T, out)
            nl += 1
        check_L3(L, out)
    print("levels checked:", nl)
    for k, v in sorted(out.items()):
        print(k, v)




def main_big():
    """Larger laws, fine level grid (step 1/8 in R-units over [0, 3 sqrt Q])."""
    out = {}
    nl = 0
    LL = [[1] * n for n in (16, 20, 25, 30, 40)] + [[1] * 20 + [3], [1] * 30 + [2] * 3, [1] * 12 + [5],
                                                    [2] * 10 + [3] * 5, [1] * 24 + [4] * 2]
    for ws in LL:
        L = Law(ws)
        from math import isqrt
        top = 3 * isqrt(L.Q) + 2
        for j in range(0, 8 * top + 1):
            check_level(L, F(j, 8), out)
            nl += 1
        check_L3(L, out)
    print("levels checked:", nl)
    for k, v in sorted(out.items()):
        print(k, v)


if __name__ == "__main__":
    main_big() if (len(sys.argv) > 1 and sys.argv[1] == "big") else main()
