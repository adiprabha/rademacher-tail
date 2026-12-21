"""Auditor C2: independent re-implementation of three of the five finite checks of
external Theorem 2 (check_direct, check_below, check_one_below).  Own law computation
(binomial convolution), exact rational thresholds derived from (10) by the auditor,
tail of an integer-valued walk at real theta = count(X > floor(theta)).  Prints counts."""
import sys, math
from fractions import Fraction as Fr

def floor_(x): return math.floor(x)          # Fraction floor is exact

def tails_from_law(law, lo):
    """law: list of counts for values lo, lo+1, ...; returns function count(X > t) for real t."""
    n = len(law); suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1): suf[i] = suf[i + 1] + law[i]
    def T(t):
        f = floor_(t)                      # X > t  <=>  X >= f+1
        idx = f + 1 - lo
        if idx <= 0: return suf[0]
        if idx >= n: return 0
        return suf[idx]
    return T, suf[0]

def law_R(A, m, k):
    G = A * m + k; lo = -G
    law = [0] * (2 * G + 1)
    for i in range(m + 1):
        ci = math.comb(m, i)
        for j in range(k + 1):
            law[A * (m - 2 * i) + (k - 2 * j) + G] += ci * math.comb(k, j)
    return law, lo

def direct():
    """h >= A, h < 8A, K = m + k/A^2 < 16, 2 <= A <= 6, m >= 1, real a >= b >= A."""
    cnt = 0; bad = []
    for A in range(2, 7):
        for m in range(1, 16):
            for k in range(0, A * A * (16 - m)):
                V = m * A * A + k
                law, lo = law_R(A, m, k); T, tot = tails_from_law(law, lo)
                q0 = A - 1 if (A - 1 - V) % 2 == 0 else A
                for q in range(q0, 8 * A, 2):        # h in [q, q+2) intersect [A, 8A)
                    z = q + 2
                    th1 = Fr(q)                        # no walk point in (q, h]
                    th2 = max(Fr(q + 2 * A), Fr(V, z))
                    th3 = th2
                    if z * z <= 2 * V: th3 = max(th3, Fr(V, z) + Fr(z, 2))
                    th4 = max(th3, Fr(2 * V, z))
                    s = T(th1) + T(th2) + T(th3) + T(th4)
                    if 2 * s > tot: bad.append((A, m, k, q))
                    cnt += 1
    return cnt, bad

def below():
    """m >= 2, 1 < h < A, 1 < h < k < 400: inequalities (19), (20), (21) of the source."""
    cnt = 0; bad = []
    for k in range(1, 400):
        law, lo = law_R(1, 0, k)      # S_k
        T, tot = tails_from_law(law, lo)
        p = k % 2
        J = T(Fr(p) - Fr(1, 2))       # #(S_k >= p)
        for q in range(1, k):         # h in [q, q+1), z = q+1 <= A
            z = q + 1
            central = tot - 2 * T(Fr(q))
            Z = max(Fr(q), Fr(k, z)); Zp = max(Z, Fr(k, z) + Fr(z, 2))
            ok20 = 343 * central >= 64 * (8 * T(Z) + 7 * T(Zp))
            ok19 = 4 * central >= 5 * T(Fr(k, z))
            B3 = Fr(2, 3) if 2 * z >= k else Fr(16, 15)
            ok21 = (J - T(Fr(2 * q - 2 + p))) >= B3 * T(Fr(k, z) - 2 + p)
            if not ok21 and (k, q) == (6, 1):
                # A >= 3: 2A >= k, rho = 0, B3 = 2/3 ; A = 2: direct central >= Pr(S=2), D0 > 3
                okA3 = (J - T(Fr(2 * q - 2 + p))) >= Fr(2, 3) * T(Fr(k, z) - 2 + p)
                okA2 = 15 * (T(Fr(1)) - T(Fr(2))) >= 16 * T(Fr(3))
                ok21 = okA3 and okA2
            if not (ok19 and ok20 and ok21): bad.append((k, q, ok19, ok20, ok21))
            cnt += 1
    return cnt, bad

def one_below(kmax=440):
    """m = 1, 1 <= h < A, h + A < k <= kmax: eight translated tails of S_k sum < 2^k."""
    cnt = 0; bad = []
    for k in range(1, kmax + 1):
        law, lo = law_R(1, 0, k); T, tot = tails_from_law(law, lo)
        suf = [T(Fr(t)) for t in range(-k - 1, k + 1)]
        Ti = lambda t: suf[0] if t < -k - 1 else (0 if t >= k else suf[t + k + 1])
        for A in range(2, k):
            V = k + A * A
            for q in range(1, min(A, k - A)):      # q = floor(h) <= A-1, h < k-A
                z = q + 1
                th1 = q                                             # integer floors of the rational bounds
                th2 = max(q + 2 * A, V // z)                        # t2 >= h+2b, V/h
                th3 = max(th2, (2 * V + z * z) // (2 * z))          # z <= A < sqrt(2V)
                th4 = max(th3, (2 * V) // z)
                s = sum(Ti(t - A) + Ti(t + A) for t in (th1, th2, th3, th4))
                if s >= tot: bad.append((k, A, q))
                cnt += 1
    return cnt, bad

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "direct": c, b = direct()
    elif which == "below": c, b = below()
    else: c, b = one_below(int(sys.argv[2]) if len(sys.argv) > 2 else 440)
    print(which, "count", c, "failures", len(b), b[:10])
