"""Round 6 geometry pass 2: Theorem A with an arbitrary head {1,2,k}.

    python3 -m src.r6G_heads N M

Exhaustive over sorted integer vectors a1>=...>=aN>=1, entries <= M.
Exact: S = sqrt(2|a|^2) is never evaluated; x <= S  <=>  x <= 0 or x^2 <= 2|a|^2.
For every vector with a3 > h (n >= 1), c0 > 0 and N >= 4: for each head k (3 <= k <= N with
a1+a2+ak >= S), expose the other residual entries in decreasing order, stop at the first prefix
y >= u_k = a1+a2+ak-S, and test the Theorem-A criterion C_{c_E}(theta_E) > 0 where
c_E = (a1-y, a2-y, ak-y, unexposed rest), theta_E = S - 2y.
Reports: G3 = vectors where head k=3 fails for all events (the first worker's G);
G_all = vectors where every admissible head fails.
"""
import itertools
import sys


def le_S(x, n2):  # x <= S
    return x <= 0 or x * x <= n2


def lt_S(x, n2):
    return x < 0 or x * x < n2


def c0_pos(a, n2):
    for rho in itertools.product((1, -1), repeat=len(a) - 2):
        r = abs(sum(p * q for p, q in zip(a[2:], rho)))
        if le_S(r + a[0] + a[1], n2):
            return True
    return False


def C_pos(c, y, n2):
    """C_c(theta) > 0 with theta = S - 2y: some signing of the non-top-pair coords has
    |Z| <= S - 2y - p1 - p2."""
    b = sorted((abs(v) for v in c), reverse=True)
    if len(b) < 3:
        return None  # p_E = 0 automatically: handled as 'strict' by caller
    p1, p2, rest = b[0], b[1], b[2:]
    for rho in itertools.product((1, -1), repeat=len(rest)):
        z = abs(sum(p * q for p, q in zip(rest, rho)))
        if le_S(z + 2 * y + p1 + p2, n2):
            return True
    return False


def head_ok(a, k, n2):
    """True if head {1,2,k} gives an event with C>0 (or an event whose c_E has <=2 nonzero coords,
    p_E = 0 < 1/8)."""
    hs = a[0] + a[1] + a[k]
    if not le_S(-hs, n2) or not (hs * hs >= n2):
        return False
    order = [a[i] for i in range(2, len(a)) if i != k]  # already decreasing
    found = [False]

    def rec(i, y):
        if found[0]:
            return
        if i == len(order):
            return
        for s in (1, -1):
            y2 = y + s * order[i]
            # stopped iff y2 >= u  <=>  S >= hs - y2
            if le_S(hs - y2, n2):
                c = [a[0] - y2, a[1] - y2, a[k] - y2] + order[i + 1:]
                if sum(1 for v in c if v != 0) <= 2:
                    found[0] = True
                    return
                if C_pos(c, y2, n2):
                    found[0] = True
                    return
            else:
                rec(i + 1, y2)

    rec(0, 0)
    return found[0]


def main():
    N, M = int(sys.argv[1]), int(sys.argv[2])
    tot = g3 = gall = g3d = galld = 0
    exd = []
    ex3 = []
    exall = []
    bestk = {}
    for t in itertools.combinations_with_replacement(range(M, 0, -1), N):
        a = list(t)
        n2 = 2 * sum(v * v for v in a)
        # region: a3 > h  <=>  a1+a2+a3 > S
        s3 = a[0] + a[1] + a[2]
        if not (s3 > 0 and s3 * s3 > n2):
            continue
        if not c0_pos(a, n2):
            continue
        tot += 1
        if head_ok(a, 2, n2):
            continue
        g3 += 1
        if len(ex3) < 5:
            ex3.append(a)
        ok = None
        for k in range(3, N):
            if head_ok(a, k, n2):
                ok = k
                break
        if len(set(a)) == N:
            g3d += 1
            if ok is None:
                galld += 1
                if len(exd) < 10:
                    exd.append(a)
        if ok is None:
            gall += 1
            if len(exall) < 20:
                exall.append(a)
        else:
            bestk[ok] = bestk.get(ok, 0) + 1
    print("N", N, "M", M, "region c0>0 (a3>h)", tot, "G3", g3, "G_all", gall)
    print("distinct-entry vectors: G3", g3d, "G_all", galld, "examples", exd)
    print("rescued by head index (0-based k):", bestk)
    print("G3 examples", ex3)
    print("G_all examples", exall)


if __name__ == "__main__":
    main()
