"""Phase 5 task 2: test the four fake laws (C-0015, C-0022, C-0028, C-0033) against
coupled-tail inequalities (i) Bentkus-Dzindzalieta Lemma 2.1 / sum form and
(ii) Keller-Klein Lemma 3.2, plus the constraint families already used.

    python3 -m src.lp3_fakes

Exact rational arithmetic throughout (thresholds compared through squares).  Laws are
given as {|value|: prob} for a symmetric variable; P(X = v) = prob/2 for v > 0.
Also runs exact sanity checks of (i)/(ii) on real Rademacher laws (atoms at levels).
"""
import hashlib
import math
from fractions import Fraction as Fr
from itertools import product

HALF = Fr(1, 2)


def dfact(k):  # (2k-1)!!
    r = 1
    for j in range(1, 2 * k, 2):
        r *= j
    return r


def mom(law, p2):  # E |X|^(2*p2)
    return sum(pr * v ** (2 * p2) for v, pr in law.items())


def var(law):
    return mom(law, 1)


def exp_bracket(y, N=80):
    """rational lo <= e^y <= hi for rational y >= 0."""
    y = Fr(y)
    s, t = Fr(1), Fr(1)
    for k in range(1, N):
        t = t * y / k
        s += t
    t = t * y / N
    assert y < N / 2
    return s, s + 2 * t


def tails_Y(law, sig2):
    """list of (y^2, prob of |Y| = y) for Y = X/sigma, y^2 rational."""
    return sorted((v * v / sig2, pr) for v, pr in law.items())


# ---------- (i) Bentkus-Dzindzalieta ----------
def bd_sum_form(law):
    """sum_{k>=1} P(Y >= sqrt k) for unit-variance Y = X/sigma (inclusive tails)."""
    s2 = var(law)
    tot = Fr(0)
    for y2, pr in tails_Y(law, s2):
        if y2 > 0:
            tot += HALF * pr * (y2.numerator // y2.denominator)  # #{k>=1: k <= y^2}
    return tot


def bd_sup(law, p2):
    """sup over level sets 0<=b_1<=...<=b_K of sum (b_k^p - b_{k-1}^p) P(|Y|>=b_k), p = 2*p2,
    Y = X/sigma.  Attained with levels = atoms: equals E|Y|^p (pointwise floor argument)."""
    s2 = var(law)
    ys = [(y2, pr) for y2, pr in tails_Y(law, s2) if y2 > 0]
    best = Fr(0)
    prev = Fr(0)
    for i, (y2, pr) in enumerate(ys):
        lv = y2 ** p2
        best += (lv - prev) * sum(p for _, p in ys[i:])
        prev = lv
    return best


def bd_brute(law, p2, extra):
    """brute force over all level pairs (a,b) from atoms U extra (in Y^2 units): max of
    a^p P(|Y|>=a) + (b^p-a^p) P(|Y|>=b)."""
    s2 = var(law)
    ys = tails_Y(law, s2)
    lv = sorted({y2 for y2, _ in ys} | set(extra))
    best = Fr(-1)
    for a2 in lv:
        for b2 in lv:
            if b2 < a2:
                continue
            Pa = sum(p for y2, p in ys if y2 >= a2)
            Pb = sum(p for y2, p in ys if y2 >= b2)
            v = a2 ** p2 * Pa + (b2 ** p2 - a2 ** p2) * Pb
            best = max(best, v)
    return best


# ---------- (ii) Keller-Klein Lemma 3.2 ----------
def kk_J(law):
    """J = E[(Y^2-1) 1{Y>1}] (one-sided), Y = X/sigma."""
    s2 = var(law)
    return sum(HALF * pr * (y2 - 1) for y2, pr in tails_Y(law, s2) if y2 > 1)


def seg(law_signed, a2, b2, a_neg_inf=False):
    pass


def kk_lhs(law, c2s):
    """sum_{i<n} (1-c_i^2) P(Y in <c_i,c_{i+1}>) for knots given by squares c2s (0=c_0..c_n=1)."""
    s2 = var(law)
    pts = {}  # signed atoms of Y via squares: only Y >= 0 side matters (knots >= 0)
    for y2, pr in tails_Y(law, s2):
        pts[y2] = pts.get(y2, Fr(0)) + (pr if y2 == 0 else pr / 2)
    tot = Fr(0)
    for c, d in zip(c2s, c2s[1:]):
        if not c < d:
            continue
        m = sum(p for y2, p in pts.items() if c <= y2 <= d) - HALF * pts.get(c, 0) - HALF * pts.get(d, 0)
        tot += (1 - c) * m
    return tot


def kk_rhs(law, d2s):
    """(R1) sum (d_i^2-d_{i-1}^2) P(Y>=d_i), (R2) sum_{i>=1} (d_i^2-1) P(Y in <d_i,d_{i+1}>), d_{m+1}=oo."""
    s2 = var(law)
    pts = {}
    for y2, pr in tails_Y(law, s2):
        pts[y2] = pts.get(y2, Fr(0)) + (pr if y2 == 0 else pr / 2)
    r1 = sum((d - dp) * sum(p for y2, p in pts.items() if y2 >= d) for dp, d in zip(d2s, d2s[1:]))
    r2 = Fr(0)
    ds = d2s + [None]
    for i in range(1, len(d2s)):
        a, b = ds[i], ds[i + 1]
        if b is None:
            m = sum(p for y2, p in pts.items() if y2 >= a) - HALF * pts.get(a, 0)
        elif a < b:
            m = sum(p for y2, p in pts.items() if a <= y2 <= b) - HALF * pts.get(a, 0) - HALF * pts.get(b, 0)
        else:
            m = Fr(0)
        r2 += (a - 1) * m
    return r1, r2


def kk_check(law, eps=Fr(1, 10 ** 6)):
    """knots: c = atoms in (0,1) and atoms minus eps (squares); d = atoms > 1.
    Returns (LHS, R1, R2, J) and asserts LHS >= max(R1,R2), R1 == J."""
    s2 = var(law)
    ys = [y2 for y2, _ in tails_Y(law, s2)]
    inner = sorted({y for y in ys if 0 < y < 1} | {y - eps for y in ys if 0 < y - eps < 1})
    c2s = [Fr(0)] + inner + [Fr(1)]
    d2s = [Fr(1)] + sorted({y for y in ys if y > 1})
    L = kk_lhs(law, c2s)
    r1, r2 = kk_rhs(law, d2s)
    return L, r1, r2, kk_J(law)


# ---------- other families ----------
def tomaszewski(law):
    """P(|X| <= sigma) inclusive (>= 1/2 required)."""
    s2 = var(law)
    return sum(pr for v, pr in law.items() if v * v <= s2)


def hoeffding_min_ratio(law):
    """min over atoms v>0 of 2 e^{-v^2/(2 s2)} / P(|X| >= v)  (>= 1 required), rational bracket."""
    s2 = var(law)
    worst = None
    for v in sorted(law):
        if v == 0:
            continue
        P = sum(pr for w, pr in law.items() if w >= v)
        lo, hi = exp_bracket(v * v / (2 * s2))
        # ratio = 2/(P e^y): bracket [2/(P hi), 2/(P lo)]
        r = (2 / (P * hi), 2 / (P * lo))
        if worst is None or r[0] < worst[0]:
            worst = r + (v,)
    return worst


def signed(law):
    pts = {}
    for v, pr in law.items():
        if v == 0:
            pts[Fr(0)] = pts.get(Fr(0), Fr(0)) + pr
        else:
            pts[v] = pts.get(v, Fr(0)) + pr / 2
            pts[-v] = pts.get(-v, Fr(0)) + pr / 2
    return pts


def lemmaR_max(law, m):
    """max over windows of P(X in [u,u+L]) - P(X in [al, al+L+2m)), L >= 0, u >= al+L,
    al+u+L+2m > 0 (Lemma R', steps <= m).  Exact enumeration (see memo)."""
    pts = signed(law)
    Z = sorted(pts)
    best = (Fr(-2), None)
    for iu, u in enumerate(Z):
        for z2 in Z[iu:]:
            L = z2 - u
            far = sum(pts[z] for z in Z if u <= z <= z2)
            ell = L + 2 * m
            lo, hi = -u - ell, u - L  # al in (lo, hi]
            if not lo < hi:
                continue
            crit = sorted({k for z in Z for k in (z, z - ell) if lo < k <= hi} | {hi})
            near = min(sum(pts[z] for z in Z if al <= z < al + ell) for al in crit)
            if far - near > best[0]:
                best = (far - near, (u, L, ell))
    return best


def peel_law(sl, m):
    """law of |m eps + R'| from law of s=|R'|."""
    out = {}
    for s, p in sl.items():
        for v in (s + m, abs(s - m)):
            out[v] = out.get(v, Fr(0)) + p / 2
    return out


def float_gauss_ratio(law, ps):
    """NUMERICAL: max over p in ps of E|Y|^p / E|G|^p (Y unit variance)."""
    s2 = float(var(law))
    best = (0, None)
    for p in ps:
        ey = sum(float(pr) * (float(v) ** 2 / s2) ** (p / 2) for v, pr in law.items())
        eg = 2 ** (p / 2) * math.gamma((p + 1) / 2) / math.sqrt(math.pi)
        best = max(best, (ey / eg, p))
    return best


# ---------- sanity on real Rademacher laws ----------
def rad_law(ws):
    """law of |sum w_i eps_i| (integers)."""
    d = {0: 1}
    for w in ws:
        nd = {}
        for s, c in d.items():
            nd[s + w] = nd.get(s + w, 0) + c
            nd[s - w] = nd.get(s - w, 0) + c
        d = nd
    tot = 2 ** len(ws)
    out = {}
    for s, c in d.items():
        out[Fr(abs(s))] = out.get(Fr(abs(s)), Fr(0)) + Fr(c, tot)
    return out


def sanity():
    n = 0
    worst_sum = Fr(0)
    for k in range(1, 8):
        for ws in product(range(1, 5), repeat=k):
            if list(ws) != sorted(ws, reverse=True):
                continue
            law = rad_law(ws)
            s2 = var(law)
            assert s2 == sum(w * w for w in ws)
            bs = bd_sum_form(law)
            assert bs <= HALF, ws
            worst_sum = max(worst_sum, bs)
            for p2 in (1, 2, 3):
                assert bd_sup(law, p2) <= mom(law, p2) / s2 ** p2
                assert mom(law, p2) <= dfact(p2) * s2 ** p2
            # levels exactly at atoms: brute pairs incl. atoms (inclusive tails)
            assert bd_brute(law, 1, []) <= 1
            L, r1, r2, J = kk_check(law)
            assert L >= r1 and L >= r2 and r1 == J and r2 <= J, ws
            n += 1
    return n, worst_sum


def report(name, law, sig_note, m_step, extra=None):
    s2 = var(law)
    print(f"== {name}: law of |X| = {{{', '.join(f'{v}: {p}' for v, p in sorted(law.items()))}}}")
    assert sum(law.values()) == 1
    print(f"   E X^2 = {s2} ({sig_note})")
    for p2 in (2, 3, 4, 5, 6):
        r = mom(law, p2) / s2 ** p2
        print(f"   E Y^{2*p2} = {r} = {float(r):.6g}  vs (2k-1)!! = {dfact(p2)}: {'SAT' if r <= dfact(p2) else 'VIOLATES'}")
    print(f"   (i) p=2 sup LHS = {bd_sup(law, 1)} (= E Y^2 = 1)")
    print(f"   (i) p=4 sup LHS = {bd_sup(law, 2)} vs 3: {'SAT' if bd_sup(law, 2) <= 3 else 'VIOLATES'}")
    bs = bd_sum_form(law)
    print(f"   (i) sum form = {bs} = {float(bs):.6g} <= 1/2: {bs <= HALF}")
    L, r1, r2, J = kk_check(law)
    print(f"   (ii) J = {J}; LHS(knots) = {L} ({float(L):.6g}); R1 = {r1}; R2 = {r2}; LHS-R1 = {float(L - r1):.3g}")
    print(f"   Tomaszewski P(|X|<=sigma) = {tomaszewski(law)} >= 1/2: {tomaszewski(law) >= HALF}")
    h = hoeffding_min_ratio(law)
    print(f"   Hoeffding min ratio bound/P in [{float(h[0]):.6g}, {float(h[1]):.6g}] at v={h[2]}: {'SAT' if h[0] >= 1 else ('VIOLATES' if h[1] < 1 else '?')}")
    if m_step is not None:
        w = lemmaR_max(law, m_step)
        print(f"   Lemma R' (steps <= {m_step}) max far-near = {w[0]} at (u,L,ell)={w[1]}: {'SAT' if w[0] <= 0 else 'VIOLATES'}")
    g = float_gauss_ratio(law, [2 + k / 100 for k in range(0, 3801)])
    print(f"   NUMERICAL max_p E|Y|^p/E|G|^p over p in [2,40] = {g[0]:.6g} at p={g[1]:.2f}")
    if extra:
        extra()


def main():
    n, ws = sanity()
    print(f"sanity: {n} integer Rademacher laws (entries 1..4, n<=7): (i) sum form, (i) p=2,4,6 sup,"
          f" even moments <= (2k-1)!!, (ii) both RHS with knots at atoms: 0 violations; max sum form = {ws}")
    # C-0015
    L15 = {Fr(0): Fr(1, 4), Fr(7, 10): Fr(1, 4), Fr(9, 10): Fr(15, 32), Fr(21, 10): Fr(1, 32)}
    report("C-0015 (one-step residual R, a=3/5)", L15, "sigma^2 = 16/25", Fr(3, 5))
    # C-0022
    mu = Fr(1, 2)
    S22 = {Fr(11, 20): Fr(461, 840), Fr(31, 20): Fr(379, 840)}
    report("C-0022 R' (x=3/2, mu=1/2)", S22, "q = 5/4", mu,
           lambda: print(f"   F- lower 4th moment: E R'^4 = {mom(S22,2)} vs 3q^2-2mu^2q = {3*Fr(25,16)-2*mu*mu*Fr(5,4)}"))
    report("C-0022 R = eps/2 + R'", peel_law(S22, mu), "x = 3/2", mu)
    # C-0028
    L28 = {Fr(0): Fr(77, 100), Fr(2): Fr(23, 100)}
    report("C-0028 R3 ((a,b,c,h)=(1,1,1,4/5))", L28, "Q3 = 23/25", Fr(1))
    # C-0033
    p1 = Fr(824826677641, 1496693698500); p3 = Fr(3517, 996799)
    S33 = {Fr(251, 1000): p1, Fr(1751, 1000): 1 - p1 - p3, Fr(13, 4): p3}
    mu = Fr(3, 4)
    assert var(S33) == Fr(23, 16), var(S33)
    report("C-0033 R' (x=2, mu=3/4)", S33, "q = 23/16", mu,
           lambda: print(f"   F- : E R'^4 = {float(mom(S33,2)):.6g} vs {float(3*Fr(23,16)**2-2*mu*mu*Fr(23,16)):.6g}"))
    report("C-0033 R = 3/4 eps + R'", peel_law(S33, mu), "x = 2", mu)


def point_fake(x=Fr(2), mu=Fr(13, 16), e=Fr(1, 1000)):
    """Exact one-peel fake at a point of the lp2 FAIL cell [2,9/4]x[25/32,27/32]:
    |R'| in {1-mu+e, 1+mu+e}, masses fixed by E s^2 = q exactly."""
    q = x - mu * mu
    s0, s1 = 1 - mu + e, 1 + mu + e
    p1 = (q - s0 * s0) / (s1 * s1 - s0 * s0)
    S = {s0: 1 - p1, s1: p1}
    assert 0 < p1 < 1 and var(S) == q
    A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + HALF); C = max(1 + 4 * mu, 2 * x)
    g = lambda r: (r > A) + (r > B) + (r > C) - (r <= 1)
    Eg = sum(p * Fr(g(s + mu) + g(abs(s - mu)), 2) for s, p in S.items())
    R = peel_law(S, mu)
    print(f"== POINT FAKE at (x, mu) = ({x}, {mu}), h = 1, q = {q}: law of |R'| = {{{s0}: {1-p1}, {s1}: {p1}}}")
    print(f"   cuts A={A} B={B} C={C};  E g(|R|) = {Eg} = {float(Eg):.6f} {'> 0 (S-LP value positive)' if Eg > 0 else ''}")
    E4 = mom(S, 2); L4 = 3 * q * q - 2 * mu * mu * q
    print(f"   F+-: {float(L4):.6f} <= E s^4 = {float(E4):.6f} <= 3q^2 = {float(3*q*q):.6f}: {L4 <= E4 <= 3*q*q}")
    for p2 in (3, 4, 5, 6):
        print(f"   M{2*p2}: E s^{2*p2} / ((2k-1)!! q^k) = {float(mom(S, p2) / (dfact(p2) * q ** p2)):.6f} <= 1: {mom(S, p2) <= dfact(p2) * q ** p2}")
    T2 = sum(p for s, p in S.items() if s * s <= q)
    T1 = sum(p for v, p in R.items() if v * v <= x)
    print(f"   T1 P(|R|<=sqrt x) = {T1} >= 1/2: {T1 >= HALF};  T2 P(|R'|<=sqrt q) = {T2} >= 1/2: {T2 >= HALF}")
    for nm, law in (("R'", S), ("R", R)):
        h = hoeffding_min_ratio(law)
        w = lemmaR_max(law, mu)
        print(f"   {nm}: Hoeffding min ratio in [{float(h[0]):.5f},{float(h[1]):.5f}] at v={h[2]}: {'SAT' if h[0] >= 1 else 'VIOLATES'};"
              f" Lemma R' (steps<= mu) max far-near = {w[0]}: {'SAT' if w[0] <= 0 else 'VIOLATES'};"
              f" (i) sum form {bd_sum_form(law)} <= 1/2: {bd_sum_form(law) <= HALF}; (i) p=4 sup {float(bd_sup(law, 2)):.5f} <= 3: {bd_sup(law, 2) <= 3}")
        L, r1, r2, J = kk_check(law)
        print(f"       (ii): J = {J}, R1 = {r1} = J: {r1 == J}, R2 = {r2} <= LHS = {float(L):.8f}: {r2 <= L and r1 <= L}")
    g2 = float_gauss_ratio(S, [2 + k / 100 for k in range(3801)])
    print(f"   NUMERICAL max_p E|Y|^p/E|G|^p (R') = {g2[0]:.6f} at p = {g2[1]}")


def point_fake_ent(x=Fr(2), mu=Fr(13, 16), e=Fr(1, 1000)):
    """Fake at (2, 13/16) surviving V, F+-, M6, M8, ENT (Haagerup p->2+), Hoeffding at atoms,
    T1, T2, Lemma R' (exact), (i), (ii).  Float LP proposes masses on atoms k/16 + e; V fixed
    exactly with the two main atoms; every check exact (ENT via rational log brackets)."""
    from scipy.optimize import linprog
    from src.lp3_entropy import log_br, C_HI
    q = x - mu * mu
    A = max(1 + 2 * mu, x); B = max(1 + 2 * mu, x + HALF); C = max(1 + 4 * mu, 2 * x)
    g = lambda r: (r > A) + (r > B) + (r > C) - (r <= 1)
    at = sorted({1 - mu + e, 1 + mu + e} | {Fr(k, 16) + e for k in range(0, 72)})
    G = [Fr(g(s + mu) + g(abs(s - mu)), 2) for s in at]
    ph = lambda s: 0.0 if s == 0 else float(s * s) * math.log(float(s * s))
    L4 = 3 * q * q - 2 * mu * mu * q
    Aub, bub = [], []
    Aub.append([-float(s ** 4) for s in at]); bub.append(-float(L4) * 1.001)
    Aub.append([float(s ** 4) for s in at]); bub.append(float(3 * q * q) * 0.999)
    Aub.append([float(s ** 6) for s in at]); bub.append(float(15 * q ** 3) * 0.999)
    Aub.append([float(s ** 8) for s in at]); bub.append(float(105 * q ** 4) * 0.999)
    Aub.append([ph(s) for s in at]); bub.append(float(q) * math.log(float(q)) + float(C_HI) * float(q) - 2e-3)
    for s in at:
        if s > 0:
            Aub.append([1.0 if t >= s else 0.0 for t in at]); bub.append(2 * math.exp(-float(s * s) / (2 * float(q))) * 0.99)
    Aub.append([-1.0 if t * t <= q else 0.0 for t in at]); bub.append(-0.51)          # T2
    Aub.append([-0.5 * (((t + mu) ** 2 <= x) + ((t - mu) ** 2 <= x)) for t in at]); bub.append(-0.51)  # T1
    r = linprog([-float(v) for v in G], A_ub=Aub, b_ub=bub, A_eq=[[1.0] * len(at), [float(s * s) for s in at]],
                b_eq=[1.0, float(q)], bounds=[(0, None)] * len(at), method="highs")
    assert r.status == 0
    p = {s: Fr(v).limit_denominator(10 ** 6) for s, v in zip(at, r.x) if v > 1e-7}
    s0, s1 = 1 - mu + e, 1 + mu + e
    p.setdefault(s0, Fr(0)); p.setdefault(s1, Fr(0))
    rest = [s for s in p if s not in (s0, s1)]
    S0 = sum(p[s] for s in rest); S2 = sum(p[s] * s * s for s in rest)
    p[s1] = (q - S2 - (1 - S0) * s0 * s0) / (s1 * s1 - s0 * s0); p[s0] = 1 - S0 - p[s1]
    S = {s: v for s, v in p.items() if v != 0}
    assert all(v > 0 for v in S.values()) and sum(S.values()) == 1 and var(S) == q
    Eg = sum(v * Fr(g(s + mu) + g(abs(s - mu)), 2) for s, v in S.items())
    print(f"== POINT FAKE (ENT-surviving) at ({x}, {mu}): law of |R'| = {{{', '.join(f'{s}: {v}' for s, v in sorted(S.items()))}}}")
    print(f"   E g(|R|) = {Eg} = {float(Eg):.6f}")
    E4 = mom(S, 2)
    print(f"   F+-: {L4 <= E4 <= 3*q*q};  M6: {mom(S,3) <= 15*q**3};  M8: {mom(S,4) <= 105*q**4};  M10: {mom(S,5) <= 945*q**5}")
    ent_hi = sum(v * s * s * log_br(s * s)[1] for s, v in S.items() if s > 0)
    ent_rhs = q * log_br(q)[0] + (C_HI - Fr(1, 10 ** 12)) * q  # c_lo-ish: C_HI - 1e-12 < c
    print(f"   ENT: E[s^2 log s^2] <= {float(ent_hi):.8f} < q log q + c q >= {float(ent_rhs):.8f}: {ent_hi < ent_rhs}")
    R = peel_law(S, mu)
    T2 = sum(v for s, v in S.items() if s * s <= q); T1 = sum(v for w, v in R.items() if w * w <= x)
    print(f"   T1 = {float(T1):.6f} >= 1/2: {T1 >= HALF}; T2 = {float(T2):.6f} >= 1/2: {T2 >= HALF}")
    for nm, law in (("R'", S), ("R", R)):
        h = hoeffding_min_ratio(law)
        w = lemmaR_max(law, mu)
        L, r1, r2, J = kk_check(law)
        print(f"   {nm}: Hoeffding min ratio >= {float(h[0]):.5f}: {'SAT' if h[0] >= 1 else 'VIOLATES'}; Lemma R' max far-near = {w[0]}"
              f" ({'SAT' if w[0] <= 0 else 'VIOLATES'}); (i) sum {float(bd_sum_form(law)):.5f} <= 1/2: {bd_sum_form(law) <= HALF};"
              f" (ii) R1 = J: {r1 == J}, LHS >= R1, R2: {L >= r1 and L >= r2}")
    g2 = float_gauss_ratio(S, [2 + k / 100 for k in range(3801)])
    print(f"   NUMERICAL max_p E|Y|^p/E|G|^p (R') = {g2[0]:.6f} at p = {g2[1]}")


if __name__ == "__main__":
    import sys as _s
    if len(_s.argv) > 1 and _s.argv[1] == "point":
        point_fake()
    elif len(_s.argv) > 1 and _s.argv[1] == "pointent":
        point_fake_ent()
    else:
        main()
