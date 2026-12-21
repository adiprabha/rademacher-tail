"""Auditor F: independent replay of C-0001 (target for all real a of length n).

Written WITHOUT reading src/allreal.py.  Method (from F0-F2 only):
  * a in K = {a1>=...>=an>=0}, a != 0 (F0).  Word x in [0, 2^n): bit i set <=> w_i = +1.
  * Prefix order: hits form an up-set (F1).
  * Certificate (F2): V = sum c_i w_i, P := clip0(PAV-decreasing(V)) (block averages),
    VERIFIED explicitly: prefix(L*V) <= prefix(L*P) and |L*P|^2 <= 2 c^2 L^2
    (strict '<' in inclusive mode), L = lcm(1..n); all integers.
  * Branch and bound over (H = asserted hits, D = asserted non-hits).
    close if H&D != 0; or a pooled certificate on H (all of H, or minimal elements of H);
    or 8*#(not D, not impossible) <= 2^n; or 8*(#H + greedy clique cover of the rest) <= 2^n.
    branch on an undecided w: hit -> H |= up(w), D |= down(incompat(w));  non-hit -> D |= down(w).
Controls: --den 9 (bound 1/9) and --inclusive must FAIL to close.
"""
import sys
import time
from math import lcm

COEFS = ((1, 1), (1, 2), (2, 1))


def make(n, inclusive=False):
    N = 1 << n
    L = 1
    for k in range(1, n + 1):
        L = lcm(L, k)
    words = [[1 if (x >> i) & 1 else -1 for i in range(n)] for x in range(N)]
    pref = []
    for w in words:
        s, p = 0, []
        for v in w:
            s += v
            p.append(s)
        pref.append(p)

    cache = {}

    def cert(V, c):
        """True iff the explicit block-average P certifies 'not all hits' for V with weight c."""
        key = (tuple(V), c)
        r = cache.get(key)
        if r is not None:
            return r
        blocks = []  # [sum, len], decreasing means
        for v in V:
            blocks.append([v, 1])
            while len(blocks) > 1 and blocks[-2][0] * blocks[-1][1] <= blocks[-1][0] * blocks[-2][1]:
                s, l = blocks.pop()
                blocks[-1][0] += s
                blocks[-1][1] += l
        LP = []
        for s, l in blocks:
            q = (L * s) // l  # exact: l <= n divides L
            assert q * l == L * s
            LP.extend([max(q, 0)] * l)
        ok = True
        sv = sp = 0
        for j in range(n):
            sv += L * V[j]
            sp += LP[j]
            if sv > sp:
                ok = False
                break
        if ok:
            nn = sum(t * t for t in LP)
            rhs = 2 * c * c * L * L
            ok = nn < rhs if inclusive else nn <= rhs
        cache[key] = ok
        return ok

    up = [0] * N
    down = [0] * N
    for x in range(N):
        px = pref[x]
        for y in range(N):
            py = pref[y]
            if all(py[j] >= px[j] for j in range(n)):
                up[x] |= 1 << y
                down[y] |= 1 << x
    imp = 0
    for x in range(N):
        if cert(words[x], 1):
            imp |= 1 << x
    inc = [0] * N
    for x in range(N):
        for y in range(x, N):
            for cx, cy in COEFS:
                V = [cx * a + cy * b for a, b in zip(words[x], words[y])]
                if cert(V, cx + cy):
                    inc[x] |= 1 << y
                    inc[y] |= 1 << x
                    break
    # close incompat downward (sound: F3 symmetry), and include impossibles
    for x in range(N):
        m, acc = inc[x], 0
        while m:
            b = m & -m
            acc |= down[b.bit_length() - 1]
            m ^= b
        inc[x] = acc
    return dict(n=n, N=N, words=words, up=up, down=down, imp=imp, inc=inc, cert=cert)


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m ^= b


def downclose(S, m):
    acc = 0
    for i in bits(m):
        acc |= S["down"][i]
    return acc


def proj_norm_grad(V):
    """float: Pi_K(V) (clip0 of decreasing isotonic regression) -- heuristic only."""
    blocks = []
    for v in V:
        blocks.append([v, 1])
        while len(blocks) > 1 and blocks[-2][0] * blocks[-1][1] <= blocks[-1][0] * blocks[-2][1]:
            s, l = blocks.pop()
            blocks[-1][0] += s
            blocks[-1][1] += l
    P = []
    for s, l in blocks:
        P.extend([max(s / l, 0.0)] * l)
    return P


def weighted_cert(S, grp, iters=400):
    """Search (float Frank-Wolfe) for weights lambda on grp minimising |Pi_K(sum lambda w)|,
    then round to integers and VERIFY exactly with cert().  Heuristic search, exact check."""
    words, cert, n = S["words"], S["cert"], S["n"]
    m = len(grp)
    W = [words[x] for x in grp]
    lam = [1.0 / m] * m
    for k in range(iters):
        V = [sum(lam[i] * W[i][j] for i in range(m)) for j in range(n)]
        P = proj_norm_grad(V)
        g = [sum(P[j] * W[i][j] for j in range(n)) for i in range(m)]
        i0 = min(range(m), key=g.__getitem__)
        step = 2.0 / (k + 3)
        lam = [(1 - step) * l for l in lam]
        lam[i0] += step
    for Q in (6, 12, 24, 60, 120, 360, 840, 2520):
        c = [round(l * Q) for l in lam]
        if sum(c) == 0:
            continue
        V = [sum(c[i] * W[i][j] for i in range(m)) for j in range(n)]
        if cert(V, sum(c)):
            return True
    return False


def solve(n, den=8, inclusive=False, node_limit=2_000_000):
    S = make(n, inclusive)
    N, full = S["N"], (1 << S["N"]) - 1
    up, down, inc, imp, words, cert = S["up"], S["down"], S["inc"], S["imp"], S["words"], S["cert"]
    stats = dict(nodes=0, c_contra=0, c_pool=0, c_count=0, c_clique=0)
    wcache = {}
    stack = [(0, imp)]  # impossible words are non-hits for every a
    while stack:
        H, D = stack.pop()
        stats["nodes"] += 1
        if stats["nodes"] > node_limit:
            return False, stats, "node limit"
        if H & D:
            stats["c_contra"] += 1
            continue
        if H:
            hl = list(bits(H))
            mins = [x for x in hl if not any(y != x and (up[y] >> x) & 1 for y in hl)]
            closed = False
            for grp in (hl, mins):
                V = [sum(words[x][j] for x in grp) for j in range(n)]
                if cert(V, len(grp)):
                    closed = True
                    break
            if not closed and len(mins) >= 2:
                r = wcache.get(H)
                if r is None:
                    r = wcache[H] = weighted_cert(S, mins)
                closed = r
            if closed:
                stats["c_pool"] += 1
                continue
        free = full & ~D
        if den * bin(free).count("1") <= N:
            stats["c_count"] += 1
            continue
        und = free & ~H
        # greedy clique cover of undecided words in the incompatibility graph
        cl = []
        for x in bits(und):
            for k in range(len(cl)):
                if (cl[k] >> x) & 1:
                    cl[k] &= inc[x]
                    break
            else:
                cl.append(inc[x])
        if den * (bin(H).count("1") + len(cl)) <= N:
            stats["c_clique"] += 1
            continue
        if not und:
            return False, stats, "leaf with all words decided: H=%s" % sorted(bits(H))
        # branch word: maximise min(#undecided above, #undecided below)
        best, bx = -1, None
        for x in bits(und):
            s = min(bin(up[x] & und).count("1"), bin(down[x] & und).count("1"))
            if s > best:
                best, bx = s, x
        stack.append((H, D | down[bx]))                       # bx not a hit
        stack.append((H | up[bx], D | downclose(S, inc[bx])))  # bx a hit
    return True, stats, ""


def selftest(n, trials=3000, seed=12345, inclusive=False):
    """Exact check of the precomputed tables against random integer a in K:
    impossible words are never hits, incompatible pairs are never both hits."""
    import random
    rng = random.Random(seed)
    S = make(n, inclusive)
    bad = 0
    for _ in range(trials):
        a = sorted((rng.choice([rng.randint(0, 3), rng.randint(0, 40), rng.randint(0, 1000)])
                    for _ in range(n)), reverse=True)
        if not any(a):
            continue
        a2 = sum(t * t for t in a)
        hits = 0
        for x, w in enumerate(S["words"]):
            d = sum(p * q for p, q in zip(a, w))
            if d > 0 and (d * d >= 2 * a2 if inclusive else d * d > 2 * a2):
                hits |= 1 << x
        if hits & S["imp"]:
            bad += 1
        for x in bits(hits):
            if S["inc"][x] & hits:
                bad += 1
                break
        # up-set check (F1)
        for x in bits(hits):
            if S["up"][x] & ~hits:
                bad += 1
                break
    return bad


def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        for n in range(2, 9):
            print("selftest n=%d violations=%d" % (n, selftest(n)), flush=True)
    ns = [int(a) for a in args if a.isdigit()] or list(range(1, 10))
    runs = [("target 1/8 strict", 8, False)]
    if "--nocontrol" not in args:
        runs += [("CONTROL 1/9 strict", 9, False), ("CONTROL 1/8 inclusive", 8, True)]
    for label, den, incl in runs:
        for n in ns:
            if label.startswith("CONTROL") and n > 6:
                continue
            t0 = time.process_time()
            ok, st, why = solve(n, den, incl)
            print("%-22s n=%2d  %s  nodes=%d contra=%d pool=%d count=%d clique=%d  cpu=%.1fs %s"
                  % (label, n, "CLOSED" if ok else "NOT CLOSED", st["nodes"], st["c_contra"],
                     st["c_pool"], st["c_count"], st["c_clique"], time.process_time() - t0, why),
                  flush=True)


if __name__ == "__main__":
    main()
