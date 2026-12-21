"""Reviewer XA, Stage 2: the table facts TF-A, TF-B of memos/equality_E3_escalation.md and the
memo-specific inequalities of its n = 2 step 3 (a), (b), (c), exactly.

  python3 -m src.r6XA_s2 tables
  python3 -m src.r6XA_s2 step3 <count> <seed>
"""
import random
import sys
from fractions import Fraction as Fr

from src.ext_round4 import one, two
from src.r6XA_chain import ROWS2, Sw, req
from src.r6XA_lib import QF, analyse, dist, gen, qmax


def tables():
    mn = None
    k0 = k1 = 0
    for (N, a, b, r, R, E), F in one.n1_rows:
        L = R if r else 0
        M = E * N
        idx = dict(enumerate(F, -L))
        zeros = [i for i, t in idx.items() if t == 0]
        i0 = max(zeros)
        A0 = max(2 * N, a)
        assert zeros == list(range(-L, i0 + 1)), "zero set is an initial segment"
        assert i0 + L < A0 and idx[M] > 0
        if r:
            k1 += 1
            assert i0 <= -1
        else:
            k0 += 1
            assert i0 <= 1
        mn = A0 - L - i0 if mn is None else min(mn, A0 - L - i0)
    print("TF-A: holds on %d rows (r=0: %d with i0<=1; r>0: %d with i0<=-1); min(A0-L-i0) = %d" % (k0 + k1, k0, k1, mn))
    last = 8
    g0max = Fr(0)
    cells = 0
    for R in ROWS2:
        l, u, J, B, M = R.l, R.u, R.J, R.B, R.M
        assert l == last < u
        last = u
        g0 = Fr(R.gi(0), B)
        assert g0 < 1 and R.gi(-J) == 0
        g0max = max(g0max, g0)
        cuts = [max(l, 24), l + 4, l + 16, l + 16, l + 20, l + 20, 2 * l + 16, l + 32, l + 36, 2 * l + 32, 2 * l + 32, 2 * l + 48]
        assert [8 * s for s in Sw(Fr(l, 8))] == cuts and [8 * s for s in R.S] == cuts
        assert min(R.S) >= Fr(3, 2)
        for i in range(-J, M):
            Ai = i * R.gi(i + (1 if i < 0 else 0)) + J * B * (int(-J <= i < J) - sum(1 for s in R.S if J * s < i + 1))
            assert Ai >= 0, (l, u, i)
            cells += 1
        assert M * R.gi(M) - 12 * J * B >= 0
    assert last == 80
    print("TF-B: (i) g(0)<1 on 16 rows, max g(0) = %s, g(-1)=0; (ii) A_i>=0 on %d interior cells + both exterior rays;"
          " (iii) rows tile [8,80]; (iv) cuts = 8*S(l/8); also min S(l/8) >= 3/2" % (g0max, cells))


def step3(count, seed):
    rng = random.Random(seed)
    done = x0 = vlt1 = 0
    hit = set()
    tries = 0
    while done < count:
        tries += 1
        l, u = two.ROWS_N2[rng.randrange(16)][:2]
        vt = rng.choice([(l + (u - l) * rng.random()) / 8, rng.random() * 1.3])
        wt = min(1.0, max((vt / 11.5) ** 0.5, rng.random()))
        vec = gen(rng, 2, vt=vt, wt=wt, mmax=12, H=rng.choice([12, 24, 40, 64]), tight=True)
        if min(vec) <= 0:
            continue
        A = analyse(vec)
        if A is None or A["n"] != 2 or not A["v_lt10"] or A["T"] == 0:
            continue
        D, p = A["D"], A["p"]
        h = QF(-p, 1, D)
        vec = A["vec"]
        a, b, c1, c2 = vec[0] / h, vec[1] / h, A["big"][0] / h, A["big"][1] / h
        small = A["small"]
        v = A["W"] / (h * h)
        x, L = c1 - c2, c1 + c2
        if v + x * x < 1:
            continue
        r = c2 - 1
        U = v + c1 * c1 + c2 * c2 - L
        d = a - b
        t2 = 1 + 2 * b
        k = len(small)
        dY = dist(small)
        tot = 2 ** k
        ymax = sum(small) / h
        # (a)
        req(U - x - v == x * x + 2 * r * (1 + x + r) and U - x - 1 == (v + x * x - 1) + 2 * r * (1 + x + r))
        req(t2 - L == U + (d - 1) * (d - 1) / 2 and t2 - L > x + 1 and ymax > x + 1 and -ymax < x - 1, "3(a) prelims")
        Px = Fr(sum(cn for Y, cn in dY.items() if x - 1 <= Y / h and Y / h <= x + 1), tot)
        req(Px >= Fr(1, tot) and Px > 0, "3(a) P_x > 0")
        # (b)
        w = qmax(v, 1)
        rows = [R for R in ROWS2 if Fr(R.l, 8) <= w and w < Fr(R.u, 8)]
        req(len(rows) == 1)
        R = rows[0]
        hit.add(R.idx)
        g0 = R.g(QF(0, 0, D))
        K = Eg = EYg = EH = 0
        for Y, cn in dY.items():
            t = Y / h - x
            g = R.g(t)
            Hl = R.Hl(t)
            kt = t * g + Hl
            req(kt >= 0, "k >= 0")                                   # (c) elsewhere
            if -1 <= t and t <= 1:
                req(Hl == 1 and kt >= 1 - g0, "k >= 1 - g(0) on [-1,1]")   # (c)
            K = K + kt * cn
            Eg = Eg + g * cn
            EYg = EYg + (Y / h) * g * cn
            EH += Hl * cn
        K, Eg, EYg, EH = K / tot, Eg / tot, EYg / tot, Fr(EH, tot)
        fac = 1 - 8 * v / R.u
        req(fac > 0, "1 - 8v/u > 0")
        req(EYg <= (8 * v / R.u) * K, "E[Yg] <= (8v/u) K")
        req(EH == K - EYg + x * Eg, "identity")
        req(EH >= fac * K + x * Eg and EH >= fac * K, "E H_l >= (1-8v/u) K + x E g")
        req(K >= (1 - g0) * Px, "K >= (1-g(0)) P_x")
        D2 = 2 * Fr(A["c0"] - A["T"], A["tot"])
        req(D2 >= EH and D2 >= fac * (1 - g0) * Px and fac * (1 - g0) * Px > 0, "D >= (1-8v/u)(1-g(0))P_x > 0")
        done += 1
        x0 += x == 0
        vlt1 += v < 1
    print("memo step 3 (a),(b),(c): %d instances with n=2, v+x^2>=1, SigmaT>0 (tries %d); x=0 in %d; v<1 (w=1) in %d;"
          " rows hit %d of 16; all inequalities held" % (done, tries, x0, vlt1, len(hit)))


if __name__ == "__main__":
    if sys.argv[1] == "tables":
        tables()
    else:
        step3(int(sys.argv[2]), int(sys.argv[3]))
