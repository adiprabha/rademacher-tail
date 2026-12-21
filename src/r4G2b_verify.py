"""R4-G2b own verifier of the n=1 and n=2 certificates, written from the TEXT (document lines 248-290, 370-411).

Does not import or execute src/ext_round4/*.py; row tables are parsed with ast.literal_eval.
  python3 -m src.r4G2b_verify n1            own corner tests + counts + independent cell-bound checks
  python3 -m src.r4G2b_verify n2
  python3 -m src.r4G2b_verify real1 <pts> <seed>   hypotheses of the principle at random rational (non-grid) points
  python3 -m src.r4G2b_verify real2 <pts> <seed>   (S2) and the cell bound at random rational points
"""
import random
import sys
from fractions import Fraction as Fr

from src.r4G2b_lib import SCALE, Row1, Row2, load_n1_rows, load_n2_rows


def n1():
    rows = load_n1_rows()
    total = 0
    rects = []
    d_equal = True
    maxthr_over_M = 0
    for head, data in rows:
        N, a0, b0, r, R, E = head
        assert all(type(t) is int for t in head) and all(type(t) is int for t in data)
        assert 64 % N == 0 and N % 2 == 0, "N must divide 64 and be even"
        assert 0 <= a0 < b0 <= 10 * N and 0 <= r < R <= N and E >= 4
        row = Row1(head, data)
        L, M, V = row.L, row.M, row.V
        assert V > 0 and len(data) == M + L + 1
        F = row.F
        assert F[-L] == 0 and all(F[i] <= F[i + 1] for i in range(-L, M)), "F must start at 0 and be nondecreasing"
        assert all(q.denominator == 1 for q in row.T), "cutoffs must be integers for the cell count"
        assert min(row.T) > -L, "left exterior must see no cutoff"
        assert len(row.T) == (12 if r > 0 else 6)
        if max(row.T) >= M:
            maxthr_over_M += 1
        G = row.G()
        # independent check of D_i: J is piecewise constant with integer breakpoints, so on [i, i+1)
        # it takes exactly the two values J(i) and J(i + 1/2)
        for i in range(-L, M):
            own = min(row.J(Fr(i)), row.J(Fr(2 * i + 1, 2)))
            dt = row.D_text(i)
            assert dt <= own, ("D_i is not a lower bound of J on the cell", head, i)
            if dt != own:
                d_equal = False
        # exterior cells: J on Ny < -L is 0; on Ny >= M it is >= -|T|
        assert row.J(Fr(-L) - Fr(1, 3)) == 0 and row.J(Fr(-L - 50)) == 0
        assert all(G[i] >= 0 for i in G), ("some G_i < 0", head)
        assert set(G) == set(range(-L - 1, M + 1))
        # corner tests, enumerated from the text: cells i <= j <= i+2R; endpoints restricted to [-L, M]
        cnt = 0

        def nodes(k):
            # grid endpoints of cell k that lie in [-L, M] (exterior cells have one endpoint)
            return [e for e in (k, k + 1) if -L <= e <= M]

        for i in range(-L - 1, M + 1):
            for j in range(i, min(i + 2 * R, M) + 1):
                for p in nodes(i):
                    for q in nodes(j):
                        if 0 < q - p <= 2 * R:
                            assert 2 * V * (F[q] - F[p]) <= (q - p) * (G[i] + G[j]), ("corner test fails", head, i, j, p, q)
                            cnt += 1
        total += cnt
        rects.append((Fr(a0, N), Fr(b0, N), Fr(r, N), Fr(R, N)))
    # independent coverage check by coordinate compression (closed rectangles)
    xs = sorted({x for a, b, _, _ in rects for x in (a, b)} | {Fr(0), Fr(10)})
    ys = sorted({y for _, _, c, d in rects for y in (c, d)} | {Fr(0), Fr(1)})
    assert xs[0] == 0 and xs[-1] == 10 and ys[0] == 0 and ys[-1] == 1
    for k in range(len(xs) - 1):
        for m in range(len(ys) - 1):
            assert any(a <= xs[k] and xs[k + 1] <= b and c <= ys[m] and ys[m + 1] <= d for a, b, c, d in rects), \
                ("uncovered box", xs[k], xs[k + 1], ys[m], ys[m + 1])
    # which rows are available at w = 0 (empty Y) and at v = 10
    print(f"n1 own verifier: rows {len(rows)}, corner comparisons {total}, coverage of [0,10]x[0,1] by closed rectangles OK "
          f"({len(xs) - 1}x{len(ys) - 1} compressed boxes)")
    print(f"  D_i(text) equals the exact infimum of J on every cell: {d_equal}; rows with some cutoff >= M: {maxthr_over_M}")
    return 0


def n2():
    rows = load_n2_rows()
    total = 0
    last = 8
    for raw in rows:
        l, u, J, B, G = raw
        assert all(type(t) is int for t in (l, u, J, B)) and all(type(t) is int for t in G)
        assert l == last and l < u and J > 0 and B > 0 and 1 <= len(G) <= 10 * J + J + 1
        last = u
        row = Row2(raw)
        M = row.M
        Gn = row.Gn
        assert Gn[-J] == 0, "g(-1) must be 0"
        assert all(Gn[i] <= Gn[i + 1] for i in range(-J, M)), "G nondecreasing"
        assert 10 * Gn[M] >= 12 * B, "10 g(10) >= 12"
        assert row.A(M) >= 0 and row.A(-J - 1) == 0
        # independent check of the cell lower bound A_i/(JB) <= t g(t) + H_l(t) at exact rational points of the cell
        eps = Fr(1, 10 ** 12)
        for i in range(-J, M):
            for t in (Fr(i, J), Fr(2 * i + 1, 2 * J), Fr(i + 1, J) - eps, Fr(i, J) + eps):
                phiJB = (t * J) * row.g_times_B(t) + J * B * row.H(t)
                assert row.A(i) <= phiJB, ("A_i is not a lower bound", raw[:4], i, t)
        for t in (Fr(-1) - eps, Fr(-7), Fr(10), Fr(10) + eps, Fr(27), Fr(1000)):
            i = row.cell(t)
            phiJB = (t * J) * row.g_times_B(t) + J * B * row.H(t)
            assert row.A(i) <= phiJB, ("exterior bound fails", raw[:4], t)
        cnt = 0
        for i in range(-J - 1, M + 1):
            for j in range(max(i, -J), min(M, i + 2 * J) + 1):
                rhs = row.A(i) + row.A(j)
                for a in (i, i + 1):
                    for b in (j, j + 1):
                        if 0 < b - a <= 2 * J:
                            assert u * J * J * (row.Gext(b) - row.Gext(a)) <= 4 * (b - a) * rhs, ("corner", raw[:4], i, j, a, b)
                            cnt += 1
        total += cnt
    assert last == 80
    print(f"n2 own verifier: rows {len(rows)}, corner comparisons {total}, boxes chain 8/8..80/8 = [1,10] OK")
    return 0


def rnd_point(rng, lo, hi):
    """random rational in [lo, hi] (integers lo, hi), biased to grid points and near-grid points."""
    u = rng.random()
    k = rng.randint(lo, hi)
    if u < 0.2:
        return Fr(k)
    if u < 0.4:
        return Fr(k) + rng.choice([1, -1]) * Fr(1, 10 ** rng.randint(3, 12))
    if u < 0.5:
        return Fr(k) + Fr(1, 2)
    return Fr(k) + Fr(rng.randint(0, 10 ** 6), 10 ** 6)


def real1(pts, seed):
    rng = random.Random(seed)
    rows = [Row1(h, d) for h, d in load_n1_rows()]
    c1 = c2 = 0
    for row in rows:
        N, L, M, V, R = row.N, row.L, row.M, row.V, row.R
        G = row.G()
        hi_thr = int(max(row.T)) + 3
        for _ in range(pts):
            # hypothesis 1 at real Ny: (Ny) S f + N S J >= G_cell
            Ny = rnd_point(rng, -L - 4, max(M, hi_thr) + 4)
            lhs = Ny * row.f_times_S(Ny) + N * SCALE * row.J(Ny)
            assert lhs >= G[row.cell(Ny)], ("hyp1 fails", (row.N, row.a0, row.b0, row.r, row.R), Ny)
            c1 += 1
            # hypothesis 2 at real pairs 0 < Nt - Ns <= 2R: 2V(Sf(t) - Sf(s)) <= (Nt - Ns)(G_s + G_t)
            Ns = rnd_point(rng, -L - 4, M + 3)
            u = rng.random()
            if u < 0.2:
                dlt = Fr(2 * R)
            elif u < 0.4:
                dlt = Fr(rng.randint(1, 2 * R))
            elif u < 0.5:
                dlt = Fr(1, 10 ** rng.randint(1, 9))
            else:
                dlt = Fr(rng.randint(1, 2 * R * 10 ** 6), 10 ** 6)
            Nt = Ns + dlt
            lhs2 = 2 * V * (row.f_times_S(Nt) - row.f_times_S(Ns))
            rhs2 = dlt * (G[row.cell(Ns)] + G[row.cell(Nt)])
            assert lhs2 <= rhs2, ("hyp2 fails", (row.N, row.a0, row.b0, row.r, row.R), Ns, Nt)
            c2 += 1
    print(f"real1: {len(rows)} rows; hypothesis 1 at {c1} rational points and hypothesis 2 at {c2} rational pairs "
          f"(grid, near-grid 1e-3..1e-12, generic; exterior included): 0 violations")
    return 0


def real2(pts, seed):
    rng = random.Random(seed)
    rows = [Row2(r) for r in load_n2_rows()]
    c = 0
    for row in rows:
        J, B, u = row.J, row.B, row.u

        def phiB(t):
            return t * row.g_times_B(t) + B * row.H(t)

        for _ in range(pts):
            y = rnd_point(rng, -4 * J, 28 * J) / J
            w = rng.random()
            if w < 0.2:
                dz = Fr(2)
            elif w < 0.4:
                dz = Fr(rng.randint(1, 2 * J), J)
            elif w < 0.5:
                dz = Fr(1, 10 ** rng.randint(1, 9))
            else:
                dz = Fr(rng.randint(1, 2 * 10 ** 6), 10 ** 6)
            z = y + dz
            # (S2) multiplied by (z-y) B:  (u/8)(gB(z) - gB(y)) <= (z-y)(phiB(z) + phiB(y))/2
            lhs = Fr(u, 8) * (row.g_times_B(z) - row.g_times_B(y))
            rhs = dz * (phiB(z) + phiB(y)) / 2
            assert lhs <= rhs, ("(S2) fails", (row.l, row.u, row.J, row.B), y, z)
            # and the cell bounds used
            for t in (y, z):
                assert Fr(row.A(row.cell(t)), J) <= phiB(t), ("cell bound fails", (row.l, row.u), t)
            c += 1
    print(f"real2: {len(rows)} rows; (S2) with the TRUE t g(t)+H_l(t) at {c} rational pairs, and the cell bounds at both points: 0 violations")
    return 0


# ---------------------------------------------------------------- additions (stage 3, after the first verifier run)
def jrows():
    """G2.4 on the ACTUAL 84 rows: J(y) <= H(z) (r=0) resp. J(y) <= H(z_+)+H(z_-) (r>0) for all y on the
    1/(8N) grid, at 3x3 points (v,w) of each closed rectangle (corners, edges, centre)."""
    rows = [Row1(h, d) for h, d in load_n1_rows()]
    comps = 0
    for row in rows:
        N, r, R = row.N, row.r, row.R
        for v in (Fr(row.a0, N), Fr(row.a0 + row.b0, 2 * N), Fr(row.b0, N)):
            A = max(Fr(2), v)
            B = max(Fr(2), v + Fr(1, 2))
            C = max(B + 2, 2 * v + 1)
            T = [A, B, C, A + 2, B + 2, C + 2]
            # T_0/N must be entrywise below the true list
            assert all(q <= t * N for q, t in zip(row.T0, T))

            def H(z):
                val = 1 if 0 <= z <= 2 else 0
                for t in T:
                    if z > t:
                        val -= 1
                return val

            for w in (Fr(r, N), Fr(r + R, 2 * N), Fr(R, N)):
                hi = int(max(T) * N) + 2 * N + 8
                for k in range(-8 * (row.L + 2), 8 * hi + 1):
                    Ny = Fr(k, 8)
                    y = Ny / N
                    if r == 0:
                        ok = row.J(Ny) <= H(y)
                    else:
                        ok = row.J(Ny) <= H(y + Fr(R, N)) + H(y + Fr(R, N) - 2 * w)
                    assert ok, ("J bound fails", (N, row.a0, row.b0, r, R), v, w, Ny)
                    comps += 1
    print(f"jrows: 84 actual rows x 9 points (v,w) x all y on the 1/(8N) grid: {comps} pointwise comparisons "
          f"J <= H resp. J <= H(z+)+H(z-); violations 0")
    return 0


def check_row1(head, data):
    """all conditions of the text for one n=1 row; returns the number of corner tests; raises AssertionError."""
    N, a0, b0, r, R, E = head
    assert 64 % N == 0 and N % 2 == 0 and 0 <= a0 < b0 <= 10 * N and 0 <= r < R <= N and E >= 4
    row = Row1(head, data)
    L, M, V, F = row.L, row.M, row.V, row.F
    assert V > 0 and len(data) == M + L + 1 and F[-L] == 0
    assert all(F[i] <= F[i + 1] for i in range(-L, M))
    G = row.G()
    assert all(G[i] >= 0 for i in G)
    cnt = 0
    for i in range(-L - 1, M + 1):
        for j in range(i, min(i + 2 * R, M) + 1):
            for p in (e for e in (i, i + 1) if -L <= e <= M):
                for q in (e for e in (j, j + 1) if -L <= e <= M):
                    if 0 < q - p <= 2 * R:
                        assert 2 * V * (F[q] - F[p]) <= (q - p) * (G[i] + G[j])
                        cnt += 1
    return cnt


def check_row2(raw):
    l, u, J, B, G = raw
    row = Row2(raw)
    M, Gn = row.M, row.Gn
    assert Gn[-J] == 0 and all(Gn[i] <= Gn[i + 1] for i in range(-J, M)) and 10 * Gn[M] >= 12 * B
    cnt = 0
    for i in range(-J - 1, M + 1):
        for j in range(max(i, -J), min(M, i + 2 * J) + 1):
            rhs = row.A(i) + row.A(j)
            for a in (i, i + 1):
                for b in (j, j + 1):
                    if 0 < b - a <= 2 * J:
                        assert u * J * J * (row.Gext(b) - row.Gext(a)) <= 4 * (b - a) * rhs
                        cnt += 1
    return cnt


def mutate(trials, seed):
    """teeth of the verifier: single-entry perturbations of the numerators and one-notch changes of the row
    parameters must (almost always) be rejected; reports the acceptance counts."""
    rng = random.Random(seed)
    rows1 = load_n1_rows()
    rows2 = load_n2_rows()
    base1 = sum(check_row1(h, d) for h, d in rows1)
    base2 = sum(check_row2(rw) for rw in rows2)
    out = {}

    def trial(name, fn):
        try:
            fn()
            out[name] = out.get(name, [0, 0])
            out[name][0] += 1
        except AssertionError:
            out[name] = out.get(name, [0, 0])
            out[name][1] += 1

    for _ in range(trials):
        head, data = rng.choice(rows1)
        N, a0, b0, r, R, E = head
        k = rng.randrange(1, len(data))
        for rel, tag in ((50, "+2%"), (-50, "-2%")):
            d2 = list(data)
            d2[k] += max(1, d2[k] // abs(rel)) * (1 if rel > 0 else -1)
            trial("n1 numerator " + tag, lambda: check_row1(head, d2))
        trial("n1 widen variance b0+1", lambda: check_row1([N, a0, b0 + 1, r, R, E], data))
        if a0 > 0:
            trial("n1 lower cutoffs a0-1", lambda: check_row1([N, a0 - 1, b0, r, R, E], data))
        if r > 1:
            trial("n1 r-1 (same L)", lambda: check_row1([N, a0, b0, r - 1, R, E], data))
        raw = rng.choice(rows2)
        l, u, J, B, G = raw
        if len(G) > 2:
            k = rng.randrange(1, len(G))
            for rel, tag in ((50, "+2%"), (-50, "-2%")):
                g2 = list(G)
                g2[k] += max(1, g2[k] // abs(rel)) * (1 if rel > 0 else -1)
                trial("n2 numerator " + tag, lambda: check_row2((l, u, J, B, g2)))
        trial("n2 widen variance u+1", lambda: check_row2((l, u + 1, J, B, G)))
        trial("n2 lower cutoffs l-1", lambda: check_row2((l - 1, u, J, B, G)))
    print(f"mutate: unmutated tables pass with {base1} and {base2} corner tests")
    for name in sorted(out):
        acc, rej = out[name]
        print(f"  {name:28s} accepted {acc:5d}   rejected {rej:5d}")
    return 0


def _min_convex_quadratic(c0, c1, c2, lo, hi):
    """exact min over [lo, hi] of c0 + c1 t + c2 t^2 with c2 >= 0 (Fractions)."""
    cands = [lo, hi]
    if c2 > 0:
        ts = -c1 / (2 * c2)
        if lo < ts < hi:
            cands.append(ts)
    return min(c0 + c1 * t + c2 * t * t for t in cands)


def infcells():
    """EXACT infimum over every cell (all real points) of the left sides of the two cell bounds:
       n=1:  Ny*S*f(y) + N*S*J(y)  >=  G_i        on  i <= Ny < i+1
       n=2:  (tJ)*B*g(t) + J*B*H_l(t) >= A_i      on  i <= tJ < i+1
    using convexity of the quadratic pieces; independent of the argument in the text."""
    worst1 = None
    n1c = 0
    for head, data in load_n1_rows():
        row = Row1(head, data)
        N, L, M, F = row.N, row.L, row.M, row.F
        G = row.G()
        for i in range(-L, M):
            dF = F[i + 1] - F[i]
            assert dF >= 0
            # on the open cell J is constant = J(i + 1/2);  S f = F_i + (t - i) dF,  t = Ny
            Jopen = row.J(Fr(2 * i + 1, 2))
            m_open = _min_convex_quadratic(Fr(0), Fr(F[i] - i * dF), Fr(dF), Fr(i), Fr(i + 1)) + N * SCALE * Jopen
            m_left = i * F[i] + N * SCALE * row.J(Fr(i))
            m = min(m_open, m_left)
            assert G[i] <= m, ("n1 cell bound exceeds the exact infimum", head, i)
            sl = m - G[i]
            if worst1 is None or sl < worst1:
                worst1 = sl
            n1c += 1
        # exterior rays
        assert G[-L - 1] == 0 and F[-L] == 0
        assert G[M] <= M * F[M] - N * SCALE * len(row.T)
    worst2 = None
    n2c = 0
    for raw in load_n2_rows():
        row = Row2(raw)
        J, B, M, Gn = row.J, row.B, row.M, row.Gn
        for i in range(-J, M):
            dG = Gn[i + 1] - Gn[i]
            assert dG >= 0
            # x = tJ in [i, i+1): B g = G_i + (x - i) dG;  (tJ) B g = x G_i + x (x - i) dG
            bps = sorted({Fr(i), Fr(i + 1)} | {J * sv for sv in row.S if i < J * sv < i + 1} | {Fr(e) for e in (-J, J) if i < e < i + 1})
            m = None
            for lo, hi in zip(bps, bps[1:]):
                mid = (lo + hi) / 2
                Hmid = row.H(mid / J)
                val = _min_convex_quadratic(Fr(0), Fr(Gn[i] - i * dG), Fr(dG), lo, hi) + J * B * Hmid
                m = val if m is None or val < m else m
                vlo = lo * (Gn[i] + (lo - i) * dG) + J * B * row.H(lo / J)
                m = min(m, vlo)
            assert row.A(i) <= m, ("n2 cell bound exceeds the exact infimum", raw[:4], i)
            sl = m - row.A(i)
            if worst2 is None or sl < worst2:
                worst2 = sl
            n2c += 1
        assert Gn[-J] == 0 and row.A(M) == M * Gn[M] - 12 * J * B
    print(f"infcells: n=1: G_i <= exact inf of Ny*S*f + N*S*J on all {n1c} interior cells (min slack {worst1}); "
          f"n=2: A_i <= exact inf of (tJ)*B*g + J*B*H_l on all {n2c} interior cells (min slack {worst2}); exterior rays checked by formula")
    return 0



def main():
    part = sys.argv[1]
    if part == "n1":
        return n1()
    if part == "n2":
        return n2()
    if part == "real1":
        return real1(int(sys.argv[2]), int(sys.argv[3]))
    if part == "real2":
        return real2(int(sys.argv[2]), int(sys.argv[3]))
    if part == "jrows":
        return jrows()
    if part == "infcells":
        return infcells()
    if part == "mutate":
        return mutate(int(sys.argv[2]), int(sys.argv[3]))
    raise SystemExit("unknown part")


if __name__ == "__main__":
    sys.exit(main())
