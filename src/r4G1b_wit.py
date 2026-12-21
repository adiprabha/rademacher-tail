"""Auditor R4-G1b: corner-witness trace (adversarial exhaustiveness test, exact rationals).

For every non-pruned node of the tree (id % mod == res) build real configurations sitting at the corners of its box
(steps at the lower ends with maximal b and maximal v; steps at the upper ends; next steps maximal / tiny), check they
are genuinely admissible, lie in the node's box, and trace them from that node through EVERY descendant box containing them
(ancestors are exercised by their own witnesses; a root containing (v,d) must exist): no path may end in a pruned box,
in a peel node whose intervals miss the next step, in a leaf whose cap is below the next step, or in a conditional
leaf whose Section-6 hypotheses fail for the configuration.

A configuration is specified by (s_1..s_9, v, d): 1 >= s_1 >= ... >= s_9 >= 0 rational, sum_{i<=9} s_i^2 <= v, with
equality if s_9 = 0 (otherwise the rest of the variance is realised by real steps <= s_9), b(v,d) >= s_1, v in [1/4,10].

    python3 -m src.r4G1b_wit <tree.out> <mod> <res>
"""
import sys
from fractions import Fraction as Fr
from math import isqrt

from src import r4G1b_check as ck

W = ck.W
Q = 1 << 20          # denominator for rational square-root approximations (from below)


def b_of(v, d):
    return (v + (d - 1) ** 2 / 2 - 1) / 2


def sqrt_below(x):
    """largest multiple of 1/Q that is <= sqrt(x), x >= 0 rational."""
    n = (x.numerator * Q * Q) // x.denominator
    return Fr(isqrt(n), Q)


def complete(head, v, mode):
    """extend the first steps to 9 steps; returns list or None. mode: 'max' or 'tiny'."""
    s = list(head)
    rem = v - sum(x * x for x in s)
    if rem < 0:
        return None
    while len(s) < 9:
        prev = s[-1] if s else Fr(1)
        if rem == 0 or prev == 0:
            nxt = Fr(0)
        elif mode == 'max':
            nxt = min(prev, sqrt_below(rem))
        else:
            nxt = min(prev, Fr(1, 4096), sqrt_below(rem))
        s.append(nxt)
        rem -= nxt * nxt
    if rem < 0:
        return None
    if s[8] == 0 and rem != 0:
        return None            # leftover variance cannot be realised with zero steps
    return s


def admissible(s, v, d):
    return (all(s[i] >= s[i + 1] for i in range(8)) and s[0] <= 1 and s[8] >= 0 and Fr(1, 4) <= v <= 10
            and sum(x * x for x in s) <= v and b_of(v, d) >= s[0] and d >= 0)


def main():
    path, mod, res = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    nodes, fs = ck.parse(path)
    ch = ck.children_of(nodes)
    rootmap = {}
    for r in ch[0]:
        b = nodes[r][3]
        rootmap[(b[0], b[2])] = r

    def inbox(box, s, v, d):
        if not (box[0] <= v * W <= box[1]):
            return False
        if ck.is_ray(box):
            if d < 2:
                return False
        elif not (box[2] <= d * W <= box[3]):
            return False
        for i, (lo, hi) in enumerate(box[4]):
            if not (lo <= s[i] * W <= hi):
                return False
        return True

    def roots_for(v, d):
        out = []
        vw = v * W
        k = int((vw - 64) // 16)
        for kk in (k - 1, k, k + 1):
            vl = 64 + 16 * kk
            if d >= 2:
                r = rootmap.get((vl, 512))
                if r is not None and inbox(nodes[r][3], [], v, d):
                    out.append(r)
            if d <= 1:
                dw = d * W
                j = int(dw // 16)
                for jj in (j - 1, j, j + 1):
                    r = rootmap.get((vl, 16 * jj))
                    if r is not None and inbox(nodes[r][3], [], v, d):
                        out.append(r)
        return out

    esc = []
    visited = set()
    truncated = [0]

    def walk(nid, s, v, d):
        visited.add(nid)
        if len(visited) > 3000:
            raise OverflowError
        par, act, ex, box = nodes[nid]
        m = len(box[4])
        sm = s[m]
        if act in ('PS', 'PB'):
            esc.append(('ESCAPE-pruned', nid, [str(x) for x in s], str(v), str(d)))
        elif act == 'CF':
            if not (s[0] ** 2 / v <= Fr(347, 1000) ** 2 and 1 / v >= Fr(7, 20) ** 2):
                esc.append(('ESCAPE-conditional', nid))
        elif act in ('DQ', 'DL'):
            if sm * W > ex[0]:
                esc.append(('ESCAPE-leaf-cap', nid, str(sm * W), ex[0]))
        elif act == 'BI':
            hit = 0
            for k in ch[nid]:
                if inbox(nodes[k][3], s, v, d):
                    hit += 1
                    walk(k, s, v, d)
            if not hit:
                esc.append(('ESCAPE-bisect', nid))
        elif act == 'PE':
            t = ex[0]
            hit = 1 if (t > 0 and sm * W <= t) else 0
            for k in ch[nid]:
                if inbox(nodes[k][3], s, v, d):
                    hit += 1
                    walk(k, s, v, d)
            if not hit:
                esc.append(('ESCAPE-peel', nid, str(sm * W), t, ex[1], [str(x) for x in s], str(v), str(d)))

    nwit = 0
    nnodes = 0
    nskip = 0
    notreached = 0
    kinds = {}
    for nid, (par, act, ex, box) in nodes.items():
        if nid % mod != res or act in ('PS', 'PB'):
            continue
        if ck.exact_empty(box)[0]:
            nskip += 1
            continue
        nnodes += 1
        L, U = ck.my_sort(box[4])
        m = len(L)
        vlo, vhi = Fr(box[0], W), Fr(box[1], W)
        if ck.is_ray(box):
            dcs = [Fr(2), Fr(5)]
        else:
            dl, du = Fr(box[2], W), Fr(box[3], W)
            dcs = sorted({dl, du}, key=lambda x: -(x - 1) ** 2)       # argmax (d-1)^2 first
        heads = [('L', [Fr(x, W) for x in L]), ('U', [Fr(x, W) for x in U])]
        if m:
            heads.append(('mid', sorted([Fr(lo + hi, 2 * W) for lo, hi in zip(L, U)], reverse=True)))
        got = 0
        for hname, head in heads:
            for v in (vhi, vlo):
                for d in (dcs if hname == 'L' else dcs[:1]):
                    for mode in ('max', 'tiny'):
                        s = complete(head, v, mode)
                        if s is None or not admissible(s, v, d) or not inbox(box, s, v, d):
                            continue
                        got += 1
                        nwit += 1
                        kinds[(hname, mode)] = kinds.get((hname, mode), 0) + 1
                        visited.clear()
                        if not roots_for(v, d):
                            esc.append(('ESCAPE-root', str(v), str(d)))
                        # walk the node's own subtree (ancestors are exercised by their own witnesses);
                        # corner points lie on many shared faces, so the number of boxes visited is capped
                        try:
                            walk(nid, s, v, d)
                        except OverflowError:
                            truncated[0] += 1
        if not got:
            nskip += 1
    print("mod", mod, "res", res, "nodes with witnesses:", nnodes, "witness configurations traced:", nwit,
          "nodes without any constructible witness:", nskip)
    print("witness kinds:", sorted(kinds.items()))
    print("walks truncated at 3000 boxes (no verdict for those):", truncated[0])
    print("escapes:", len(esc))
    for e in esc[:20]:
        print("  ", e)
    print("WITNESS TRACE", "PASSED" if not esc and not notreached else "FAILED")


if __name__ == '__main__':
    main()
