"""Auditor T3-F2, Stage 3: attack each inequality in the proof of Theorem 3 separately.

Units h = 1.  Y = sum w_i e_i with w_i = k_i/den in (0,1]  (small part),  v = sum w_i^2.
Everything that can be decided in rational arithmetic IS decided in rational arithmetic:
  T1  (23) at t=0 / (24):  E[Y f(Y)] = E[1_{Y>0} Y (f(Y)-f(-Y))] <= v p_x                      exact
  T2  Q_Y(x+1) <= v p_x/(x+1),  F(0) <= (1+v) p_x   (x >= 0)                                    exact
  T3  (27): Q_Y(v+Delta) + Q_Y(v+Delta+1/2) <= 2 p_x  for 0 <= x <= Delta+1, and the pointwise
      inequality 1_{y>T} + 1_{y>T+1/2} <= alpha 1_{|y-x|<=1} + beta g(y) on atoms y>0 (v < x+1)   exact
  T4  identity for F' and (23) in its pre-tanh form  F' - sum w_i tanh(t w_i) F <= v e^{t(x+1)} p_x
      with e^{t/den} = rho^2 rational, so e^{tY}, cosh, tanh, e^{t(x+1)} are all rational          exact
      (the remaining step tanh(u) <= u, u >= 0, is elementary).  rho < 1 (t < 0) is run for the record.
  T5  (25): Pr(Y >= T) <= C_eta(D,v) e^{-D z} p_x  for T >= x+1, T = v+Delta+z, x <= Delta+eta      float C (exploration)
  T6  end-to-end on exact rational configurations (h = 1, H rational): thresholds (10), (26), balanced
      signings, B_n count, 2^n Pr(|Y+Z|<=1) >= B_n p, (27), and (9) itself                          exact
      plus the assembled bound (28) with the true C_eta                                             float (exploration)
Run:  python3 -m src.audT3F2_chain <test> <seed> <trials> [den]
"""
import sys
import random
import itertools
from fractions import Fraction as Fr
from math import comb, exp


def dist_int(ks):
    d = {0: 1}
    for k in ks:
        nd = {}
        for s, c in d.items():
            nd[s + k] = nd.get(s + k, 0) + c
            nd[s - k] = nd.get(s - k, 0) + c
        d = nd
    return d


def framp(y, x):
    return min(Fr(1), max(Fr(0), (y - x + 1) / 2))


class Small:
    def __init__(self, ks, den):
        self.ks, self.den, self.m = list(ks), den, len(ks)
        self.d = dist_int(self.ks)
        self.tot = 2 ** self.m
        self.v = Fr(sum(k * k for k in self.ks), den * den)
        self.atoms = sorted(Fr(K, den) for K in self.d)
        self.items = [(Fr(K, den), c) for K, c in self.d.items()]

    def prob(self, pred):
        return Fr(sum(c for y, c in self.items if pred(y)), self.tot)

    def E(self, fun):
        return sum(c * fun(y) for y, c in self.items) / self.tot

    def p(self, x):
        return self.prob(lambda y: abs(y - x) <= 1)

    def Q(self, T):
        return self.prob(lambda y: y > T)

    def Qge(self, T):
        return self.prob(lambda y: y >= T)


def rand_small(rng, den, mmax):
    style = rng.randint(0, 4)
    m = rng.randint(0, mmax)
    if style == 0:
        ks = [rng.randint(1, den) for _ in range(m)]
    elif style == 1:
        ks = [den] * m
    elif style == 2:
        ks = [rng.choice([den, den, den - 1, max(1, den // 2)]) for _ in range(m)]
    elif style == 3:
        ks = [rng.randint(1, max(1, den // 3)) for _ in range(m)]
    else:
        k0 = rng.randint(1, den)
        ks = [k0] * m
    return Small(ks, den)


def rand_x(rng, den, hi):
    """x >= 0 on the half-lattice (so window endpoints fall on and between atoms)."""
    return Fr(rng.randint(0, int(2 * den * hi)), 2 * den)


class Track:
    def __init__(self, name):
        self.name, self.n, self.fail, self.best, self.arg, self.zero = name, 0, [], None, None, 0

    def add(self, lhs, rhs, arg):
        """checks lhs <= rhs (exact objects); tracks max lhs/rhs."""
        self.n += 1
        if lhs > rhs:
            if len(self.fail) < 5:
                self.fail.append((lhs, rhs, arg))
            else:
                self.fail.append(None)
        if rhs == 0:
            self.zero += 1
            return
        r = lhs / rhs
        if self.best is None or r > self.best:
            self.best, self.arg = r, arg

    def report(self):
        b = self.best
        bs = str(b)
        if len(bs) > 40:
            bs = "<long exact fraction>"
        print("%-66s n=%-7d FAIL=%-4d rhs=0:%-6d max lhs/rhs=%s (%s)\n      at %s" % (
            self.name, self.n, len(self.fail), self.zero, bs,
            ("%.6f" % float(b)) if b is not None else "-", self.arg))
        for f in self.fail[:3]:
            if f is not None:
                print("      FAILURE: lhs~%.6g rhs~%.6g at %s" % (float(f[0]), float(f[1]), f[2]))
        sys.stdout.flush()


# ------------------------------------------------------------------ T1, T2
def test_t0(seed, trials, den):
    rng = random.Random(seed)
    t1 = Track("T1 (24)/(23)@t=0: E[1_{Y>0} Y (f(Y)-f(-Y))] <= v p_x")
    t2a = Track("T2a Pr(Y >= x+1) <= v p_x/(x+1)")
    t2b = Track("T2b F(0)=E f(Y) <= (1+v) p_x")
    t2c = Track("T2c [for the record, x<0 NOT claimed] F(0) <= (1+v) p_x with x in [-3,0)")
    for _ in range(trials):
        Y = rand_small(rng, den, 12)
        for _x in range(6):
            x = rand_x(rng, den, 5)
            p = Y.p(x)
            EYf = Y.E(lambda y: y * framp(y, x))
            sym = Y.E(lambda y: y * (framp(y, x) - framp(-y, x)) if y > 0 else Fr(0))
            assert EYf == sym
            arg = (Y.ks, den, str(x))
            t1.add(sym, Y.v * p, arg)
            t2a.add(Y.Qge(x + 1), Y.v * p / (x + 1), arg)
            t2b.add(Y.E(lambda y: framp(y, x)), (1 + Y.v) * p, arg)
            xn = -rand_x(rng, den, 3)
            if xn < 0:
                t2c.add(Y.E(lambda y: framp(y, xn)), (1 + Y.v) * Y.p(xn), (Y.ks, den, str(xn)))
    print("== T1/T2 seed %d trials %d den %d (exact)" % (seed, trials, den))
    for t in (t1, t2a, t2b, t2c):
        t.report()


# ------------------------------------------------------------------ T3
def test_27(seed, trials, den):
    rng = random.Random(seed)
    t3 = Track("T3 (27): Q(v+Dl)+Q(v+Dl+1/2) <= 2 p_x, Dl = max(x-1,0) (tightest admissible)")
    t3b = Track("T3b pointwise 1_{y>T}+1_{y>T+1/2} <= alpha 1_win + beta g(y), atoms y>0, v<x+1")
    t3c = Track("T3c [record, x = Dl+1+1/2 NOT admissible] same as T3 with x beyond Dl+1")
    for _ in range(trials):
        Y = rand_small(rng, den, 12)
        v = Y.v
        for _x in range(6):
            x = rand_x(rng, den, 4)
            Dl = max(x - 1, Fr(0)) + rng.choice([Fr(0), Fr(0), Fr(1, 2 * den), Fr(rng.randint(0, den), den)])
            T = v + Dl
            p = Y.p(x)
            arg = (Y.ks, den, "x=%s" % x, "Delta=%s" % Dl)
            t3.add(Y.Q(T) + Y.Q(T + Fr(1, 2)), 2 * p, arg)
            if v < x + 1:
                beta = 2 / (x + 1)
                alpha = 2 - beta * v
                for y in Y.atoms:
                    if y > 0:
                        lhs = (1 if y > T else 0) + (1 if y > T + Fr(1, 2) else 0)
                        g = y * (framp(y, x) - framp(-y, x))
                        rhs = alpha * (1 if abs(y - x) <= 1 else 0) + beta * g
                        t3b.add(Fr(lhs), rhs, arg + ("y=%s" % y,))
            Dl2 = max(x - Fr(3, 2), Fr(0))
            t3c.add(Y.Q(v + Dl2) + Y.Q(v + Dl2 + Fr(1, 2)), 2 * p, (Y.ks, den, "x=%s" % x, "Delta=%s" % Dl2))
    print("== T3 seed %d trials %d den %d (exact)" % (seed, trials, den))
    for t in (t3, t3b, t3c):
        t.report()


# ------------------------------------------------------------------ T4
def test_23(seed, trials, den):
    rng = random.Random(seed)
    tid = [0]
    t4 = Track("T4 (23) pre-tanh: F'-sum w tanh(tw) F <= v e^{t(x+1)} p_x, t>0")
    t4a = Track("T4a per-atom: e^{tY_i}/cosh(t w_i) * diff <= w_i e^{t(x+1)}, t>0")
    t4b = Track("T4b Pr(diff>0) <= 2 p_x")
    t4c = Track("T4c per-atom, Y_i > x+1: diff <= w_i/2")
    t4d = Track("T4d per-atom, Y_i > x+1, diff>0: e^{tY_i}/cosh(t w_i) <= 2 e^{t(x+1)}, t>0")
    t4n = Track("T4n [record, t<0 NOT claimed] pre-tanh form with rho<1")
    t4x = Track("T4x [record, x<0, t>0; (23) itself does not need x>=0]")
    rhos = [Fr(101, 100), Fr(21, 20), Fr(11, 10), Fr(5, 4), Fr(3, 2)]
    for _ in range(trials):
        Y = rand_small(rng, den, 9)
        if Y.m == 0:
            continue
        for neg in (False, True):
            rho = rng.choice(rhos)
            if neg:
                rho = 1 / rho
            r = rho * rho                      # e^{t/den}
            xs = [rand_x(rng, den, 4)] + ([-rand_x(rng, den, 3)] if not neg else [])
            for x in xs:
                p = Y.p(x)
                F = Y.E(lambda y: r ** int(y * den) * framp(y, x))
                Fp = Y.E(lambda y: y * r ** int(y * den) * framp(y, x))
                etx = rho ** int(2 * (x + 1) * den)          # e^{t(x+1)}, 2(x+1)den is an integer
                bnd = Fr(0)
                tanh_sum = Fr(0)
                for i, k in enumerate(Y.ks):
                    w = Fr(k, den)
                    ch = (r ** k + r ** (-k)) / 2
                    th = (r ** k - r ** (-k)) / (r ** k + r ** (-k))
                    tanh_sum += w * th
                    di = dist_int(Y.ks[:i] + Y.ks[i + 1:])
                    tot_i = 2 ** (Y.m - 1)
                    acc = Fr(0)
                    npos = 0
                    for K, c in di.items():
                        yi = Fr(K, den)
                        diff = framp(yi + w, x) - framp(yi - w, x)
                        assert diff >= 0
                        if diff > 0:
                            npos += c
                            term = r ** K / ch * diff
                            acc += c * term
                            if not neg and x >= 0:
                                t4a.add(term, w * etx, (Y.ks, den, str(x), str(rho), i, K))
                                if yi > x + 1:
                                    t4c.add(diff, w / 2, (Y.ks, den, str(x), i, K))
                                    t4d.add(r ** K / ch, 2 * etx, (Y.ks, den, str(x), str(rho), i, K))
                    if not neg and x >= 0:
                        t4b.add(Fr(npos, tot_i), 2 * p, (Y.ks, den, str(x), i))
                    bnd += w * acc / tot_i
                bnd /= 2
                assert Fp - tanh_sum * F == bnd, "IDENTITY FAILS"     # exact identity, any sign of t
                tid[0] += 1
                arg = (Y.ks, den, "x=%s" % x, "rho=%s" % rho)
                if neg:
                    t4n.add(bnd, Y.v * etx * p, arg)
                elif x < 0:
                    t4x.add(bnd, Y.v * etx * p, arg)
                else:
                    t4.add(bnd, Y.v * etx * p, arg)
    print("== T4 seed %d trials %d den %d (exact; e^{t/den}=rho^2)" % (seed, trials, den))
    print("exact identity F'-sum w_i tanh(t w_i) F = (1/2) sum w_i E[e^{tY_i}(f(Y_i+w_i)-f(Y_i-w_i))/cosh(t w_i)] verified %d times (t>0 and t<0)" % tid[0])
    for t in (t4, t4a, t4b, t4c, t4d, t4x, t4n):
        t.report()


# ------------------------------------------------------------------ T5
def C_float(eta, D, v, nstep=2000):
    hstep = D / nstep
    s = 0.0
    for k in range(nstep + 1):
        t = k * hstep
        wgt = 1 if k in (0, nstep) else (4 if k % 2 else 2)
        s += wgt * exp((1 + eta) * t - v * t * t / 2)
    integ = s * hstep / 3
    return exp((D * D / 2 - D) * v) * (1 + v + v * integ)


def test_25(seed, trials, den):
    rng = random.Random(seed)
    tr = {}
    for D in (1.0, 1.5, 2.0):
        for eta in (0, 1):
            tr[(D, eta)] = Track("T5 (25) D=%.1f eta=%d: Pr(Y>=T) <= C e^{-Dz} p_x  [float C]" % (D, eta))
    cache = {}
    for _ in range(trials):
        Y = rand_small(rng, den, 13)
        v = Y.v
        for _x in range(4):
            for eta in (0, 1):
                x = rand_x(rng, den, 4)
                Dl = max(x - eta, Fr(0))                    # smallest admissible Delta (tightest)
                p = Y.p(x)
                for D in (1.0, 1.5, 2.0):
                    key = (eta, D, v)
                    if key not in cache:
                        cache[key] = C_float(eta, D, float(v))
                    C = cache[key]
                    for T in [x + 1] + [y for y in Y.atoms if y > x + 1]:
                        z = float(T - v - Dl)
                        lhs = float(Y.Qge(T)) if T > x + 1 else float(Y.Qge(T))
                        rhs = C * exp(-D * z) * float(p)
                        tr[(D, eta)].add(lhs, rhs * (1 + 1e-9), (Y.ks, den, "x=%s" % x, "T=%s" % T, "v=%s" % v))
    print("== T5 seed %d trials %d den %d (float exploration; a FAIL here would need exact confirmation)" % (seed, trials, den))
    for key in sorted(tr):
        tr[key].report()


# ------------------------------------------------------------------ T6
def Bn(n):
    r = (n + 1) // 2
    return comb(2 * r, r)


def chain_one(ks_small, js_large, den, d, stats, label=""):
    """ks_small: integers k (weights k/den <= 1); js_large: integers j>den (weights j/den > 1); d Fraction >= 0."""
    Y = Small(ks_small, den)
    v = Y.v
    bl = [Fr(j, den) for j in js_large]
    n = len(bl)
    L = sum(bl, Fr(0))
    Delta = sum((b * b - b for b in bl), Fr(0))
    V = v + L + Delta
    assert V == v + sum((b * b for b in bl), Fr(0))
    t2 = V + (d - 1) ** 2 / 2
    t3 = V + (d + 1) ** 2 / 2
    t4 = 2 * V + d * d
    H = (1 + d * d + 2 * V) / 2
    b = (H - 1 - d) / 2
    a = b + d
    # (10) and the definition of h, exactly:
    assert H * H == 2 * (a * a + b * b + V) and H - a - b == 1
    assert t2 == H - d and t3 == H + d and t4 == 2 * H - 1 and t2 == 1 + 2 * b and t3 == 1 + 2 * a
    maxw = max([Fr(k, den) for k in ks_small] + bl + [Fr(0)])
    admissible = (b >= maxw) and (b >= 0)
    stats["cases"] += 1
    stats["admissible"] += admissible
    # exact law of R
    dR = dist_int(list(ks_small) + list(js_large))
    totR = 2 ** (len(ks_small) + n)
    centre = Fr(sum(c for K, c in dR.items() if abs(Fr(K, den)) <= 1), totR)
    tails = sum(Fr(sum(c for K, c in dR.items() if abs(Fr(K, den)) > t), totR) for t in (t2, t3, t4))
    # sanity: the target probability itself, Pr(a e1 + b e2 + R > H), computed from scratch
    hits = sum(c for K, c in dR.items() for sa in (1, -1) for sb in (1, -1) if sa * a + sb * b + Fr(K, den) > H)
    assert Fr(hits, 4 * totR) == (1 - centre + tails) / 8
    hyp = (v >= 10) or (n >= 3)
    key = ("v>=10" if v >= 10 else "v<10") + (",n>=3" if n >= 3 else ",n=%d" % n)
    if not hyp:
        stats["nohyp"] += 1
        if centre < tails:
            stats["VIOL_nohyp"].append((ks_small, js_large, den, str(d)))
        return
    stats["hyp:" + key] = stats.get("hyp:" + key, 0) + 1
    if v == 10:
        stats["v==10"] += 1
    if any(k == den for k in ks_small):
        stats["has weight == h"] += 1
    if centre < tails:
        stats["VIOL_THEOREM"].append((ks_small, js_large, den, str(d), admissible))
    if centre == tails:
        stats["equality 0=0" if centre == 0 else "equality positive"] += 1
    eta = n % 2
    # (26)
    Qsum_exact = Fr(0)
    per_tau = []
    for tau in itertools.product((1, -1), repeat=n):
        Z = sum((s * x for s, x in zip(tau, bl)), Fr(0))
        j = tau.count(-1)
        th = (v + Delta + 2 * j, v + Delta + 2 * j + Fr(1, 2), v + Delta + 2 * j + n)
        for tk, thk in zip((t2, t3, t4), th):
            if tk - Z < thk:
                stats["FAIL(26)"].append((ks_small, js_large, den, str(d), tau))
            Qsum_exact += Y.Q(tk - Z)
        per_tau.append((j, Z))
    assert 2 * Qsum_exact / 2 ** n == tails
    # balanced signings
    lo, hi = n // 2, (n + 1) // 2
    bal = [tau for tau in itertools.product((1, -1), repeat=n) if tau.count(1) in (lo, hi)]
    assert len(bal) == Bn(n)
    pmin, xstar = None, None
    psum_bal = Fr(0)
    for tau in bal:
        x = abs(sum((s * xx for s, xx in zip(tau, bl)), Fr(0)))
        if x > Delta + eta:
            stats["FAIL(x<=Delta+eta)"].append((ks_small, js_large, den, tau))
        px = Y.p(x)
        psum_bal += px
        if pmin is None or px < pmin:
            pmin, xstar = px, x
    psum_all = sum((Y.p(abs(Z)) for _j, Z in per_tau), Fr(0))
    assert psum_all == centre * 2 ** n
    if not (centre * 2 ** n >= psum_bal >= Bn(n) * pmin):
        stats["FAIL(2^n centre >= B_n p)"].append((ks_small, js_large, den, str(d)))
    # thresholds exceed x+1 where (25) is applied
    T0 = v + Delta
    if v >= 10:
        if not (T0 > xstar + 1):
            stats["FAIL(T>x+1, v>=10)"].append((ks_small, js_large, den))
    if n >= 3:
        if not (T0 + 2 >= xstar + 1 and T0 + n >= xstar + 1):
            stats["FAIL(T>=x+1, n>=3)"].append((ks_small, js_large, den))
        lhs27 = Y.Q(T0) + Y.Q(T0 + Fr(1, 2))
        if lhs27 > 2 * pmin:
            stats["FAIL(27)"].append((ks_small, js_large, den, str(d)))
        if pmin > 0:
            stats["max (27) ratio"] = max(stats["max (27) ratio"], lhs27 / (2 * pmin))
    # tightness of the two exact outer links
    if pmin > 0:
        stats["max 2^n tails/(B_n p)"] = max(stats["max 2^n tails/(B_n p)"], (tails * 2 ** n / (Bn(n) * pmin), key, tuple(ks_small), tuple(js_large), str(d)))
    elif tails > 0:
        stats["FAIL(p=0 but tails>0)"].append((ks_small, js_large, den, str(d)))
    if centre > 0:
        stats["max tails/centre"] = max(stats["max tails/centre"], (tails / centre, key, tuple(ks_small), tuple(js_large), str(d)))
    # assembled bound with true C (float exploration)
    fv = float(v)
    rows = []
    if v >= 10:
        rows.append(("v>=10", 1.0))
    if n >= 3:
        rows.append(("n>=3", 2.0 if v <= Fr(7, 2) else 1.5))
    for name, D in rows:
        C = C_float(eta, D, fv, 400)
        q = exp(-2 * D)
        if name == "v>=10":
            total = 2 * C * (1 + q) ** n * (1 + exp(-D / 2) + exp(-n * D))
        else:
            total = 4 + 2 * C * (((1 + q) ** n - 1) * (1 + exp(-D / 2)) + (1 + q) ** n * exp(-n * D))
        if float(tails) * 2 ** n > total * float(pmin) * (1 + 1e-9):
            stats["FAIL(assembled bound, float)"].append((name, ks_small, js_large, den, str(d)))
        if total > Bn(n) * (1 + 1e-12):
            stats["FAIL(bracket<=B_n, float)"].append((name, n, fv, total))
        stats["max bracket/B_n (%s)" % name] = max(stats.get("max bracket/B_n (%s)" % name, (0.0,)), (total / Bn(n), n, fv))


def new_stats():
    s = {"cases": 0, "admissible": 0, "nohyp": 0, "v==10": 0, "has weight == h": 0,
         "equality 0=0": 0, "equality positive": 0,
         "max (27) ratio": Fr(0), "max 2^n tails/(B_n p)": (Fr(0),), "max tails/centre": (Fr(0),)}
    for k in ("VIOL_THEOREM", "VIOL_nohyp", "FAIL(26)", "FAIL(x<=Delta+eta)", "FAIL(2^n centre >= B_n p)",
              "FAIL(T>x+1, v>=10)", "FAIL(T>=x+1, n>=3)", "FAIL(27)", "FAIL(p=0 but tails>0)",
              "FAIL(assembled bound, float)", "FAIL(bracket<=B_n, float)"):
        s[k] = []
    return s


def print_stats(title, s):
    print("== %s" % title)
    for k in sorted(s):
        val = s[k]
        if isinstance(val, list):
            print("  %-32s count=%d %s" % (k, len(val), val[:3]))
        elif isinstance(val, tuple) and val and isinstance(val[0], Fr):
            print("  %-32s %s (~%.6f) %s" % (k, val[0], float(val[0]), val[1:]))
        elif isinstance(val, Fr):
            print("  %-32s %s (~%.6f)" % (k, val, float(val)))
        else:
            print("  %-32s %s" % (k, val))
    sys.stdout.flush()


def test_chain(seed, trials, den):
    rng = random.Random(seed)
    s = new_stats()
    dchoices = [Fr(0), Fr(0), Fr(1, den), Fr(1, 2), Fr(1), Fr(1), Fr(3, 2), Fr(2), Fr(5), Fr(20)]
    for _ in range(trials):
        mode = rng.randint(0, 5)
        if mode == 0:        # n>=3, tiny small part, large weights just above h
            n = rng.randint(3, 7)
            js = [den + rng.choice([1, 1, 1, 2, 3]) for _ in range(n)]
            ks = [rng.randint(1, den) for _ in range(rng.randint(0, 5))]
        elif mode == 1:      # n>=3 generic, unequal large weights
            n = rng.randint(3, 8)
            js = [den + rng.randint(1, 4 * den) for _ in range(n)]
            ks = [rng.randint(1, den) for _ in range(rng.randint(0, 10))]
        elif mode == 2:      # v = 10 exactly or just above, n = 0,1,2
            n = rng.randint(0, 2)
            js = [den + rng.choice([1, 2, rng.randint(1, 3 * den)]) for _ in range(n)]
            ks = [den] * 10 if rng.random() < 0.5 else [den] * 9 + [den // 2] * 4
            ks = ks + [rng.randint(1, den) for _ in range(rng.randint(0, 3))]
        elif mode == 3:      # v >= 10 with mixed small weights
            n = rng.randint(0, 3)
            js = [den + rng.randint(1, 2 * den) for _ in range(n)]
            ks = []
            while sum(k * k for k in ks) < 10 * den * den:
                ks.append(rng.choice([den, den, den - 1, (2 * den) // 3, den // 2]))
        elif mode == 4:      # n = 3 exactly with small-part variance 0..10
            n = 3
            js = [den + rng.choice([1, 2, den // 2, den, 2 * den]) for _ in range(n)]
            ks = [rng.choice([den, den, den // 2, max(1, den // 3)]) for _ in range(rng.randint(0, 12))]
        else:                # weights exactly h, large slightly above, single small weight / empty small part
            n = rng.randint(3, 5)
            js = [den + 1] * n
            ks = [den] * rng.randint(0, 3) if rng.random() < 0.6 else [rng.randint(1, den)]
        d = rng.choice(dchoices)
        chain_one(ks, js, den, d, s)
    print_stats("T6 end-to-end exact chain, seed %d trials %d den %d" % (seed, trials, den), s)


def main():
    test = sys.argv[1]
    seed, trials = int(sys.argv[2]), int(sys.argv[3])
    den = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    {"t0": test_t0, "t27": test_27, "t23": test_23, "t25": test_25, "chain": test_chain}[test](seed, trials, den)


if __name__ == "__main__":
    main()
