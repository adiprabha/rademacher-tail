"""NUMERICAL (float) exploration of the Gaussian three-step functional (route G3).

Unit vector, sorted magnitudes a >= b >= c, s = sqrt(Q3) = sqrt(1-a^2-b^2-c^2) > 0,
h = sqrt2 - a - b, window [c-h, c+h], six levels T (C-0025).
Gam3(a,b,c) = Phi((c+h)/s) - Phi((c-h)/s) - sum_T Phibar(T/s)  ( = 1 - 8 P(a e1+b e2+c e3+sG > sqrt2) ).
Gam3s(m') = Phi((c+h)/s - m') - Phi((c-h)/s + m') - sum_T Phibar(T/s - m').
kappa*(a,b,c) = sup{m' : Gam3s(m'') >= K_S m'' for all m'' <= m'}  (float, step 1/4096).
Floats here decide nothing; this only maps the landscape.  Run: python3 -m src.gauss3_explore
"""
import math

R2 = math.sqrt(2.0)
K_S = 4 + math.sqrt(2 * math.pi)


def Phi(x):
    return 0.5 * math.erfc(-x / R2)


def Phibar(x):
    return 0.5 * math.erfc(x / R2)


def levels(a, b, c):
    h = R2 - a - b
    return h, [h + 2 * b - c, h + 2 * a - c, h + 2 * b + c, h + 2 * a + c,
               h + 2 * a + 2 * b - c, h + 2 * a + 2 * b + c]


def gam3s(a, b, c, mp):
    s = math.sqrt(1 - a * a - b * b - c * c)
    h, T = levels(a, b, c)
    lo, hi = (c - h) / s + mp, (c + h) / s - mp
    w = (Phibar(lo) - Phibar(hi)) if lo > 0 else (Phi(hi) - Phi(lo))   # no cancellation
    return w - sum(Phibar(t / s - mp) for t in T)


def kappa_star(a, b, c):
    j = 0
    while j < 4096:
        mp = (j + 1) / 4096
        if gam3s(a, b, c, mp) < K_S * mp:
            break
        j += 1
    return j / 4096


def main():
    N = 120
    worst = (9, None)
    neg = 0
    cnt = 0
    for i in range(1, N):
        a = i / N
        for j in range(1, i + 1):
            b = j / N
            for k in range(0, j + 1):
                c = k / N
                q = 1 - a * a - b * b - c * c
                if q <= 1e-9:
                    continue
                g = gam3s(a, b, c, 0.0)
                cnt += 1
                if g < 0:
                    neg += 1
                if g < worst[0]:
                    worst = (g, (a, b, c, math.sqrt(q)))
    print("grid", N, "points", cnt, "Gam3<0 count", neg, "min Gam3", worst)
    # (K,K,K,1^k) family in unit scale: c = 1/sqrt(3+r), r = k/K^2, m' = 1/sqrt(k)
    print("equal heads a=b=c=1/sqrt(3+r): r, s, (c-h)/s, Gam3, kappa*, k_needed=1/kappa*^2")
    for r in [0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 1.25, 1.5, 2, 3, 5, 10]:
        c = 1 / math.sqrt(3 + r)
        s = math.sqrt(r / (3 + r))
        h = R2 - 2 * c
        g = gam3s(c, c, c, 0.0)
        ks = kappa_star(c, c, c)
        print("  r=%5.2f s=%.4f (c-h)/s=%+.3f Gam3=%.5f kappa*=%.5f k>=%s"
              % (r, s, (c - h) / s, g, ks, ("%.0f" % (1 / ks ** 2)) if ks > 0 else "inf"))
    # landscape of kappa* over (a,b,c), coarse
    print("kappa* landscape: min over grid cells binned by s and (c-h)/s")
    bins = {}
    M = 60
    for i in range(1, M):
        a = i / M
        for j in range(1, i + 1):
            b = j / M
            for k in range(1, j + 1):
                c = k / M
                q = 1 - a * a - b * b - c * c
                if q <= 1e-9:
                    continue
                s = math.sqrt(q)
                h = R2 - a - b
                key = (min(int(s * 10), 9), max(-3, min(3, math.floor((c - h) / s))))
                ks = kappa_star(a, b, c)
                if key not in bins or ks < bins[key][0]:
                    bins[key] = (ks, (round(a, 3), round(b, 3), round(c, 3)))
    for key in sorted(bins):
        print("  s in [%.1f,%.1f) floor((c-h)/s)=%+d  min kappa* %.5f at %s"
              % (key[0] / 10, key[0] / 10 + 0.1, key[1], bins[key][0], bins[key][1]))




def bands(M=90):
    """min kappa* over s-bands (float)."""
    edges = [1 / 16, 1 / 8, 3 / 16, 1 / 4, 5 / 16, 3 / 8, 1 / 2, 5 / 8, 3 / 4, 1.0001]
    best = [(9, None)] * (len(edges) - 1)
    for i in range(1, M):
        a = i / M
        for j in range(0, i + 1):
            b = j / M
            for k in range(0, j + 1):
                c = k / M
                q = 1 - a * a - b * b - c * c
                if q <= 0:
                    continue
                s = math.sqrt(q)
                for t in range(len(edges) - 1):
                    if edges[t] <= s < edges[t + 1]:
                        ks = kappa_star(a, b, c)
                        if ks < best[t][0]:
                            best[t] = (ks, (round(a, 4), round(b, 4), round(c, 4)))
    for t in range(len(edges) - 1):
        print("  s in [%.4f,%.4f): min kappa* %.5f at %s" % (edges[t], edges[t + 1], best[t][0], best[t][1]))




def bands2(M=90):
    """kappa_band(lam) = min{kappa*(p): lam*h/s > kappa*(p)} over s-bands (float)."""
    edges = [1 / 16, 1 / 8, 3 / 16, 1 / 4, 5 / 16, 3 / 8, 1 / 2, 5 / 8, 3 / 4, 1.0001]
    lams = [1 / 4, 1 / 8, 1 / 16, 1 / 32]
    best = {(t, l): (9, None) for t in range(len(edges) - 1) for l in lams}
    for i in range(1, M):
        a = i / M
        for j in range(0, i + 1):
            b = j / M
            for k in range(0, j + 1):
                c = k / M
                q = 1 - a * a - b * b - c * c
                if q <= 0:
                    continue
                s = math.sqrt(q)
                h = R2 - a - b
                if s < edges[0]:
                    continue
                t = max(u for u in range(len(edges) - 1) if edges[u] <= s)
                ks = kappa_star(a, b, c)
                for l in lams:
                    if l * h / s > ks and ks < best[(t, l)][0]:
                        best[(t, l)] = (ks, (round(a, 4), round(b, 4), round(c, 4)))
    for t in range(len(edges) - 1):
        print("  s in [%.4f,%.4f):" % (edges[t], edges[t + 1]),
              "  ".join("lam=1/%d: %.5f %s" % (round(1 / l), best[(t, l)][0], best[(t, l)][1]) for l in lams))


if __name__ == "__main__":
    import sys as _s
    {"bands": bands, "bands2": bands2}.get((_s.argv[1:] or ["main"])[0], main)()
