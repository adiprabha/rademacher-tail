"""Auditor XV: third, independent structural (exhaustiveness) checker for the n = 0 tree of zero.cpp.

Written from memos/external_round4.md Section 3 (l.98-163) only; not derived from the G1a/G1b checkers.
Reads the G1b dump format (N lines; F lines ignored):
    N id parent ACT e0 e1 e2 e3 | vl vu dl du m lo_1 hi_1 ... lo_m hi_m        (mesh units 1/W, W = 256)

    python3 -m src.r5XV_exh <dump>

Semantics. A node stands for the set S of configurations (v, d, s_1 >= s_2 >= ... >= 0, finitely many nonzero, zeros pad)
with v in [vl,vu]/W, d in [dl,du]/W (or d >= 2 for the ray entry dl = du = 2W), s_i in [lo_i,hi_i]/W (i <= m),
sum s_i^2 = v, s_1 <= 1, s_1 <= b = (v + (d-1)^2/2 - 1)/2.  The checker proves, by induction on the tree, that every
configuration of every root lies in a pruned box only if that box is empty, and otherwise ends in a CF/leaf/peel-certificate
whose hypotheses hold for it.  It verifies only STRUCTURE: emptiness, caps, tiling, conditional trigger, and that every
node needing a certificate names one (kind, J) -- the certificates themselves are verified by the leaf checkers.
All tests are integer tests.  A test is accepted only in the safe direction (containment, not equality).
"""
import sys

W = 256
RAY = (2 * W, 2 * W)


def closure(r):
    lo = [a for a, _ in r]
    hi = [b for _, b in r]
    for i in range(len(r) - 2, -1, -1):
        lo[i] = max(lo[i], lo[i + 1])
    for i in range(1, len(r)):
        hi[i] = min(hi[i], hi[i - 1])
    return lo, hi


def bmax_num(box):
    """4W * W * bmax (integer) on a finite d box; None on the ray.  b W = (2 vu W + (d W - W)^2 - 2 W^2) / (4 W)."""
    vl, vu, dl, du = box[:4]
    if (dl, du) == RAY:
        return None
    p2 = max((dl - W) ** 2, (du - W) ** 2)
    return 2 * vu * W + p2 - 2 * W * W


def empty(box):
    vl, vu, dl, du, r = box
    lo, hi = closure(r)
    if any(a > b for a, b in zip(lo, hi)):
        return "order"
    if sum(a * a for a in lo) > vu * W:                 # sum s_i^2 <= v <= vu
        return "variance"
    if lo and lo[0] > W:                                 # s_1 <= 1
        return "step>1"
    bn = bmax_num(box)
    if bn is not None:
        if bn < 0:                                       # b >= 0 impossible (b >= s_1 >= 0)
            return "b<0"
        if lo and 4 * W * lo[0] > bn:                    # s_1 <= b
            return "b<s1"
    return None


def cap_ok(box, cap):
    """cap/W >= s_{m+1} for every configuration of the box."""
    vl, vu, dl, du, r = box
    lo, hi = closure(r)
    bn = bmax_num(box)
    lin_ok = cap >= W or (bn is not None and 4 * W * cap >= bn) or any(cap >= h for h in hi)
    var = vu * W - sum(a * a for a in lo)
    var_ok = cap * cap >= max(var, 0)                    # s_{m+1}^2 <= v - sum_{i<=m} s_i^2 <= vu - sum lo^2
    return lin_ok or var_ok


def contains(outer, inner):
    return outer[0] <= inner[0] and inner[1] <= outer[1]


def covers(ivs, a, b):
    """closed intervals ivs cover [a,b] (reals)"""
    if a > b:
        return True
    ivs = sorted(ivs)
    x = a
    for lo, hi in ivs:
        if lo > x:
            return False
        x = max(x, hi)
        if x >= b:
            return True
    return x >= b


def main(path):
    nodes = {}
    kids = {}
    for line in open(path):
        if line[0] != "N":
            continue
        left, right = line.split("|")
        a = left.split()
        b = list(map(int, right.split()))
        m = b[4]
        assert len(b) == 5 + 2 * m
        box = (b[0], b[1], b[2], b[3], [(b[5 + 2 * i], b[6 + 2 * i]) for i in range(m)])
        nid, par = int(a[1]), int(a[2])
        assert nid not in nodes
        nodes[nid] = (par, a[3], list(map(int, a[4:8])), box)
        kids.setdefault(par, []).append(nid)
    bad = []
    stat = {}
    # roots: [64,2560] x ([0,256] u ray)
    roots = kids.get(0, [])
    for rid in roots:
        if nodes[rid][3][4]:
            bad.append(("root with peeled steps", rid))
    vcuts = sorted(set([64, 2560] + [nodes[r][3][0] for r in roots] + [nodes[r][3][1] for r in roots]))
    for i in range(len(vcuts) - 1):
        va, vb = vcuts[i], vcuts[i + 1]
        if vb <= 64 or va >= 2560:
            continue
        here = [nodes[r][3] for r in roots if nodes[r][3][0] <= va and vb <= nodes[r][3][1]]
        fin = [(x[2], x[3]) for x in here if (x[2], x[3]) != RAY]
        if not covers(fin, 0, W):
            bad.append(("roots: d in [0,1] not covered", va, vb))
        if not any((x[2], x[3]) == RAY for x in here):
            bad.append(("roots: ray not covered", va, vb))
    # reachability
    seen = set()
    stack = list(roots)
    while stack:
        x = stack.pop()
        if x in seen:
            bad.append(("node reached twice", x))
            continue
        seen.add(x)
        stack.extend(kids.get(x, []))
    if len(seen) != len(nodes):
        stat["unreachable"] = len(nodes) - len(seen)
    for nid, (par, act, ex, box) in nodes.items():
        stat[act] = stat.get(act, 0) + 1
        ch = kids.get(nid, [])
        vl, vu, dl, du, r = box
        m = len(r)
        if act in ("PS", "PB"):
            if ch:
                bad.append(("pruned with children", nid))
            if not empty(box):
                bad.append(("pruned box not provably empty", nid, box))
            continue
        lo, hi = closure(r)
        if act == "CF":
            c = ex[0]
            if ch:
                bad.append(("CF with children", nid))
            # c bounds the largest step s_1 of the whole residual
            if m:
                okc = c >= hi[0]
            else:
                okc = cap_ok(box, c)
            if not (okc and vu <= 7 * W // 2 and 10000 * c * c <= 1156 * vl * W):
                bad.append(("conditional trigger fails", nid, box, c))
            continue
        if act in ("DQ", "DL"):
            if ch:
                bad.append(("leaf with children", nid))
            if not cap_ok(box, ex[0]) or ex[0] < 1:
                bad.append(("leaf cap invalid", nid, box, ex[0]))
            if ex[1] not in (8, 16, 32):
                bad.append(("leaf without certificate J", nid))
            continue
        if act == "BI":
            which, t = ex[0], ex[1]
            if len(ch) != 2:
                bad.append(("bisection without two children", nid))
                continue
            cb = [nodes[k][3] for k in ch]
            # every configuration of the parent lies in one child: each child contains the parent in all coordinates
            # except the split one, and the split coordinate's two child intervals cover the parent's interval.
            if which == -1:
                pa, ia = (vl, vu), [(x[0], x[1]) for x in cb]
                others_ok = all((x[2], x[3]) == (dl, du) and len(x[4]) == m and
                                all(contains(c_, (lo[i], hi[i])) for i, c_ in enumerate(x[4])) for x in cb)
            elif which == -2:
                if (dl, du) == RAY:
                    bad.append(("bisection of the ray", nid))
                pa, ia = (dl, du), [(x[2], x[3]) for x in cb]
                others_ok = all(contains((x[0], x[1]), (vl, vu)) and len(x[4]) == m and
                                all(contains(c_, (lo[i], hi[i])) for i, c_ in enumerate(x[4])) for x in cb)
            else:
                pa = (lo[which], hi[which])
                ia = [x[4][which] for x in cb]
                others_ok = all(contains((x[0], x[1]), (vl, vu)) and (x[2], x[3]) == (dl, du) and len(x[4]) == m and
                                all(contains(c_, (lo[i], hi[i])) for i, c_ in enumerate(x[4]) if i != which) for x in cb)
            if not others_ok or not covers(ia, pa[0], pa[1]):
                bad.append(("bisection does not cover parent", nid, box, [nodes[k][3] for k in ch]))
            continue
        if act == "PE":
            t, pcap, kj = ex[0], ex[1], ex[2]
            if not cap_ok(box, pcap):
                bad.append(("peel cap invalid", nid, box, pcap))
            if t > 0 and (kj // 100 not in (1, 2) or kj % 100 not in (8, 16, 32)):
                bad.append(("peel t > 0 without a certificate", nid))
            if t < 0:
                bad.append(("negative t", nid))
            ivs = []
            for k in ch:
                x = nodes[k][3]
                if not (contains((x[0], x[1]), (vl, vu)) and (x[2], x[3]) == (dl, du) and len(x[4]) == m + 1 and
                        all(contains(x[4][i], (lo[i], hi[i])) for i in range(m))):
                    bad.append(("peel child does not contain parent", nid, k))
                ivs.append(x[4][m])
            # s_{m+1} ranges over [0, pcap]; [0, t] is covered by the certificate at cap t when t > 0
            if not covers(ivs, t, pcap) or (t == 0 and not covers(ivs, 0, pcap)):
                bad.append(("peel intervals do not cover", nid, t, pcap, sorted(ivs)))
            if not ch and t < pcap:
                bad.append(("peel without children", nid))
            continue
        bad.append(("unknown action", nid, act))
    print("nodes", len(nodes), "roots", len(roots), "reachable", len(seen), "actions", sorted(stat.items()))
    print("failures", len(bad))
    for x in bad[:15]:
        print("  BAD", x)
    print("XV-EXH", "PASSED" if not bad and len(seen) == len(nodes) else "FAILED")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
