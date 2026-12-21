"""Exact certification of condition S on (x, mu) cells with step-resolved constraints.

    python3 -m src.lp2_cert [--budget SECONDS] [--out logs/lp2_cells.json]

For each cell of the examined grid not already covered by the 303 audited cells
(logs/lp_cert_VFT.out) or by Theorem R (memos/route_reflection.md), try in order
  LP2 (one peel, law of |R'|)            cons VFHW   -> new-uncond
  LP2                                     cons VFHWT  -> new-T
  LP3 (two peels, 4 pieces of mu2 in [0,mu1]), each piece VFHW else VFHWT -> new-uncond / new-T
A cell counts only if every LP used is verified EXACTLY (rational duals, weak duality,
lp2_core.LP2.verify) and passes the inline real-residual validation (every row and the
objective chain checked on integer residuals entries<=4 length<=8 that hit the cell).
Certificates (row names + rational duals) go to logs/lp2_certs.jsonl.
"""
import argparse
import hashlib
import json
import math
import re
import time
from fractions import Fraction as Fr

from src.lp2_core import LP2
from src.lp2_peel2 import LP3
from src.lp_validate import law_abs, lists

POOL = None


def pool():
    global POOL
    if POOL is None:
        POOL = []
        for w in lists(4, 8):
            w = list(w)
            Q = sum(v * v for v in w)
            POOL.append((w, Q, w[0], law_abs(w), law_abs(w[1:]),
                         w[1] if len(w) > 1 else 0, law_abs(w[2:])))
    return POOL


def true_Eg(lawR, h, x, mu):
    A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + Fr(1, 2)); C = max(1 + 4 * mu, 2 * x)
    e = Fr(0)
    for v, p in lawR.items():
        r = Fr(v) / h
        e += p * ((r > A) + (r > B) + (r > C) - (r <= 1))
    return e


def check_hits(L, rows, ys, bound, peel):
    """exact real-residual validation of every row + objective chain. Returns #hits."""
    M = L.mesh
    tN = M.t[M.N]
    nh = 0
    for w, Q, m, lawR, law1, m2, law2 in pool():
        if peel == 2 and len(w) < 1:
            continue
        cands = set()
        for hh in (Fr(m) / L.m1, (Fr(m) / L.m0) if L.m0 > 0 else None):
            if hh is not None:
                cands.add(hh)
        lo = max(Fr(m) / L.m1, Fr(math.isqrt(int(Q * 10 ** 12 / L.x1)), 10 ** 6))
        hi = min(Fr(m) / L.m0 if L.m0 > 0 else Fr(10 ** 9), Fr(math.isqrt(int(Q * 10 ** 12 / L.x0)) + 1, 10 ** 6) if L.x0 > 0 else Fr(10 ** 9))
        if lo <= hi:
            cands |= {lo, hi, (lo + hi) / 2, (3 * lo + hi) / 4}
        for h in cands:
            if h <= 0:
                continue
            x, mu = Fr(Q) / (h * h), Fr(m) / h
            if not (L.x0 <= x <= L.x1 and L.m0 <= mu <= L.m1):
                continue
            if peel == 2:
                mu2 = Fr(m2) / h
                if not (L.n0 <= mu2 <= L.n1):
                    continue
                law = law2
            else:
                law = law1
            nh += 1
            nu = [Fr(0)] * M.nat
            s2 = s4 = Fr(0)
            for v, p in law.items():
                s = Fr(v) / h
                nu[M.pos(s)[0]] += p
                if s > tN:
                    s2 += p * s * s
                    s4 += p * s ** 4
            for r in rows:
                lhs = r.b2 * s2 + r.b4 * s4
                for i, j, c in r.ranges:
                    lhs += c * sum(nu[i:j + 1])
                for j, c in r.dense.items():
                    lhs += c * nu[j]
                assert lhs <= r.rhs, ("ROW VIOLATED", r.name, w, h, L.x0, L.m0)
            eg = true_Eg(lawR, h, x, mu)
            cnu = sum(o * p for o, p in zip(L.obj, nu))
            assert eg <= cnu <= bound <= 0, ("CHAIN", w, h, eg, cnu, bound)
    return nh


def try_lp(L, certs, tag):
    sol, rows, hist = L.run(maxit=40, top=40)
    if sol is None or hist[-1] > -1e-6:
        return None, (hist[-1] if hist else None)
    val, xv, y, _ = sol
    rows = rows[:len(y)]
    bound, ys = L.verify(rows, y)
    if bound is None or bound > 0:
        return None, val
    usedT = any(r.name.startswith("T") and q > 0 for r, q in ys)
    peel = 2 if isinstance(L, LP3) else 1
    nh = check_hits(L, rows, ys, bound, peel)
    certs.append({"tag": tag, "bound": str(bound), "T": usedT, "hits": nh,
                  "duals": [[r.name, str(q)] for r, q in ys]})
    return ("T" if usedT else "U"), val


def params(x1):
    return (Fr(1, 16), Fr(8)) if x1 <= 4 else (Fr(1, 8), Fr(14))


def cert_cell(x0, x1, m0, m1, certs, npieces=4):
    d, smax = params(x1)
    tag = f"x[{x0},{x1}] mu[{m0},{m1}]"
    info = {}
    for cons, st in (("VFHW", "new-uncond"), ("VFHWT", "new-T")):
        r, v = try_lp(LP2(x0, x1, m0, m1, d, smax, cons), certs, tag + " LP2 " + cons)
        info["LP2" + cons] = v
        if r is not None:
            return ("new-uncond" if r == "U" else "new-T"), info
    if info["LP2VFHWT"] is not None and info["LP2VFHWT"] > 0.15:
        return "fail", info
    anyT = False
    stack = [(Fr(0), m1 / 2), (m1 / 2, 3 * m1 / 4), (3 * m1 / 4, m1)]
    while stack:
        n0, n1 = stack.pop(0)
        got, best = None, None
        for cons in ("VFHW", "VFHWT"):
            L = LP3(x0, x1, m0, m1, n0, n1, d, smax, cons)
            if L.empty:
                got = "U"
                break
            r, v = try_lp(L, certs, tag + f" LP3 nu[{n0},{n1}] " + cons)
            info[f"LP3 [{n0},{n1}] {cons}"] = v
            best = v
            if r is not None:
                got = r
                break
            if cons == "VFHW" and (v is None or v > 0.05):
                break
        if got is None:
            if best is not None and best < 0.05 and n1 - n0 > m1 / 16:
                mid = (n0 + n1) / 2
                stack[:0] = [(n0, mid), (mid, n1)]
                continue
            info["fail_piece"] = f"[{n0},{n1}]"
            return "fail", info
        anyT |= got == "T"
    return ("new-T" if anyT else "new-uncond"), info


def cert_adaptive(x0, x1, m0, m1, certs, depth=1):
    st, info = cert_cell(x0, x1, m0, m1, certs)
    if st != "fail" or depth == 0:
        return [(x0, x1, m0, m1, st, info)]
    if info.get("LP2VFHWT") is not None and info["LP2VFHWT"] > 0.15:
        return [(x0, x1, m0, m1, st, info)]
    xm = (x0 + x1) / 2
    out = []
    for a, b in ((x0, xm), (xm, x1)):
        out += cert_adaptive(a, b, m0, m1, certs, depth - 1)
    return out


# ---------------- coverage bookkeeping ----------------
THM_R = [(Fr(1, 100), Fr(240, 100)), (Fr(1, 10), Fr(242, 100)), (Fr(1, 4), Fr(247, 100)), (Fr(1, 3), Fr(251, 100)),
         (Fr(1, 2), Fr(260, 100)), (Fr(2, 3), Fr(272, 100)), (Fr(3, 4), Fr(282, 100)), (Fr(9, 10), Fr(313, 100)),
         (Fr(99, 100), Fr(385, 100))]


def thmR_covers(x0, x1, m0, m1):
    """cell inside {mu <= c, x >= z0(c)^2} for some table pair."""
    return any(m1 <= c and x0 >= z * z for c, z in THM_R)


def old_cells():
    out = []
    pat = re.compile(r"OK x\[([^,]+),([^\]]+)\] mu\[([^,]+),([^\]]+)\] .* t1=(\S+) t2=(\S+)")
    for line in open("logs/lp_cert_VFT.out"):
        mt = pat.match(line)
        if mt:
            x0, x1, m0, m1, t1, t2 = (Fr(v) for v in mt.groups())
            out.append((x0, x1, m0, m1, "T" if (t1 > 0 or t2 > 0) else "V+F"))
    return out


def covered_by(cell, cells):
    """True if the box is a union-subset of the listed boxes (exact test on a common refinement)."""
    x0, x1, m0, m1 = cell
    inside = [c for c in cells if c[0] < x1 and c[1] > x0 and c[2] < m1 and c[3] > m0]
    if not inside:
        return False
    xs = sorted({x0, x1} | {v for c in inside for v in (c[0], c[1]) if x0 < v < x1})
    ms = sorted({m0, m1} | {v for c in inside for v in (c[2], c[3]) if m0 < v < m1})
    for a, b in zip(xs, xs[1:]):
        for p, q in zip(ms, ms[1:]):
            if not any(c[0] <= a and b <= c[1] and c[2] <= p and q <= c[3] for c in inside):
                return False
    return True


def resume(a, t0):
    """Continue not-run cells of a previous run.  mu0 < 31/32: descending x; else ascending x.
    A strip stops at its first fail or when its cap is used."""
    prev = json.load(open(a.resume))
    cells = prev["cells"]
    certs, stats = [], {}
    strips = {}
    for i, c in enumerate(cells):
        if c["status"] == "not-run":
            strips.setdefault((Fr(c["mu0"]), Fr(c["mu1"])), []).append(i)
    newcells = []
    done = set()
    for (m0, m1) in sorted(strips):
        idx = sorted(strips[(m0, m1)], key=lambda i: Fr(cells[i]["x0"]), reverse=m0 < Fr(31, 32))
        st0 = time.time()
        for i in idx:
            c = cells[i]
            if time.time() - t0 > a.budget or time.time() - st0 > a.strip_budget:
                break
            done.add(i)
            x0, x1 = Fr(c["x0"]), Fr(c["x1"])
            res = cert_adaptive(x0, x1, m0, m1, certs)
            for (a0, a1, b0, b1, st, info) in res:
                r2 = {"x0": str(a0), "x1": str(a1), "mu0": str(b0), "mu1": str(b1), "status": st, "run": 2,
                      "info": {k: (None if v is None else (round(v, 4) if isinstance(v, float) else v)) for k, v in info.items()}}
                print(f"{st:10s} x[{a0},{a1}] mu[{b0},{b1}] {r2['info']}  t={time.time()-t0:.0f}s", flush=True)
                stats[st] = stats.get(st, 0) + 1
                newcells.append(r2)
            if any(r[4] == "fail" for r in res):
                break
    cells = [c for i, c in enumerate(cells) if i not in done] + newcells
    h = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    with open(a.out, "w") as f:
        json.dump({"grid": vars(a), "previous": prev.get("grid"), "previous_digest": prev.get("cert_digest"),
                   "cells": cells, "cert_digest": h}, f, indent=0)
    with open(a.certs_out, "w") as f:
        for c in certs:
            f.write(json.dumps(c) + "\n")
    print("stats", stats)
    print("certificates", len(certs), "digest", h)
    print("hits validated", sum(c["hits"] for c in certs))
    print("wall", round(time.time() - t0, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=600)
    ap.add_argument("--mu", default="3/32,3/2")
    ap.add_argument("--mustep", default="1/16")
    ap.add_argument("--xstep", default="1/4")
    ap.add_argument("--xmax_hi", default="6")
    ap.add_argument("--out", default="logs/lp2_cells.json")
    ap.add_argument("--strip_budget", type=float, default=30)
    ap.add_argument("--resume", default=None, help="cells json of a previous run: continue its not-run cells")
    ap.add_argument("--certs_out", default="logs/lp2_certs.jsonl")
    a = ap.parse_args()
    t0 = time.time()
    if a.resume:
        return resume(a, t0)
    mlo, mhi = (Fr(v) for v in a.mu.split(","))
    mstep, xstep, xmaxhi = Fr(a.mustep), Fr(a.xstep), Fr(a.xmax_hi)
    old = old_cells()
    oldboxes = [c[:4] for c in old]
    certs, cells = [], []
    for c in old:
        cells.append({"x0": str(c[0]), "x1": str(c[1]), "mu0": str(c[2]), "mu1": str(c[3]), "status": c[4]})
    todo = []
    m = mlo
    while m < mhi:
        m1 = min(m + mstep, mhi)
        # x range: up to the Theorem R threshold for mu <= 99/100, else xmax_hi
        zc = [z for c, z in THM_R if c >= m1]
        xtop = (zc[0] * zc[0]) if zc else xmaxhi
        x = Fr(0)
        while x < xtop:
            x1 = min(x + (xstep if x < 4 else 2 * xstep), xtop)
            if x1 <= m * m:
                x = x1
                continue
            todo.append((x, x1, m, m1))
            x = x1
        m = m1
    stats = {}
    # within each mu strip, go from large x down (adjacent to Theorem R first); per-strip cap
    todo.sort(key=lambda c: (c[2], -c[0]))
    strip_t0, cur = time.time(), None
    for i, (x0, x1, m0, m1) in enumerate(todo):
        if m0 != cur:
            cur, strip_t0 = m0, time.time()
        rec = {"x0": str(x0), "x1": str(x1), "mu0": str(m0), "mu1": str(m1)}
        if covered_by((x0, x1, m0, m1), oldboxes):
            stats["old"] = stats.get("old", 0) + 1
            continue
        elif thmR_covers(x0, x1, m0, m1):
            rec["status"] = "thmR"
        elif time.time() - t0 > a.budget or time.time() - strip_t0 > a.strip_budget:
            rec["status"] = "not-run"
        else:
            for (a0, a1, b0, b1, st, info) in cert_adaptive(x0, x1, m0, m1, certs):
                r2 = {"x0": str(a0), "x1": str(a1), "mu0": str(b0), "mu1": str(b1), "status": st,
                      "info": {k: (None if v is None else (round(v, 4) if isinstance(v, float) else v)) for k, v in info.items()}}
                print(f"{st:10s} x[{a0},{a1}] mu[{b0},{b1}] {r2['info']}  t={time.time()-t0:.0f}s", flush=True)
                stats[st] = stats.get(st, 0) + 1
                cells.append(r2)
            continue
        stats[rec["status"]] = stats.get(rec["status"], 0) + 1
        cells.append(rec)
    h = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    with open(a.out, "w") as f:
        json.dump({"grid": vars(a), "cells": cells, "cert_digest": h}, f, indent=0)
    with open(a.certs_out, "w") as f:
        for c in certs:
            f.write(json.dumps(c) + "\n")
    print("stats", stats)
    print("certificates", len(certs), "digest", h)
    print("hits validated", sum(c["hits"] for c in certs))
    print("wall", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
