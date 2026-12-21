"""Auditor XV: compare the G1a and G1b dumps of the n = 0 tree, and convert between their formats.

    python3 -m src.r5XV_cmp cmp   <g1a_dump1> <g1b_tree_all>
    python3 -m src.r5XV_cmp b2a   <g1b_tree_all> <out_g1a_format>     # G1b dump -> G1a format (H rows from G1b's scorer)
    python3 -m src.r5XV_cmp a2b   <g1a_dump1> <out_g1b_format>        # G1a dump -> G1b format

Normalised record per node (G1a id = G1b id - 1; root parent -1 <-> 0):
  parent, raw box (v, d, r), kind in P1 P2 C AQ AL B S, kind-specific parameters, hash of the F row.
Nothing here decides validity; it only compares/converts.
"""
import hashlib
import sys


def h_row(xs):
    return hashlib.sha256(" ".join(map(str, xs)).encode()).hexdigest()[:16]


def parse_a(path):
    """G1a format. Returns dict id -> record."""
    R = {}
    for line in open(path):
        t = line.split()
        k = t[0]
        if k == "N":
            nid, par, m = int(t[1]), int(t[2]), int(t[3])
            rr = list(map(int, t[8:]))
            R[nid] = dict(par=par, box=(int(t[4]), int(t[5]), int(t[6]), int(t[7]),
                                        tuple((rr[2 * i], rr[2 * i + 1]) for i in range(m))))
            continue
        n = R[int(t[1])]
        if k == "P":
            n["kind"] = "P%s" % t[2]
        elif k == "X":
            n["X"] = tuple(map(int, t[2:]))
        elif k == "C":
            n["kind"] = "C"
            n["c"] = int(t[2])
        elif k in "QL":
            n["cert"] = (k,) + tuple(map(int, t[2:]))
        elif k == "F":
            n["F"] = h_row(map(int, t[2:]))
        elif k == "H":
            n["H"] = h_row(map(int, t[2:]))
        elif k == "A":
            n["kind"] = "A" + n["cert"][0]
        elif k == "B":
            n["kind"] = "B"
            w = int(t[2])
            n["which"] = {-2: "v", -1: "d"}.get(w, w)
            n["t"] = int(t[3])
        elif k == "S":
            n["kind"] = "S"
            n["t"], n["pcap"] = int(t[2]), int(t[3])
    return R


def norm_a(n):
    k = n["kind"]
    out = [n["par"], n["box"], k]
    if k == "C":
        out += [n["c"], n["X"][0]]
    elif k in ("AQ", "AL"):
        c = n["cert"]
        out += [n["X"][0], c[2], c[6], n["X"][1]]          # cap, J, t|z, V
        if k == "AL":
            out += [n.get("F")]
    elif k == "B":
        out += [n["which"], n["t"]]
    elif k == "S":
        out += [n["t"], n["pcap"]]
        if n["t"]:
            c = n["cert"]
            out += [{"Q": 1, "L": 2}[c[0]] * 100 + c[2], c[6]]
            if c[0] == "L":
                out += [n.get("F")]
        else:
            out += [0, 0]
    return tuple(out)


def iter_b(path):
    """G1b format, streaming: yields ('N', id, par, act, ex, box) and ('F', fid, J, N, M, B, cap, F)."""
    for line in open(path):
        if line[0] == "N":
            left, right = line.split("|")
            a = left.split()
            b = list(map(int, right.split()))
            m = b[4]
            yield ("N", int(a[1]), int(a[2]), a[3], tuple(map(int, a[4:8])),
                   (b[0], b[1], b[2], b[3], tuple((b[5 + 2 * i], b[6 + 2 * i]) for i in range(m))))
        elif line[0] == "F":
            a = line.split()
            yield ("F", int(a[1]), int(a[2]), int(a[3]), int(a[4]), int(a[5]), int(a[6]), list(map(int, a[7:])))


def parse_b(path):
    R = {}
    Fs = {}
    for rec in iter_b(path):
        if rec[0] == "N":
            _, nid, par, act, ex, box = rec
            R[nid - 1] = dict(par=par - 1, act=act, ex=ex, box=box)
        else:
            _, fid, J, N, M, B, cap, F = rec
            Fs[fid] = (J, N, M, B, cap, h_row(F))
    return R, Fs


def norm_b(nid, n, Fs):
    act, ex = n["act"], n["ex"]
    kind = {"PS": "P1", "PB": "P2", "CF": "C", "DQ": "AQ", "DL": "AL", "BI": "B", "PE": "S"}[act]
    out = [n["par"], n["box"], kind]
    if kind == "C":
        out += [ex[0], ex[1]]
    elif kind in ("AQ", "AL"):
        out += [ex[0], ex[1], ex[2], ex[3]]
        if kind == "AL":
            f = Fs.get(nid + 1)
            out += [f[5] if f else None]
    elif kind == "B":
        out += [{-1: "v", -2: "d"}.get(ex[0], ex[0]), ex[1]]
    elif kind == "S":
        out += [ex[0], ex[1], ex[2], ex[3]]
        if ex[0] and ex[2] // 100 == 2:
            f = Fs.get(-(nid + 1))
            out += [f[5] if f else None]
    return tuple(out)


def cmd_cmp(pa, pb):
    A = parse_a(pa)
    B, Fs = parse_b(pb)
    print("nodes: G1a", len(A), "G1b", len(B), "G1b F records", len(Fs))
    ka, kb = set(A), set(B)
    print("ids only in G1a:", len(ka - kb), "only in G1b:", len(kb - ka))
    diff = 0
    kinds = {}
    for i in sorted(ka & kb):
        x, y = norm_a(A[i]), norm_b(i, B[i], Fs)
        kinds[x[2]] = kinds.get(x[2], 0) + 1
        if x != y:
            diff += 1
            if diff <= 20:
                print("DIFF", i, x, y)
    # F parameters of G1b records vs G1a certificate lines
    pdiff = 0
    for fid, (J, N, M, Bv, cap, _) in Fs.items():
        n = A[abs(fid) - 1]
        c = n["cert"]
        if (c[2], c[3], c[4], c[5], c[1]) != (J, N, M, Bv, cap):
            pdiff += 1
            if pdiff <= 10:
                print("FPARAM DIFF", fid, c, (J, N, M, Bv, cap))
    nF_a = sum(1 for n in A.values() if "F" in n)
    print("kinds:", sorted(kinds.items()))
    print("F rows: G1a", nF_a, "G1b", len(Fs), "; F-parameter (J,N,M,B,cap) mismatches:", pdiff)
    print("normalised node records differing:", diff)
    print("CMP", "IDENTICAL" if diff == 0 and pdiff == 0 and ka == kb else "DIFFERENT")


def cmd_b2a(pb, out):
    """G1b -> G1a format. G1b does not dump thresholds T, the variance V of internal nodes, or H rows.
    These are FILLED from the text formulas (G1a's own text_bounds) and H from G1b's scorer my_H, so the G1a
    equality tests T == text and H == own scorer become a cross-check of the two scorers / of nothing (T)."""
    from src import r4G1a_check as A
    from src import r4G1b_check as Bc
    nodes = {}
    Fs = {}
    order = []
    for rec in iter_b(pb):
        if rec[0] == "N":
            nodes[rec[1]] = rec
            order.append(rec[1])
        else:
            Fs[rec[1]] = rec[2:]
    fo = open(out, "w")

    def X_line(i, box, cap):
        r, emp = A.normalise(list(box[4]))
        tb = A.text_bounds((box[0], box[1]), (box[2], box[3]), r)
        T = tb["T"]
        fo.write("X %d %d %d %d %d %d %d\n" % (i, cap, tb["Veff"], T[0], T[1], T[2], T[3]))
        return r, tb

    def cert_lines(i, box, cap, kind, J, tval, frec):
        mb = Bc.my_bounds(box)
        N, M, Bv = Bc.cert_params(mb, cap, J)
        if kind == 1:
            fo.write("Q %d %d %d %d %d %d %d\n" % (i, cap, J, N, M, Bv, tval))
        else:
            fJ, fN, fM, fB, fcap, F = frec
            fo.write("L %d %d %d %d %d %d %d\n" % (i, fcap, fJ, fN, fM, fB, tval))
            fo.write("F %d %s\n" % (i, " ".join(map(str, F))))
            H = Bc.my_H(mb, fJ, fN)
            fo.write("H %d %s\n" % (i, " ".join(map(str, H))))

    for nid in order:
        _, _, par, act, ex, box = nodes[nid]
        i = nid - 1
        m = len(box[4])
        fo.write("N %d %d %d %d %d %d %d%s\n" % (i, par - 1, m, box[0], box[1], box[2], box[3],
                                               "".join(" %d %d" % x for x in box[4])))
        if act == "PS":
            fo.write("P %d 1\n" % i)
        elif act == "PB":
            fo.write("P %d 2\n" % i)
        elif act == "CF":
            X_line(i, box, ex[1])
            fo.write("C %d %d\n" % (i, ex[0]))
        elif act in ("DQ", "DL"):
            X_line(i, box, ex[0])
            cert_lines(i, box, ex[0], 1 if act == "DQ" else 2, ex[1], ex[2], Fs.get(nid))
            fo.write("A %d\n" % i)
        elif act == "BI":
            X_line(i, box, ex[3])
            fo.write("B %d %d %d\n" % (i, {-1: -2, -2: -1}.get(ex[0], ex[0]), ex[1]))
        elif act == "PE":
            X_line(i, box, ex[1])
            if ex[0]:
                cert_lines(i, box, ex[0], ex[2] // 100, ex[2] % 100, ex[3], Fs.get(-nid))
            fo.write("S %d %d %d\n" % (i, ex[0], ex[1]))
    fo.close()
    print("written", out, "nodes", len(order))


def cmd_a2b(pa, out):
    """G1a -> G1b format (complete: every field G1b's checker reads is present in G1a's dump)."""
    fo = open(out, "w")
    cur = {}
    lines = {}

    def boxstr(n):
        b = n["box"]
        return " | %d %d %d %d %d%s" % (b[0], b[1], b[2], b[3], len(b[4]), "".join(" %d %d" % x for x in b[4]))

    for line in open(pa):
        t = line.split()
        k = t[0]
        if k == "N":
            nid, par, m = int(t[1]), int(t[2]), int(t[3])
            rr = list(map(int, t[8:]))
            cur[nid] = dict(par=par, box=(int(t[4]), int(t[5]), int(t[6]), int(t[7]),
                                          tuple((rr[2 * i], rr[2 * i + 1]) for i in range(m))))
            continue
        nid = int(t[1])
        n = cur[nid]
        g = nid + 1
        gp = n["par"] + 1
        if k == "P":
            fo.write("N %d %d %s 0 0 0 0%s\n" % (g, gp, "PS" if t[2] == "1" else "PB", boxstr(n)))
            del cur[nid]
        elif k == "X":
            n["X"] = list(map(int, t[2:]))
        elif k == "C":
            fo.write("N %d %d CF %d %d 0 0%s\n" % (g, gp, int(t[2]), n["X"][0], boxstr(n)))
            del cur[nid]
        elif k in "QL":
            n["cert"] = [k] + list(map(int, t[2:]))
        elif k == "F":
            n["F"] = t[2:]
        elif k == "H":
            pass
        elif k == "A":
            c = n["cert"]
            fo.write("N %d %d %s %d %d %d %d%s\n" % (g, gp, "DQ" if c[0] == "Q" else "DL", n["X"][0], c[2], c[6], n["X"][1], boxstr(n)))
            if c[0] == "L":
                fo.write("F %d %d %d %d %d %d %s\n" % (g, c[2], c[3], c[4], c[5], c[1], " ".join(n["F"])))
            del cur[nid]
        elif k == "B":
            w = int(t[2])
            fo.write("N %d %d BI %d %d %d %d%s\n" % (g, gp, {-2: -1, -1: -2}.get(w, w), int(t[3]), 0, n["X"][0], boxstr(n)))
        elif k == "S":
            ts, pcap = int(t[2]), int(t[3])
            if ts:
                c = n["cert"]
                kj = {"Q": 1, "L": 2}[c[0]] * 100 + c[2]
                fo.write("N %d %d PE %d %d %d %d%s\n" % (g, gp, ts, pcap, kj, c[6], boxstr(n)))
                if c[0] == "L":
                    fo.write("F %d %d %d %d %d %d %s\n" % (-g, c[2], c[3], c[4], c[5], c[1], " ".join(n["F"])))
            else:
                fo.write("N %d %d PE 0 %d 0 0%s\n" % (g, gp, pcap, boxstr(n)))
    fo.close()
    print("written", out)


if __name__ == "__main__":
    {"cmp": cmd_cmp, "b2a": cmd_b2a, "a2b": cmd_a2b}[sys.argv[1]](*sys.argv[2:])
