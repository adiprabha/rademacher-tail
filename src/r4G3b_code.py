"""R4-G3b Stage 3: code-vs-text checks for src/ext_round4/conditional.py and conditional_extension.py.

The two scripts are imported read-only (no bytecode written); nothing in src/ext_round4 is modified.
Parts (select with argv[1] in {A,B,C,E,all}):
  A  region trees: leaves reconstructed, exact tiling of the (s,r) domain + r=1 line, thresholds/c recomputed
     independently and compared with the scripts' setup(); skipped leaves infeasible; random admissible (s,r,c*) samples.
  B  sec 6.1 enclosures fourier(c): script values vs my rigorous evaluation of the text formulas (direction of rounding);
     sec 6.2 first row likewise; cut(): x_i >= cos(omega t_i), alias >= 2 exp(-(2pi/omega-t)^2/2).
  C  polynomial majorant: independent exact Bernstein/de Casteljau check of P - j >= 0 on each of the five intervals,
     plus exact evaluation on a rational grid; independent recomputation of the certificate value per leaf.
  E  truth test: rigorous phi(j omega) of explicit configurations must lie in the scripts' enclosures
     (sec 6.1: fourier(c); sec 6.2: in EVERY frequency of the row selected by the configuration's (k, D)).

    python3 -m src.r4G3b_code all [seed] [nrandom]
"""
import importlib
import random
import sys
from fractions import Fraction as F
from math import comb, isqrt

sys.dont_write_bytecode = True

from src.r4G3b_iv import PI_LO, PI_HI, cos_iv, exp_iv, sqrt_iv, phi_iv, dn, up
from src import r4G3b_blind as blind

cond = importlib.import_module("src.ext_round4.conditional")
ext = importlib.import_module("src.ext_round4.conditional_extension")

H = 10 ** 9
QQ = 10 ** 6
SPEC = {
    "61": dict(mod=cond, om=F(7, 10), l0=F(3, 10), cap=F(3, 10), n_cert=113, n_list=231),
    "62": dict(mod=ext, om=F(151, 200), l0=F(7, 20), cap=F(347, 1000), n_cert=120, n_list=246),
}


def ceil_frac(x):
    x = F(x)
    return -((-x.numerator) // x.denominator)


def my_setup(kind, l, u, p, q, far):
    """thresholds and c exactly as I derived them blind (packet (b),(c) + document rounding rules)"""
    cap = SPEC[kind]["cap"]
    cbound = cap if far else min(cap, (1 / l + l * ((1 - p) ** 2 / 2 - 1)) / 2)
    if kind == "61":
        if cbound <= 0:
            return None, None
        c = max(F(1, 5), F(ceil_frac(cbound * 1000), 1000))
        z = max(l, 1 / u + l * (1 - q) ** 2 / 2)
        y = max(z + 2 * l * p, 1 / u + l * (1 + p) ** 2 / 2)
        w = max(y, 2 / u + l * p * p)
    else:
        if cbound <= F(3, 10):
            return None, None
        c = min(F(i, 1000) for i in (310, 320, 330, 340, 347) if F(i, 1000) >= cbound)
        z = max(l + F(3, 5), 1 / u + l * (1 - q) ** 2 / 2)
        y = max(z + 2 * l * p, 1 / u + l * (1 + p) ** 2 / 2)
        w = max(y + F(3, 5), 2 / u + l * p * p)
    return c, (l, z, y, w)


def leaves(kind):
    sp = SPEC[kind]
    certs = sp["mod"].CERTS
    i = 0
    out, skipped = [], []
    todo = [(sp["l0"], F(2), F(0), F(1), False), (sp["l0"], F(2), F(1), F(1), True)]
    while todo:
        l, u, p, q, far = todo.pop()
        c, t = my_setup(kind, l, u, p, q, far)
        if c is None:
            skipped.append((l, u, p, q, far))
            continue
        C = certs[i]
        i += 1
        if C is not None:
            out.append(dict(l=l, u=u, p=p, q=q, far=far, c=c, t=t, C=C))
            continue
        if (u - l) * 2 >= q - p:
            z = (l + u) / 2
            todo.extend([(l, z, p, q, far), (z, u, p, q, far)])
        else:
            z = (p + q) / 2
            todo.extend([(l, u, p, z, far), (l, u, z, q, far)])
    assert i == len(certs) == sp["n_list"], (i, len(certs))
    assert len(out) == sp["n_cert"], len(out)
    return out, skipped


# ------------------------------------------------------------------ Part A
def part_A(rng):
    print("== Part A: region trees ==")
    okall = True
    for kind in ("61", "62"):
        sp = SPEC[kind]
        lv, sk = leaves(kind)
        rect = [x for x in lv if not x["far"]]
        line = [x for x in lv if x["far"]]
        skr = [x for x in sk if not x[4]]
        skl = [x for x in sk if x[4]]
        area = sum((x["u"] - x["l"]) * (x["q"] - x["p"]) for x in rect) + sum((u - l) * (q - p) for l, u, p, q, _ in skr)
        length = sum(x["u"] - x["l"] for x in line) + sum(u - l for l, u, p, q, _ in skl)
        boxes = [(x["l"], x["u"], x["p"], x["q"]) for x in rect] + [(l, u, p, q) for l, u, p, q, _ in skr]
        overlap = 0
        for a in range(len(boxes)):
            for b in range(a + 1, len(boxes)):
                A, Bx = boxes[a], boxes[b]
                if max(A[0], Bx[0]) < min(A[1], Bx[1]) and max(A[2], Bx[2]) < min(A[3], Bx[3]):
                    overlap += 1
        inside = all(sp["l0"] <= b[0] < b[1] <= 2 and 0 <= b[2] < b[3] <= 1 for b in boxes)
        segs = sorted([(x["l"], x["u"]) for x in line] + [(l, u) for l, u, p, q, _ in skl])
        contiguous = segs[0][0] == sp["l0"] and segs[-1][1] == 2 and all(segs[i][1] == segs[i + 1][0] for i in range(len(segs) - 1))
        tiling = (area == (2 - sp["l0"]) and overlap == 0 and inside and length == 2 - sp["l0"] and contiguous)
        print(" sec", kind, ": certified rect", len(rect), "certified line", len(line), "skipped rect", len(skr),
              "skipped line", len(skl), "| area", area, "target", 2 - sp["l0"], "| overlaps", overlap,
              "| line contiguous", contiguous, "| TILING", tiling)
        okall &= tiling
        # compare with the scripts' own setup
        same = True
        for x in lv:
            c2, t2 = sp["mod"].setup(x["l"], x["u"], x["p"], x["q"], x["far"])
            same &= (c2 == x["c"] and tuple(t2) == tuple(x["t"]))
        for l, u, p, q, far in sk:
            c2, _ = sp["mod"].setup(l, u, p, q, far)
            same &= c2 is None
        print("   setup() of the script == my blind formulas on all leaves:", same)
        okall &= same
        # skipped leaves: no admissible point. max over the box of (z-s)/2 is at (l,p) (decreasing in s and in r<=1)
        thr = F(0) if kind == "61" else F(3, 10)
        inf_ok = True
        for l, u, p, q, far in sk:
            if far:
                inf_ok = False
                continue
            for _ in range(20):
                s = l + (u - l) * F(rng.randint(0, 1000), 1000)
                r = p + (q - p) * F(rng.randint(0, 1000), 1000)
                if (1 / s + s * (1 - r) ** 2 / 2 - s) / 2 > max(thr, (1 / l + l * ((1 - p) ** 2 / 2 - 1)) / 2):
                    inf_ok = False
            if (1 / l + l * ((1 - p) ** 2 / 2 - 1)) / 2 > thr:
                inf_ok = False
        print("   skipped leaves infeasible (c_* <= (z-s)/2 <= %s everywhere; none on the r>=1 line): %s" % (thr, inf_ok))
        okall &= inf_ok
        # sampling: thresholds are lower bounds, c is an upper bound, for admissible points of each leaf
        bad = 0
        nsamp = 0
        cs = set()
        for x in lv:
            cs.add(x["c"])
            for _ in range(30):
                s = x["l"] + (x["u"] - x["l"]) * F(rng.randint(0, 1000), 1000)
                if x["far"]:
                    r = 1 + F(rng.choice([0, 1, 5, 50, 500, 3000, 20000]), 1000) * F(rng.randint(0, 1000), 1000)
                else:
                    r = x["p"] + (x["q"] - x["p"]) * F(rng.randint(0, 1000), 1000)
                zz = 1 / s + s * (1 - r) ** 2 / 2
                yy = 1 / s + s * (1 + r) ** 2 / 2
                ww = 2 / s + s * r * r
                # admissible iff exists c_* with lo < c_* <= min(cap, (z-s)/2)
                cmax = min(sp["cap"], (zz - s) / 2)
                clo = F(0) if kind == "61" else F(3, 10)
                if cmax <= clo:
                    continue
                nsamp += 1
                t = x["t"]
                if not (t[0] <= s and t[1] <= zz and t[2] <= yy and t[3] <= ww and cmax <= x["c"]):
                    bad += 1
                if not (t[0] <= t[1] <= t[2] <= t[3]):
                    bad += 1
        print("   admissible samples", nsamp, "violations of threshold/c bounds", bad, "| c values used:",
              sorted(str(c) for c in cs)[:3], "...", len(cs), "distinct, min", min(cs), "max", max(cs))
        okall &= (bad == 0)
        okall &= all(c <= sp["cap"] for c in cs)
        # high-frequency range checks at the largest c
        tmax = 15 * sp["om"]
        print("   t_max*c_max = %s < 3pi/2: %s ; omega*4 < pi: %s" % (tmax * max(cs), tmax * max(cs) < 3 * PI_LO / 2, 4 * sp["om"] < PI_LO))
        okall &= tmax * max(cs) < 3 * PI_LO / 2
    print("PART A:", "OK" if okall else "FAIL")
    return okall


# ------------------------------------------------------------------ Part B
def part_B():
    print("== Part B: enclosure formulas, rounding directions ==")
    okall = True
    # sec 6.1
    lv, _ = leaves("61")
    cs = sorted({x["c"] for x in lv})
    worst_lo = worst_hi = F(-1)
    min_lo = min_hi = F(10)
    for c in cs:
        lo, hi = cond.fourier(c)
        for j in range(16):
            t = j * F(7, 10)
            if 2 * t * c <= cond.pi0:
                L, U = blind.low_bounds(t, c)      # rigorous outer values of the text formulas (L below, U above)
            else:
                L, U = blind.high_bounds(t, c)
            # script must be at least as wide as the exact formula value; my L,U are within 1e-25 of the formula value
            dlo = L - F(lo[j], H)
            dhi = F(hi[j], H) - U
            min_lo, min_hi = min(min_lo, dlo), min(min_hi, dhi)
            worst_lo, worst_hi = max(worst_lo, dlo), max(worst_hi, dhi)
    tol = F(1, 10 ** 20)
    print(" sec 6.1: %d c-values x 16 freq: (formula - script_lo) in [%.3e, %.3e], (script_hi - formula) in [%.3e, %.3e]"
          % (len(cs), float(min_lo), float(worst_lo), float(min_hi), float(worst_hi)))
    b61 = min_lo >= -tol and min_hi >= -tol
    print("   script enclosure contains the text formula value everywhere:", b61)
    okall &= b61
    # sec 6.2 first row
    min_lo = min_hi = F(10)
    worst_lo = worst_hi = F(-1)
    d_lo, d_hi = PI_LO / (30 * F(151, 200)), PI_HI / (30 * F(151, 200))
    for ci in (310, 320, 330, 340, 347):
        c = F(ci, 1000)
        rows = ext.fourier(c)
        for j in range(16):
            t = j * F(151, 200)
            a, b = rows[0][j]
            if 2 * t * c <= ext.pi0:
                L, U = blind.low_bounds(t, c)
            else:
                best = {0: F(0), 1: F(0)}
                for q in range(0, 53):
                    _, sq = sqrt_iv(q)
                    if q > 16:
                        Uq = sq
                    else:
                        _, s2 = sqrt_iv(q * (1 - d_lo * d_lo))
                        Uq = max(sq - F(35, 1000), s2)
                    Uq = min(q * c, Uq)
                    e = t * t + q * PI_LO ** 2 - 2 * PI_HI * t * Uq
                    _, bb = exp_iv(-e / 2)
                    bb = min(bb, F(1))
                    best[q & 1] = max(best[q & 1], bb)
                L, U = -best[1], best[0]
            dlo = L - F(a, H)
            dhi = F(b, H) - U
            min_lo, min_hi = min(min_lo, dlo), min(min_hi, dhi)
            worst_lo, worst_hi = max(worst_lo, dlo), max(worst_hi, dhi)
    print(" sec 6.2 row 1: (formula - script_lo) in [%.3e, %.3e], (script_hi - formula) in [%.3e, %.3e]"
          % (float(min_lo), float(worst_lo), float(min_hi), float(worst_hi)))
    # my L/U for the high branch are OUTER values (within ~1e-9 relative of pi enclosure 1e-28): allow 1e-20
    b62 = min_lo >= -tol and min_hi >= -tol
    print("   script row-1 enclosure contains the text formula value everywhere:", b62)
    okall &= b62
    # cut(): x_i and alias
    for kind in ("61", "62"):
        sp = SPEC[kind]
        lv, _ = leaves(kind)
        ts = sorted({ti for x in lv for ti in x["t"]})
        badx = bada = 0
        maxloss = 0
        for ti in ts:
            x, loss = sp["mod"].cut(ti)
            tc = min(ti, F(4))
            _, chi = cos_iv(sp["om"] * tc)
            if F(x, QQ) < chi:
                badx += 1
            lam = 2 * PI_LO / sp["om"] - tc
            assert lam > 0
            _, ehi = exp_iv(-lam * lam / 2)        # upper bound of exp at a lower bound of lam: alias upper bound
            ex_lo, _ = exp_iv(-(2 * PI_HI / sp["om"] - tc) ** 2 / 2)
            if F(loss, H) < 2 * ex_lo:             # script value below a rigorous LOWER bound of the true alias term
                bada += 1
            maxloss = max(maxloss, loss)
        print(" sec %s cut(): %d distinct thresholds; x_i < cos(omega t_i) in %d cases; alias below true value in %d cases; max alias %.3e"
              % (kind, len(ts), badx, bada, maxloss / H))
        okall &= (badx == 0 and bada == 0)
    print("PART B:", "OK" if okall else "FAIL")
    return okall


# ------------------------------------------------------------------ Part C
def cheb_power(C):
    """power-basis integer coefficients of sum C_j T_j (own recurrence)"""
    n = len(C)
    Tm, Tc = [1] + [0] * (n - 1), [0, 1] + [0] * (n - 2)
    P = [C[0] * a + C[1] * b for a, b in zip(Tm, Tc)]
    for j in range(2, n):
        Tn = [(2 * Tc[i - 1] if i else 0) - Tm[i] for i in range(n)]
        P = [p + C[j] * a for p, a in zip(P, Tn)]
        Tm, Tc = Tc, Tn
    return P


def bern_nonneg(P, alpha, beta, depth=40):
    """exact test: polynomial sum P[i] x^i >= 0 on [alpha, beta] (sufficient criterion, own implementation)"""
    n = len(P) - 1
    # q(u) = P(alpha + (beta-alpha) u) by Horner in the polynomial ring
    q = [F(0)] * (n + 1)
    w = beta - alpha
    for coef in reversed(P):
        new = [F(0)] * (n + 1)
        for i in range(n + 1):
            if q[i]:
                new[i] += q[i] * alpha
                if i + 1 <= n:
                    new[i + 1] += q[i] * w
        new[0] += coef
        q = new
    b = [sum(F(comb(j, i), comb(n, i)) * q[i] for i in range(j + 1)) for j in range(n + 1)]
    den = 1
    for x in b:
        den = den * x.denominator // __import__("math").gcd(den, x.denominator)
    bi = [int(x * den) for x in b]
    stack = [(bi, 0)]
    nodes = 0
    while stack:
        cur, dep = stack.pop()
        nodes += 1
        if min(cur) >= 0:
            continue
        if cur[0] < 0 or cur[-1] < 0 or dep >= depth:
            return False, nodes
        left, right = [], []
        row = cur
        for j in range(n + 1):
            left.append(row[0] << (n - j))
            right.append(row[-1] << (n - j))
            row = [a + c for a, c in zip(row, row[1:])]
        stack.append((left, dep + 1))
        stack.append((right[::-1], dep + 1))
    return True, nodes


def my_fourier61(c):
    lo, hi = [], []
    for j in range(16):
        t = j * F(7, 10)
        if 2 * t * c < PI_LO:
            L, U = blind.low_bounds(t, c)
        else:
            L, U = blind.high_bounds(t, c)
        lo.append(L)
        hi.append(U)
    return lo, hi


def part_C():
    print("== Part C: polynomial majorant and certificate values ==")
    okall = True
    for kind in ("61", "62"):
        sp = SPEC[kind]
        mod = sp["mod"]
        lv, _ = leaves(kind)
        mod.values.clear()
        mod.tree(mod.CERTS)                         # the script's own run; values in visiting order (= my leaf order)
        vals = list(mod.values)
        assert len(vals) == len(lv)
        nbad = 0
        maxnodes = 0
        grid_bad = 0
        minslack = F(10)
        val_bad = 0
        worst_gap = F(-1)
        for x, val in zip(lv, vals):
            C = x["C"]
            assert len(C) == 16 and all(type(a) is int for a in C)
            P = [F(a, H) for a in cheb_power(C)]
            cuts = []
            alias = F(0)
            for ti in x["t"]:
                tc = min(ti, F(4))
                xi, loss = mod.cut(ti)
                _, chi = cos_iv(sp["om"] * tc)
                assert F(xi, QQ) >= chi              # x_i >= cos(omega t_i), rigorous
                cuts.append(F(xi, QQ))
                lam = 2 * PI_LO / sp["om"] - tc
                alias += 2 * exp_iv(-lam * lam / 2)[1]
            xx = [F(1)] + cuts + [F(-1)]
            assert all(xx[i] >= xx[i + 1] for i in range(5)) and xx[1] < 1 and xx[4] > -1
            for j in range(5):
                a, b = xx[j], xx[j + 1]
                if a == b:
                    continue
                Pj = [P[0] - j] + P[1:]
                good, nodes = bern_nonneg(Pj, b, a)
                maxnodes = max(maxnodes, nodes)
                if not good:
                    nbad += 1
                # exact grid evaluation including both endpoints
                for g in range(0, 41):
                    pt = b + (a - b) * F(g, 40)
                    v = F(0)
                    for coef in reversed(Pj):
                        v = v * pt + coef
                    minslack = min(minslack, v)
                    if v < 0:
                        grid_bad += 1
            # certificate value recomputed with my enclosures (sec 6.1 only; sec 6.2 rows are tested in part E)
            if kind == "61":
                lo, hi = my_fourier61(x["c"])
                mine = sum(F(z, H) * (lo[j] if z < 0 else hi[j]) for j, z in enumerate(C)) + alias
                gap = F(val, H * H) - mine
                worst_gap = max(worst_gap, gap)
                if gap < -F(1, 10 ** 15) or mine >= 1:
                    val_bad += 1
            if val >= H * H:
                val_bad += 1
        print(" sec %s: %d leaves; Bernstein failures (own exact test) %d; max subdivision nodes %d; "
              "exact grid points with P - j < 0: %d; min slack on grid %.3e"
              % (kind, len(lv), nbad, maxnodes, grid_bad, float(minslack)))
        print("   script max value %s ; all < 1: %s" % (F(max(vals), H * H), max(vals) < H * H))
        if kind == "61":
            print("   certificate value recomputed from the text formulas <= script value on every leaf: %s (largest script-mine %.3e)"
                  % (val_bad == 0, float(worst_gap)))
        okall &= (nbad == 0 and grid_bad == 0 and val_bad == 0)
    print("PART C:", "OK" if okall else "FAIL")
    return okall


# ------------------------------------------------------------------ Part E
def row_index_map(c):
    """(k, f) -> (row index, S, T), replicating the documented slice construction (text lines 512)"""
    idx = {}
    n = 1
    for k in range(1, 17):
        g = F(isqrt(k * H * H) + 1, H)
        for f in range(35):
            S = g - F(1, H) - F(f + 1, 1000)
            T = min(k * c, g - F(f, 1000))
            if S > T:
                continue
            idx[(k, f)] = (n, S, T)
            n += 1
    return idx, n


def slice_family():
    """configurations aimed at the slice rows: k in 9..16 steps with D = sqrt k - x"""
    dl = 3.141592653589793 / 22.65
    for k in range(9, 17):
        for x in [0.0002, 0.0355, 0.05] + [0.0005 + 0.001 * f for f in range(35)]:
            D = k ** 0.5 - x
            mu = D / k
            if mu > 0.347:
                continue
            V = 1 - D * D / k
            for typ in ("dust", "small", "spread", "outlier", "mixed", "twosmall"):
                if typ in ("mixed", "twosmall") and int(round(x * 10000)) % 50 != 5:
                    continue
                us = []
                small = []
                if typ == "dust":
                    us = [mu] * k
                elif typ == "small":
                    us = [mu] * k
                    size = 0.995 * min(V ** 0.5, dl)
                    small = [size] * int(V / size ** 2)
                elif typ == "twosmall":
                    us = [mu] * k
                    size = 0.7 * min(V ** 0.5, dl)
                    small = [size] * int(V / size ** 2)
                elif typ == "spread":
                    half = k // 2
                    g = (V / (2 * half)) ** 0.5 * 0.999
                    us = [mu + g] * half + [mu - g] * half + [mu] * (k - 2 * half)
                elif typ == "outlier":
                    e = (V * (k - 1) / k) ** 0.5 * 0.999
                    us = [mu - e] + [mu + e / (k - 1)] * (k - 1)
                elif typ == "mixed":
                    half = k // 2
                    g = (V / 2 / (2 * half)) ** 0.5
                    us = [mu + g] * half + [mu - g] * half + [mu] * (k - 2 * half)
                    size = 0.99 * min((V / 2) ** 0.5, dl)
                    small = [size] * int((V / 2) / size ** 2)
                if max(us) > 0.3469 or min(us) <= 0:
                    continue
                N = 6000 / max(us)
                g = {}
                for u in us + small:
                    a = int(round(u * N))
                    if a > 0:
                        g[a] = g.get(a, 0) + 1
                used = sum(m * a * a for a, m in g.items())
                dust = int(round(N * N - used))
                if dust > 0:
                    g[1] = g.get(1, 0) + dust
                yield "G:k=%d x=%s %s" % (k, x, typ), sorted(g.items(), reverse=True)


def part_E(rng, nrandom):
    print("== Part E: rigorous phi of explicit configurations vs the scripts' enclosures ==")
    viol = []
    st = dict(c61=0, c62=0, rows_hit=set(), amb=0, nocover=0, min61=F(10), min62=F(10), row0=0, slice=0, skipped_delta=0)
    om61, om62 = F(7, 10), F(151, 200)
    d_lo, d_hi = PI_LO / (30 * om62), PI_HI / (30 * om62)
    maps = {ci: row_index_map(F(ci, 1000)) for ci in (310, 320, 330, 340, 347)}
    fams = list(blind.families(rng, nrandom)) + list(slice_family())
    ncfg = 0
    for tag, g in fams:
        Q = sum(m * a * a for a, m in g)
        amax = max(a for a, m in g)
        if amax * amax * 10 ** 6 > 347 * 347 * Q:
            continue
        ncfg += 1
        slo, shi = sqrt_iv(Q)
        # ---- sec 6.1
        if amax * amax * 100 <= 9 * Q:
            ct = max(F(1, 5), blind.tight_c(g, Q))
            ph = [(F(1), F(1))] + [phi_iv(g, j * om61) for j in range(1, 16)]      # phi(0) = 1 exactly
            for c in sorted({ct, F(3, 10)}):
                lo, hi = cond.fourier(c)
                st["c61"] += 1
                for j in range(16):
                    pl, phh = ph[j]
                    st["min61"] = min(st["min61"], pl - F(lo[j], H), F(hi[j], H) - phh)
                    if phh < F(lo[j], H) or pl > F(hi[j], H):
                        viol.append(("61", tag, str(c), j, float(pl), lo[j] / H, hi[j] / H))
                    elif pl < F(lo[j], H) or phh > F(hi[j], H):
                        st["amb"] += 1
        # ---- sec 6.2
        k = 0
        Dlo = Dhi = F(0)
        amb = False
        for a, m in g:
            ulo, uhi = a / shi, a / slo
            if ulo > d_hi:
                k += m
                Dlo += m * ulo
                Dhi += m * uhi
            elif uhi >= d_lo:
                amb = True
        if amb:
            st["skipped_delta"] += 1
            continue
        ph = [(F(1), F(1))] + [phi_iv(g, j * om62) for j in range(1, 16)]
        for ci in (310, 320, 330, 340, 347):
            c = F(ci, 1000)
            if amax * amax > c * c * Q:
                continue
            rows = ext.fourier(c)
            idx, nrows = maps[ci]
            assert nrows == len(rows), (nrows, len(rows))
            cand = []
            if k == 0 or k > 16 or (Dhi + F(35, 1000)) ** 2 <= k:
                cand.append(0)
            if 1 <= k <= 16:
                for f in range(35):
                    if (k, f) in idx:
                        n, S, T = idx[(k, f)]
                        if S <= Dlo and Dhi <= T:
                            cand.append(n)
            if not cand:
                st["nocover"] += 1
                viol.append(("62-NOROW", tag, str(c), k, float(Dlo)))
                continue
            st["c62"] += 1
            # the proof needs: the configuration is enclosed by EVERY row whose hypothesis it satisfies
            for n in cand:
                st["rows_hit"].add((ci, n))
                if n == 0:
                    st["row0"] += 1
                else:
                    st["slice"] += 1
                for j in range(16):
                    a, b = rows[n][j]
                    pl, phh = ph[j]
                    st["min62"] = min(st["min62"], pl - F(a, H), F(b, H) - phh)
                    if phh < F(a, H) or pl > F(b, H):
                        viol.append(("62", tag, str(c), "row", n, "k", k, j, float(pl), a / H, b / H))
                    elif pl < F(a, H) or phh > F(b, H):
                        st["amb"] += 1
        if ncfg % 200 == 0:
            print("  ... %d configurations, violations %d" % (ncfg, len(viol)), flush=True)
    print(" configurations tested", ncfg, "| sec 6.1 (config,c) pairs", st["c61"], "| sec 6.2 (config,c) pairs", st["c62"],
          "| row-1 hits", st["row0"], "slice-row hits", st["slice"], "distinct (c,row) hit", len(st["rows_hit"]),
          "of", sum(maps[ci][1] for ci in maps), "rows in total", {ci: maps[ci][1] for ci in maps})
    print(" min margin 6.1 %.3e ; min margin 6.2 %.3e ; ambiguous (within interval width) %d ; skipped (delta-ambiguous) %d ; no covering row %d"
          % (float(st["min61"]), float(st["min62"]), st["amb"], st["skipped_delta"], st["nocover"]))
    print(" VIOLATIONS:", len(viol))
    for v in viol[:40]:
        print("   ", v)
    print("PART E:", "OK" if not viol else "FAIL")
    return not viol


def main():
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261221
    nrandom = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    rng = random.Random(seed)
    print("R4-G3b code-vs-text; part", part, "seed", seed, "nrandom", nrandom)
    res = {}
    if part in ("A", "all"):
        res["A"] = part_A(rng)
    if part in ("B", "all"):
        res["B"] = part_B()
    if part in ("C", "all"):
        res["C"] = part_C()
    if part in ("E", "all"):
        res["E"] = part_E(rng, nrandom)
    print("SUMMARY", res)


if __name__ == "__main__":
    main()
