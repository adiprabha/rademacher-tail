"""Geometry memo check: shifted up-sets of size 2^(n-3)+1 and exact dist(0, conv F).

Geometric form (memos/geometry.md): for unit a, H(a) = {e in {-1,1}^n : a.e > sqrt2}.
A vertex set F lies in some H(a)  <=>  dist(0, conv F) > sqrt2.
WLOG a_1 >= ... >= a_n >= 0, then H(a) is an up-set for the moves
  (i) flip a -1 to +1,  (ii) move a +1 from position j to an empty position i < j.
Target <=> every such up-set F with |F| = 2^(n-3)+1 has dist(0,conv F)^2 <= 2.

Exact: Wolfe's min-norm-point algorithm in Fractions, then an exact optimality
check x.y >= x.x for every y in F (so the reported d^2 is the exact minimum).

Run:  python3 -m src.geom_upsets 7
"""
import sys
import hashlib
from fractions import Fraction


def vec(mask, n):
    return tuple(1 if (mask >> i) & 1 else -1 for i in range(n))


def up_moves(mask, n):
    out = []
    for j in range(n):
        if not (mask >> j) & 1:
            out.append(mask | (1 << j))                       # flip -1 -> +1
    for j in range(n):
        if (mask >> j) & 1:
            for i in range(j):
                if not (mask >> i) & 1:
                    out.append((mask & ~(1 << j)) | (1 << i))  # shift + left
    return out


def upsets_of_size(n, N):
    full = (1 << n) - 1
    ups = {m: up_moves(m, n) for m in range(1 << n)}
    level = {frozenset([full])}
    for _ in range(N - 1):
        nxt = set()
        for F in level:
            for m in range(1 << n):
                if m not in F and all(u in F for u in ups[m]):
                    nxt.add(F | {m})
        level = nxt
    return level


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def solve(A, b):
    """Exact Gaussian elimination; returns None if singular."""
    k = len(A)
    M = [list(map(Fraction, A[r])) + [Fraction(b[r])] for r in range(k)]
    for c in range(k):
        p = next((r for r in range(c, k) if M[r][c] != 0), None)
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        for r in range(k):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[r][k] / M[r][r] for r in range(k)]


def min_norm(points):
    """Wolfe's algorithm, exact. Returns (d2, {point: weight})."""
    pts = list(points)
    S = [pts[0]]
    lam = [Fraction(1)]
    n = len(pts[0])

    def comb(S, w):
        return [sum(w[t] * S[t][i] for t in range(len(S))) for i in range(n)]

    x = comb(S, lam)
    for _ in range(10000):
        xx = dot(x, x)
        y = min(pts, key=lambda p: dot(x, p))
        if dot(x, y) >= xx or y in S:
            break
        S.append(y)
        lam.append(Fraction(0))
        while True:
            k = len(S)
            A = [[dot(S[r], S[c]) for c in range(k)] + [1] for r in range(k)] + [[1] * k + [0]]
            sol = solve(A, [0] * k + [1])
            mu = sol[:k]
            if all(m > 0 for m in mu):
                lam = mu
                break
            theta = min(lam[t] / (lam[t] - mu[t]) for t in range(k) if mu[t] <= 0)
            lam = [lam[t] + theta * (mu[t] - lam[t]) for t in range(k)]
            keep = [t for t in range(k) if lam[t] > 0]
            S = [S[t] for t in keep]
            lam = [lam[t] for t in keep]
        x = comb(S, lam)
    xx = dot(x, x)
    assert sum(lam) == 1 and all(l >= 0 for l in lam)
    assert all(dot(x, p) >= xx for p in pts), "optimality check failed"
    return xx, dict(zip(S, lam))


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    h = hashlib.sha256()
    for n in range(3, nmax + 1):
        N = 2 ** (n - 3) + 1
        fams = upsets_of_size(n, N)
        best, best_fams, n_pairless, n_tight = None, [], 0, 0
        for F in sorted(fams, key=lambda s: sorted(s)):
            P = [vec(m, n) for m in sorted(F)]
            d2, cert = min_norm(P)
            h.update(("%d:%s:%s\n" % (n, sorted(F), d2)).encode())
            # pair certificate: two members at Hamming distance >= n-2
            has_pair = any(bin(a ^ b).count("1") >= n - 2 for a in F for b in F)
            n_pairless += (not has_pair)
            n_tight += (d2 == 2)
            if best is None or d2 > best:
                best, best_fams = d2, [(sorted(F), cert)]
            elif d2 == best:
                best_fams.append((sorted(F), cert))
        print("n=%d N=%d shifted-upsets=%d max dist^2=%s (<=2: %s) tight(=2)=%d pairless=%d"
              % (n, N, len(fams), best, best <= 2, n_tight, n_pairless))
        for F, cert in best_fams[:3]:
            print("   argmax F(+masks, bit0=heaviest)=%s cert=%s"
                  % (F, {''.join('+' if c > 0 else '-' for c in p): str(w) for p, w in cert.items()}))
    print("sha256:", h.hexdigest())


if __name__ == "__main__":
    main()
