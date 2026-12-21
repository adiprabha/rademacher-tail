"""R4-G2a OWN verifier for the n = 1 certificate (external_round4.md Section 4, text lines 248-290).

Written from the TEXT.  Only the data table n1_rows is taken from src/ext_round4/one.py (import of the module,
its check_n1 is NOT called here).  Exact int / Fraction arithmetic for every decision.

    python3 -m src.r4G2a_ver1 verify            # discrete certificate, all rows, counts
    python3 -m src.r4G2a_ver1 cont <seed> <K>   # random real-point checks of the two hypotheses of the principle
    python3 -m src.r4G2a_ver1 e2e <seed> <K>    # random sign sums in each rectangle: E J >= lambda E f, E J <= (1 or 2) E H

Differences in STRUCTURE from one.py (deliberate, for independence):
  * coverage of [0,10]x[0,1] by coordinate compression on the exact rational rectangle edges (no 1/64 grid);
  * thresholds built as Fractions from the text formula, integrality checked;
  * D_i is compared with the true infimum of the text's J over the half-open cell;
  * corner tests enumerated by grid-point pair (p,q) and then by the cells having these corners.
"""
import random
import sys
from fractions import Fraction as Fr

S = 10 ** 9


class Reject(Exception):
    pass


def req(cond, msg):
    if not cond:
        raise Reject(msg)


class Row:
    def __init__(self, row):
        (N, a0, b0, r, R, E), data = row
        for t in (N, a0, b0, r, R, E):
            req(type(t) is int, "header not int")
        req(N > 0 and 64 % N == 0, "N does not divide 64")
        req(0 <= a0 <= b0 <= 10 * N, "v-range")
        req(0 <= r <= R <= N, "w-range")
        req(E >= 4, "E < 4")
        self.N, self.a0, self.b0, self.r, self.R, self.E = N, a0, b0, r, R, E
        self.L = L = 0 if r == 0 else R
        self.M = M = E * N
        self.V = V = b0 * N - r * r
        req(V > 0, "V <= 0")
        req(len(data) == M + L + 1, "length of F")
        req(all(type(t) is int for t in data), "F not int")
        self.F = F = {k - L: data[k] for k in range(len(data))}
        req(F[-L] == 0, "F_{-L} != 0")
        req(all(F[i] <= F[i + 1] for i in range(-L, M)), "F not nondecreasing")
        A0 = max(Fr(2 * N), Fr(a0))
        B0 = max(Fr(2 * N), a0 + Fr(N, 2))
        C0 = max(B0 + 2 * N, Fr(2 * a0 + N))
        T0 = [A0, B0, C0, A0 + 2 * N, B0 + 2 * N, C0 + 2 * N]
        self.T0 = T0
        T = list(T0) if r == 0 else [q - R for q in T0] + [q + 2 * r - R for q in T0]
        req(all(q.denominator == 1 for q in T), "non-integer threshold (count q <= i would be unsafe)")
        self.T = [int(q) for q in T]
        req(len(self.T) == (6 if r == 0 else 12), "threshold count")
        # exterior-left needs J = 0 there: every threshold >= -L
        req(min(self.T) >= -L, "threshold below -L")
        # cell data
        G = {-L - 1: 0}
        self.D = D = {}
        for i in range(-L, M):
            D[i] = (1 if i < 2 * N + 2 * r - L else 0) + (1 if (r > 0 and R <= i < 2 * N - R) else 0) \
                - sum(1 for q in self.T if q <= i)
            # text claim "J >= D_i on the cell": J is constant on (i,i+1) (all break points are integers)
            jinf = min(self.J(Fr(i)), self.J(Fr(2 * i + 1, 2)))
            req(D[i] <= jinf, "D_i exceeds inf of J on cell %d" % i)
            G[i] = min(i * F[i], i * F[i + 1]) + N * S * D[i]
        G[M] = M * F[M] - N * S * len(self.T)
        self.G = G
        req(all(G[i] >= 0 for i in G), "some G_i < 0")
        req(self.J(Fr(-L) - Fr(1, 2)) == 0 and self.J(Fr(-L) - 10 ** 6) == 0, "J != 0 on left exterior")

    def J(self, Ny):
        """text display l.265-267, argument N*y"""
        N, r, R, L = self.N, self.r, self.R, self.L
        s = 1 if -L <= Ny <= 2 * N + 2 * r - L else 0
        if r > 0 and R <= Ny <= 2 * N - R:
            s += 1
        return s - sum(1 for q in self.T if Ny > q)

    def f(self, Ny):
        """f(y) as a Fraction, argument N*y"""
        L, M, F = self.L, self.M, self.F
        if Ny <= -L:
            return Fr(0)
        if Ny >= M:
            return Fr(F[M], S)
        i = Ny.numerator // Ny.denominator
        return (F[i] + (Ny - i) * (F[i + 1] - F[i])) / S

    def cell(self, Ny):
        if Ny < -self.L:
            return -self.L - 1
        if Ny >= self.M:
            return self.M
        return Ny.numerator // Ny.denominator

    def g(self, Ny):
        return Fr(self.N * self.G[self.cell(Ny)], self.V * S)

    def corner_tests(self):
        """all (cell i, cell j, corner p of i, corner q of j) with i <= j <= i+2R, 0 < q-p <= 2R.
        Returns (count, min slack, count of zero slack)."""
        L, M, R, V, F, G = self.L, self.M, self.R, self.V, self.F, self.G
        cnt = 0
        minslack = None
        zero = 0
        for p in range(-L, M + 1):
            for q in range(p + 1, min(M, p + 2 * R) + 1):
                lhs = 2 * V * (F[q] - F[p])
                for i in (p - 1, p):          # cells with corner p (cell -L-1 has the single corner -L, cell M the single corner M)
                    for j in (q - 1, q):
                        if i <= j <= i + 2 * R:
                            sl = (q - p) * (G[i] + G[j]) - lhs
                            req(sl >= 0, "corner test fails i=%d j=%d p=%d q=%d" % (i, j, p, q))
                            cnt += 1
                            if minslack is None or sl < minslack[0]:
                                minslack = (sl, i, j, p, q)
                            if sl == 0:
                                zero += 1
        return cnt, minslack, zero


def coverage(rows, need_square=True):
    """closed rectangles [a0/N,b0/N] x [r/N,R/N] cover [0,10]x[0,1]?  coordinate compression, exact."""
    rects = [(Fr(P.a0, P.N), Fr(P.b0, P.N), Fr(P.r, P.N), Fr(P.R, P.N)) for P in rows]
    xs = sorted({Fr(0), Fr(10)} | {t for rc in rects for t in rc[:2] if 0 <= t <= 10})
    ys = sorted({Fr(0), Fr(1)} | {t for rc in rects for t in rc[2:] if 0 <= t <= 1})
    miss = []
    miss_feasible = []
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            if not any(rc[0] <= x0 and x1 <= rc[1] and rc[2] <= y0 and y1 <= rc[3] for rc in rects):
                miss.append((x0, x1, y0, y1))
                if y0 * y0 < x1:      # cell meets the feasible region w^2 <= v in its interior/closure
                    miss_feasible.append((x0, x1, y0, y1))
    return len(xs) - 1, len(ys) - 1, miss, miss_feasible


def verify(rows_raw, quiet=False):
    rows = [Row(rw) for rw in rows_raw]
    nx, ny, miss, miss_f = coverage(rows)
    req(not miss, "coverage of [0,10]x[0,1] fails on %d elementary cells, e.g. %s" % (len(miss), miss[:1]))
    total = 0
    tight = None
    zeros = 0
    exactD = 0
    cells = 0
    for k, P in enumerate(rows):
        cnt, ms, z = P.corner_tests()
        total += cnt
        zeros += z
        for i in range(-P.L, P.M):
            cells += 1
            if P.D[i] == min(P.J(Fr(i)), P.J(Fr(2 * i + 1, 2))):
                exactD += 1
        # relative slack: slack / (2V * F_M) to compare rows
        rel = Fr(ms[0], 2 * P.V * max(1, P.F[P.M]))
        if tight is None or rel < tight[0]:
            tight = (rel, k, ms)
    if not quiet:
        print("rows", len(rows), "corner comparisons", total)
        print("coverage: elementary cells %d x %d all inside some closed rectangle" % (nx, ny))
        print("D_i equals the exact inf of J on the cell in %d of %d cells (never exceeds it)" % (exactD, cells))
        print("corner tests with zero slack:", zeros)
        print("tightest (relative) test: row %d slack %s at (i,j,p,q)=%s rel %.3e" % (tight[1], tight[2][0], tight[2][1:], float(tight[0])))
        print("N values", sorted({P.N for P in rows}), "E values", sorted({P.E for P in rows}),
              "r=0 rows", sum(1 for P in rows if P.r == 0), "r>0 rows", sum(1 for P in rows if P.r > 0))
        print("min V", min(P.V for P in rows), "max R/N", max(Fr(P.R, P.N) for P in rows),
              "rows with a0==b0 or r==R:", sum(1 for P in rows if P.a0 == P.b0 or P.r == P.R))
    return len(rows), total


# ---------------------------------------------------------------- continuous random checks of the two hypotheses
def cont(rows_raw, seed, K):
    rng = random.Random(seed)
    eps = Fr(1, 10 ** 7)
    n1 = n2 = 0
    for k, rw in enumerate(rows_raw):
        P = Row(rw)
        N, L, M, R, V = P.N, P.L, P.M, P.R, P.V

        def rpt():
            m = rng.randint(0, 5)
            base = rng.randint(-L - 3, M + 3)
            if m == 0:
                return Fr(base)
            if m == 1:
                return base - eps
            if m == 2:
                return base + eps
            if m == 3:
                return base + Fr(1, 2)
            if m == 4:
                return Fr(rng.randint(-L - 3, M + 1000)) + Fr(rng.randint(0, 999), 1000)
            return base + Fr(rng.randint(0, 10 ** 6), 10 ** 6)
        for _ in range(K):
            Ny = rpt()
            y = Ny / N
            if not y * P.f(Ny) + P.J(Ny) >= Fr(V, N * N) * P.g(Ny):
                print("HYP1 FAILS row", k, "Ny", Ny)
                return False
            n1 += 1
            Ns = rpt()
            m = rng.randint(0, 5)
            dl = [eps, Fr(1), Fr(2 * R), 2 * R - eps, Fr(rng.randint(1, 2 * R * 1000), 1000), Fr(rng.randint(1, 2 * R))][m]
            Nt = Ns + dl
            if not 2 * (P.f(Nt) - P.f(Ns)) <= (Nt - Ns) / N * (P.g(Ns) + P.g(Nt)):
                print("HYP2 FAILS row", k, "Ns", Ns, "Nt", Nt)
                return False
            n2 += 1
    print("cont: hypothesis-1 points", n1, "hypothesis-2 pairs", n2, "violations 0")
    return True


# ---------------------------------------------------------------- end-to-end on random sign sums inside each rectangle
def random_steps(P, rng):
    """integer steps k_i (units 1/Dn), k_1 the largest, with a0/N <= sum k_i^2/Dn^2 <= b0/N, r/N <= k_1/Dn <= R/N."""
    N, a0, b0, r, R = P.N, P.a0, P.b0, P.r, P.R
    mul = rng.choice([1, 1, 2, 4])
    Dn = N * mul
    lo, hi = a0 * N * mul * mul, b0 * N * mul * mul       # bounds on sum k^2
    kw = rng.randint(r * mul, R * mul)
    if kw == 0:
        return (Dn, []) if a0 == 0 else None
    if kw * kw > hi:
        return None
    steps = [kw]
    tot = kw * kw
    target = rng.randint(max(lo, tot), hi)
    mode = rng.randint(0, 2)
    while tot < target:
        rem = target - tot
        kmax = min(kw, int(rem ** 0.5))
        while kmax * kmax > rem:
            kmax -= 1
        if kmax < 1:
            break
        k = kmax if mode == 0 else (rng.randint(1, kmax) if mode == 1 else rng.choice([kmax, kmax, max(1, kmax // 2)]))
        steps.append(k)
        tot += k * k
        if len(steps) > 60:
            break
    if not (lo <= tot <= hi):
        return None
    return Dn, steps


def law_of(steps):
    law = {0: 1}
    for k in steps:
        new = {}
        for s, p in law.items():
            new[s + k] = new.get(s + k, 0) + p
            new[s - k] = new.get(s - k, 0) + p
        law = new
    return law


def e2e(rows_raw, seed, K):
    rng = random.Random(seed)
    done = 0
    minratio = None
    eq = 0
    for k, rw in enumerate(rows_raw):
        P = Row(rw)
        N, r, R = P.N, P.r, P.R
        got = 0
        tries = 0
        while got < K and tries < 50 * K:
            tries += 1
            st = random_steps(P, rng)
            if st is None:
                continue
            Dn, steps = st
            if r > 0 and not steps:
                continue
            v = Fr(sum(s * s for s in steps), Dn * Dn)
            w = Fr(steps[0], Dn) if steps else Fr(0)
            assert Fr(P.a0, N) <= v <= Fr(P.b0, N) and Fr(r, N) <= w <= Fr(R, N)
            l = rng.choice([Fr(1, 10 ** 6), Fr(1, 64), Fr(1, 7), Fr(1, 2), Fr(1), Fr(3, 2), Fr(rng.randint(1, 400), 100)])
            A = max(Fr(2), v)
            B = max(Fr(2), v + Fr(1, 2))
            C = max(B + 2, 2 * v + 1)
            T = [A, B, C, A + 2, B + 2, C + 2]

            def H(z):
                return (1 if 0 <= z <= 2 else 0) - sum(1 for t in T if z > t)
            if r == 0:
                lam = l
                lawX = law_of(steps)
            else:
                lam = l + Fr(R, N) - w
                lawX = law_of(steps[1:])
            tot = sum(lawX.values())
            EJ = Fr(0)
            Ef = Fr(0)
            EH = Fr(0)
            for s, p in lawX.items():
                y = Fr(s, Dn) - lam
                Ny = N * y
                EJ += p * P.J(Ny)
                Ef += p * P.f(Ny)
                if r == 0:
                    EH += p * H(y)
                else:
                    zp = y + Fr(R, N)
                    zm = zp - 2 * w
                    assert zp == Fr(s, Dn) + w - l and zm == Fr(s, Dn) - w - l
                    EH += p * (H(zp) + H(zm))        # = 2 E[H(z)|X]
            EJ /= tot
            Ef /= tot
            EH /= tot
            if not (lam >= 0 and Ef >= 0 and EJ >= lam * Ef and EJ <= EH):
                print("E2E FAILS row", k, "Dn", Dn, "steps", steps, "l", l, "EJ", EJ, "lam*Ef", lam * Ef, "EH", EH)
                return False
            if EJ == lam * Ef:
                eq += 1
            sl = EJ - lam * Ef
            if minratio is None or sl < minratio[0]:
                minratio = (sl, k, Dn, steps[:6], len(steps), str(l))
            got += 1
            done += 1
    print("e2e: sign sums checked", done, "violations 0; equalities E J = lambda E f:", eq)
    print("     min (E J - lambda E f) =", float(minratio[0]), "row", minratio[1], "Dn", minratio[2], "first steps", minratio[3],
          "nsteps", minratio[4], "l", minratio[5])
    return True


def half(rows_raw):
    """EXHAUSTIVE check of both hypotheses on the half-integer grid (Ny, Ns, Nt in Z/2, incl. cell midpoints and both
    exterior rays), using the real f, g, J - a check of the affine-corner argument at non-corner points.  Integers only:
    with a = 2Ny, phi2(a) = 2 S f, hypothesis 2 reads 2V (phi2(b) - phi2(a)) <= (b - a)(G_cell(a) + G_cell(b)) for 0 < b - a <= 4R."""
    n1 = n2 = 0
    for k, rw in enumerate(rows_raw):
        P = Row(rw)
        N, L, M, R, V, F, G = P.N, P.L, P.M, P.R, P.V, P.F, P.G
        lo, hi = 2 * (-L - 2 * R - 2), 2 * (M + 2 * R + 2)

        def phi2(a):
            if a <= -2 * L:
                return 0
            if a >= 2 * M:
                return 2 * F[M]
            i = a // 2
            return 2 * F[i] if a % 2 == 0 else F[i] + F[i + 1]

        def cell(a):
            if a < -2 * L:
                return -L - 1
            if a >= 2 * M:
                return M
            return a // 2
        ph = {a: phi2(a) for a in range(lo, hi + 4 * R + 1)}
        gc = {a: G[cell(a)] for a in range(lo, hi + 4 * R + 1)}
        for a in range(lo, hi + 1):
            # hypothesis 1 at Ny = a/2:  y f + J >= (V/N^2) g   <=>   a*phi2(a) + 4 N S J >= 4 G_cell   (times 4 N S)
            if not a * ph[a] + 4 * N * S * P.J(Fr(a, 2)) >= 4 * gc[a]:
                print("HALF hyp1 FAILS row", k, "Ny", Fr(a, 2))
                return False
            n1 += 1
            ga, pa = gc[a], ph[a]
            for b in range(a + 1, a + 4 * R + 1):
                if 2 * V * (ph[b] - pa) > (b - a) * (ga + gc[b]):
                    print("HALF hyp2 FAILS row", k, "Ns", Fr(a, 2), "Nt", Fr(b, 2))
                    return False
                n2 += 1
    print("half: hypothesis-1 points", n1, "hypothesis-2 pairs", n2, "(all half-integer positions, exhaustive) violations 0")
    return True


def main():
    from src.ext_round4 import one
    rows = one.n1_rows
    mode = sys.argv[1]
    print("r4G2a_ver1", " ".join(sys.argv[1:]))
    try:
        if mode == "verify":
            nrows, total = verify(rows)
            print("RESULT ACCEPT rows=%d comparisons=%d (document: 84 rows, 1,034,734)" % (nrows, total))
            ok = True
        elif mode == "cont":
            ok = cont(rows, int(sys.argv[2]), int(sys.argv[3]))
            print("RESULT", "PASS" if ok else "FAIL")
        elif mode == "e2e":
            ok = e2e(rows, int(sys.argv[2]), int(sys.argv[3]))
            print("RESULT", "PASS" if ok else "FAIL")
        elif mode == "half":
            ok = half(rows)
            print("RESULT", "PASS" if ok else "FAIL")
        else:
            raise SystemExit("mode?")
    except Reject as e:
        print("RESULT REJECT:", e)
        ok = False
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
