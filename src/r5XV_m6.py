"""Auditor XV: mutation test of the two Section-6 verifiers (G3a: src.r4G3a_verify, Sturm; G3b: src.r4G3b_code /
src.r4G3b_rows, Bernstein + own row tables) on the 233 certificates of src/ext_round4/conditional*.py.

    python3 -m src.r5XV_m6 <seed> <n_mutants>

For each mutant (one coefficient C_j changed by +-1 .. +-10^6, or a region boundary changed by re-assigning a
certificate to its parent region (a None entry of CERTS replaced by the first child's coefficients, rest of the
subtree removed), or two certificates swapped) both verifiers' OWN functions are run:
  G3a: walk() for the regions, check_poly() (Sturm), region_bound() with its own rows61/rows62 tables;
  G3b: leaves() regions (own traversal), bern_nonneg() (Bernstein) on P - j between the script's cut points (checked
       >= cos(omega t) as in part C), value with its own tables (my_fourier61; the r4G3b_rows fallback/taylor table).
Ground truth (own): exact evaluation of P - j on a 400-point rational grid per interval incl. endpoints (refutes a
majorant), and the value computed with BOTH row tables; a mutant is INVALID if the grid refutes, or if the value is
>= 1 with both tables.  Disagreements are printed.
"""
import copy
import random
import sys
from fractions import Fraction as F
from math import isqrt

sys.dont_write_bytecode = True

from src import r4G3a_verify as A
from src import r4G3b_code as Bc
from src import r4G3b_rows as Br
from src.r4G3b_iv import cos_iv, exp_iv, PI_LO

H = 10 ** 9


def b_rows62():
    """G3b's own sec-6.2 table, built with ITS functions exactly as in r4G3b_rows.main (comparisons dropped)."""
    mine = {}
    for ci in (310, 320, 330, 340, 347):
        c = F(ci, 1000)
        r1 = [(F(1), F(1))]
        for j in range(1, 16):
            t = j * Br.OM
            if t * c < PI_LO / 2:
                r1.append(Br.blind.low_bounds(t, c))
            else:
                best = {0: F(0), 1: F(0)}
                for q in range(0, 53):
                    best[q & 1] = max(best[q & 1], Br.Ebound(t, q, Br.row1_U(q, c)))
                r1.append((-best[1], best[0]))
        tab = [r1]
        for k in range(1, 17):
            g = F(isqrt(k * H * H) + 1, H)
            for f in range(35):
                S = g - F(1, H) - F(f + 1, 1000)
                T = min(k * c, g - F(f, 1000))
                if S > T:
                    continue
                row = [(F(1), F(1))]
                for j in range(1, 16):
                    t = j * Br.OM
                    fl, fu = Br.fallback(t, c, k, S, T)
                    st, tl, tu = Br.taylor(t, c, k, S, T)
                    row.append((tl, tu) if st == "yes" else (fl, fu))
                tab.append(row)
        mine[c] = tab
    return mine


def value(C, table, alias):
    return max(sum(F(z, H) * (r[j][0] if z < 0 else r[j][1]) for j, z in enumerate(C)) for r in table) + alias


def grid_ok(C, cuts):
    P = [F(a, H) for a in Bc.cheb_power(C)]
    xx = [F(1)] + cuts + [F(-1)]
    for j in range(5):
        a, b = xx[j], xx[j + 1]
        if a == b:
            continue
        Pj = [P[0] - j] + P[1:]
        for g in range(401):
            x = b + (a - b) * F(g, 400)
            v = F(0)
            for coef in reversed(Pj):
                v = v * x + coef
            if v < 0:
                return False
    return True


def main(seed, nmut, big=0):
    rng = random.Random(seed)
    setups = {"61": (A.setup61, F(7, 10), F(3, 10), "src/ext_round4/conditional.py"),
              "62": (A.setup62, F(151, 200), F(7, 20), "src/ext_round4/conditional_extension.py")}
    rowsA = {"61": {}, "62": {}}
    rowsB = {"61": {}, "62": b_rows62()}
    certs0 = {k: A.load_certs(setups[k][3]) for k in setups}
    # same 233 certificates, same regions, same order in both verifiers?
    for k in setups:
        la, _ = A.walk(certs0[k], setups[k][2], setups[k][0])
        lb, _ = Bc.leaves(k)
        same = len(la) == len(lb) and all(
            (x[0][:5] == (y["l"], y["u"], y["p"], y["q"], y["far"]) and x[1][0] == y["c"] and tuple(x[1][1]) == tuple(y["t"])
             and x[2] == y["C"]) for x, y in zip(la, lb))
        print("sec", k, "regions G3a", len(la), "G3b", len(lb), "identical regions/c/thresholds/coefficients:", same)

    def judge(k, reg, st, C):
        setup, om, s0, path = setups[k]
        c, th = st
        if c not in rowsA[k]:
            rowsA[k][c] = A.rows61(om, c) if k == "61" else A.rows62(om, c)[0]
        if k == "61" and c not in rowsB[k]:
            lo, hi = Bc.my_fourier61(c)
            rowsB[k][c] = [list(zip(lo, hi))]
        t4 = [min(t, F(4)) for t in th]
        xs = []
        for t in t4:
            ch = A.cos_pt(om * t)[1]
            xs.append(F(-((-ch.numerator * 10 ** 6) // ch.denominator), 10 ** 6))
        okpA, _ = A.check_poly(C, xs)
        bA, _, aliasA = A.region_bound(C, rowsA[k][c], t4, om)
        vA = okpA and bA <= 1
        # G3b
        mod = Bc.SPEC[k]["mod"]
        cuts, alias = [], F(0)
        for ti in th:
            tc = min(ti, F(4))
            xi, loss = mod.cut(ti)
            assert F(xi, Bc.QQ) >= cos_iv(om * tc)[1]
            cuts.append(F(xi, Bc.QQ))
            lam = 2 * PI_LO / om - tc
            alias += 2 * exp_iv(-lam * lam / 2)[1]
        P = [F(a, H) for a in Bc.cheb_power(C)]
        xx = [F(1)] + cuts + [F(-1)]
        okpB = all(Bc.bern_nonneg([P[0] - j] + P[1:], xx[j + 1], xx[j])[0] for j in range(5) if xx[j] != xx[j + 1])
        bB = value(C, rowsB[k][c], alias)
        vB = okpB and bB < 1
        g1 = grid_ok(C, xs)
        g2 = grid_ok(C, cuts)
        truth_poly = g1 and g2          # refutation only
        truth_val = bA <= 1 or bB < 1
        return vA, vB, truth_poly, truth_val, (okpA, float(bA), okpB, float(bB))

    res = []
    leavesA = {k: A.walk(certs0[k], setups[k][2], setups[k][0])[0] for k in setups}
    # baseline: 10 random regions
    for _ in range(6):
        k = rng.choice(["61", "62"])
        reg, st, C = rng.choice(leavesA[k])
        v = judge(k, reg, st, C)
        print("baseline", k, [str(x) for x in reg[:4]], reg[4], v[:4])
    for n in range(nmut):
        k = rng.choice(["61", "62"])
        typ = rng.random()
        if typ < 0.75 and big:
            # boundary-probing: raise C_j so that G3a's own bound crosses 1 by about one unit (or stays just below)
            reg, st, C = rng.choice(leavesA[k])
            setup, om, s0, path = setups[k]
            c, th = st
            if c not in rowsA[k]:
                rowsA[k][c] = A.rows61(om, c) if k == "61" else A.rows62(om, c)[0]
            t4 = [min(t, F(4)) for t in th]
            bA, arg, _ = A.region_bound(C, rowsA[k][c], t4, om)
            row = rowsA[k][c][arg]
            j = rng.choice([jj for jj in range(16) if row[jj][1] > 0])
            need = (1 - bA) * H / row[j][1]
            dd = -((-need.numerator) // need.denominator) + rng.choice([1, 1, -2])
            C2 = list(C)
            C2[j] += dd
            desc = ("coef-cross" + ("+" if dd > need else "-"), k, j, dd)
            v = judge(k, reg, st, C2)
            res.append((desc, reg, v))
        elif typ < 0.75:
            reg, st, C = rng.choice(leavesA[k])
            C2 = list(C)
            j = rng.randrange(16)
            d = rng.choice([1, -1, 100, -100, 10 ** 4, -10 ** 4, 10 ** 6, -10 ** 6] if not big else [10 ** 7, -10 ** 7, 10 ** 8, -10 ** 8, 10 ** 9, -10 ** 9])
            C2[j] += d
            desc = ("coef", k, j, d)
            v = judge(k, reg, st, C2)
            res.append((desc, reg, v))
        elif typ < 0.9:
            # region boundary: replace an internal node (None) by a leaf carrying the coefficients of its first leaf
            certs = list(certs0[k])
            idx = [i for i, x in enumerate(certs) if x is None]
            i = rng.choice(idx)
            # subtree extent by simulating the documented traversal (stack: second child first; skipped regions
            # consume no entry)
            ext_end = {}
            setup_f = setups[k][0]
            pos_ = [0]

            def rec(l, u, p, q, far):
                if setup_f(l, u, p, q, far) is None:
                    return
                me = pos_[0]
                C_ = certs[me]
                pos_[0] += 1
                if C_ is not None:
                    return
                if (u - l) * 2 >= q - p:
                    z = (l + u) / 2
                    ch = [(l, z, p, q, far), (z, u, p, q, far)]
                else:
                    z = (p + q) / 2
                    ch = [(l, u, p, z, far), (l, u, z, q, far)]
                rec(*ch[1])
                rec(*ch[0])
                ext_end[me] = pos_[0]
            s0_ = setups[k][2]
            rec(s0_, F(2), F(1), F(1), True)
            rec(s0_, F(2), F(0), F(1), False)
            assert pos_[0] == len(certs)
            jj = ext_end[i]
            first = next(x for x in certs[i + 1:jj] if x is not None)
            new = certs[:i] + [first] + certs[jj:]
            try:
                lv, _ = A.walk(new, setups[k][2], setups[k][0])
                ok_walk = True
            except Exception:
                ok_walk = False
            if not ok_walk:
                res.append((("region-merge (list inconsistent, walk rejects)", k, i), None, (False, False, False, False, None)))
                continue
            # the merged region is the one whose coefficients are `first` at position of i
            pos = sum(1 for x in new[:i] if x is not None)
            reg, st, C = lv[pos]
            v = judge(k, reg, st, C)
            res.append((("region-merge", k, i), reg, v))
        else:
            reg, st, C = rng.choice(leavesA[k])
            reg2, st2, C2 = rng.choice(leavesA[k])
            v = judge(k, reg, st, C2)
            res.append((("swap", k), reg, v))
    tot = len(res)
    inv = surv = 0
    disagree = 0
    for desc, reg, v in res:
        vA, vB, tp, tv = v[:4]
        invalid = not (tp and tv)
        inv += invalid
        if invalid and (vA or vB):
            surv += 1
            print("SURVIVOR", desc, None if reg is None else [str(x) for x in reg[:4]], v)
        if vA != vB:
            disagree += 1
            print("DISAGREE", desc, None if reg is None else [str(x) for x in reg[:4]], v)
    print("mutants", tot, "invalid by own truth", inv, "accepted-invalid (survivors)", surv, "G3a/G3b disagreements", disagree)
    acc = sum(1 for d, r, v in res if v[0] and v[1])
    print("mutants accepted by both (valid ones):", acc)
    by = {}
    for desc, reg, v in res:
        key = desc[0] if desc[0] != "coef" else "coef %+d" % desc[3]
        s = by.setdefault(key, [0, 0, 0, 0])
        s[0] += 1
        s[1] += not (v[2] and v[3])
        s[2] += bool(v[0])
        s[3] += bool(v[1])
    print("class: total, invalid, accepted G3a, accepted G3b")
    for kx, s in sorted(by.items()):
        print("  %-50s %s" % (kx, s))


if __name__ == "__main__":
    main(*map(int, sys.argv[1:]))
