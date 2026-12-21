"""Auditor XV: small independent certificate verifier for n = 0 leaves (ground truth for mutants only).

Written from memos/external_round4.md l.128-197; pure Python integers. Box format as in the G1b dump:
box = (vl, vu, dl, du, [(lo, hi), ...]) in mesh units 1/W.
    verify(box, cap, kind, J, t_or_None, F_or_None, N=None) -> (ok, reason)
"""
W = 256
D = 10 ** 8
E = 2 * W * W
RAY = (2 * W, 2 * W)
CAPS = {3: 5, 4: 9, 6: 42, 8: 112}


def closure(r):
    lo = [a for a, _ in r]
    hi = [b for _, b in r]
    for i in range(len(r) - 2, -1, -1):
        lo[i] = max(lo[i], lo[i + 1])
    for i in range(1, len(r)):
        hi[i] = min(hi[i], hi[i - 1])
    return lo, hi


def taus(box, lo):
    vl, vu, dl, du, _ = box
    if (dl, du) == RAY:
        zmin2, dmin = W * W, 2 * W
    else:
        zmin2 = 0 if dl <= W <= du else min((dl - W) ** 2, (du - W) ** 2)
        dmin = dl
    rm = max(lo) if lo else 0
    t2 = max(2 * W * W + 4 * W * rm, 2 * W * vl + zmin2)
    t3 = max(t2 + 4 * W * dmin, 2 * W * vl + (W + dmin) ** 2)
    return [E, t2, t3, t2 + t3 - E]


def grouped(m, sa, sb, sr):
    neg = [s < 0 for s in sr]
    if m == 3:
        return sa > 0 and (sb < 0) + sum(neg) == 1
    if m == 4:
        first = (sa < 0) + (sb < 0) + neg[0] + neg[1]
        return (first == 1 and not neg[2] and not neg[3]) or (first == 0 and neg[2] and neg[3])
    if m == 6:
        return (sa < 0) + (sb < 0) + sum(neg) == 2
    if m == 8:
        return sa > 0 and (sb < 0) + sum(neg) == 3
    return False


def scores(box, J, N):
    lo, hi = closure(box[4])
    m = len(lo)
    C = 1 << m
    T = taus(box, lo)
    free = [0] * N
    grp = [0] * N
    for k, (sa, sb) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
        for mask in range(C):
            sr = [1 if (mask >> i) & 1 else -1 for i in range(m)]
            sp = sum(hi[i] if sr[i] > 0 else -lo[i] for i in range(m))
            q = J * (T[k] - 2 * W * sp)           # J * E * q
            tgt = grp if grouped(m, sa, sb, sr) else free
            for i in range(N):
                tgt[i] += (E * (i + 1) > q) + (-E * i > q)
    capm = CAPS.get(m)
    H = [D * (free[i] + (min(grp[i], capm) if capm else grp[i]) - C) for i in range(N)]
    return H + [3 * C * D]


def ustar_W2(box, lo):
    return max(1, box[1] * W - sum(a * a for a in lo))


def verify(box, cap, kind, J, t=None, F=None, N=None):
    lo, hi = closure(box[4])
    if any(a > b for a, b in zip(lo, hi)):
        return True, "empty box"
    if N is None:
        N = (16 if box[1] > 7 * W // 2 else 6) * J
    M = -((-2 * J * cap) // W)
    U = ustar_W2(box, lo)
    B = -((-2 * J * J * U) // (W * W))
    H = scores(box, J, N)
    if kind == 1:
        if t is None or t < 0:
            return False, "t<0"
        for i in range(N + 1):
            if H[i] > t * (2 * i * i - B):
                return False, "quad i=%d" % i
        return True, "ok"
    if F is None or len(F) != N + 1 or F[0] != 0:
        return False, "F shape"
    for i in range(1, N + 1):
        if F[i] < F[i - 1]:
            return False, "F not monotone"
    G = [i * F[i] - H[i] for i in range(N + 1)]
    if min(G) < 0:
        return False, "G<0"

    def f(x):
        return F[x] if x >= 0 else -F[-x]

    def g(c):                         # signed cell c: [c, c+1); c = -N-1 and c = N exterior rays
        return G[c] if c >= 0 else G[-c - 1]

    def ends(c):
        return [x for x in (c, c + 1) if -N <= x <= N]
    for i in range(-N - 1, N + 1):
        for j in range(i, min(i + M, N) + 1):
            rhs = g(i) + g(j)
            for x in ends(i):
                for y in ends(j):
                    if 0 < y - x <= M and B * (f(y) - f(x)) > (y - x) * rhs:
                        return False, "corner %d %d" % (x, y)
    return True, "ok"
