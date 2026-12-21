"""Exact scans for the mixture certificates (falsification + coverage beyond P++).

usage:
  python3 -m src.mix_scan ident                 # mixture representation identity on lattice-unimodal laws
  python3 -m src.mix_scan k1 CMAX               # k1(c) = least k with c e + B_k lattice-unimodal (and for all k' in [k, k+40])
  python3 -m src.mix_scan fam3 KMAX kMAX        # (K1,K2,K3,1^k), K1>=K2>=K3>=2
  python3 -m src.mix_scan famc KMAX cMAX jMAX kMAX   # (K1,K2,c^j,1^k)
"""
import sys
from fractions import Fraction as F
from src import poly, mix_core, mix_cert


def ident():
    """For lattice-unimodal symmetric laws: 2P(U>t) == sum_m w_m (1 - l(t)/W_m)_+ exactly, all t on a half-grid."""
    tests = [[1] * k for k in range(1, 12)] + [[3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [2, 1, 1, 1], [2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
    n = 0
    for ws in tests:
        if not mix_cert.lattice_unimodal_law(ws):
            print("skip (not unimodal)", ws)
            continue
        d = mix_core.law(ws)
        tot = sum(d.values())
        r0, delta = mix_cert.lattice_info(ws)
        pos = sorted(s for s in d if s >= 0)
        # mixture weights: for support point m >= 0, U_m uniform on {-m, -m+delta, ..., m}; W = m + delta/2
        wts = {}
        for m in pos:
            nxt = d.get(m + delta, 0)
            npts = (2 * m) // delta + 1
            wts[m] = F(npts * (d[m] - nxt), tot)
        assert sum(wts.values()) == 1, ws
        assert min(wts.values()) >= 0
        top = max(pos)
        t2 = 0
        while t2 <= 2 * top + 2:
            t = F(t2, 2)
            lhs = F(2 * sum(c for s, c in d.items() if s > t), tot)
            g = (t.numerator // t.denominator)
            g = g - ((g - r0) % delta)
            l = F(g) + F(delta, 2)
            rhs = sum(w * max(F(0), 1 - l / (m + F(delta, 2))) for m, w in wts.items())
            assert lhs == rhs, (ws, t, lhs, rhs)
            n += 1
            t2 += 1
        # second moment of W
        Q = sum(w * w for w in ws)
        EW2 = sum(w * (m + F(delta, 2)) ** 2 for m, w in wts.items())
        assert EW2 == 3 * Q + F(delta * delta, 4), (ws, EW2)
    print("ident: %d (law, t) checks, all equal; E W^2 = 3Q + delta^2/4 on all" % n)


def k1(cmax):
    for c in range(2, cmax + 1):
        k = 0
        while True:
            if mix_cert.lattice_unimodal_law([c] + [1] * k) and all(
                    mix_cert.lattice_unimodal_law([c] + [1] * kk) for kk in range(k, k + 41)):
                break
            k += 1
        print("c=%d k1=%d  k1/c^2=%.4f" % (c, k, k / c / c))


def run_vec(v, stats, show):
    s, i, tot = poly.hit_counts(v)
    pr = F(s, tot)
    mu = mix_cert.mixture_U(v)
    mp = mix_cert.mixture_P(v)
    pp = mix_cert.in_Ppp(v)
    unc = [p for p in pp if p != "P8(cond)"]
    cert = (mu is not None and mu != "Q=0") or mp is not None
    stats["n"] += 1
    if cert:
        stats["cert"] += 1
        if pr > F(1, 8):
            print("VIOLATION", v, pr)
            stats["viol"] += 1
        slack = F(1, 8) - pr
        if not unc:
            stats["new"] += 1
            if not pp:
                stats["new_even_P8"] += 1
            if len(show) < 40:
                show.append((v, "U" if mu not in (None, "Q=0") else "P", float(8 * slack), pp))
    else:
        if not unc and not pp:
            stats["uncov"] += 1
            if len(stats["unc_ex"]) < 15:
                stats["unc_ex"].append((v, float(1 - 8 * pr)))


def fam3(KMAX, kMAX):
    stats = {"n": 0, "cert": 0, "viol": 0, "new": 0, "new_even_P8": 0, "uncov": 0, "unc_ex": []}
    show = []
    for K1 in range(2, KMAX + 1):
        for K2 in range(2, K1 + 1):
            for K3 in range(2, K2 + 1):
                for k in range(0, kMAX + 1):
                    run_vec([K1, K2, K3] + [1] * k, stats, show)
    report(stats, show)


def famc(KMAX, cMAX, jMAX, kMAX):
    stats = {"n": 0, "cert": 0, "viol": 0, "new": 0, "new_even_P8": 0, "uncov": 0, "unc_ex": []}
    show = []
    for K1 in range(2, KMAX + 1):
        for K2 in range(2, K1 + 1):
            for c in range(2, min(cMAX, K2) + 1):
                for j in range(2, jMAX + 1):
                    for k in range(0, kMAX + 1):
                        run_vec([K1, K2] + [c] * j + [1] * k, stats, show)
    report(stats, show)


def report(stats, show):
    unc_ex = stats.pop("unc_ex")
    print(stats)
    print("examples newly covered (vector, mode, 1-8Pr, P++ parts):")
    for x in show:
        print("  ", x[0][:3], "+ %d more" % (len(x[0]) - 3), "tail", sorted(set(x[0][2:])), "len", len(x[0]), x[1], "%.5f" % x[2], x[3])
    print("examples uncovered by mixture and by all of P1..P9:")
    for v, sl in unc_ex:
        print("  ", v[:4], "len", len(v), "slack %.5f" % sl)


def main():
    cmd = sys.argv[1]
    if cmd == "ident":
        ident()
    elif cmd == "k1":
        k1(int(sys.argv[2]))
    elif cmd == "fam3":
        fam3(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "famc":
        famc(*(int(a) for a in sys.argv[2:6]))


if __name__ == "__main__":
    main()
