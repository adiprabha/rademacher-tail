"""Phase 5 task 2: add coupled-tail rows to the lp2 mesh LPs (one peel LP2, two peels LP3).

    python3 -m src.lp3_coupled [--cells fail|notrun|all] [--budget SECONDS] [--two]

New row families (law nu of s = |R'| (LP2) or t = |R''| (LP3); v = vhi >= E s^2):
  KK17[r]  (Keller-Klein Lemma 3.2 (17), all mesh knots c in [0,r], d in [r, t_N], scale r):
           sum_d (d_i^2-d_{i-1}^2) nu[d_i,oo) - sum_c (r^2-c_i^2) nu<c_i,c_{i+1}>' <= v - r^2
           (nu<.,.>' : half mass at mesh-point endpoints, FULL mass at 0;  = 2x the P-form)
  KK18[r]  same with sum_{i>=1} (d_i^2 - r^2) nu<d_i,d_{i+1}>' (d_{m+1} = oo).
  BD2      sum_k (b_k^2-b_{k-1}^2) nu[b_k,oo) <= v,  levels = all mesh points (Lemma 2.1, s=2)
  BDsum    sum_{k>=1} nu{s^2 >= k v} <= 1             (B-D p.3 sum form, scale v)
  BD4      levels = mesh points, s = 4:  <= 3 v^2
  M6, M8   E s^6 <= 15 v^3, E s^8 <= 105 v^4 (even Gaussian-dominated moments; = (i) at p=6,8)
Each row holds for the TRUE atom masses of every residual in the cell (memos/route_coupled.md).
Reports, per cell: baseline value (logs/lp2_cells.json or recomputed), value with KK+BD rows,
value with KK+BD+M rows; exact verification (lp2_core.LP2.verify) + real-residual check
(lp2_cert.check_hits) for any certificate.
"""
import argparse
import json
import time
from fractions import Fraction as Fr

from src.lp2_core import LP2, Row, HALF
from src.lp2_peel2 import LP3
from src.lp2_cert import check_hits, params


def coupled_rows(L, vhi, fams):
    M = L.mesh
    t, N, nat = M.t, M.N, M.nat
    tN = t[N]
    rows = []

    def idx_point(k):
        return 2 * k

    def lhs_coef(r_k):
        """dense coefs of LHS_nu = sum_{i<r_k} (r^2 - t_i^2) nu<t_i,t_{i+1}>'  (knots = mesh pts)."""
        r2 = t[r_k] ** 2
        co = {}
        for i in range(r_k):
            w = r2 - t[i] ** 2
            # segment <t_i, t_{i+1}>: left endpoint (half, or full at 0), gap atom full, right half
            co[2 * i] = co.get(2 * i, 0) + (w if i == 0 else HALF * w)
            co[2 * i + 1] = co.get(2 * i + 1, 0) + w
            co[2 * i + 2] = co.get(2 * i + 2, 0) + HALF * w
        return co

    def tail17(r_k):
        """coefs of sum_{d_i} (d_i^2-d_{i-1}^2) nu[d_i,oo), d = t_{r_k}..t_N: atom j gets
        (largest d_i <= atom)^2 - r^2 (constant on each atom)."""
        r2 = t[r_k] ** 2
        co = {}
        for j in range(2 * r_k, nat):
            lo, _ = M.bounds(j)
            co[j] = lo * lo - r2
        return co

    def tail18(r_k):
        r2 = t[r_k] ** 2
        co = {}
        for i in range(r_k, N):  # segments <t_i, t_{i+1}>, coefficient t_i^2 - r^2
            w = t[i] ** 2 - r2
            co[2 * i] = co.get(2 * i, 0) + HALF * w
            co[2 * i + 1] = co.get(2 * i + 1, 0) + w
            co[2 * i + 2] = co.get(2 * i + 2, 0) + HALF * w
        w = tN ** 2 - r2  # <t_N, oo>
        co[2 * N] = co.get(2 * N, 0) + HALF * w
        co[nat - 1] = co.get(nat - 1, 0) + w
        return co

    if "K" in fams:
        rks = [k for k in range(1, N) if t[k] ** 2 <= 4 * vhi and t[k] ** 2 >= vhi / 16]
        for rk in rks:
            lc = lhs_coef(rk)
            for name, tc in (("KK17", tail17(rk)), ("KK18", tail18(rk))):
                co = dict(tc)
                for j, c in lc.items():
                    co[j] = co.get(j, 0) - c
                co = {j: Fr(c) for j, c in co.items() if c}
                rows.append(Row(f"{name} r={t[rk]}", vhi - t[rk] ** 2, dense=co))
    if "B" in fams:
        co2, co4, cs = {}, {}, {}
        for j in range(nat):
            lo, _ = M.bounds(j)
            co2[j] = lo * lo
            co4[j] = lo ** 4
            q = lo * lo / vhi  # inf over atom of floor(s^2/v) = floor(lo^2/v)
            fl = q.numerator // q.denominator
            if fl:
                cs[j] = Fr(fl)
        rows.append(Row("BD2", vhi, dense={j: c for j, c in co2.items() if c}))
        rows.append(Row("BD4", 3 * vhi * vhi, dense={j: c for j, c in co4.items() if c}))
        if cs:
            rows.append(Row("BDsum", 1, dense=cs))
    if "M" in fams:
        c6, c8 = {}, {}
        for j in range(nat - 1):
            lo, _ = M.bounds(j)
            if lo:
                c6[j], c8[j] = lo ** 6, lo ** 8
        rows.append(Row("M6", 15 * vhi ** 3, dense=c6, b4=tN ** 2))
        rows.append(Row("M8", 105 * vhi ** 4, dense=c8, b4=tN ** 4))
    return rows


def run_lp(L, extra, certs, tag):
    L.rows = list(L.rows) + extra
    sol, rows, hist = L.run(maxit=40, top=40)
    if sol is None:
        return None, None
    val = hist[-1]
    if val > -1e-6:
        return val, None
    _, xv, y, _ = sol
    rows = rows[:len(y)]
    bound, ys = L.verify(rows, y)
    if bound is None or bound > 0:
        return val, None
    peel = 2 if isinstance(L, LP3) else 1
    nh = check_hits(L, rows, ys, bound, peel)
    used = sorted({r.name.split()[0] for r, q in ys if q > 0})
    certs.append({"tag": tag, "bound": str(bound), "hits": nh, "families": used,
                  "duals": [[r.name, str(q)] for r, q in ys]})
    return val, {"bound": str(bound), "hits": nh, "families": used}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", default="fail")
    ap.add_argument("--budget", type=float, default=900)
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--two", action="store_true", help="also two-peel LP3 on the recorded fail piece")
    ap.add_argument("--out", default="logs/lp3_coupled.json")
    a = ap.parse_args()
    cells = json.load(open("logs/lp2_cells.json"))
    cells = cells if isinstance(cells, list) else cells["cells"]
    want = {"fail": ["fail"], "notrun": ["not-run"], "all": ["fail", "not-run"]}[a.cells]
    todo = [c for c in cells if c["status"] in want][: a.limit]
    t0 = time.time()
    out, certs = [], []
    for c in todo:
        if time.time() - t0 > a.budget:
            print("budget exhausted; remaining cells not run:", len(todo) - len(out))
            break
        x0, x1, m0, m1 = (Fr(c[k]) for k in ("x0", "x1", "mu0", "mu1"))
        d, smax = params(x1)
        rec = {"cell": [c["x0"], c["x1"], c["mu0"], c["mu1"]], "old": c["status"],
               "old_LP2VFHW": c.get("info", {}).get("LP2VFHW")}
        for fams in ("", "KB", "KBM"):
            L = LP2(x0, x1, m0, m1, d, smax, "VFHW")
            ex = coupled_rows(L, L.cell.vhi, fams) if fams else []
            v, cert = run_lp(L, ex, certs, f"LP2C {fams or 'base'} {rec['cell']}")
            rec["LP2 " + (fams or "base")] = None if v is None else round(v, 5)
            if cert:
                rec["cert " + (fams or "base")] = cert
        if a.two and "fail_piece" in c.get("info", {}):
            n0, n1 = (Fr(s) for s in c["info"]["fail_piece"].strip("[]").split(","))
            for fams in ("", "KBM"):
                L = LP3(x0, x1, m0, m1, n0, n1, d, smax, "VFHW")
                if L.empty:
                    continue
                ex = coupled_rows(L, L.vhi, fams) if fams else []
                v, cert = run_lp(L, ex, certs, f"LP3C {fams or 'base'} {rec['cell']} nu[{n0},{n1}]")
                rec[f"LP3 [{n0},{n1}] " + (fams or "base")] = None if v is None else round(v, 5)
                if cert:
                    rec[f"cert3 {fams or 'base'}"] = cert
        out.append(rec)
        print(json.dumps(rec), flush=True)
    json.dump({"cells": out, "certs": certs}, open(a.out, "w"))
    gain = [r for r in out if r.get("LP2 KBM") is not None and r.get("LP2 base") is not None
            and r["LP2 KBM"] < r["LP2 base"] - 1e-4]
    print(f"cells run {len(out)}; certified base {sum('cert base' in r for r in out)}, "
          f"KB {sum('cert KB' in r for r in out)}, KBM {sum('cert KBM' in r for r in out)}; "
          f"cells where KBM lowers the LP2 value by > 1e-4: {len(gain)}")
    print(f"max decrease KB vs base: {max([r['LP2 base'] - r['LP2 KB'] for r in out if r.get('LP2 KB') is not None and r.get('LP2 base') is not None] or [0]):.3g}; "
          f"KBM vs base: {max([r['LP2 base'] - r['LP2 KBM'] for r in out if r.get('LP2 KBM') is not None and r.get('LP2 base') is not None] or [0]):.3g}")
    print(f"wall {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
