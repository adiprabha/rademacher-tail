"""Fresh replay of Theorem P++ parts P8 and P9 (packet C-0048).

Usage (from repo root):
  python3 -m src.replay_Ppp xcheck            # P9 counting formula vs src.poly / src.enum
  python3 -m src.replay_Ppp p9sweep KC        # exact sweep: k<=1400 all K1<=204; 1400<k<=KC all K1<=120
  python3 -m src.replay_Ppp p9sparse SEED M   # M random large triples, exact
  python3 -m src.replay_Ppp p9hoeff           # exact-rational check of the s>=205 Hoeffding inequality chain
  python3 -m src.replay_Ppp p8eval            # NUMERICAL evaluation of the KK Prop 4.2 bound
  python3 -m src.replay_Ppp p8falsify SEED    # exact P(X>sqrt2), P(X>=sqrt2) for a1<=0.24711

P9 exact count.  X = K1 e1 + K2 e2 + S, S = k-2j (j = # of -1 among the k ones).
With x in {s,d,-d,-s}: strict hit iff y=x+S >= m := isqrt(2N)+1 (then y>0).
S >= m-x  <=>  j <= (k-m+x)//2.
"""
import sys
import math
import random
from fractions import Fraction
from math import isqrt, comb

from src import poly
from src import enum as sign_enum


# ---------------------------------------------------------------- P9
def p9_count_row(K1, K2, k, cum):
    """cum[J] = sum_{j<=J} C(k,j).  Returns (strict count, total=4*2^k)."""
    N = K1 * K1 + K2 * K2 + k
    m = isqrt(2 * N) + 1
    s, d = K1 + K2, K1 - K2
    tot = 0
    for x in (s, d, -d, -s):
        J = (k - m + x) // 2
        if J >= 0:
            tot += cum[min(J, k)]
    return tot, 4 << k


def predicted_equality(K1, K2, k):
    s, d = K1 + K2, K1 - K2
    return (k % 2 == 1) and (d * d + 2 * k <= 2 * s)


def in_subregion(K1, K2, k):
    s, d = K1 + K2, K1 - K2
    N = K1 * K1 + K2 * K2 + k
    return 50 * N < (5 * s + 32) ** 2 or (k + d) ** 2 <= 2 * N


def xcheck():
    bad = 0
    n = 0
    for K1 in range(1, 9):
        for K2 in range(1, K1 + 1):
            for k in range(0, 15):
                row = [comb(k, j) for j in range(k + 1)]
                cum = []
                acc = 0
                for c in row:
                    acc += c
                    cum.append(acc)
                c, tot = p9_count_row(K1, K2, k, cum)
                w = [K1, K2] + [1] * k
                sp, ip, tp = poly.hit_counts(w)
                ok = Fraction(c, tot) == Fraction(sp, tp)
                if k <= 10:
                    se, ie, te = sign_enum.hit_counts(w)
                    ok = ok and Fraction(se, te) == Fraction(sp, tp)
                n += 1
                if not ok:
                    bad += 1
                    print("MISMATCH", K1, K2, k)
    print(f"xcheck: {n} triples, mismatches={bad}")


def p9sweep(KC):
    KC = int(KC)
    row = [1]
    tested = 0
    viol = []
    eqs = []
    eq_mismatch = []
    best = Fraction(0)
    best_t = None
    best_sub = Fraction(0)
    best_sub_t = None
    strict_needed_fail = []   # u>=1, k>u+2K2, u<6.4, s<=204 : need strict
    for k in range(0, KC + 1):
        if k > 0:
            new = [1] * (k + 1)
            for j in range(1, k):
                new[j] = row[j - 1] + row[j]
            row = new
        cum = []
        acc = 0
        for c in row:
            acc += c
            cum.append(acc)
        Kmax = 204 if k <= 1400 else 120
        half = 1 << (k + 1)      # tot/8 = 4*2^k/8 = 2^(k-1); compare 8*c vs 4*2^k
        lim = 4 << k
        for K1 in range(1, Kmax + 1):
            for K2 in range(1, K1 + 1):
                c, tot = p9_count_row(K1, K2, k, cum)
                tested += 1
                e8 = 8 * c
                pred = predicted_equality(K1, K2, k)
                sub = in_subregion(K1, K2, k)
                if e8 > lim:
                    viol.append((K1, K2, k, Fraction(c, tot)))
                    print("VIOLATION", K1, K2, k, Fraction(c, tot), flush=True)
                elif e8 == lim:
                    eqs.append((K1, K2, k))
                    if sub and not pred:
                        eq_mismatch.append((K1, K2, k, "equality not predicted"))
                    if not sub:
                        print("equality outside subregion", K1, K2, k, flush=True)
                else:
                    if sub and pred:
                        eq_mismatch.append((K1, K2, k, "predicted equality missing"))
                    # max below 1/8 (screen by float first)
                    if c * 1.0 / tot > float(best) - 1e-15:
                        f = Fraction(c, tot)
                        if f > best:
                            best, best_t = f, (K1, K2, k)
                    if sub and c * 1.0 / tot > float(best_sub) - 1e-15:
                        f = Fraction(c, tot)
                        if f > best_sub:
                            best_sub, best_sub_t = f, (K1, K2, k)
        if k % 500 == 0:
            print(f"k={k} tested={tested} viol={len(viol)} eqs={len(eqs)} "
                  f"best<1/8={float(best):.12f}@{best_t}", flush=True)
    print(f"DONE tested={tested} violations={len(viol)} equalities={len(eqs)} "
          f"eq_mismatch={len(eq_mismatch)}")
    print(f"max Pr<1/8 = {best} = {float(best):.15f} at {best_t}")
    print(f"max Pr<1/8 in subregion = {best_sub} = {float(best_sub):.15f} at {best_sub_t}")
    ks = sorted(set(t[2] for t in eqs))
    print(f"equality k values (first 20): {ks[:20]}; max K1 in equalities {max(t[0] for t in eqs)}")
    print("eq mismatches:", eq_mismatch[:20])
    # independent re-derivation of the predicted equality set inside the box
    pred_set = set()
    for k in range(0, KC + 1):
        Kmax = 204 if k <= 1400 else 120
        for K1 in range(1, Kmax + 1):
            for K2 in range(1, K1 + 1):
                if predicted_equality(K1, K2, k):
                    pred_set.add((K1, K2, k))
    print(f"predicted equality set size={len(pred_set)}; found==predicted: {pred_set == set(eqs)}")


def tail_cum(k, J):
    """sum_{j<=J} C(k,j) exactly."""
    if J < 0:
        return 0
    if J >= k:
        return 1 << k
    if J > k // 2:
        return (1 << k) - tail_cum(k, k - J - 1)
    acc = 0
    c = 1
    for j in range(0, J + 1):
        acc += c
        c = c * (k - j) // (j + 1)
    return acc


def p9_exact(K1, K2, k):
    N = K1 * K1 + K2 * K2 + k
    m = isqrt(2 * N) + 1
    s, d = K1 + K2, K1 - K2
    tot = 0
    for x in (s, d, -d, -s):
        tot += tail_cum(k, (k - m + x) // 2)
    return Fraction(tot, 4 << k)


def p9sparse(seed, M):
    rng = random.Random(int(seed))
    M = int(M)
    best = Fraction(0)
    bt = None
    viol = eq = 0
    eqmis = 0
    for i in range(M):
        K1 = rng.randint(121, 5000)
        mode = rng.random()
        if mode < 0.4:
            K2 = rng.randint(max(1, K1 - 60), K1)
        else:
            K2 = rng.randint(1, K1)
        s, d = K1 + K2, K1 - K2
        if mode < 0.7:
            u = rng.uniform(0, 9)
            k = int(u * s + (u * u - d * d) / 2)
            if k < 0:
                k = rng.randint(0, 2 * K2 + 3)
        else:
            k = rng.randint(0, 60000)
        k = min(k, 60000)
        P = p9_exact(K1, K2, k)
        pred = predicted_equality(K1, K2, k)
        if P > Fraction(1, 8):
            viol += 1
            print("VIOLATION", K1, K2, k, P)
        elif P == Fraction(1, 8):
            eq += 1
            if in_subregion(K1, K2, k) and not pred:
                eqmis += 1
                print("EQ not predicted", K1, K2, k)
        else:
            if in_subregion(K1, K2, k) and pred:
                eqmis += 1
                print("predicted EQ missing", K1, K2, k)
            if P > best:
                best, bt = P, (K1, K2, k)
    print(f"sparse: M={M} violations={viol} equalities={eq} eq_mismatch={eqmis} "
          f"max<1/8={float(best):.15f} at {bt}")


def p9hoeff():
    """Check (sqrt s - sqrt13)^2 > 13 ln(6 sqrt13) + 6.5 ln s at s=205 with margin, plus derivative claim."""
    s = 205
    lhs = (math.sqrt(s) - math.sqrt(13)) ** 2
    rhs = 13 * math.log(6 * math.sqrt(13)) + 6.5 * math.log(s)
    print(f"s=205: lhs={lhs:.6f} rhs={rhs:.6f} margin={lhs - rhs:.6f}")
    print(f"d lhs/ds at 205 = {1 - math.sqrt(13 / s):.6f} >= d rhs/ds = {6.5 / s:.6f}")
    # also check exact inequality 12.8 s + 40.96 <= 13 s  <=> s >= 204.8
    print("12.8*205+40.96 <= 13*205:", Fraction(128, 10) * 205 + Fraction(4096, 100) <= 13 * 205)


# ---------------------------------------------------------------- P8 numerics
def p8eval():
    import numpy as np
    from scipy.optimize import brentq
    from scipy.integrate import quad
    from scipy.special import erf

    x = math.sqrt(2.0)
    T = 103.0 / 8.0
    q = 0.2
    theta = brentq(lambda y: math.exp(-y * y / 2) + math.cos(y), 1.0, 3.0, xtol=1e-16)
    print(f"theta = {theta:.15f}")

    def kf(u):
        return (1 - u) * np.sin(np.pi * u - T * u * x) / np.sin(np.pi * u) - np.sin(T * u * x) / np.pi

    def g(v, a):
        av = a * v
        out = np.where(av <= np.pi / 2,
                       np.exp(-v * v / 2) - np.exp(np.log(np.maximum(np.cos(np.minimum(av, np.pi / 2)), 1e-300)) / a ** 2),
                       np.exp(-v * v / 2) + 1)
        return out

    def h(v, a):
        av = a * v
        mid = np.exp(np.log(np.maximum(-np.cos(np.clip(av, theta, np.pi)), 1e-300)) / a ** 2)
        return np.where(av <= theta, np.exp(-v * v / 2), np.where(av <= np.pi, mid, 1.0))

    # zeros of k on (0,1)
    grid = np.linspace(1e-9, 1 - 1e-9, 200001)
    kv = kf(grid)
    zeros = []
    for i in range(len(grid) - 1):
        if kv[i] == 0:
            zeros.append(grid[i])
        elif kv[i] * kv[i + 1] < 0:
            zeros.append(brentq(kf, grid[i], grid[i + 1], xtol=1e-16))
    print(f"zeros of k in (0,1): {len(zeros)}")

    gl_cache = {}

    def gl(f, a_, b_, npts, pieces):
        if npts not in gl_cache:
            gl_cache[npts] = np.polynomial.legendre.leggauss(npts)
        xs, ws = gl_cache[npts]
        edges = np.linspace(a_, b_, pieces + 1)
        tot = 0.0
        for lo, hi in zip(edges[:-1], edges[1:]):
            m, r = (lo + hi) / 2, (hi - lo) / 2
            tot += r * np.dot(ws, f(m + r * xs))
        return tot

    def bound(a, npts=30, pieces=4):
        bps = sorted(set([0.0, q, 1.0] + [z for z in zeros] +
                         [b / (a * T) for b in (np.pi / 2, theta, np.pi) if 0 < b / (a * T) < 1]))
        I1 = I2 = I3 = 0.0
        for lo, hi in zip(bps[:-1], bps[1:]):
            if hi <= q + 1e-18:
                I1 += gl(lambda u: np.abs(kf(u)) * g(T * u, a), lo, hi, npts, pieces)
                I3 += gl(lambda u: kf(u) * np.exp(-(T * u) ** 2 / 2), lo, hi, npts, pieces)
            else:
                I2 += gl(lambda u: np.abs(kf(u)) * h(T * u, a), lo, hi, npts, pieces)
        # bound on P(X>=x) = 1 - Phi(x) + RHS, RHS = I1+I2+I3+int_0^x phi
        Phi = 0.5 * (1 + erf(x / math.sqrt(2)))
        int0x = Phi - 0.5
        return 1 - Phi + I1 + I2 + I3 + int0x, (I1, I2, I3)

    for a in (0.24711, 0.2472, 0.2470, 0.24):
        b1, parts = bound(a, 30, 4)
        b2, _ = bound(a, 40, 8)
        print(f"a1={a}: bound={b1:.15f} (refined {b2:.15f}, diff {abs(b1 - b2):.2e}) "
              f"I1={parts[0]:.12f} I2={parts[1]:.12f} I3={parts[2]:.12f}")
    # independent check with scipy quad (adaptive) for a1=0.24711 and 0.2472
    for a in (0.24711, 0.2472):
        bps = sorted(set([0.0, q, 1.0] + zeros +
                         [b / (a * T) for b in (np.pi / 2, theta, np.pi) if 0 < b / (a * T) < 1]))
        tot = 0.5
        for lo, hi in zip(bps[:-1], bps[1:]):
            if hi <= q + 1e-18:
                f = lambda u: abs(float(kf(u))) * float(g(T * u, a)) + float(kf(u)) * math.exp(-(T * u) ** 2 / 2)
            else:
                f = lambda u: abs(float(kf(u))) * float(h(T * u, a))
            val, err = quad(f, lo, hi, epsabs=1e-15, epsrel=1e-14, limit=200)
            tot += val
        print(f"quad check a1={a}: 1/2+I1+I2+I3 = {tot:.15f}")
    # monotonicity spot check of the integrand pieces in a
    vs = np.linspace(0, T, 20001)
    aa = np.linspace(0.05, 0.24711, 60)
    for tol in (1e-15, 1e-12):
        mono_g = all(np.all(g(vs, aa[i]) <= g(vs, aa[i + 1]) + tol) for i in range(len(aa) - 1))
        mono_h = all(np.all(h(vs, aa[i]) <= h(vs, aa[i + 1]) + tol) for i in range(len(aa) - 1))
        print(f"numerical spot check (float tol {tol}): g nondecr in a: {mono_g}; h nondecr in a: {mono_h}")


# ---------------------------------------------------------------- P8 exact falsification
A_NUM, A_DEN = 24711, 100000
CMP = Fraction(124997313735, 10 ** 12)


def dist_multiset(pairs):
    """pairs: list of (weight, multiplicity). Exact distribution {sum: count}."""
    dist = {0: 1}
    for w, mlt in pairs:
        b = {w * (mlt - 2 * j): comb(mlt, j) for j in range(mlt + 1)}
        nd = {}
        for x, c in dist.items():
            for y, e in b.items():
                nd[x + y] = nd.get(x + y, 0) + c * e
        dist = nd
    return dist


def probs_multiset(pairs):
    W2 = sum(w * w * m for w, m in pairs)
    dist = dist_multiset(pairs)
    tot = sum(dist.values())
    st = sum(c for y, c in dist.items() if y > 0 and y * y > 2 * W2)
    inc = sum(c for y, c in dist.items() if y > 0 and y * y >= 2 * W2)
    return Fraction(st, tot), Fraction(inc, tot)


def admissible(pairs):
    W2 = sum(w * w * m for w, m in pairs)
    wm = max(w for w, m in pairs if m > 0)
    return wm * wm * A_DEN * A_DEN <= A_NUM * A_NUM * W2


def p8falsify(seed):
    rng = random.Random(int(seed))
    stats = {}

    def rec(tag, pairs):
        if not admissible(pairs):
            return
        st, inc = probs_multiset(pairs)
        cur = stats.setdefault(tag, [Fraction(0), None, Fraction(0), None, 0])
        cur[4] += 1
        if st > cur[0]:
            cur[0], cur[1] = st, pairs
        if inc > cur[2]:
            cur[2], cur[3] = inc, pairs
        if st > Fraction(1, 8) or inc > Fraction(1, 8):
            print("VIOLATION 1/8", tag, pairs, st, inc)
        if inc > CMP:
            print("EXCEEDS 0.124997313735", tag, pairs, float(inc))

    for n in range(17, 201):
        rec("equal", [(1, n)])
    # (b^j, 1^k) via binomial rows (fast exact path), cross-checked against dist_multiset on a subsample
    bj = [Fraction(0), None, Fraction(0), None, 0]
    row = [1]
    for k in range(0, 801):
        if k > 0:
            row = [1] + [row[i - 1] + row[i] for i in range(1, k)] + [1]
        cum = []; acc = 0
        for c in row:
            acc += c; cum.append(acc)
        def ge(t):   # #{S_k >= t}, S_k = k-2i  <=> i <= (k-t)/2
            J = (k - t) // 2
            return 0 if J < 0 else cum[min(J, k)]
        for b in range(2, 16):
            for j in range(1, 61):
                pairs = [(b, j), (1, k)]
                if not admissible(pairs):
                    continue
                W2 = b * b * j + k
                ms = isqrt(2 * W2) + 1
                mi = isqrt(2 * W2 - 1) + 1
                st = inc = 0
                for i in range(j + 1):
                    cj = comb(j, i); bs = b * (j - 2 * i)
                    st += cj * ge(ms - bs); inc += cj * ge(mi - bs)
                tot = 1 << (j + k)
                fs, fi = Fraction(st, tot), Fraction(inc, tot)
                bj[4] += 1
                if (k + j) % 97 == 0:
                    assert (fs, fi) == probs_multiset(pairs), pairs
                if fs > bj[0]: bj[0], bj[1] = fs, pairs
                if fi > bj[2]: bj[2], bj[3] = fi, pairs
                if fs > Fraction(1, 8) or fi > Fraction(1, 8):
                    print("VIOLATION 1/8", pairs, fs, fi)
                if fi > CMP:
                    print("EXCEEDS 0.124997313735", pairs, float(fi))
    stats["b^j,1^k (b<=15,j<=60,k<=800)"] = bj
    for i in range(3000):
        b = rng.randint(2, 30); c = rng.randint(1, b - 1) if b > 1 else 1
        j = rng.randint(1, 25); k = rng.randint(1, 120)
        rec("two-scale", [(b, j), (c, k)])
    for i in range(3000):
        b = rng.randint(3, 25); c = rng.randint(2, b - 1); d = rng.randint(1, c - 1)
        rec("three-scale", [(b, rng.randint(1, 12)), (c, rng.randint(1, 30)), (d, rng.randint(1, 60))])
    for i in range(1500):
        n = rng.randint(17, 34)
        w = [rng.randint(1, 40) for _ in range(n)]
        W2 = sum(x * x for x in w)
        if max(w) ** 2 * A_DEN ** 2 > A_NUM ** 2 * W2:
            continue
        sp, ip, tp = poly.hit_counts(w)
        cur = stats.setdefault("random(poly)", [Fraction(0), None, Fraction(0), None, 0])
        cur[4] += 1
        fs, fi = Fraction(sp, tp), Fraction(ip, tp)
        if fs > cur[0]: cur[0], cur[1] = fs, w
        if fi > cur[2]: cur[2], cur[3] = fi, w
        if fs > Fraction(1, 8) or fi > CMP:
            print("FLAG random", w, fs, fi)
    for tag, (st, ps, inc, pi, cnt) in stats.items():
        print(f"{tag}: tested={cnt} max strict={float(st):.12f} ({st if st.denominator < 10**12 else ''}) at {ps if len(str(ps)) < 120 else str(ps)[:120]}")
        print(f"    max inclusive={float(inc):.12f} at {pi if len(str(pi)) < 120 else str(pi)[:120]}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    args = sys.argv[2:]
    {"xcheck": xcheck, "p9sweep": p9sweep, "p9sparse": p9sparse, "p9hoeff": p9hoeff,
     "p8eval": p8eval, "p8falsify": p8falsify}[cmd](*args)
