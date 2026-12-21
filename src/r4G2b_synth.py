"""R4-G2b: direct falsification attempts at the statements the certificates are supposed to prove,
over synthetic lattice laws that need not come from an admissible vector (so the variance budget of
every row can be filled exactly and atoms can be placed on every endpoint).  Pure integer arithmetic,
own evaluation code (does not use the cell bounds G_i / A_i at all, only F resp. G numerators).

  cert1 <per_row> <seed>   every n=1 row: X lattice sum, steps <= R/N, Var X <= V/N^2, lambda >= 0:
                           E J(X - lambda) >= lambda E f(X - lambda) >= 0
  cert2 <per_row> <seed>   every n=2 row: Y lattice sum, steps <= 1, Var Y <= u/8, x >= 0:
                           E H_l(Y - x) >= x E g(Y - x) >= 0
  direct1 <samples> <seed> E H(z) >= 0 for lattice Y (steps <= 1, v <= 10), l >= 0 (no certificate involved)
  direct2 <samples> <seed> E N_w(Y - x) <= P_x, w = max(1, v) <= 10, x >= 0 (no certificate involved)
"""
import random
import sys
from fractions import Fraction as Fr

from src.r4G2b_lib import SCALE, Row1, Row2, load_n1_rows, load_n2_rows


def law(weights):
    dist = {0: 1}
    for wt in weights:
        nd = {}
        for s, c in dist.items():
            nd[s + wt] = nd.get(s + wt, 0) + c
            nd[s - wt] = nd.get(s - wt, 0) + c
        dist = nd
    return dist


def fill_steps(rng, maxstep, budget, maxcount=400):
    """integer steps 1..maxstep with sum of squares <= budget; several shapes, often saturating the budget."""
    mode = rng.random()
    steps = []
    left = budget
    if mode < 0.3:
        m = maxstep
        k = min(left // (m * m), maxcount)
        k = rng.choice([k, k, rng.randint(0, k)]) if k > 0 else 0
        steps = [m] * k
        left -= k * m * m
    elif mode < 0.55:
        m = rng.randint(1, maxstep)
        k = min(left // (m * m), maxcount)
        k = rng.choice([k, k, rng.randint(0, k)]) if k > 0 else 0
        steps = [m] * k
        left -= k * m * m
    elif mode < 0.7:
        k = rng.randint(0, 3)
        for _ in range(k):
            m = rng.randint(1, maxstep)
            if m * m <= left:
                steps.append(m)
                left -= m * m
        return steps
    # fill the remainder with random steps (keeps the variance close to the budget)
    while left > 0 and len(steps) < maxcount:
        m = rng.randint(1, maxstep)
        if m * m > left:
            m = int(left ** 0.5)
            while m * m > left:
                m -= 1
            if m == 0:
                break
        steps.append(m)
        left -= m * m
        if rng.random() < 0.02:
            break
    return steps


def cert1(per_row, seed):
    rng = random.Random(seed)
    rows = [Row1(h, d) for h, d in load_n1_rows()]
    checks = 0
    tight = 0
    minratio = None
    for row in rows:
        N, L, M, V, R, r = row.N, row.L, row.M, row.V, row.R, row.r
        F = row.F
        T = [int(q) for q in row.T]
        for _ in range(per_row):
            q = rng.choice([1, 1, 2, 3])
            steps = fill_steps(rng, R * q, V * q * q, maxcount=120)
            assert sum(m * m for m in steps) <= V * q * q and all(1 <= m <= R * q for m in steps)
            dist = law(steps)
            top = sum(steps)
            js = {0, rng.randint(0, top + L * q + 1), rng.randint(0, top + L * q + 1), max(0, top - 2 * N * q), top + L * q,
                  max(0, top - min(T) * q), max(0, top - min(T) * q - 1)}
            for j in js:
                sumJ = 0
                sumqf = 0
                for S_, cnt in dist.items():
                    K = S_ - j                                   # K = q * N * y
                    Jv = 0
                    if -L * q <= K <= (2 * N + 2 * r - L) * q:
                        Jv += 1
                    if r > 0 and R * q <= K <= (2 * N - R) * q:
                        Jv += 1
                    for t in T:
                        if K > t * q:
                            Jv -= 1
                    k = K // q
                    if k < -L:
                        qf = 0
                    elif k >= M:
                        qf = q * F[M]
                    else:
                        qf = q * F[k] + (K - k * q) * (F[k + 1] - F[k])
                    sumJ += cnt * Jv
                    sumqf += cnt * qf
                assert sumqf >= 0
                lhs = sumJ * N * q * SCALE * q
                rhs = j * sumqf
                if lhs < rhs:
                    print("VIOLATION cert1", (row.N, row.a0, row.b0, row.r, row.R, row.E), "q", q, "steps", steps, "j", j)
                    return 1
                if lhs == rhs and sumJ != 0:
                    tight += 1
                checks += 1
    print(f"cert1: {len(rows)} rows x {per_row} lattice laws x <=7 shifts = {checks} exact evaluations of "
          f"E J >= lambda E f >= 0; violations 0; nontrivial equalities {tight}")
    return 0


def cert2(per_row, seed):
    rng = random.Random(seed)
    rows = [Row2(rw) for rw in load_n2_rows()]
    checks = 0
    for row in rows:
        J, B, M, l, u = row.J, row.B, row.M, row.l, row.u
        G = row.Gn
        cuts8 = [int(8 * s) for s in row.S]
        assert all(Fr(c, 8) == s for c, s in zip(cuts8, row.S))
        for _ in range(per_row):
            q = rng.choice([1, 2, 3, 4, 8])
            # Y steps m/q <= 1, sum m^2/q^2 <= u/8   <=>  8 sum m^2 <= u q^2
            steps = fill_steps(rng, q, (u * q * q) // 8, maxcount=200)
            assert 8 * sum(m * m for m in steps) <= u * q * q
            if not steps:
                continue
            dist = law([m * J for m in steps])                  # units 1/(qJ)
            top = sum(steps) * J
            xs = {0, rng.randint(0, top + q * J), rng.randint(0, top + q * J), max(0, top - q * J), top + q * J,
                  max(0, top - 3 * q * J), rng.randint(0, 2 * q * J)}
            for j in xs:
                sumH = 0
                sumqg = 0
                for S_, cnt in dist.items():
                    K = S_ - j                                   # K = q J t
                    Hv = 1 if -q * J <= K <= q * J else 0
                    for c in cuts8:
                        if 8 * K > c * q * J:
                            Hv -= 1
                    k = K // q
                    if k < -J:
                        qg = q * G[-J]
                    elif k >= M:
                        qg = q * G[M]
                    else:
                        qg = q * G[k] + (K - k * q) * (G[k + 1] - G[k])
                    sumH += cnt * Hv
                    sumqg += cnt * qg
                assert sumqg >= 0
                if sumH * q * J * B * q < j * sumqg:
                    print("VIOLATION cert2", (l, u, J, B), "q", q, "steps", steps, "j", j)
                    return 1
                checks += 1
    print(f"cert2: {len(rows)} rows x {per_row} lattice laws x <=7 shifts = {checks} exact evaluations of "
          f"E H_l(Y-x) >= x E g(Y-x) >= 0; violations 0")
    return 0


def direct1(samples, seed):
    rng = random.Random(seed)
    checks = 0
    zero = 0
    worst = None
    for _ in range(samples):
        q = rng.choice([1, 2, 3, 4, 8])
        steps = fill_steps(rng, q, rng.choice([10, 10, rng.randint(1, 10)]) * q * q * rng.choice([1, 1, 1]), maxcount=200)
        if rng.random() < 0.3:
            # arbitrary variance below 10
            vb = rng.randint(0, 10 * q * q)
            steps = fill_steps(rng, q, vb, maxcount=200)
        vq = sum(m * m for m in steps)                           # v = vq / q^2
        assert vq <= 10 * q * q
        dist = law(steps)
        tot = sum(dist.values())
        # thresholds times 2 q^2 (integers):  z = Y - l, Y = S/q, l = j/(2q)
        W = 2 * q * q
        A = max(2 * W, 2 * vq)
        Bq = max(2 * W, 2 * vq + q * q)
        C = max(Bq + 2 * W, 4 * vq + W)
        T = [A, Bq, C, A + 2 * W, Bq + 2 * W, C + 2 * W]
        top = sum(steps)
        for j in {0, 1, rng.randint(0, 2 * top + 1), rng.randint(0, 2 * top + 1), max(0, 2 * top - 4 * q), 2 * top}:
            EH = 0
            for S_, cnt in dist.items():
                z2 = 2 * S_ - j                                  # z = z2/(2q);  z*W = z2*q
                zz = z2 * q
                hv = 1 if 0 <= zz <= 2 * W else 0
                for t in T:
                    if zz > t:
                        hv -= 1
                EH += cnt * hv
            if EH < 0:
                print("VIOLATION direct1: E H(z) < 0", "q", q, "steps", steps, "l=", Fr(j, 2 * q))
                return 1
            if EH == 0:
                zero += 1
            ratio = EH / tot
            checks += 1
    print(f"direct1: {checks} exact evaluations of E H(z) >= 0 for lattice Y (steps <= 1, v <= 10, up to 200 steps), l >= 0; "
          f"violations 0; exact zeros {zero}")
    return 0


def direct2(samples, seed):
    rng = random.Random(seed)
    checks = 0
    for _ in range(samples):
        q = rng.choice([1, 2, 3, 4, 8])
        vb = rng.choice([10 * q * q, rng.randint(1, 10 * q * q), rng.randint(1, 2 * q * q)])
        steps = fill_steps(rng, q, vb, maxcount=200)
        if not steps:
            continue
        vq = sum(m * m for m in steps)
        dist = law(steps)
        W = 2 * q * q                                           # scale: value * W
        w = max(W, 2 * vq)                                      # w*W
        Sw = [max(3 * W, w), w + W // 2, w + 2 * W, w + 2 * W, w + 5 * W // 2, w + 5 * W // 2, 2 * w + 2 * W,
              w + 4 * W, w + 9 * W // 2, 2 * w + 4 * W, 2 * w + 4 * W, 2 * w + 6 * W]
        top = sum(steps)
        for j in {0, 1, 2, rng.randint(0, 2 * top + 2 * q), rng.randint(0, 2 * top + 2 * q), rng.randint(0, 4 * q),
                  max(0, 2 * top - 2 * q), max(0, 2 * top - 6 * q)}:
            # x = j/(2q);  t = Y - x = (2S - j)/(2q);  t*W = (2S - j) q
            P = 0
            Nn = 0
            for S_, cnt in dist.items():
                tt = (2 * S_ - j) * q
                if -W <= tt <= W:
                    P += cnt
                for s in Sw:
                    if tt > s:
                        Nn += cnt
            if Nn > P:
                print("VIOLATION direct2: E N_w(Y-x) > P_x", "q", q, "steps", steps, "x=", Fr(j, 2 * q))
                return 1
            checks += 1
    print(f"direct2: {checks} exact evaluations of E N_w(Y-x) <= P_x for lattice Y (steps <= 1, v <= 10), x >= 0, "
          f"w = max(1,v) (ALL x >= 0, i.e. also outside the regime v + x^2 >= 1); violations 0")
    return 0


def main():
    part = sys.argv[1]
    n = int(sys.argv[2])
    seed = int(sys.argv[3])
    return {"cert1": cert1, "cert2": cert2, "direct1": direct1, "direct2": direct2}[part](n, seed)


if __name__ == "__main__":
    sys.exit(main())
