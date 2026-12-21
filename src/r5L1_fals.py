"""Reviewer L1 (round 5): exact falsification of T2, T3, T4, T8 and Theorem 3 (scaled)
on small random instances with rational weights.  Decisions: exact Fractions for T3, T8,
Theorem 3; rigorous exp enclosures (src.r5L1_iv) for T2, T4 (a case counts as a
refutation only if the enclosures separate the wrong way; 'undecided' is reported).

usage: python3 -m src.r5L1_fals SEED TRIALS
"""
import random
import sys
from fractions import Fraction as Fr
from src.r5L1_iv import exp_iv, exp_lo, exp_hi


def dist(ws):
    d = {Fr(0): 1}
    for w in ws:
        nd = {}
        for y, c in d.items():
            nd[y + w] = nd.get(y + w, 0) + c
            nd[y - w] = nd.get(y - w, 0) + c
        d = nd
    tot = 2 ** len(ws)
    return {y: Fr(c, tot) for y, c in d.items()}


def f(y, x):
    return min(Fr(1), max(Fr(0), (y - x + 1) / 2))


def px(d, x):
    return sum(p for y, p in d.items() if abs(y - x) <= 1)


def tail(d, T):
    return sum(p for y, p in d.items() if y > T)


def rand_w(rnd, m, kind):
    ws = []
    for _ in range(m):
        r = rnd.random()
        if kind == 0 and r < 0.2:
            ws.append(Fr(1))
        elif kind == 0 and r < 0.3:
            ws.append(Fr(0))
        else:
            ws.append(Fr(rnd.randint(1, 24), 24))
    return ws


def xcands(d, lo, hi, rnd):
    pts = {lo, hi}
    for y in d:
        for e in (-1, 1):
            if lo <= y + e <= hi:
                pts.add(y + e)
    s = sorted(pts)
    mids = [(a + b) / 2 for a, b in zip(s, s[1:])]
    out = s + mids
    rnd.shuffle(out)
    return out[:60]


def check_T3(d, v, x):
    lhs1 = sum(p * y * (f(y, x) - f(-y, x)) for y, p in d.items() if y > 0)
    bad = []
    if not (v * px(d, x) >= lhs1):
        bad.append(("T3a", x))
    if x >= 0:
        if not ((x + 1) * sum(p for y, p in d.items() if y >= x + 1) <= v * px(d, x)):
            bad.append(("T3b", x))
        if not (sum(p * f(y, x) for y, p in d.items()) <= (1 + v) * px(d, x)):
            bad.append(("T3c", x))
    return bad


def check_T8(d, v, rnd):
    bad = []
    atoms = sorted(d)
    dps = {Fr(0)}
    for y in atoms:
        for off in (Fr(0), Fr(1, 2)):
            if y - v - off >= 0:
                dps.add(y - v - off)
        for e in (-1, 1):
            if y + e - 1 >= 0:
                dps.add(y + e - 1)
    dps = list(dps)
    rnd.shuffle(dps)
    worst = None
    for Dp in dps[:25] + [Fr(rnd.randint(0, 40), 8)]:
        T = v + Dp
        L = tail(d, T) + tail(d, T + Fr(1, 2))
        for x in xcands(d, Fr(0), Dp + 1, rnd):
            R = 2 * px(d, x)
            if L > R:
                bad.append(("T8", Dp, x, L, R))
            if R > 0 and (worst is None or L / R > worst[0]):
                worst = (L / R, Dp, x)
    return bad, worst


def F_iv(d, x, t):
    """enclosures of F(t)=E e^{tY} f(Y) and F'(t)=E Y e^{tY} f(Y)."""
    Fl = Fh = Gl = Gh = Fr(0)
    for y, p in d.items():
        fy = f(y, x)
        if fy == 0:
            continue
        lo, hi = exp_iv(t * y)
        Fl += p * fy * lo
        Fh += p * fy * hi
        if y >= 0:
            Gl += p * fy * y * lo
            Gh += p * fy * y * hi
        else:
            Gl += p * fy * y * hi
            Gh += p * fy * y * lo
    return (Fl, Fh), (Gl, Gh)


def check_T2(d, v, x, t):
    (Fl, Fh), (Gl, Gh) = F_iv(d, x, t)
    lhs_lo, lhs_hi = Gl - v * t * Fh, Gh - v * t * Fl
    lo, hi = exp_iv(t * (x + 1))
    p = px(d, x)
    rhs_lo, rhs_hi = v * lo * p, v * hi * p
    if lhs_lo > rhs_hi:
        return "refuted"
    if lhs_hi <= rhs_lo:
        return "ok"
    return "undecided"


def C_lo(D, eta, v, nt=60):
    h = D / nt
    s = Fr(0)
    for k in range(nt):
        tk, tk1 = k * h, (k + 1) * h
        s += h * exp_lo((1 + eta) * tk - v * tk1 * tk1 / 2)
    return exp_lo((D * D / 2 - D) * v) * (1 + v + v * s)


def C_hi(D, eta, v, nt=60):
    h = D / nt
    s = Fr(0)
    for k in range(nt):
        tk, tk1 = k * h, (k + 1) * h
        s += h * exp_hi((1 + eta) * tk1 - v * tk * tk / 2)
    return exp_hi((D * D / 2 - D) * v) * (1 + v + v * s)


def check_T4(d, v, x, D, eta, T):
    Dp = max(Fr(0), x - eta)
    z = T - v - Dp          # largest admissible z (worst case)
    P = tail(d, T)
    p = px(d, x)
    if P > C_hi(D, eta, v) * exp_hi(-D * z) * p:
        return "refuted"
    if P <= C_lo(D, eta, v) * exp_lo(-D * z) * p:
        return "ok"
    return "undecided"


def check_thm(rnd):
    m = rnd.randint(0, 7)
    ws = rand_w(rnd, m, rnd.randint(0, 1))
    if rnd.random() < 0.15:
        ws = ws + [Fr(1)] * rnd.randint(9, 11)   # push v toward 10
    n = rnd.randint(0, 6)
    bs = [Fr(1) if rnd.random() < 0.4 else 1 + Fr(rnd.randint(1, 30), 12) for _ in range(n)]
    dd = Fr(rnd.randint(0, 24), 8) if rnd.random() < 0.8 else Fr(0)
    v = sum(w * w for w in ws)
    L = sum(bs)
    Dl = sum(b * b - b for b in bs)
    V = v + L + Dl
    t2, t3, t4 = V + (dd - 1) ** 2 / 2, V + (dd + 1) ** 2 / 2, 2 * V + dd * dd
    R = dist(ws + bs)
    lhs = sum(p for y, p in R.items() if abs(y) <= 1)
    rhs = sum(p for y, p in R.items() if abs(y) > t2) + sum(p for y, p in R.items() if abs(y) > t3) \
        + sum(p for y, p in R.items() if abs(y) > t4)
    hyp = (v >= 10) or (n >= 3)
    return hyp, lhs >= rhs, (ws, bs, dd, lhs, rhs)


def main():
    seed, trials = int(sys.argv[1]), int(sys.argv[2])
    rnd = random.Random(seed)
    cnt = {"T2": [0, 0, 0], "T3": [0, 0], "T4": [0, 0, 0], "T8": [0, 0], "thm": [0, 0], "thm_nohyp_fail": 0}
    worst8 = None
    for it in range(trials):
        m = rnd.randint(0, 9)
        ws = rand_w(rnd, m, rnd.randint(0, 1))
        d = dist(ws)
        v = sum(w * w for w in ws)
        for x in [Fr(0), Fr(rnd.randint(-40, 40), 8)] + xcands(d, Fr(-3), Fr(6), rnd)[:4]:
            b = check_T3(d, v, x)
            cnt["T3"][0] += 1
            if b:
                cnt["T3"][1] += 1
                print("T3 FAIL", ws, b)
            t = Fr(rnd.randint(0, 40), 10)
            r = check_T2(d, v, x, t)
            cnt["T2"][["ok", "refuted", "undecided"].index(r)] += 1
            if r == "refuted":
                print("T2 FAIL", ws, x, t)
        b, w8 = check_T8(d, v, rnd)
        cnt["T8"][0] += 1
        if b:
            cnt["T8"][1] += 1
            print("T8 FAIL", ws, b[:3])
        if w8 and (worst8 is None or w8[0] > worst8[0][0]):
            worst8 = (w8, ws)
        if it % 4 == 0:
            for _ in range(2):
                x = Fr(rnd.randint(0, 24), 8)
                eta = Fr(rnd.choice([0, 1, 0, 1, 3]), 2) if rnd.random() < 0.3 else rnd.choice([0, 1])
                eta = Fr(eta)
                D = Fr(rnd.randint(1, 12), 4)
                T = max(x + 1, v + max(Fr(0), x - eta)) + Fr(rnd.randint(0, 16), 8)
                r = check_T4(d, v, x, D, eta, T)
                cnt["T4"][["ok", "refuted", "undecided"].index(r)] += 1
                if r == "refuted":
                    print("T4 FAIL", ws, x, D, eta, T)
        hyp, good, info = check_thm(rnd)
        if hyp:
            cnt["thm"][0] += 1
            if not good:
                cnt["thm"][1] += 1
                print("THM FAIL", info)
        elif not good:
            cnt["thm_nohyp_fail"] += 1
    print("counts [T2 ok,refuted,undecided] [T3 cases,fails] [T4 ok,refuted,undecided] [T8 instances,fails] [thm hyp-cases,fails]:")
    print(cnt)
    if worst8:
        (r, Dp, x), ws = worst8
        print(f"T8 worst ratio LHS/(2p_x) = {r} = {float(r/2):.4f}*2? (LHS/R={float(r):.4f}) at Delta'={Dp}, x={x}, w={ws}")


if __name__ == "__main__":
    main()
