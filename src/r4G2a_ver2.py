"""R4-G2a OWN verifier for the n = 2 certificate (external_round4.md Section 5, text lines 370-411).

Written from the TEXT.  Only the data table ROWS_N2 is taken from src/ext_round4/two.py (check_n2 is NOT called).
Exact int / Fraction arithmetic for every decision.

    python3 -m src.r4G2a_ver2 verify
    python3 -m src.r4G2a_ver2 cont <seed> <K>    # (S2) and the cell bound at random real points, true Phi
    python3 -m src.r4G2a_ver2 e2e <seed> <K>     # random sign sums: E H_l(Y-x) >= x E g(Y-x) >= 0 and E N_w(Y-x) <= P_x
"""
import random
import sys
from fractions import Fraction as Fr


class Reject(Exception):
    pass


def req(cond, msg):
    if not cond:
        raise Reject(msg)


def S_tuple(w):
    """text l.355-359"""
    w = Fr(w)
    return [max(Fr(3), w), w + Fr(1, 2), w + 2, w + 2, w + Fr(5, 2), w + Fr(5, 2), 2 * w + 2,
            w + 4, w + Fr(9, 2), 2 * w + 4, 2 * w + 4, 2 * w + 6]


class Row2:
    def __init__(self, row):
        l, u, J, B, G = row
        for t in (l, u, J, B):
            req(type(t) is int, "header not int")
        req(all(type(t) is int for t in G), "G not int")
        req(J >= 1 and B >= 1, "J,B")
        req(l <= u, "box")
        self.l, self.u, self.J, self.B = l, u, J, B
        self.M = M = 10 * J
        req(1 <= len(G) <= M + J + 1, "length of G")
        self.G = Gx = {i: G[min(i + J, len(G) - 1)] for i in range(-J, M + 1)}   # "repeating the last numerator"
        req(Gx[-J] == 0, "g(-1) != 0")
        req(all(Gx[i] <= Gx[i + 1] for i in range(-J, M)), "G not nondecreasing")
        req(10 * Gx[M] >= 12 * B, "10 g(10) < 12")
        self.S = S_tuple(Fr(l, 8))
        req(len(self.S) == 12 and min(self.S) > 0, "tuple")
        A = {-J - 1: Fr(0)}
        for i in range(-J, M):
            A[i] = i * Gx[i + (1 if i < 0 else 0)] + J * B * ((1 if -J <= i < J else 0) - sum(1 for s in self.S if J * s < i + 1))
        A[M] = Fr(M * Gx[M] - 12 * J * B)
        self.A = A
        req(A[M] >= 0, "A_M < 0")

    def gk(self, k):
        """G extended constantly outside its index range"""
        return self.G[max(-self.J, min(self.M, k))]

    def g(self, t):
        """g(t) exact, t Fraction (real units)"""
        J, M, G = self.J, self.M, self.G
        Jt = J * t
        if Jt <= -J:
            return Fr(0)
        if Jt >= M:
            return Fr(G[M], self.B)
        i = Jt.numerator // Jt.denominator
        return (G[i] + (Jt - i) * (G[i + 1] - G[i])) / self.B

    def H(self, t):
        return (1 if -1 <= t <= 1 else 0) - sum(1 for s in self.S if s < t)

    def Phi(self, t):
        return t * self.g(t) + self.H(t)

    def cell(self, t):
        Jt = self.J * t
        if Jt < -self.J:
            return -self.J - 1
        if Jt >= self.M:
            return self.M
        return Jt.numerator // Jt.denominator

    def corner_tests(self):
        """cells i <= j <= i+2J in [-J-1, M]; a in {i,i+1}, b in {j,j+1}, 0 < b-a <= 2J; G extended constantly.
        Enumerated by (a,b).  Returns (count excluding the cell pair (-J-1,-J-1), count of that pair, minslack, zeros)."""
        J, M, u, A = self.J, self.M, self.u, self.A
        cnt = 0
        cnt_ll = 0
        minslack = None
        zeros = 0
        for a in range(-J - 1, M + 2):
            for b in range(a + 1, min(M + 1, a + 2 * J) + 1):
                lhs = u * J * J * (self.gk(b) - self.gk(a))
                for i in (a - 1, a):
                    if not -J - 1 <= i <= M:
                        continue
                    for j in (b - 1, b):
                        if not -J - 1 <= j <= M:
                            continue
                        if i <= j <= i + 2 * J:
                            sl = 4 * (b - a) * (A[i] + A[j]) - lhs
                            req(sl >= 0, "corner test fails i=%d j=%d a=%d b=%d" % (i, j, a, b))
                            if i == j == -J - 1:
                                cnt_ll += 1
                            else:
                                cnt += 1
                            if minslack is None or sl < minslack[0]:
                                minslack = (sl, i, j, a, b)
                            if sl == 0:
                                zeros += 1
        return cnt, cnt_ll, minslack, zeros


def coverage(rows):
    """closed boxes [l/8,u/8] cover [1,10]?"""
    iv = sorted((Fr(P.l, 8), Fr(P.u, 8)) for P in rows)
    reach = Fr(1)
    for lo, hi in iv:
        if lo > reach:
            return False, reach
        reach = max(reach, hi)
    return reach >= 10, reach


def verify(rows_raw, quiet=False):
    rows = [Row2(rw) for rw in rows_raw]
    ok, reach = coverage(rows)
    req(ok, "coverage of [1,10] fails at w = %s" % reach)
    total = 0
    total_ll = 0
    zeros = 0
    info = []
    for k, P in enumerate(rows):
        cnt, cll, ms, z = P.corner_tests()
        total += cnt
        total_ll += cll
        zeros += z
        info.append((k, P.l, P.u, P.J, cnt, str(ms[0]), ms[1:]))
    if not quiet:
        print("rows", len(rows), "corner comparisons", total, "(+%d trivial tests of the cell pair (-J-1,-J-1), all 0 <= 0)" % total_ll)
        print("coverage: boxes [l/8,u/8] cover [1,10]; l..u chain", [(P.l, P.u) for P in rows])
        print("zero-slack tests (incl. trivial 0<=0):", zeros)
        for t in info:
            print("  row %d l=%d u=%d J=%d tests=%d minslack=%s at (i,j,a,b)=%s" % t)
    return len(rows), total


def cont(rows_raw, seed, K):
    rng = random.Random(seed)
    eps = Fr(1, 10 ** 7)
    n1 = n2 = 0
    for k, rw in enumerate(rows_raw):
        P = Row2(rw)
        J, M, B, u = P.J, P.M, P.B, P.u
        bps = sorted(set(P.S) | {Fr(-1), Fr(1), Fr(10)})

        def rpt():
            m = rng.randint(0, 6)
            base = Fr(rng.randint(-J - 2 * J, M + 3 * J), J)
            if m == 0:
                return base
            if m == 1:
                return base - eps
            if m == 2:
                return base + eps
            if m == 3:
                return rng.choice(bps) + rng.choice([-eps, 0, eps])
            if m == 4:
                return Fr(rng.randint(-3000, 40000), 1000)
            return base + Fr(rng.randint(0, 10 ** 6), 10 ** 6 * J)
        for _ in range(K):
            t = rpt()
            # cell bound A_i/(JB) <= Phi(t)
            if not P.A[P.cell(t)] <= J * B * P.Phi(t):
                print("CELL BOUND FAILS row", k, "t", t)
                return False
            n1 += 1
            y = rpt()
            m = rng.randint(0, 5)
            dl = [eps, Fr(1, J), Fr(2), 2 - eps, Fr(rng.randint(1, 2000), 1000), Fr(rng.randint(1, 2 * J), J)][m]
            z = y + dl
            if not Fr(u, 8) * (P.g(z) - P.g(y)) <= (z - y) * (P.Phi(z) + P.Phi(y)) / 2:
                print("(S2) FAILS row", k, "y", y, "z", z)
                return False
            n2 += 1
    print("cont: cell-bound points", n1, "(S2) pairs with the true Phi", n2, "violations 0")
    return True


def half(rows_raw, sub=4):
    """EXHAUSTIVE check of (S2) with the TRUE Phi = t g(t) + H_l(t) on the grid of mesh 1/(sub*J) (all pairs 0 < z - y <= 2,
    y in [-3, 13]), and of the cell bound A_i/(JB) <= Phi at every such point.  Fractions."""
    n1 = n2 = 0
    for k, rw in enumerate(rows_raw):
        P = Row2(rw)
        J, B, u = P.J, P.B, P.u
        m = sub * J
        pts = range(-3 * m, 13 * m + 2 * m + 1)
        g = {a: P.g(Fr(a, m)) for a in pts}
        ph = {a: Fr(a, m) * g[a] + P.H(Fr(a, m)) for a in pts}
        for a in pts:
            if not P.A[P.cell(Fr(a, m))] <= J * B * ph[a]:
                print("HALF cell bound FAILS row", k, "t", Fr(a, m))
                return False
            n1 += 1
        for a in range(-3 * m, 13 * m + 1):
            for b in range(a + 1, a + 2 * m + 1):
                # (u/8)(g(z)-g(y)) <= (z-y)(Phi(z)+Phi(y))/2 ,  z - y = (b-a)/m
                if not u * (g[b] - g[a]) * 2 * m <= 8 * (b - a) * (ph[b] + ph[a]):
                    print("HALF (S2) FAILS row", k, "y", Fr(a, m), "z", Fr(b, m))
                    return False
                n2 += 1
    print("half: cell-bound points", n1, "(S2) pairs", n2, "(mesh 1/(%d J), exhaustive, true Phi) violations 0" % sub)
    return True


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
    eq = 0
    worst = None
    for k, rw in enumerate(rows_raw):
        P = Row2(rw)
        l, u = P.l, P.u
        got = 0
        tries = 0
        while got < K and tries < 100 * K:
            tries += 1
            Dn = rng.choice([1, 2, 4, 8, 16])
            # v with max(1,v) in [l/8,u/8]
            lo = 1 if l == 8 else (l * Dn * Dn + 7) // 8          # sum k^2 >= lo (v > 0)
            hi = u * Dn * Dn // 8
            if lo > hi:
                continue
            target = rng.randint(lo, hi)
            steps = []
            tot = 0
            mode = rng.randint(0, 2)
            while tot < target and len(steps) < 60:
                rem = target - tot
                kmax = min(Dn, int(rem ** 0.5))
                while kmax * kmax > rem:
                    kmax -= 1
                if kmax < 1:
                    break
                kk = kmax if mode == 0 else (rng.randint(1, kmax) if mode == 1 else rng.choice([kmax, max(1, kmax // 2)]))
                steps.append(kk)
                tot += kk * kk
            if not (lo <= tot <= hi) or not steps:
                continue
            v = Fr(tot, Dn * Dn)
            w = max(Fr(1), v)
            assert Fr(l, 8) <= w <= Fr(u, 8) and max(steps) <= Dn
            # x >= 0 with v + x^2 >= 1 (the certificate claim itself needs only x >= 0; test both kinds)
            xm = rng.randint(0, 6)
            if xm == 0:
                x = Fr(0)
            elif xm == 1:
                x = Fr(rng.randint(0, 4 * Dn), Dn)                 # lattice-aligned: atoms of Y - x at +-1 possible
            elif xm == 2:
                x = Fr(rng.randint(0, 4 * Dn), Dn) + Fr(1, 10 ** 6)
            else:
                x = Fr(rng.randint(0, 3000), 1000)
            law = law_of(steps)
            tot_p = sum(law.values())
            EH = Eg = EN = Px = Fr(0)
            Sw = S_tuple(w)
            for s, p in law.items():
                t = Fr(s, Dn) - x
                EH += p * P.H(t)
                Eg += p * P.g(t)
                EN += p * sum(1 for c in Sw if c < t)
                if -1 <= t <= 1:
                    Px += p
            EH /= tot_p
            Eg /= tot_p
            EN /= tot_p
            Px /= tot_p
            if not (Eg >= 0 and EH >= x * Eg):
                print("E2E certificate claim FAILS row", k, "Dn", Dn, "steps", steps, "x", x, EH, x * Eg)
                return False
            if not Px - EN >= EH:
                print("E2E N_w <= N_{l/8} direction FAILS row", k)
                return False
            if EH == x * Eg:
                eq += 1
            if worst is None or EH - x * Eg < worst[0]:
                worst = (EH - x * Eg, k, Dn, steps[:6], len(steps), str(x))
            got += 1
            done += 1
    print("e2e: sign sums checked", done, "violations 0; equalities E H_l = x E g:", eq)
    print("     min (E H_l - x E g) =", float(worst[0]), "row", worst[1], "Dn", worst[2], "first steps", worst[3], "nsteps", worst[4], "x", worst[5])
    return True


def main():
    from src.ext_round4 import two
    rows = two.ROWS_N2
    mode = sys.argv[1]
    print("r4G2a_ver2", " ".join(sys.argv[1:]))
    try:
        if mode == "verify":
            nrows, total = verify(rows)
            print("RESULT ACCEPT rows=%d comparisons=%d (document: 16 rows, 28,800)" % (nrows, total))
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
