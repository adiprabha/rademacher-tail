"""Auditor XV: mutation testing of the two n = 0 checkers (src.r4G1a_check, src.r4G1b_check) and of src.r5XV_exh.

    python3 -m src.r5XV_mut <g1b_tree_all> <seed> <n_roots_sample>

Design. The checkers are imported unchanged; their file readers (r4G1a_check.load, r4G1b_check.parse) are
monkeypatched to return in-memory structures, so the checkers' own check code runs on each mutant.
Tree mutants run on a REDUCED tree: all 2652 roots; the real full subtrees of a random sample of roots; every other
root replaced by a stand-in leaf (DQ with its true cap). Tree-mode checks are local to a node and its children, so the
sampled subtrees are checked exactly as in a full run. Certificate mutants run the leaf checkers on single leaves.
Ground truth: structural mutants are invalid by construction (stated per class); certificate mutants are classified
with src.r5XV_cert (own verifier).  A mutant ACCEPTED while invalid is a hole and is printed.
"""
import contextlib
import copy
import io
import random
import sys

from src import r4G1a_check as GA
from src import r4G1b_check as GB
from src import r5XV_cert as XC
from src import r5XV_exh as XE
from src import r5XV_cmp as CMP

W = 256


def load_b(path):
    nodes, fs = {}, {}
    for rec in CMP.iter_b(path):
        if rec[0] == "N":
            _, nid, par, act, ex, box = rec
            nodes[nid] = [par, act, list(ex), [box[0], box[1], box[2], box[3], [tuple(x) for x in box[4]]]]
        else:
            fs[rec[1]] = rec[2:]
    return nodes, fs


def kids_of(nodes):
    k = {}
    for nid, n in nodes.items():
        k.setdefault(n[0], []).append(nid)
    for v in k.values():
        v.sort()
    return k


def subtree(kids, r):
    out, st = [], [r]
    while st:
        x = st.pop()
        out.append(x)
        st.extend(kids.get(x, []))
    return out


# ---------------------------------------------------------------- format adapters (in memory)
def to_gb(nodes):
    """G1b parse() output: {nid: (par, act, ex, (vl,vu,dl,du,r))}"""
    return {nid: (n[0], n[1], list(n[2]), (n[3][0], n[3][1], n[3][2], n[3][3], [tuple(x) for x in n[3][4]]))
            for nid, n in nodes.items()}


def to_ga(nodes, fs, with_rows=False):
    """G1a load() output, built from G1b records. X = (cap, Veff, T) from the text (equal to the real dump, shown by
    byte identity of the full conversion); cert lines with N, M, B from the text."""
    out = {}
    order = sorted(nodes)
    for nid in order:
        par, act, ex, box = nodes[nid]
        i = nid - 1
        m = len(box[4])
        t = ["N", str(i), str(par - 1), str(m), str(box[0]), str(box[1]), str(box[2]), str(box[3])]
        for lo, hi in box[4]:
            t += [str(lo), str(hi)]
        n = GA.Node(t)
        out[i] = n
    for nid in order:
        par, act, ex, box = nodes[nid]
        i = nid - 1
        if par - 1 >= 0 and (par - 1) in out:
            out[par - 1].children.append(i)
        n = out[i]
        if act in ("PS", "PB"):
            n.status, n.extra = "P", 1 if act == "PS" else 2
            continue
        r, _ = GA.normalise(n.r)
        tb = GA.text_bounds(n.v, n.d, r)
        cap = {"CF": ex[1] if len(ex) > 1 else 0, "DQ": ex[0], "DL": ex[0], "BI": ex[3], "PE": ex[1]}[act]
        n.X = (cap, tb["Veff"]) + tuple(tb["T"])

        def cert(c, kind, J, tv, frec):
            mb = GB.my_bounds(box)
            N, M, B = GB.cert_params(mb, c, J)
            if kind == 1:
                n.cert = ("Q", c, J, N, M, B, tv)
            else:
                if frec is not None:
                    # G1a's dump has ONE copy of cap and J (the L line); take them from the N line (possibly
                    # mutated), N from the length of the F row, M and B from the text.
                    F = frec[5]
                    fN = len(F) - 1
                    n.cert = ("L", c, J, fN, M, B, tv)
                    if with_rows:
                        n.F = list(F)
                        n.H = GB.my_H(mb, J, fN)
                else:
                    n.cert = ("L", c, J, N, M, B, tv)
        if act == "CF":
            n.status, n.extra = "C", ex[0]
        elif act in ("DQ", "DL"):
            n.status = "A"
            cert(ex[0], 1 if act == "DQ" else 2, ex[1], ex[2], fs.get(nid))
        elif act == "BI":
            n.status, n.extra = "B", ({-1: -2, -2: -1}.get(ex[0], ex[0]), ex[1])
        elif act == "PE":
            n.status, n.extra = "S", (ex[0], ex[1])
            if ex[0]:
                cert(ex[0], ex[2] // 100, ex[2] % 100, ex[3], fs.get(-nid))
    return out


def to_lines(nodes):
    lines = []
    for nid in sorted(nodes):
        par, act, ex, box = nodes[nid]
        lines.append("N %d %d %s %d %d %d %d | %d %d %d %d %d%s\n" % (
            nid, par, act, ex[0], ex[1], ex[2], ex[3], box[0], box[1], box[2], box[3], len(box[4]),
            "".join(" %d %d" % x for x in box[4])))
    return lines


# ---------------------------------------------------------------- running the three checkers
def run_ga_tree(nodes, fs):
    ga = to_ga(nodes, fs)
    old = GA.load
    GA.load = lambda path, skip_rows=False: ga
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            GA.cmd_tree("<mem>")
        return "accept"
    except Exception as e:  # AssertionError or KeyError etc.: the checker refuses
        return "reject"
    finally:
        GA.load = old


def run_gb_tree(nodes, fs):
    gb = to_gb(nodes)
    old = GB.parse
    GB.parse = lambda path: (gb, fs)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            GB.tree_check("<mem>")
    except Exception:
        return "reject"
    finally:
        GB.parse = old
    return "accept" if "TREE CHECK PASSED" in buf.getvalue() else "reject"


def run_xe(nodes):
    import tempfile
    import os
    fd, p = tempfile.mkstemp(dir="/tmp/claude-0/s/575874993120/scratchpad/r5XV")
    with os.fdopen(fd, "w") as fh:
        fh.writelines(to_lines(nodes))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = XE.main(p)
    except Exception:
        rc = 1
    os.unlink(p)
    return "accept" if rc == 0 else "reject"


def run_ga_leaf(nid, n, fs):
    one = {nid: n}
    ga = to_ga(one, fs, with_rows=True)
    node = ga[nid - 1]
    node.parent = -1
    old = GA.load
    GA.load = lambda path, skip_rows=False: ga
    try:
        with contextlib.redirect_stdout(io.StringIO()) as buf:
            if node.cert[0] == "Q":
                GA.cmd_quad("<mem>", 1)
            else:
                GA.cmd_lin("<mem>")
        return "accept"
    except Exception:
        return "reject"
    finally:
        GA.load = old


def run_gb_leaf(nid, n, fs):
    gb = {nid: (n[0], n[1], list(n[2]), (n[3][0], n[3][1], n[3][2], n[3][3], [tuple(x) for x in n[3][4]]))}
    old = GB.parse
    GB.parse = lambda path: (gb, fs)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            GB.leaves_check("<mem>", 1, 0)
    except Exception:
        return "reject"
    finally:
        GB.parse = old
    return "accept" if "LEAF CHECK PASSED" in buf.getvalue() else "reject"


def truth_leaf(n, fs, nid):
    par, act, ex, box = n
    if act in ("DQ", "DL"):
        cap, kind, J, tv = ex[0], 1 if act == "DQ" else 2, ex[1], ex[2]
        fr = fs.get(nid)
    else:
        cap, kind, J, tv = ex[0], ex[2] // 100, ex[2] % 100, ex[3]
        fr = fs.get(-nid)
    if kind == 2 and fr is None:
        return False, "no F"
    if kind == 2:
        fJ, fN, fM, fB, fcap, F = fr
        if fcap != cap or fJ != J:
            return False, "F record for other params"
        # the leaf box must also bound the cap
    else:
        F = None
    if not XE.cap_ok(box, ex[0] if act in ("DQ", "DL") else ex[1]):
        return False, "cap"
    return XC.verify(box, cap, kind, J, tv, F)


# ---------------------------------------------------------------- mutant generators
def main(path, seed, nsample):
    rng = random.Random(seed)
    nodes, fs = load_b(path)
    kids = kids_of(nodes)
    roots = kids[0]
    sample = rng.sample(roots, nsample)
    with_bi = [r for r in roots if r not in sample and any(nodes[x][1] == "BI" for x in subtree(kids, r))]
    with_bi.sort(key=lambda r: len(subtree(kids, r)))
    sample += with_bi[:3]                                      # make sure bisection nodes are present (3 smallest such roots)
    keep = {}
    for r in roots:
        if r in sample:
            for x in subtree(kids, r):
                keep[x] = copy.deepcopy(nodes[x])
        else:
            n = copy.deepcopy(nodes[r])
            par, act, ex, box = n
            if act in ("PS", "PB"):
                keep[r] = n
                continue
            cap = {"CF": ex[1], "DQ": ex[0], "DL": ex[0], "BI": ex[3], "PE": ex[1]}[act]
            mb = GB.my_bounds(box)
            V = int(mb["Ustar"] * W * W)
            keep[r] = [0, "DQ", [cap, 8, 0, V], box]
    base = keep
    print("reduced tree:", len(base), "nodes; sampled roots", len(sample), "->", sum(len(subtree(kids, r)) for r in sample))
    res0 = (run_ga_tree(base, fs), run_gb_tree(base, fs), run_xe(base))
    print("baseline (G1a, G1b, XV):", res0)
    bk = kids_of(base)
    by_act = {}
    for nid, n in base.items():
        if nid in sample or any(nid in subtree(kids, r) for r in []):
            pass
        by_act.setdefault(n[1], []).append(nid)
    sampled_ids = set()
    for r in sample:
        sampled_ids.update(subtree(kids, r))
    pick = lambda act: [x for x in by_act.get(act, []) if x in sampled_ids]

    results = []

    def record(cls, desc, verdicts, invalid=True):
        results.append((cls, desc, verdicts, invalid))

    def tree_mut(cls, desc, mutate, n_items, invalid=True):
        m = copy.deepcopy(base)
        try:
            ok = mutate(m)
        except IndexError:
            ok = False
        if ok is False:
            return False
        v = (run_ga_tree(m, fs), run_gb_tree(m, fs), run_xe(m))
        record(cls, desc, v, invalid)
        return True

    # T1 gap between peel siblings: raise the lower end of a non-lowest child by one mesh unit
    pes = [x for x in pick("PE") if len(bk.get(x, [])) >= 2]
    for nid in rng.sample(pes, min(40, len(pes))):
        ch = sorted(bk[nid], key=lambda k: base[k][3][4][-1][0])
        k = rng.choice(ch[1:])

        def mu(m, k=k):
            lo, hi = m[k][3][4][-1]
            if lo + 1 > hi:
                return False
            m[k][3][4][-1] = (lo + 1, hi)
        tree_mut("T1 peel gap", (nid, k), mu, 1)
    # T1b gap at the bottom of a peel range: lowest child starts at t+1
    for nid in rng.sample(pes, min(15, len(pes))):
        ch = sorted(bk[nid], key=lambda k: base[k][3][4][-1][0])
        k = ch[0]

        def mu(m, k=k):
            lo, hi = m[k][3][4][-1]
            if lo + 1 > hi:
                return False
            m[k][3][4][-1] = (lo + 1, hi)
        tree_mut("T1b peel bottom gap", (nid, k), mu, 1)
    # T1c top gap: highest child ends at cap-1
    for nid in rng.sample(pes, min(15, len(pes))):
        ch = sorted(bk[nid], key=lambda k: base[k][3][4][-1][0])
        k = ch[-1]

        def mu(m, k=k):
            lo, hi = m[k][3][4][-1]
            if hi - 1 < lo:
                return False
            m[k][3][4][-1] = (lo, hi - 1)
        tree_mut("T1c peel top gap", (nid, k), mu, 1)
    # T2 gap between bisection halves (second half starts at t+1)
    bis = pick("BI")
    for nid in rng.sample(bis, min(30, len(bis))):
        which, t = base[nid][2][0], base[nid][2][1]
        k = bk[nid][1]

        def mu(m, k=k, which=which):
            b = m[k][3]
            if which == -1:
                b[0] += 1
            elif which == -2:
                b[2] += 1
            else:
                lo, hi = b[4][which]
                b[4][which] = (lo + 1, hi)
        tree_mut("T2 bisection gap", (nid, which), mu, 1)
    # T3 delete a child (and its subtree)
    for nid in rng.sample(pes + bis, min(40, len(pes + bis))):
        k = rng.choice(bk[nid])

        def mu(m, k=k):
            for x in subtree(bk, k):
                del m[x]
        tree_mut("T3 delete child", (nid, k), mu, 1)
    # T4 non-empty box marked pruned (leaf or internal; subtree removed)
    cand = [x for x in sampled_ids if base[x][1] not in ("PS", "PB")]
    for nid in rng.sample(cand, min(40, len(cand))):
        def mu(m, nid=nid):
            for x in subtree(bk, nid)[1:]:
                del m[x]
            m[nid][1] = rng.choice(["PB", "PS"])
            m[nid][2] = [0, 0, 0, 0]
        e = XE.empty(base[nid][3])
        tree_mut("T4 prune non-empty" + (" (box empty!)" if e else ""), (nid, base[nid][1]), mu, 1, invalid=not e)
    # T5 cap lowered below a legal step: minimal valid cap c0 (own test), set cap = c0 - 1 (if that is invalid)
    for act, pos in (("DQ", 0), ("DL", 0), ("PE", 1), ("BI", 3)):
        L = pick(act)
        for nid in rng.sample(L, min(12, len(L))):
            box = base[nid][3]
            c0 = next(c for c in range(1, W + 1) if XE.cap_ok(box, c))
            if c0 - 1 < 1:
                continue

            def mu(m, nid=nid, c0=c0, pos=pos):
                m[nid][2][pos] = c0 - 1
                if m[nid][1] == "PE" and m[nid][2][0] >= c0 - 1:
                    return False
                # keep the peel children consistent with the lowered cap (top child truncated)
                if m[nid][1] == "PE":
                    for k in bk.get(nid, []):
                        lo, hi = m[k][3][4][-1]
                        if hi > c0 - 1:
                            if lo > c0 - 1:
                                return False
                            m[k][3][4][-1] = (lo, c0 - 1)
            tree_mut("T5 cap below legal (%s)" % act, (nid, c0), mu, 1)
    # T6a leaf that fails the conditional trigger relabelled as conditional (c = hi_1 or cap)
    leaves = pick("DQ") + pick("DL")
    nt = 0
    for nid in rng.sample(leaves, len(leaves)):
        if nt >= 25:
            break
        par, act, ex, box = base[nid]
        lo, hi = XE.closure(box[4])
        c = hi[0] if hi else ex[0]
        if box[1] <= 896 and 10000 * c * c <= 1156 * box[0] * W:
            continue
        nt += 1

        def mu(m, nid=nid, c=c):
            m[nid][1] = "CF"
            m[nid][2] = [c, m[nid][2][0], 0, 0]
        tree_mut("T6a non-trigger leaf as conditional", (nid, box[1], c), mu, 1)
    # T6b conditional leaf whose c no longer bounds s_1 (c lowered by 1..8; trigger still holds)
    cfs = pick("CF")
    for nid in rng.sample(cfs, min(25, len(cfs))):
        par, act, ex, box = base[nid]
        dc = rng.randint(1, 8)
        if ex[0] - dc < 1:
            continue
        lo, hi = XE.closure(box[4])
        # invalid iff c - dc does not bound s_1 (own test)
        okc = (ex[0] - dc >= hi[0]) if hi else XE.cap_ok(box, ex[0] - dc)

        def mu(m, nid=nid, dc=dc):
            m[nid][2][0] -= dc
        tree_mut("T6b conditional c lowered", (nid, dc), mu, 1, invalid=not okc)
    # T6c conditional leaf with v interval pushed above 7/2 or v_lo lowered (box changed; parent tiling broken too)
    for nid in rng.sample(cfs, min(10, len(cfs))):
        def mu(m, nid=nid):
            m[nid][3][0] -= 16
        vl2 = base[nid][3][0] - 16
        trig = 10000 * base[nid][2][0] ** 2 <= 1156 * vl2 * W
        tree_mut("T6c conditional v_lo lowered by 16" + ("" if not trig else " (trigger still holds: valid)"), (nid,), mu, 1,
                 invalid=not trig)
    # T7 root deleted / root shifted
    for r in rng.sample(roots, 5):
        def mu(m, r=r):
            if r in sample:
                for x in subtree(kids, r):
                    del m[x]
            else:
                del m[r]
        tree_mut("T7 delete root", (r,), mu, 1)
    # T8 peel child whose prefix intervals no longer contain the parent (prefix narrowed by 1)
    for nid in rng.sample(pes, min(15, len(pes))):
        par, act, ex, box = base[nid]
        if not box[4]:
            continue
        k = rng.choice(bk[nid])

        def mu(m, k=k):
            lo, hi = m[k][3][4][0]
            if lo + 1 > hi:
                return False
            m[k][3][4][0] = (lo + 1, hi)
        tree_mut("T8 peel child prefix narrowed", (nid, k), mu, 1)

    # ------------------------------------------------ certificate mutants (single leaves)
    cert_nodes = [x for x in sampled_ids if base[x][1] in ("DQ", "DL") or (base[x][1] == "PE" and base[x][2][0] > 0)]

    def leaf_mut(cls, nid, n, fs2):
        tr, why = truth_leaf(n, fs2, nid)
        v = (run_ga_leaf(nid, n, fs2), run_gb_leaf(nid, n, fs2), "valid" if tr else "INVALID:" + why)
        record(cls, (nid,), v, invalid=not tr)

    # baseline leaves
    base_leaf = 0
    for nid in rng.sample(cert_nodes, min(20, len(cert_nodes))):
        n = base[nid]
        tr, why = truth_leaf(n, fs, nid)
        a, b = run_ga_leaf(nid, n, fs), run_gb_leaf(nid, n, fs)
        if not (tr and a == "accept" and b == "accept"):
            print("BASELINE LEAF PROBLEM", nid, tr, why, a, b)
        base_leaf += 1
    print("baseline leaves checked:", base_leaf)
    # C1 quadratic multiplier changed
    qs = [x for x in cert_nodes if base[x][1] == "DQ"]
    for nid in rng.sample(qs, min(30, len(qs))):
        n = copy.deepcopy(base[nid])
        delta = rng.choice([-1, -10, -10 ** 3, -10 ** 6, 1, 10 ** 6, 10 ** 9])
        n[2][2] = n[2][2] + delta
        leaf_mut("C1 quadratic t %+d" % delta, nid, n, fs)
    # C2 one F value changed by 1..1e6 units
    pls = [x for x in cert_nodes if base[x][1] == "DL" or base[x][1] == "PE"]
    for nid in rng.sample(pls, min(60, len(pls))):
        n = copy.deepcopy(base[nid])
        key = nid if n[1] == "DL" else -nid
        fr = list(fs[key])
        F = list(fr[5])
        i = rng.randint(1, len(F) - 1)
        delta = rng.choice([1, -1, 10, -10, 1000, -1000, 10 ** 6, -10 ** 6])
        F[i] += delta
        fr[5] = F
        fs2 = dict(fs)
        fs2[key] = tuple(fr)
        leaf_mut("C2 F[i] %+d" % delta, nid, n, fs2)
    # C3 leaf box enlarged (v_hi + 1..16, or last interval upper end + 1..8 / lower end - 1..8)
    for nid in rng.sample(cert_nodes, min(40, len(cert_nodes))):
        n = copy.deepcopy(base[nid])
        box = n[3]
        how = rng.randint(0, 2)
        if how == 0 or not box[4]:
            box[1] += rng.randint(1, 16)
            cls = "C3 v_hi raised"
        elif how == 1:
            lo, hi = box[4][-1]
            box[4][-1] = (max(0, lo - rng.randint(1, 8)), hi)
            cls = "C3 last lower end lowered"
        else:
            lo, hi = box[4][0]
            box[4][0] = (lo, min(W, hi + rng.randint(1, 8)))
            cls = "C3 first upper end raised"
        leaf_mut(cls, nid, n, fs)
    # C4 certificate swapped with another leaf of the same kind (params and F)
    for nid in rng.sample(cert_nodes, min(40, len(cert_nodes))):
        n = copy.deepcopy(base[nid])
        same = [x for x in cert_nodes if base[x][1] == n[1] and x != nid]
        o = rng.choice(same)
        fs2 = dict(fs)
        if n[1] in ("DQ", "DL"):
            n[2][1], n[2][2] = base[o][2][1], base[o][2][2]
            if n[1] == "DL":
                fs2[nid] = fs[o]
        else:
            n[2][2], n[2][3] = base[o][2][2], base[o][2][3]
            if n[2][2] // 100 == 2:
                fs2[-nid] = fs[-o]
        leaf_mut("C4 swapped certificate", nid, n, fs2)
    # C5 J changed (8/16/32) keeping t / F
    for nid in rng.sample(cert_nodes, min(15, len(cert_nodes))):
        n = copy.deepcopy(base[nid])
        if n[1] in ("DQ", "DL"):
            n[2][1] = rng.choice([j for j in (8, 16, 32) if j != n[2][1]])
        else:
            J = n[2][2] % 100
            n[2][2] = n[2][2] // 100 * 100 + rng.choice([j for j in (8, 16, 32) if j != J])
        leaf_mut("C5 J changed", nid, n, fs)
    # C6 F record deleted (the 'nof' / missing-row path)
    for nid in rng.sample(pls, min(5, len(pls))):
        n = copy.deepcopy(base[nid])
        fs2 = dict(fs)
        fs2.pop(nid if n[1] == "DL" else -nid, None)
        leaf_mut("C6 F record deleted", nid, n, fs2)

    # ------------------------------------------------ report
    tot = len(results)
    inv = [x for x in results if x[3]]
    print("mutants:", tot, "invalid by ground truth:", len(inv))
    cls = {}
    for c, d, v, invalid in results:
        key = c.split(" (")[0] if c.startswith("T5") else c.split(" %")[0] if c.startswith("C") else c
        s = cls.setdefault(key, [0, 0, 0, 0, 0])
        s[0] += 1
        s[1] += invalid
        s[2] += invalid and v[0] == "accept"
        s[3] += invalid and v[1] == "accept"
        s[4] += invalid and len(v) > 2 and v[2] == "accept"
    print("class: total, invalid, accepted-by-G1a, accepted-by-G1b, accepted-by-XV(tree only)")
    for k, s in sorted(cls.items()):
        print("  %-45s %s" % (k, s))
    print("SURVIVORS (invalid mutant accepted by some checker):")
    for c, d, v, invalid in results:
        if invalid and ("accept" in v[:2] or v[2] == "accept"):
            print("  ", c, d, v)
    print("VALID mutants (not counted as holes):")
    for c, d, v, invalid in results:
        if not invalid:
            print("  ", c, d, v)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
