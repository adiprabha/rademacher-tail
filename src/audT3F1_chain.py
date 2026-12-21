"""Auditor T3-F1, Stage 3: instantiate the proof chain of external Theorem 3.

Two modes.

lemma SEED COUNT
    Small parts given directly in units h = 1 (rational weights in [0,1]); exact
    enumeration of all sign patterns.  Checks, for random x >= 0:
      identity   F' - sum w tanh(tw) F = (1/2) sum w E[e^{tY_i}/cosh(tw_i) (f(Y_i+w_i)-f(Y_i-w_i))]
      per-i bound  (1/2) w_i E[...] <= w_i^2 e^{t(x+1)} p_x
      (23)       F'(t) - v t F(t) <= v e^{t(x+1)} p_x
      (24)       v p_x >= E[1_{Y>0} Y (f(Y)-f(-Y))] = E[Y f(Y)]        (exact rationals)
      corollaries Q_Y(x+1) <= v p_x/(x+1),  F(0) <= (1+v) p_x          (exact rationals)
      (25) core  Q_Y(T) <= e^{-DT+vD^2/2} p_x (1+v+v int_0^D e^{t(x+1)-vt^2/2} dt),  T >= x+1.

vec SEED COUNT   /   fixed
    Integer weight vectors (original units, h usually irrational).  Every event
    (window, tails, small/large, (26), (27), balancedness) is decided EXACTLY as
    the sign of alpha + beta*sqrt(2S); constants by interval arithmetic.  The
    whole chain  2^n RHS(9) <= bracket * p <= B_n p <= 2^n centre  is checked
    link by link, and the end result is cross-checked against the independent
    falsifier (src.audT3F1_fals.analyse).

A link passes only if it is certain on interval endpoints (or both sides are
exactly zero).  Floats are used for printed ratios only.
"""
import random
import sys
import time
from fractions import Fraction as Fr
from itertools import product
from bisect import bisect_left
from math import comb, isqrt

from src.audT3F1_fals import admissible, analyse, from_params, residual_law
from src.audT3F1_iv import IV, exp, integrate

ZERO = IV.of(0)
CHECK_DIRECT = [200000]      # number of fast counts still to be re-derived from the direct definition


def le_cert(a, b):
    """certainly a <= b (interval endpoints), exact zeros allowed."""
    a, b = IV.of(a), IV.of(b)
    return a.hi <= b.lo


def ratio(a, b):
    """float diagnostic a/b (upper of a over lower of b); 0/0 -> None."""
    a, b = IV.of(a), IV.of(b)
    if b.lo <= 0:
        return None if a.hi <= 0 else float("inf")
    return float(a.upper() / b.lower())


def B(n):
    r = (n + 1) // 2
    return comb(2 * r, r)


def sgn_lin(alpha, beta, twoS):
    """exact sign of alpha + beta*sqrt(twoS)."""
    if beta == 0:
        return (alpha > 0) - (alpha < 0)
    if alpha == 0:
        return (beta > 0) - (beta < 0)
    if alpha > 0 and beta > 0:
        return 1
    if alpha < 0 and beta < 0:
        return -1
    a2 = alpha * alpha
    b2 = beta * beta * twoS
    if alpha > 0:
        return (a2 > b2) - (a2 < b2)
    return (b2 > a2) - (b2 < a2)


def C_eta(eta, D, v_iv, pieces=120):
    """enclosure of e^{(D^2/2-D)v}(1+v+v int_0^D e^{(1+eta)t - v t^2/2} dt), v an IV."""
    half_v = v_iv * Fr(1, 2)
    integ = integrate(lambda t: exp(t * (1 + eta) - t.sq() * half_v), 0, D, pieces)
    return exp(v_iv * (D * D / 2 - D)) * (1 + v_iv + v_iv * integ)


# ----------------------------------------------------------------------------- lemma mode
def lemma_instance(rng):
    k = rng.randint(1, 8)
    style = rng.randint(0, 6)
    if style == 0:
        w = [Fr(rng.randint(0, 12), 12) for _ in range(k)]
    elif style == 1:
        w = [Fr(1)] * k
    elif style == 2:
        w = [Fr(rng.randint(1, 8), 8)] * k
    elif style == 3:
        w = [rng.choice([Fr(1), Fr(1, 2)]) for _ in range(k)]
    elif style == 4:
        w = [Fr(1)] * rng.randint(1, 3) + [Fr(rng.randint(1, 30), 300) for _ in range(k)]
        w = w[:8]
    elif style == 5:
        w = [Fr(rng.randint(90, 100), 100) for _ in range(k)]
    else:
        w = [Fr(rng.randint(1, 20), 20) for _ in range(k)]
    ys = []
    for signs in product((1, -1), repeat=len(w)):
        ys.append(sum(s * x for s, x in zip(signs, w)))
    atoms = sorted(set(abs(y) for y in ys))
    r = rng.random()
    if r < 0.3:
        x = Fr(rng.randint(0, 72), 12)
    elif r < 0.6:       # an atom exactly on a window endpoint
        x = abs(rng.choice(atoms) + rng.choice([-1, 1]))
    elif r < 0.8:
        x = rng.choice(atoms)
    else:
        x = Fr(rng.randint(0, 400), 100)
    return w, x


def ramp(y, x):
    return min(Fr(1), max(Fr(0), (y - x + 1) / 2))


def mode_lemma(seed, count):
    rng = random.Random(seed)
    t0 = time.time()
    fails = 0
    stats = {"identity": 0, "per_i": 0, "(23)": 0, "(24)": 0, "Q(x+1)": 0, "F(0)": 0, "(25)core": 0}
    tight = {"(23)": 0.0, "(24)": 0.0, "(25)core": 0.0, "per_i": 0.0}
    ts = [Fr(0), Fr(1, 4), Fr(1), Fr(3, 2), Fr(2), Fr(7, 2)]
    for trial in range(count):
        w, x = lemma_instance(rng)
        k = len(w)
        v = sum(a * a for a in w)
        pats = list(product((1, -1), repeat=k))
        ys = [sum(s * a for s, a in zip(sg, w)) for sg in pats]
        N = len(ys)
        px = Fr(sum(1 for y in ys if abs(y - x) <= 1), N)
        fv = [ramp(y, x) for y in ys]
        # exact rational statements
        EYf = sum(y * f for y, f in zip(ys, fv)) / N
        Eg = sum(y * (ramp(y, x) - ramp(-y, x)) for y in ys if y > 0) / N
        stats["(24)"] += 1
        if not (EYf == Eg and v * px >= Eg):
            fails += 1
            print("FAIL (24)", w, x, v * px, Eg, EYf)
        if v * px > 0:
            tight["(24)"] = max(tight["(24)"], float(Eg / (v * px)))
        elif Eg != 0:
            fails += 1
            print("FAIL (24) zero", w, x)
        Qx1 = Fr(sum(1 for y in ys if y > x + 1), N)
        F0 = sum(fv) / N
        stats["Q(x+1)"] += 1
        stats["F(0)"] += 1
        if not (Qx1 <= v * px / (x + 1)):
            fails += 1
            print("FAIL Q(x+1)", w, x)
        if not (F0 <= (1 + v) * px):
            fails += 1
            print("FAIL F(0)", w, x)
        # interval statements
        # per-i tables (independent of t): Y_i value -> sum over patterns of the f-difference
        difftab = []
        for i in range(k):
            wi = w[i]
            tab = {}
            if wi:
                for sg, y in zip(pats, ys):
                    yi = y - sg[i] * wi
                    diff = ramp(yi + wi, x) - ramp(yi - wi, x)
                    if diff < 0:
                        raise AssertionError("negative difference")
                    if diff:
                        # proof's pointwise claims (exact): diff <= w_i if Y_i <= x+1, <= w_i/2 if Y_i > x+1,
                        # and diff > 0 forces an endpoint in [x-1,x+1] and Y_i - w_i < x+1
                        cap = wi if yi <= x + 1 else wi / 2
                        if not (diff <= cap and (abs(yi + wi - x) <= 1 or abs(yi - wi - x) <= 1) and yi - wi < x + 1):
                            fails += 1
                            print("FAIL pointwise difference claim", w, x, i, yi, diff)
                        tab[yi] = tab.get(yi, Fr(0)) + diff
            difftab.append(tab)
        for t in ts:
            ecache = {}

            def ex(val):
                if val not in ecache:
                    ecache[val] = exp(t * val)
                return ecache[val]
            F = ZERO
            Fp = ZERO
            for y, f in zip(ys, fv):
                if f:
                    e = ex(y) * f
                    F = F + e
                    Fp = Fp + e * y
            F = F * Fr(1, N)
            Fp = Fp * Fr(1, N)
            bound_e = exp(t * (x + 1))
            lhs_id = Fp
            rhs_sum = ZERO
            for i in range(k):
                wi = w[i]
                if wi == 0:
                    continue
                ewi = ex(wi)
                cosh_i = (ewi + ewi.inv()) * Fr(1, 2)
                tanh_i = (ewi - ewi.inv()) / (ewi + ewi.inv())
                lhs_id = lhs_id - tanh_i * wi * F
                acc = ZERO
                for yi, tot in difftab[i].items():
                    acc = acc + ex(yi) * tot
                    # exponential factor claim: e^{tY_i}/cosh(t w_i) <= e^{t(x+1)} (Y_i<=x+1) or 2e^{t(x+1)}
                    capf = bound_e if yi <= x + 1 else bound_e * 2
                    if not (ex(yi) / cosh_i).lo <= capf.hi:
                        fails += 1
                        print("FAIL exponential factor claim", w, x, t, i, yi)
                term = acc * Fr(1, N) * wi * Fr(1, 2) / cosh_i
                rhs_sum = rhs_sum + term
                stats["per_i"] += 1
                cap = bound_e * (wi * wi * px)
                if not (le_cert(term, cap) or (px == 0 and not difftab[i])):
                    fails += 1
                    print("FAIL per-i bound", w, x, t, i, term, cap)
                rr = ratio(term, cap)
                if rr is not None:
                    tight["per_i"] = max(tight["per_i"], rr)
            stats["identity"] += 1
            # identity: intervals must overlap and be narrow
            if not (lhs_id.lo <= rhs_sum.hi and rhs_sum.lo <= lhs_id.hi and (lhs_id - rhs_sum).width() < Fr(1, 10 ** 30)):
                fails += 1
                print("FAIL identity", w, x, t, lhs_id, rhs_sum)
            stats["(23)"] += 1
            l23 = Fp - F * (v * t)
            r23 = bound_e * (v * px)
            if not (le_cert(l23, r23) or (px == 0 and not any(fv))):
                fails += 1
                print("FAIL (23)", w, x, t, l23, r23)
            rr = ratio(l23, r23)
            if rr is not None:
                tight["(23)"] = max(tight["(23)"], rr)
        for D in (Fr(1), Fr(3, 2), Fr(2)):
            J = integrate(lambda s: exp(s * (x + 1) - s.sq() * (v / 2)), 0, D, 60)
            for T in (x + 1, x + Fr(4, 3), x + 2, x + 3):
                QT = Fr(sum(1 for y in ys if y > T), N)
                rhs = exp(-D * T + v * D * D / 2) * px * (1 + v + v * J)
                stats["(25)core"] += 1
                if not le_cert(QT, rhs):
                    fails += 1
                    print("FAIL (25) core", w, x, D, T, QT, rhs)
                rr = ratio(QT, rhs)
                if rr is not None:
                    tight["(25)core"] = max(tight["(25)core"], rr)
    print("lemma seed=%d instances=%d checks=%s fails=%d" % (seed, count, sorted(stats.items()), fails))
    print("largest lhs/rhs seen (float diagnostic): %s   wall=%.1fs" % (sorted(tight.items()), time.time() - t0))
    return fails


# ----------------------------------------------------------------------------- vec mode
def chain(w, verbose=False, analytic_limit=400):
    """Returns (status, info) with status in {'skip', 'ok', 'FAIL'}; info has link results."""
    out = {"fails": [], "links": 0}

    def link(name, ok, detail=""):
        out["links"] += 1
        if verbose:
            print("   %-4s %s %s" % ("ok" if ok else "FAIL", name, detail))
        if not ok:
            out["fails"].append(name + " " + detail)

    w = sorted((abs(int(x)) for x in w), reverse=True)
    A1, A2, res = w[0], w[1], w[2:]
    s, dd = A1 + A2, A1 - A2
    V = sum(c * c for c in res)
    twoS = 2 * (A1 * A1 + A2 * A2 + V)
    if sgn_lin(-s, 1, twoS) <= 0:
        return "skip", out
    small = [c for c in res if sgn_lin(c + s, -1, twoS) <= 0]
    large = [c for c in res if sgn_lin(c + s, -1, twoS) > 0]
    n = len(large)
    eta = n % 2
    ssq = sum(c * c for c in small)
    BL = sum(large)
    BQ = sum(c * c for c in large)
    hh_a, hh_b = twoS + s * s, -2 * s                 # h^2 = hh_a + hh_b H
    v_ge10 = sgn_lin(ssq - 10 * hh_a, -10 * hh_b, twoS) >= 0
    v_le72 = sgn_lin(ssq - Fr(7, 2) * hh_a, -Fr(7, 2) * hh_b, twoS) <= 0
    ref = analyse(w)
    link("split agrees with falsifier (n, v>=10)", ref["n"] == n and ref["v_ge10"] == v_ge10)
    if not (n >= 3 or v_ge10):
        return "skip", out
    out.update(n=n, v_ge10=v_ge10)
    law = residual_law(small)
    totY = 2 ** len(small)
    ysorted = sorted(law)

    Hfl = isqrt(twoS)                 # floor(H); for integers u:  u > H  <=>  u > Hfl
    suffix = [0] * (len(ysorted) + 1)
    for idx in range(len(ysorted) - 1, -1, -1):
        suffix[idx] = suffix[idx + 1] + law[ysorted[idx]]

    def count_ge(lo):                 # #{y >= lo}
        return suffix[bisect_left(ysorted, lo)]

    def window_count(x):              # |y-x| + s <= H  <=>  |y-x| <= Hfl - s  (integers)
        r = Hfl - s
        val = count_ge(x - r) - count_ge(x + r + 1)
        if CHECK_DIRECT[0] > 0:
            CHECK_DIRECT[0] -= 1
            assert val == sum(k for y, k in law.items() if (abs(y - x) + s) ** 2 <= twoS)
        return val

    def tail_count_int(u0):           # #{y : y + u0 > H}
        val = count_ge(Hfl + 1 - u0)
        if CHECK_DIRECT[0] > 0:
            CHECK_DIRECT[0] -= 1
            assert val == sum(k for y, k in law.items() if y + u0 > 0 and (y + u0) ** 2 > twoS)
        return val

    assigns = []
    for signs in product((1, -1), repeat=n):
        Z = sum(sg * c for sg, c in zip(signs, large))
        assigns.append((signs.count(-1), Z))
    wcache = {}
    centre = 0
    for j, Z in assigns:
        x = abs(Z)
        if x not in wcache:
            wcache[x] = window_count(x)
        centre += wcache[x]
    link("centre count = sum over assignments of window counts = falsifier centre", centre == ref["centre"])
    bal = [(j, Z) for j, Z in assigns if abs((n - j) - j) == eta]
    link("number of balanced assignments = B_n", len(bal) == B(n), "%d" % len(bal))
    okb = True
    for j, Z in bal:
        x = abs(Z)
        # x <= (Delta+eta) h  <=>  (x+BL) h - BQ - eta h^2 <= 0
        al = -(x + BL) * s - BQ - eta * hh_a
        be = (x + BL) - eta * hh_b
        okb = okb and sgn_lin(al, be, twoS) <= 0
    link("every balanced |Z| <= (Delta+eta) h", okb)
    p_cnt, xstar = min((wcache[abs(Z)], abs(Z)) for j, Z in bal)
    link("2^n centre >= B_n p", centre >= B(n) * p_cnt, "centre=%d B_n*p=%d" % (centre, B(n) * p_cnt))
    out.update(p_cnt=p_cnt, centre=centre, totY=totY)

    taus = (-dd, dd, s)
    zk = (Fr(0), Fr(1, 2), Fr(n))
    tails = []                       # one entry per (assignment, threshold)
    tot_tail = 0
    ok26 = True
    okx1 = True
    for j, Z in assigns:
        for ki in range(3):
            q = tail_count_int(Z - taus[ki])
            tails.append((j, Z, ki, q))
            tot_tail += q
            c = 2 * j + zk[ki]
            tp = taus[ki] - Z + BL
            al = -tp * s + twoS - V - c * hh_a
            be = tp - s - c * hh_b
            ok26 = ok26 and sgn_lin(al, be, twoS) >= 0
    link("(26): every one-sided threshold >= (v+Delta+2j+z_k) h", ok26)
    link("2*sum of one-sided tail counts = falsifier t2+t3+t4", 2 * tot_tail == ref["t2"] + ref["t3"] + ref["t4"],
         "%d" % (2 * tot_tail))
    out.update(tails2=2 * tot_tail)

    H = IV.of(twoS).sqrt()
    h = H - s
    v_iv = IV.of(ssq) / h.sq()

    def tail_terms(skip_j0_first_two):
        for j, Z, ki, q in tails:
            if skip_j0_first_two and j == 0 and ki < 2:
                continue
            yield j, Z, ki, q

    worst25 = 0.0
    if v_ge10:
        D = Fr(1)
        Ct = C_eta(eta, D, v_iv)
        b1 = exp(-v_iv * Fr(1, 2)) * (1 + v_iv + v_iv * exp(2 / v_iv))
        b2 = exp(-v_iv * Fr(1, 2)) * (1 + v_iv * Fr(9, 4))
        link("[v>=10] C_eta(1,v) <= e^{-v/2}(1+v+v e^{2/v}) <= e^{-v/2}(1+9v/4) < 1/6",
             le_cert(Ct, b1) and le_cert(b1, b2) and b2.lt(Fr(1, 6)), "C in %r" % Ct)
        ok = True
        okT = True
        for j, Z, ki, q in tail_terms(False):
            okT = okT and (taus[ki] - Z - xstar + s >= 0)        # T >= (x+1) h
            rhs = Ct * exp(-D * (2 * j + zk[ki])) * p_cnt
            good = (q == 0) if p_cnt == 0 else le_cert(q, rhs)
            ok = ok and good
            out["nz25_v10"] = out.get("nz25_v10", 0) + (q > 0)
            rr = ratio(q, rhs)
            if rr is not None:
                worst25 = max(worst25, rr)
        link("[v>=10] all thresholds >= (x+1) h", okT)
        link("[v>=10] (25) with D=1 for every (assignment, threshold)", ok)
        opq = IV.of(1)
        for _ in range(n):
            opq = opq * (1 + exp(-2))
        link("[v>=10] 2^n RHS(9) <= (1+e^-2)^n p <= B_n p",
             le_cert(2 * tot_tail, opq * p_cnt) and le_cert(opq, B(n)), "tails2=%d p=%d" % (2 * tot_tail, p_cnt))
    if n >= 3:
        # (27): T0 = (v+Delta) h = V/h - BL ;  y > T0 <=> (y+BL) h - V > 0
        c0 = sum(k for y, k in law.items() if sgn_lin(-(y + BL) * s - V, (y + BL), twoS) > 0)
        c1 = sum(k for y, k in law.items()
                 if sgn_lin(-(y + BL) * s - V - Fr(1, 2) * hh_a, (y + BL) - Fr(1, 2) * hh_b, twoS) > 0)
        link("[n>=3] (27): Q(T)+Q(T+1/2) <= 2p", c0 + c1 <= 2 * p_cnt, "%d+%d vs 2*%d" % (c0, c1, p_cnt))
        q02 = sum(q for j, Z, ki, q in tails if j == 0 and ki == 0)
        q03 = sum(q for j, Z, ki, q in tails if j == 0 and ki == 1)
        link("[n>=3] j=0 first two tails <= Q(T), Q(T+1/2)", q02 <= c0 and q03 <= c1)
        out["r27"] = None if p_cnt == 0 else (c0 + c1) / (2 * p_cnt)
        if v_le72:
            D, Ctab = Fr(2), (Fr(61, 5) if eta else Fr(9))
        else:
            D, Ctab = Fr(3, 2), (Fr(31, 8) if eta else Fr(3))
        Ct = C_eta(eta, D, v_iv)
        link("[n>=3] true C_eta(D,v) <= table constant", le_cert(Ct, Ctab), "D=%s C in %r table %s" % (D, Ct, Ctab))
        ok = True
        okT = True
        rest = 0
        for j, Z, ki, q in tail_terms(True):
            okT = okT and (taus[ki] - Z - xstar + s >= 0)
            rest += q
            rhs = Ct * exp(-D * (2 * j + zk[ki])) * p_cnt
            good = (q == 0) if p_cnt == 0 else le_cert(q, rhs)
            ok = ok and good
            out["nz25_n3"] = out.get("nz25_n3", 0) + (q > 0)
            rr = ratio(q, rhs)
            if rr is not None:
                worst25 = max(worst25, rr)
        link("[n>=3] remaining thresholds >= (x+1) h", okT)
        link("[n>=3] (25) for every remaining (assignment, threshold)", ok)
        q = exp(-2 * D)
        opq = IV.of(1)
        for _ in range(n):
            opq = opq * (1 + q)
        inner = (opq - 1) * (1 + exp(-D / 2)) + opq * exp(-n * D)
        bracket = 4 + 2 * Ctab * inner
        link("[n>=3] (28) bracket <= B_n", le_cert(bracket, B(n)), "bracket in %r B_n=%d" % (bracket, B(n)))
        link("[n>=3] 2^n RHS(9) <= bracket * p", le_cert(2 * tot_tail, bracket * p_cnt))
        link("[n>=3] remaining tails <= C{...} p", le_cert(rest, Ctab * inner * p_cnt))
    out["worst25"] = worst25
    link("END: 2^n RHS(9) <= B_n p <= 2^n centre and falsifier slack >= 0",
         2 * tot_tail <= B(n) * p_cnt <= centre and ref["slack"] >= 0)

    # ---- analytic links at x = x*  (F, (23), (24), integrated form) -----------------
    if len(law) <= analytic_limit:
        x_iv = IV.of(xstar) / h
        px = Fr(p_cnt, totY)
        fvals = {}
        for y in ysorted:
            if sgn_lin(y - xstar - s, 1, twoS) <= 0:          # y - x + h <= 0
                continue
            if sgn_lin(y - xstar + s, -1, twoS) >= 0:         # y - x - h >= 0
                fvals[y] = IV.of(1)
            else:
                fvals[y] = (IV.of(y - xstar) + h) / (h * 2)

        def Fpair(t):
            F = ZERO
            Fp = ZERO
            for y, f in fvals.items():
                yh = IV.of(y) / h
                e = exp(yh * t) * f * law[y]
                F = F + e
                Fp = Fp + e * yh
            return F * Fr(1, totY), Fp * Fr(1, totY)

        Dset = [Fr(1)] if (v_ge10 and n < 3) else ([Fr(2)] if v_le72 else [Fr(3, 2)])
        if v_ge10 and n >= 3:
            Dset.append(Fr(1))
        F0, Fp0 = Fpair(Fr(0))
        # (24)
        g = ZERO
        for y in ysorted:
            if y <= 0:
                continue
            fy = fvals.get(y, ZERO)
            fm = fvals.get(-y, ZERO)
            g = g + (fy - fm) * (IV.of(y) / h) * law[y]
        g = g * Fr(1, totY)
        link("(24): v p_x >= E[1_{Y>0} Y (f(Y)-f(-Y))] = F'(0)",
             (le_cert(g, v_iv * px) or (p_cnt == 0 and g.hi == 0 and g.lo == 0)) and g.lo <= Fp0.hi and Fp0.lo <= g.hi)
        Qx1 = sum(k for y, k in law.items() if sgn_lin(y - xstar + s, -1, twoS) > 0)
        link("Q_Y(x+1) <= v p_x/(x+1)", le_cert(Fr(Qx1, totY), v_iv * px / (x_iv + 1)) or (p_cnt == 0 and Qx1 == 0))
        link("F(0) <= (1+v) p_x", le_cert(F0, (1 + v_iv) * px) or (p_cnt == 0 and F0.hi == 0))
        r23 = 0.0
        for D in Dset:
            for t in (Fr(0), D / 2, D):
                F, Fp = Fpair(t)
                l = Fp - F * v_iv * t
                r = exp((x_iv + 1) * t) * v_iv * px
                link("(23) at t=%s" % t, le_cert(l, r) or (p_cnt == 0 and l.hi == 0 and l.lo == 0))
                rr = ratio(l, r)
                if rr is not None:
                    r23 = max(r23, rr)
            FD, _ = Fpair(D)
            J = integrate(lambda tt: exp(tt * (x_iv + 1) - tt.sq() * v_iv * Fr(1, 2)), 0, D, 80)
            lhsI = FD * exp(-v_iv * (D * D / 2))
            rhsI = F0 + v_iv * px * J
            # v == 0 exactly (empty small part): Y = 0, F is constant and the link is the EQUALITY F(D) = F(0);
            # a certain "<=" on two enclosures of the same irrational number is impossible, so require overlap.
            eq_case = (ssq == 0 and lhsI.lo <= rhsI.hi and rhsI.lo <= lhsI.hi and (lhsI - rhsI).width() < Fr(1, 10 ** 40))
            if eq_case:
                out["eq_links"] = out.get("eq_links", 0) + 1
            link("integrated (23): F(D) e^{-vD^2/2} <= F(0) + v p_x J  (D=%s)" % D,
                 le_cert(lhsI, rhsI) or (p_cnt == 0 and FD.hi == 0) or eq_case)
            okq = True
            for j, Z, ki, q in tails:
                if q == 0:
                    continue
                if taus[ki] - Z - xstar + s < 0:
                    continue
                Th = (IV.of(taus[ki] - Z) + H) / h
                okq = okq and le_cert(Fr(q, totY), exp(-Th * D) * FD)
            link("Q_Y(T) <= e^{-DT} F(D) for all used T >= x+1 (D=%s)" % D, okq)
        out["r23"] = r23
    return ("FAIL" if out["fails"] else "ok"), out


def vec_instance(rng):
    style = rng.randint(0, 8)
    if style >= 7:       # tuned for NONZERO tails: large just above h, small near h/2, d near h (t2 minimal)
        hn = rng.randint(8, 30)
        res = [hn + 1] * rng.randint(3, 5) if style == 7 else [hn + rng.randint(1, 3) for _ in range(rng.randint(3, 4))]
        res += [rng.randint(hn // 3, max(1, 2 * hn // 3)) for _ in range(rng.randint(2, 9))]
        return from_params(hn, hn + rng.randint(-1, 1), res, None)
    if style == 0:       # rational h, 3-5 large just above h, several mid small: nonzero tails
        hn = rng.randint(6, 24)
        res = [hn + rng.randint(1, 2) for _ in range(rng.randint(3, 5))]
        res += [rng.randint(max(1, hn // 4), hn) for _ in range(rng.randint(1, 9))]
        return from_params(hn, rng.randint(0, 2 * hn), res, None)
    if style == 1:       # v >= 10 region, n = 0..2
        hn = rng.randint(2, 6)
        res = [rng.randint(1, hn) for _ in range(rng.randint(10, 26))]
        res += [rng.randint(hn + 1, 3 * hn) for _ in range(rng.randint(0, 2))]
        return from_params(hn, rng.randint(0, 3 * hn), res, None)
    if style == 2:       # v exactly 10 (rational h), weights == h possible
        hn = rng.randint(1, 5)
        target = 10 * hn * hn
        res = []
        while target > 0:
            c = rng.randint(1, hn)
            while c * c > target:
                c -= 1
            res.append(c)
            target -= c * c
        res += [rng.randint(hn + 1, 2 * hn + 2) for _ in range(rng.randint(0, 4))]
        if len(res) > 40:
            return None
        return from_params(hn, rng.randint(0, 2 * hn + 1), res, None)
    if style == 3:       # generic integers, irrational h
        big = rng.randint(30, 300)
        w = [big, rng.randint(big // 2, big)]
        w += [rng.randint(max(1, big // 6), max(2, w[1] * 2 // 3)) for _ in range(rng.randint(3, 6))]
        w += [rng.randint(1, max(1, big // 8)) for _ in range(rng.randint(0, 8))]
        return w
    if style == 4:       # perturbed equality vectors
        base = rng.choice([[10, 10, 3, 3, 3], [7, 7, 3, 3, 3, 1]])
        k = rng.choice([10, 60])
        w = [max(1, k * x + rng.randint(-k // 4, k // 4)) for x in base]
        w += [rng.randint(1, k) for _ in range(rng.randint(0, 5))]
        return w
    if style == 5:       # many large (n up to 9) + small
        hn = rng.randint(3, 10)
        res = [hn + rng.randint(1, hn) for _ in range(rng.randint(5, 9))]
        res += [rng.randint(1, hn) for _ in range(rng.randint(0, 10))]
        return from_params(hn, rng.randint(0, 2 * hn), res, None)
    # style 6: two big + many small, irrational h
    w = [rng.randint(15, 70), rng.randint(15, 70)] + [rng.randint(1, 5) for _ in range(rng.randint(12, 26))]
    return w


def tail_instance(rng):
    """Targeted generator (mode vecT): n >= 3 large weights barely above h (small Delta) and MANY small
    weights near h/2, so that assignments with j >= 1 negative large signs still have nonzero tails and
    (25) is exercised non-vacuously in the n >= 3 chain; also v >= 10 with 1-3 large weights."""
    hn = rng.randint(10, 40)
    if rng.random() < 0.7:
        res = [hn + 1] * rng.randint(3, 4)
        res += [rng.randint(2 * hn // 5, 3 * hn // 5) for _ in range(rng.randint(10, 18))]
    else:
        res = [hn + rng.randint(1, 2) for _ in range(rng.randint(1, 3))]
        res += [rng.randint(hn // 2, hn) for _ in range(rng.randint(14, 24))]
    return from_params(hn, hn + rng.randint(-1, 1), res, None)


def mode_vec(seed, count, gen=None):
    rng = random.Random(seed)
    gen = gen or vec_instance
    t0 = time.time()
    done = fails = links = 0
    nz = 0
    cnt_v10 = cnt_n3 = eq_cases = 0
    w25 = w23 = w27 = 0.0
    wend = None
    analytic = 0
    eq_links = 0
    nz25 = [0, 0, 0, 0]
    while done < count:
        w = gen(rng)
        if w is None or len(w) < 3:
            continue
        status, out = chain(w)
        if status == "skip":
            continue
        done += 1
        links += out["links"]
        cnt_v10 += out["v_ge10"]
        cnt_n3 += out["n"] >= 3
        if out["tails2"] > 0:
            nz += 1
            rr = out["tails2"] / out["centre"] if out["centre"] else float("inf")
            if wend is None or rr > wend[0]:
                wend = (rr, sorted(w, reverse=True))
        if out["centre"] == 0:
            eq_cases += 1
        w25 = max(w25, out["worst25"])
        eq_links += out.get("eq_links", 0)
        nz25[0] += out.get("nz25_v10", 0)
        nz25[1] += out.get("nz25_n3", 0)
        nz25[2] += (out["v_ge10"] and out["tails2"] > 0)
        nz25[3] += (out.get("r27") or 0) > 0
        if "r23" in out:
            analytic += 1
            w23 = max(w23, out["r23"])
        if out.get("r27"):
            w27 = max(w27, out["r27"])
        if status == "FAIL":
            fails += 1
            print("FAIL", sorted(w, reverse=True), out["fails"])
    print("vec seed=%d admissible instances=%d (v>=10: %d, n>=3: %d) links checked=%d failed instances=%d"
          % (seed, done, cnt_v10, cnt_n3, links, fails))
    print("instances with nonzero tails=%d ; with centre=0 (then tails=0, chain 0<=0)=%d ; with analytic links (23)/(24)=%d ; "
          "integrated-(23) links that are exact equalities because v=0 (checked by overlap)=%d"
          % (nz, eq_cases, analytic, eq_links))
    print("non-vacuity: (25) applications with a NONZERO tail count: %d in the v>=10 chain, %d in the n>=3 chain ; "
          "v>=10 instances with nonzero tails: %d ; n>=3 instances with Q(T)+Q(T+1/2) > 0 in (27): %d" % tuple(nz25))
    print("float diagnostics: max tails/centre=%s ; max (25) lhs/rhs=%.4f ; max (23) lhs/rhs=%.4f ; max (27) lhs/rhs=%.4f ; wall=%.1fs"
          % (wend, w25, w23, w27, time.time() - t0))
    return fails


FIXED = [
    ("mandatory equality", [10, 10, 3, 3, 3]),
    ("mandatory equality", [7, 7, 3, 3, 3, 1]),
    ("hill-climb worst (ratio 3)", [372, 228, 190, 186, 182, 88, 3]),
    ("v = 10 exactly, weights == h, n=0", [11, 9] + [2] * 10),
    ("v = 10 exactly, d=6, n=0", [17, 11] + [2] * 10),
    ("v = 10 exactly, unit small, n=0", [22, 18] + [2] * 40),
    ("n=3, v=0 (empty small part)", [40, 40, 31, 31, 31]),
    ("n=3, one weight == h (small), rational h", None),
    ("d = 0, n = 4", [50, 50, 20, 19, 18, 17, 5, 4, 3]),
    ("large weights >> h", [1000, 1000, 400, 390, 380, 1, 1, 1]),
    ("h small", [1000, 999, 30, 29, 28, 2, 1]),
    ("h tiny, large weights ~ 2e4 h, v=0", [100000, 100000, 3, 3, 3]),
    ("v>=10 and n=3 together", None),
    ("n=6 with small part", [60, 55, 14, 13, 13, 12, 12, 11, 3, 3, 2, 2, 1, 1]),
]


def mode_fixed():
    fails = 0
    for tag, w in FIXED:
        if w is None and tag.startswith("n=3"):
            # h = 6 units: large 7,8,9 ; small 6 (== h), 3, 2 ; d = 4
            w = from_params(6, 4, [7, 8, 9, 6, 3, 2], None)
        elif w is None:
            # h = 2 units: small 2^10 (v = 10 exactly, all == h) ; large 3,3,4 ; d = 1
            w = from_params(2, 1, [2] * 10 + [3, 3, 4], None)
        print("%s  w=%s" % (tag, w if len(w) <= 16 else str(w[:16]) + "..."))
        status, out = chain(w, verbose=True)
        if status == "skip":
            print("   (not admissible: skipped)")
            fails += 1
            continue
        print("   -> %s  n=%d v>=10:%s  p=%d/%d  2^n*centre=%d  2^n*RHS(9)=%d  (counts over 2^|small|)"
              % (status, out["n"], out["v_ge10"], out["p_cnt"], out["totY"], out["centre"], out["tails2"]))
        if status == "FAIL":
            fails += 1
    return fails


def main(argv):
    mode = argv[1]
    if mode == "lemma":
        bad = mode_lemma(int(argv[2]), int(argv[3]))
    elif mode == "vec":
        bad = mode_vec(int(argv[2]), int(argv[3]))
    elif mode == "vecT":
        bad = mode_vec(int(argv[2]), int(argv[3]), tail_instance)
    elif mode == "fixed":
        bad = mode_fixed()
    else:
        raise SystemExit("unknown mode")
    print("RESULT failures=%d" % bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv)
