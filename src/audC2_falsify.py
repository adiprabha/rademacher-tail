"""Auditor C2 blind exact falsifier for (T2): vector (a, b, A^m, 1^k), a >= b >= A rational p/q.
Integer arithmetic: scale by q -> weights (P1, P2, qA^m, q^k).  Hit iff y=s1P1+s2P2+qR > 0 and
y^2 > D = 2(P1^2+P2^2+q^2 V), V = mA^2+k.  Since y integer: y >= isqrt(D)+1.
Box cut-offs (rigorous, see memo): only 2b < Rmax and a < (Rmax-b)/(sqrt2-1) can exceed 1/8.
Float screen at 1/8-1e-9, then exact integer recheck of every flagged point."""
import sys, math
import numpy as np
from fractions import Fraction

def rdist(A, m, k):
    Rmax = A * m + k
    c = [0] * (2 * Rmax + 1)
    for i in range(m + 1):
        ci = math.comb(m, i)
        for j in range(k + 1):
            c[A * (m - 2 * i) + (k - 2 * j) + Rmax] += ci * math.comb(k, j)
    T = [0] * (2 * Rmax + 2)
    for idx in range(2 * Rmax, -1, -1):
        T[idx] = T[idx + 1] + c[idx]
    return Rmax, T

def isqrt_np(D):
    s = np.floor(np.sqrt(D.astype(np.float64))).astype(np.int64)
    s = np.where(s * s > D, s - 1, s); s = np.where(s * s > D, s - 1, s)
    s = np.where((s + 1) * (s + 1) <= D, s + 1, s); s = np.where((s + 1) * (s + 1) <= D, s + 1, s)
    return s

_pc = {}
def pairs(q, A, Rmax):
    key = (q, A, Rmax)
    if len(_pc) > 64: _pc.clear()
    if key not in _pc:
        r = math.sqrt(2) - 1
        P1s, P2s = [], []
        for P2 in range(q * A, q * Rmax // 2 + 1):          # b <= Rmax/2
            amax = int(q * (Rmax - P2 / q) / r) + 2
            if amax < P2: continue
            row = np.arange(P2, amax + 1, dtype=np.int64)
            P1s.append(row); P2s.append(np.full(row.size, P2, dtype=np.int64))
        if P1s:
            _pc[key] = (np.concatenate(P1s), np.concatenate(P2s))
        else:
            _pc[key] = (np.zeros(0, np.int64), np.zeros(0, np.int64))
    return _pc[key]

def exact_count(P1, P2, q, A, m, k, Rmax, T):
    V = m * A * A + k
    D = 2 * (P1 * P1 + P2 * P2 + q * q * V)
    s = math.isqrt(D)
    tot = 0
    for c in (P1 + P2, P1 - P2, P2 - P1, -P1 - P2):
        need = -((-(s + 1 - c)) // q)
        idx = min(max(need + Rmax, 0), 2 * Rmax + 1)
        tot += T[idx]
    return Fraction(tot, 4 * 2 ** (m + k))

def run(qs, Amax, mmax, kmax):
    npts = 0; viol = []; eq = []; maxbelow = Fraction(0)
    for q in qs:
        for A in range(2, Amax + 1):
            for m in range(0, mmax + 1):
                for k in range(0, kmax + 1):
                    Rmax, T = rdist(A, m, k)
                    if Rmax == 0: continue
                    P1, P2 = pairs(q, A, Rmax)
                    if P1.size == 0: continue
                    if q > 1:   # keep only points not representable with smaller denominator in qs
                        g = np.gcd(np.gcd(P1, P2), q)
                        sel = g == 1
                        P1, P2 = P1[sel], P2[sel]
                    npts += P1.size
                    V = m * A * A + k
                    D = 2 * (P1 * P1 + P2 * P2 + q * q * V)
                    s = isqrt_np(D)
                    Tf = np.array([float(Fraction(t, 2 ** (m + k))) for t in T])
                    tot = np.zeros(P1.size)
                    for c in (P1 + P2, P1 - P2, P2 - P1, -P1 - P2):
                        need = -((-(s + 1 - c)) // q)
                        idx = np.clip(need + Rmax, 0, 2 * Rmax + 1)
                        tot += Tf[idx]
                    pr = tot / 4
                    flag = np.nonzero(pr >= 0.125 - 1e-9)[0]
                    for i in flag:
                        p = exact_count(int(P1[i]), int(P2[i]), q, A, m, k, Rmax, T)
                        if p > Fraction(1, 8): viol.append((q, A, m, k, int(P1[i]), int(P2[i]), p))
                        elif p == Fraction(1, 8): eq.append((A, m, k, Fraction(int(P1[i]), q), Fraction(int(P2[i]), q)))
    return npts, viol, eq

if __name__ == "__main__":
    qs = [int(x) for x in sys.argv[1].split(",")]
    Amax, mmax, kmax = map(int, sys.argv[2:5])
    npts, viol, eq = run(qs, Amax, mmax, kmax)
    print("points", npts, "violations", len(viol))
    for v in viol[:50]: print("VIOL", v)
    print("equalities", len(eq))
    import collections
    byres = collections.defaultdict(list)
    for (A, m, k, a, b) in eq: byres[(A, m, k)].append((a, b))
    for key in sorted(byres):
        L = byres[key]
        neq = [x for x in L if x[0] != x[1]]
        aeq = sorted(x[0] for x in L if x[0] == x[1])
        print("EQ", key, "n=%d" % len(L), "a=b:", (str(aeq[0]) + ".." + str(aeq[-1]) + " (%d)" % len(aeq)) if aeq else "-",
              "a!=b:", [(str(a), str(b)) for a, b in neq[:12]], ("+%d more" % (len(neq) - 12)) if len(neq) > 12 else "")
