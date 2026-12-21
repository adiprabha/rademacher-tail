"""Auditor R4-G1a, Stage 1 (blind): exact attacks on the packet statements G1.1-G1.9, G1.12.

Written from memos/packet_round4.md sections 0 and G1 only (before reading the document or zero.cpp).
All decisions use fractions.Fraction / integers.

    python3 -m src.r4G1a_blind caps  <seed> <trials>
    python3 -m src.r4G1a_blind capsT <seed> <trials>      # only T >= sqrt2|p| assumed (no identity, no order)
    python3 -m src.r4G1a_blind capsgrid                   # exhaustive small rational grids
    python3 -m src.r4G1a_blind weakT <seed> <trials>      # T replaced by something smaller: find violations
    python3 -m src.r4G1a_blind h3c   <seed> <trials>      # H <= 3C and TARGET <=> E H(X) <= 0
    python3 -m src.r4G1a_blind tau   <seed> <trials>      # tau_i lower bounds, d -> 2-d map, b bound
    python3 -m src.r4G1a_blind prinS <seed> <trials>      # identity (F), principle (S)
    python3 -m src.r4G1a_blind grid  <seed> <trials>      # grid sufficiency G1.3
"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from math import isqrt


# ---------------------------------------------------------------- groups
def group_rows(kind):
    """Sign rows (tuples of +-1 over positions (a, b, r_1..r_m)) of the four packet groups."""
    if kind == "a":          # m=3: a positive, exactly one minus among (b,r1,r2,r3)
        rows = []
        for k in range(1, 5):
            e = [1] * 5
            e[k] = -1
            rows.append(tuple(e))
        return 3, rows, 5
    if kind == "b":          # m=4: single minus among first four positions, or minus exactly at last two
        rows = []
        for k in range(4):
            e = [1] * 6
            e[k] = -1
            rows.append(tuple(e))
        rows.append((1, 1, 1, 1, -1, -1))
        return 4, rows, 9
    if kind == "c":          # m=6: exactly two minuses among the eight positions
        rows = []
        for i, j in itertools.combinations(range(8), 2):
            e = [1] * 8
            e[i] = e[j] = -1
            rows.append(tuple(e))
        return 6, rows, 42
    if kind == "d":          # m=8: a positive, exactly three minuses among the other nine
        rows = []
        for tr in itertools.combinations(range(1, 10), 3):
            e = [1] * 10
            for k in tr:
                e[k] = -1
            rows.append(tuple(e))
        return 8, rows, 112
    raise ValueError(kind)


def max_joint_count(scores):
    """max over y >= 0 of #{u + y > 0} + #{u - y > 0}; returns (max, argmax y). Exact.

    The count is piecewise constant in y with breakpoints at |u|; test 0, every breakpoint,
    midpoints and one point beyond the last breakpoint.
    """
    bps = sorted(set(abs(u) for u in scores) | {Fr(0)})
    cands = list(bps)
    for i in range(len(bps) - 1):
        cands.append((bps[i] + bps[i + 1]) / 2)
    cands.append(bps[-1] + 1)
    best, arg = -1, None
    for y in cands:
        c = sum(1 for u in scores if u + y > 0) + sum(1 for u in scores if u - y > 0)
        if c > best:
            best, arg = c, y
    return best, arg


def rand_frac(rng, lo, hi, den):
    k_lo = int(lo * den)
    k_hi = int(hi * den)
    return Fr(rng.randint(k_lo, k_hi), den)


def sample_config(rng, m):
    """Rational configuration satisfying the identity (1+a+b)^2 = 2(a^2+b^2+sum r^2+VarX), VarX >= 0,
    a >= b >= r_1 >= ... >= r_m >= 0, r_1 <= 1.   Returns (a, b, r, VarX) or None."""
    den = rng.choice([1, 2, 3, 4, 6, 8, 12, 16, 60, 256])
    mode = rng.random()
    r = sorted([rand_frac(rng, 0, 1, den) for _ in range(m)], reverse=True)
    if mode < 0.15:                     # many ties
        x = rand_frac(rng, 0, 1, den)
        k = rng.randint(1, m)
        r = sorted([x] * k + [rand_frac(rng, 0, x, den) for _ in range(m - k)], reverse=True)
    elif mode < 0.3:                    # zeros padded
        k = rng.randint(0, m)
        r = sorted([rand_frac(rng, 0, 1, den) for _ in range(k)], reverse=True) + [Fr(0)] * (m - k)
    elif mode < 0.4:
        r = [Fr(1)] * m
    S2 = sum(x * x for x in r)
    # choose VarX >= 0 and d rational, then b from 1+2b = U + (d-1)^2/2
    var_mode = rng.random()
    if var_mode < 0.4:
        varx = Fr(0)
    elif var_mode < 0.7:
        varx = rand_frac(rng, 0, 1, den) * rand_frac(rng, 0, 1, den)
    else:
        varx = rand_frac(rng, 0, 12, den)
    U = S2 + varx
    dm = rng.random()
    if dm < 0.6:
        d = rand_frac(rng, 0, 1, den)
    elif dm < 0.8:
        d = rand_frac(rng, 1, 2, den)
    else:
        d = rand_frac(rng, 2, 8, den)
    b = (U + (d - 1) ** 2 / 2 - 1) / 2
    if b < r[0]:
        return None
    a = b + d
    assert (1 + a + b) ** 2 == 2 * (a * a + b * b + U)
    return a, b, r, varx


def scores_for(rows, p, T):
    return [sum(e * x for e, x in zip(row, p)) - T for row in rows]


def cmd_caps(seed, trials):
    rng = random.Random(seed)
    for kind in "abcd":
        m, rows, cap = group_rows(kind)
        got = 0
        worst = (-1, None)
        hist = {}
        while got < trials:
            cfg = sample_config(rng, m)
            if cfg is None:
                continue
            a, b, r, varx = cfg
            got += 1
            p = [a, b] + r
            T = 1 + a + b
            mx, y = max_joint_count(scores_for(rows, p, T))
            hist[mx] = hist.get(mx, 0) + 1
            if mx > worst[0]:
                worst = (mx, (a, b, r, varx, y))
            if mx > cap:
                print("VIOLATION cap", kind, cap, "count", mx, "a,b,r,varx,y =", a, b, r, varx, y)
                return 1
        print(f"cap({kind}) m={m} cap={cap}: {trials} identity configs, max joint count seen {worst[0]}"
              f" at {worst[1]}; top of histogram {sorted(hist.items())[-3:]}")
    return 0


def ceil_sqrt_frac(x, den):
    """smallest k/den with (k/den)^2 >= x  (x a nonnegative Fraction)."""
    # k^2 >= x*den^2
    n = x * den * den
    k = isqrt(n.numerator // n.denominator)
    while Fr(k * k) < n:
        k += 1
    while k > 0 and Fr((k - 1) * (k - 1)) >= n:
        k -= 1
    return Fr(k, den)


def cmd_capsT(seed, trials):
    """Only T >= sqrt2 |p| (T the smallest multiple of 1e-9 with T^2 >= 2|p|^2); p arbitrary real signs/order."""
    rng = random.Random(seed)
    for kind in "abcd":
        m, rows, cap = group_rows(kind)
        worst = -1
        viol = None
        for _ in range(trials):
            den = rng.choice([1, 2, 3, 7, 16, 100])
            mode = rng.random()
            if mode < 0.5:
                p = [rand_frac(rng, 0, 3, den) for _ in range(m + 2)]
            elif mode < 0.75:
                p = [rand_frac(rng, -3, 3, den) for _ in range(m + 2)]
            else:   # near the extremal directions: mean vectors of the group plus noise
                mean = [Fr(sum(row[k] for row in rows), len(rows)) for k in range(m + 2)]
                p = [x + Fr(rng.randint(-3, 3), 50) for x in mean]
            n2 = sum(x * x for x in p)
            T = ceil_sqrt_frac(2 * n2, 10 ** 9)
            assert T * T >= 2 * n2
            mx, y = max_joint_count(scores_for(rows, p, T))
            if mx > worst:
                worst = mx
            if mx > cap and viol is None:
                viol = (p, T, y, mx)
        print(f"capsT({kind}) cap={cap}: {trials} vectors with only T>=sqrt2|p|: max count {worst}"
              + (f"  VIOLATION e.g. {viol}" if viol else ""))
    return 0


def cmd_capsgrid():
    """Exhaustive: m=3 and m=4 on rational grids, identity enforced."""
    total = 0
    for kind, rgrid_den, dden, bmax in (("a", 4, 8, 6), ("b", 3, 6, 4)):
        m, rows, cap = group_rows(kind)
        worst = -1
        cnt = 0
        rvals = [Fr(k, rgrid_den) for k in range(rgrid_den + 1)]
        for r in itertools.combinations_with_replacement(sorted(rvals, reverse=True), m):
            r = list(r)
            S2 = sum(x * x for x in r)
            for dk in range(0, 6 * dden + 1):
                d = Fr(dk, dden)
                for bk in range(0, bmax * rgrid_den * 2 + 1):
                    b = r[0] + Fr(bk, rgrid_den * 2)
                    U = 1 + 2 * b - (d - 1) ** 2 / 2
                    varx = U - S2
                    if varx < 0:
                        continue
                    a = b + d
                    cnt += 1
                    mx, y = max_joint_count(scores_for(rows, [a, b] + r, 1 + a + b))
                    worst = max(worst, mx)
                    if mx > cap:
                        print("VIOLATION", kind, a, b, r, varx, y, mx)
                        return 1
        total += cnt
        print(f"capsgrid({kind}): {cnt} grid configs (r on k/{rgrid_den}, d on k/{dden} in [0,6], "
              f"b-r1 on k/{rgrid_den*2} up to {bmax}), max joint count {worst} <= cap {cap}")
    return 0


def cmd_weakT(seed, trials):
    """Replace T by T - delta (delta > 0 small or large): do the caps survive?  Reports first violation."""
    rng = random.Random(seed)
    # explicit tight configurations first
    ex = {
        "a": ([Fr(1), Fr(1), Fr(1), Fr(1), Fr(1)], "a=b=r1=r2=r3=1 (then VarX = -? see note)"),
        "b": ([Fr(1), Fr(1), Fr(1), Fr(1), Fr(1, 2), Fr(1, 2)], "a=b=r1=r2=1, r3=r4=1/2, VarX=0, T=3=sqrt2|p|"),
        "c": ([Fr(1)] * 8, "all eight equal (T=sqrt2|p|=4, not the identity)"),
        "d": ([Fr(3)] + [Fr(1)] * 9, "p=(3,1^9), T=sqrt2|p|=6"),
    }
    for kind in "abcd":
        m, rows, cap = group_rows(kind)
        p, note = ex[kind]
        n2 = sum(x * x for x in p)
        T0 = ceil_sqrt_frac(2 * n2, 10 ** 9)
        for delta in (Fr(0), Fr(1, 1000), Fr(1, 10)):
            mx, y = max_joint_count(scores_for(rows, p, T0 - delta))
            print(f"weakT({kind}) explicit {note}: T=sqrt2|p|-{delta}: max count {mx} (cap {cap})"
                  + ("  EXCEEDS" if mx > cap else ""))
    # random identity configs with T replaced by T - delta
    for kind in "abcd":
        m, rows, cap = group_rows(kind)
        for delta in (Fr(1, 100), Fr(1, 4), Fr(1)):
            got, bad, ex1 = 0, 0, None
            while got < trials:
                cfg = sample_config(rng, m)
                if cfg is None:
                    continue
                got += 1
                a, b, r, varx = cfg
                mx, y = max_joint_count(scores_for(rows, [a, b] + r, 1 + a + b - delta))
                if mx > cap:
                    bad += 1
                    if ex1 is None:
                        ex1 = (a, b, r, varx, y, mx)
            print(f"weakT({kind}) identity configs, T -> T-{delta}: {bad}/{trials} exceed cap {cap}"
                  + (f"; e.g. {ex1}" if ex1 else ""))
    return 0


# ---------------------------------------------------------------- H <= 3C and TARGET <=> E H(X) <= 0
def cmd_h3c(seed, trials):
    rng = random.Random(seed)
    # (1) H <= 3C for arbitrary real p and T >= 0, all y (exact, breakpoints + midpoints)
    worst_ratio = Fr(-10)
    for _ in range(trials):
        m = rng.randint(0, 5)
        den = rng.choice([1, 2, 5, 12])
        p = [rand_frac(rng, 0, 4, den) for _ in range(m + 2)]
        T = rand_frac(rng, 0, 6, den)
        rows = list(itertools.product((1, -1), repeat=m + 2))
        sc = scores_for(rows, p, T)
        C = 2 ** m
        bps = sorted(set(abs(u) for u in sc) | {Fr(0)})
        cands = bps + [(bps[i] + bps[i + 1]) / 2 for i in range(len(bps) - 1)] + [bps[-1] + 1]
        for y in cands:
            H = sum(1 for u in sc if u + y > 0) + sum(1 for u in sc if u - y > 0) - C
            assert H <= 3 * C, (p, T, y, H)
            worst_ratio = max(worst_ratio, Fr(H, C))
    print(f"H<=3C: {trials} random (p,T>=0) m<=5, all breakpoints: max H/C seen = {worst_ratio}")
    # (2) TARGET <=> E H(X) <= 0, on integer vectors (unnormalised): w_1>=w_2>=...; peel m of the rest.
    agree = 0
    eq_cases = 0
    for _ in range(trials):
        n = rng.randint(3, 9)
        w = sorted([rng.randint(0, 9) for _ in range(n)], reverse=True)
        if w[0] == 0:
            continue
        s2 = sum(x * x for x in w)
        # strict tail count: sum e.w > sqrt(2 s2)  <=> S > 0 and S^2 > 2 s2
        wins = 0
        for e in itertools.product((1, -1), repeat=n):
            S = sum(x * y for x, y in zip(e, w))
            if S > 0 and S * S > 2 * s2:
                wins += 1
        target_ok = 8 * wins <= 2 ** n
        m = rng.randint(0, n - 2)
        p = w[:2 + m]
        rest = w[2 + m:]
        C = 2 ** m
        # E N(X): N(y) = #{eta: eta.p + y > T}, T = sqrt(2 s2) (unnormalised units)
        EH_num = 0          # sum over X atoms of H(x), each atom prob 2^-len(rest)
        EN_num = 0
        for ex in itertools.product((1, -1), repeat=len(rest)):
            x = sum(u * v for u, v in zip(ex, rest))
            Np = Nm = 0
            for eta in itertools.product((1, -1), repeat=2 + m):
                s = sum(u * v for u, v in zip(eta, p))
                if s + x > 0 and (s + x) ** 2 > 2 * s2:
                    Np += 1
                if s - x > 0 and (s - x) ** 2 > 2 * s2:
                    Nm += 1
            EN_num += Np
            EH_num += Np + Nm - C
        # (i) probability = E N(X)/(4C)
        assert Fr(wins, 2 ** n) == Fr(EN_num, 2 ** len(rest)) / (4 * C), (w, m)
        assert (EH_num <= 0) == target_ok, (w, m, EH_num, wins)
        if EH_num == 0:
            eq_cases += 1
        agree += 1
    print(f"TARGET<=>E H(X)<=0 and Pr=E N/(4C): {agree} random integer vectors n<=9, all agree; "
          f"{eq_cases} equality cases (E H = 0); violations of target seen: 0 expected")
    return 0


# ---------------------------------------------------------------- tau bounds, reflection
def cmd_tau(seed, trials):
    rng = random.Random(seed)
    W = 256
    ok = 0
    refl = 0
    ray = 0
    while ok < trials:
        m = rng.randint(0, 8)
        cfg = sample_config(rng, m) if m else None
        if m == 0:
            den = rng.choice([2, 3, 16, 256])
            varx = rand_frac(rng, 0, 10, den)
            d = rand_frac(rng, 0, 6, den)
            b = (varx + (d - 1) ** 2 / 2 - 1) / 2
            if b < 0:
                continue
            cfg = (b + d, b, [], varx)
        if cfg is None:
            continue
        a, b, r, varx = cfg
        d = a - b
        v = sum(x * x for x in r) + varx
        U = v
        t = [Fr(1), 1 + 2 * b, 1 + 2 * a, 1 + 2 * a + 2 * b]
        assert t[1] == U + (d - 1) ** 2 / 2 and t[2] == U + (d + 1) ** 2 / 2 and t[3] == 2 * U + d * d
        assert t[3] == t[1] + t[2] - 1
        # G1.8 reflection for 1 <= d <= 2
        if 1 <= d <= 2:
            d2 = 2 - d
            a2 = b + d2
            assert (1 + a2 + b) ** 2 == 2 * (a2 * a2 + b * b + U)
            t2 = [Fr(1), 1 + 2 * b, 1 + 2 * a2, 1 + 2 * a2 + 2 * b]
            assert t2[0] == t[0] and t2[1] == t[1] and t2[2] <= t[2] and t2[3] <= t[3]
            assert a2 >= b
            refl += 1
            d_eff, t_eff = d2, t2
        else:
            d_eff, t_eff = d, t
        # random box containing the configuration: v in [vlo, vhi], d in [dlo, dhi] (or the ray), r_i in [lo_i, hi_i]
        def box(x, wmax):
            xw = x * W
            fl = xw.numerator // xw.denominator                 # floor
            ce = -((-xw.numerator) // xw.denominator)           # ceil
            lo = Fr(fl - rng.randint(0, wmax), W)
            hi = Fr(ce + rng.randint(0, wmax), W)
            assert lo <= x <= hi
            return max(lo, Fr(0)), hi
        vlo, vhi = box(v, 16)
        lows = [box(x, 4)[0] for x in r]
        rminus = max(lows) if lows else Fr(0)
        if d_eff >= 2:
            ray += 1
            dlo = Fr(2)
            min_dm1_sq = Fr(1)
            max_dm1_sq = None
        else:
            dlo, dhi = box(d_eff, 16)
            # min and max of (d-1)^2 on [dlo, dhi]
            if dlo <= 1 <= dhi:
                min_dm1_sq = Fr(0)
            else:
                min_dm1_sq = min((dlo - 1) ** 2, (dhi - 1) ** 2)
            max_dm1_sq = max((dlo - 1) ** 2, (dhi - 1) ** 2)
        tau1 = Fr(1)
        tau2 = max(1 + 2 * rminus, vlo + min_dm1_sq / 2)
        tau3 = max(tau2 + 2 * dlo, vlo + (1 + dlo) ** 2 / 2)
        tau4 = tau2 + tau3 - 1
        for ti, taui in zip(t_eff, (tau1, tau2, tau3, tau4)):
            assert ti >= taui, (cfg, ti, taui)
        # for the original (unreflected) thresholds too, since t >= t_eff
        for ti, taui in zip(t, (tau1, tau2, tau3, tau4)):
            assert ti >= taui
        Ustar = max(Fr(1, W * W), vhi - sum(x * x for x in lows))
        assert varx <= Ustar
        if max_dm1_sq is not None:
            assert b <= (vhi + max_dm1_sq / 2 - 1) / 2
        ok += 1
    print(f"tau: {trials} configurations in random boxes: t_i >= tau_i, VarX <= U*, b bound all hold;"
          f" reflections tested {refl}, ray cases {ray}")
    return 0


# ---------------------------------------------------------------- (F) and (S)
def dist_of(ws):
    """exact law of sum w_i e_i as dict value -> prob."""
    law = {Fr(0): Fr(1)}
    for w in ws:
        new = {}
        for x, pr in law.items():
            for s in (x + w, x - w):
                new[s] = new.get(s, 0) + pr / 2
        law = new
    return law


def make_pl(knots, vals):
    """piecewise-linear function through (knots, vals), constant outside."""
    def f(x):
        if x <= knots[0]:
            return vals[0]
        if x >= knots[-1]:
            return vals[-1]
        for i in range(len(knots) - 1):
            if knots[i] <= x <= knots[i + 1]:
                t = (x - knots[i]) / (knots[i + 1] - knots[i])
                return vals[i] + t * (vals[i + 1] - vals[i])
        raise AssertionError
    return f


def cmd_prinS(seed, trials):
    rng = random.Random(seed)
    nF = nS = 0
    for _ in range(trials):
        n = rng.randint(0, 6)
        c = Fr(rng.randint(1, 8), 8)
        ws = [Fr(rng.randint(1, int(c * 16)), 16) for _ in range(n)]     # 0 < w <= c
        lam = Fr(rng.randint(-16, 16), 8)
        knots = [Fr(k, 4) for k in range(-12, 13)]
        monotone = rng.random() < 0.6
        if monotone:
            incs = [Fr(rng.randint(0, 5), 3) for _ in range(len(knots) - 1)]
        else:
            incs = [Fr(rng.randint(-5, 5), 3) for _ in range(len(knots) - 1)]
        vals = [Fr(rng.randint(-3, 3))]
        for inc in incs:
            vals.append(vals[-1] + inc)
        f = make_pl(knots, vals)
        law = dist_of(ws)
        # identity (F)
        lhs = sum(pr * x * f(x - lam) for x, pr in law.items())
        rhs = Fr(0)
        for i, w in enumerate(ws):
            lawi = dist_of(ws[:i] + ws[i + 1:])
            rhs += w * w * sum(pr * (f(x - lam + w) - f(x - lam - w)) / (2 * w) for x, pr in lawi.items())
        assert lhs == rhs
        nF += 1
        # principle (S): take G = K (constant) with K >= V* * Lip(f): then (S) holds for all pairs.
        var = sum(w * w for w in ws)
        Vstar = var + Fr(rng.randint(0, 8), 8) + Fr(1, 64)
        lip = max(abs(inc) for inc in incs) * 4
        K = Vstar * lip + Fr(rng.randint(0, 3), 2)
        # J* = G - x f(x)
        Jst = lambda x: K - x * f(x)
        EJ = sum(pr * Jst(x - lam) for x, pr in law.items())
        Ef = sum(pr * f(x - lam) for x, pr in law.items())
        assert EJ >= lam * Ef, (ws, lam, monotone)
        nS += 1
    print(f"(F): {nF} exact identities hold (f monotone or not, lambda any sign, empty sum included)")
    print(f"(S): {nS} instances with constant G = K >= V* Lip(f) >= 0: E J*(X-lam) >= lam E f(X-lam) holds"
          f" (also for non-monotone f: monotonicity is not needed for the conclusion)")
    # necessity of G >= 0 when Var X < V*: f = 0, G = J* = -1 satisfies (S) (0 <= (y-x)(-2) fails!) -> see memo.
    # Example showing V* cannot be below Var X: f(x)=x clipped, G const.
    ws = [Fr(1)]
    f = make_pl([Fr(-4), Fr(4)], [Fr(-4), Fr(4)])
    Vstar = Fr(1, 2)                      # < Var X = 1
    K = Vstar * 1
    law = dist_of(ws)
    EJ = sum(pr * (K - x * f(x)) for x, pr in law.items())
    print(f"(S) with V* = 1/2 < Var X = 1, f(x)=x, G=V*: E J* = {EJ} (negative: the hypothesis Var X <= V* is needed)")
    return 0


# ---------------------------------------------------------------- grid sufficiency
def cmd_grid(seed, trials):
    """Random piecewise-linear f on mesh 1/J in a window [-N,N] (mesh units), constant outside; random cell
    constants g_i >= 0 (index i = cell [i,i+1], exterior cells -N-1 and N); 2c = M mesh steps.
    If all corner tests pass, test (S) with G replaced by the cell constants at random real (rational) points,
    including exterior points and points on cell boundaries (both adjacent constants)."""
    rng = random.Random(seed)
    passed = tested = fails_seen = 0
    while passed < trials:
        J = rng.choice([1, 2, 4])
        N = rng.randint(1, 6)
        M = rng.randint(1, 5)
        V2 = Fr(rng.randint(1, 40), 4)            # 2 V*
        F = [0]
        for _ in range(N):
            F.append(F[-1] + rng.randint(0, 3))
        # odd extension: f(k/J) = sign(k) F[|k|] (mesh units: take values directly)
        def fgrid(k):
            k = max(-N, min(N, k))
            return F[k] if k >= 0 else -F[-k]
        g = {}
        for i in range(0, N + 1):
            g[i] = Fr(rng.randint(0, 30), 2)
        def gc(j):
            return g[max(j, -j - 1)]
        # corner tests: cells i <= j <= i+M over cells -N-1..N; corners clipped to the window
        def clip(k):
            return max(-N, min(N, k))
        okc = True
        for i in range(-N - 1, N + 1):
            for j in range(i, min(N, i + M) + 1):
                for xk in (i, i + 1):
                    for yk in (j, j + 1):
                        x, y = clip(xk), clip(yk)
                        if not (0 < y - x <= M):
                            continue
                        if V2 * (fgrid(y) - fgrid(x)) * J > (y - x) * (gc(i) + gc(j)):
                            okc = False
        tested += 1
        if not okc:
            continue
        passed += 1
        # now test real points (mesh units; f piecewise linear between integers)
        def f(x):
            if x <= -N:
                return Fr(fgrid(-N))
            if x >= N:
                return Fr(fgrid(N))
            k = x.numerator // x.denominator
            t = x - k
            return fgrid(k) + t * (fgrid(k + 1) - fgrid(k))
        def cells(x):
            """all closed cells containing x (index), exterior cells included."""
            if x < -N:
                return [-N - 1]
            if x > N:
                return [N]
            k = x.numerator // x.denominator
            out = [k]
            if x == k:
                out.append(k - 1)
            return [c for c in out if -N - 1 <= c <= N]
        for _ in range(60):
            den = rng.choice([1, 2, 3, 7])
            x = Fr(rng.randint(-(N + 4) * den, (N + 4) * den), den)
            sep = Fr(rng.randint(1, M * den), den)
            y = x + sep
            # a function G with G >= g_i on every CLOSED cell satisfies G(x) >= max over the closed cells
            # containing x; (S) must hold with that lower bound (first version of this test wrongly demanded
            # every combination of adjacent constants; see memo, Stage 1, G1.3).
            gx = max(gc(ci) for ci in cells(x))
            gy = max(gc(cj) for cj in cells(y))
            lhs = V2 * (f(y) - f(x)) * J
            rhs = (y - x) * (gx + gy)
            if lhs > rhs:
                fails_seen += 1
                print("GRID FAIL", J, N, M, V2, F, g, x, y, lhs, rhs)
                return 1
    print(f"grid: {tested} random instances, {passed} pass all corner tests; for those, (S) with cell constants holds"
          f" at 60 random rational points each (interior, boundary with both adjacent constants, exterior): 0 failures")
    return 0


def main():
    cmd = sys.argv[1]
    args = [int(x) for x in sys.argv[2:]]
    fn = {"caps": cmd_caps, "capsT": cmd_capsT, "capsgrid": cmd_capsgrid, "weakT": cmd_weakT,
          "h3c": cmd_h3c, "tau": cmd_tau, "prinS": cmd_prinS, "grid": cmd_grid}[cmd]
    sys.exit(fn(*args))


if __name__ == "__main__":
    main()
