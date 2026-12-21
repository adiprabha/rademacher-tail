"""k-step Gaussian bound G_k (memos/route_gauss3.md, section 'k-step form'), exact tests.

Unit vector, sorted magnitudes; heads a_1..a_k, R_k = rest, s_k = sqrt(Q_k), m'_k = |a_{k+1}|/s_k,
L_k = sum_{i>k}|a_i|, L3'_k = sum_{i>k}|a_i|^3/s_k^3.  For each sigma in {+-1}^k, T_sigma = sqrt2 - sigma.a:
  P(R_k > T) = 0 if T >= L_k;  = 1 if T < -L_k;  else <= Phibar(T/s_k - m'_k) + e,  8e = (4+sqrt(2pi)) L3'_k.
  => 1 - 8Pr >= 1 - 2^{3-k} [ #{T < -L_k} + sum_active (Phibar_hi + e) ]   (rigorous; integer enclosures).
Families: (K,K,K,J^p,1^q) and (K,L,M,J^p,1^q) with a middle scale J; exact slack by exact counting.
Run: python3 -m src.gauss3_kstep
"""
import hashlib
import math
import sys
from fractions import Fraction as F
from itertools import product

from src import gauss3_cert as C
from src.gauss3_test import law, prior

ONE, D, SC = C.ONE, C.D, C.SC


def exact_slack_full(w):
    N2 = 2 * sum(x * x for x in w)
    L = law(list(w))
    hits = sum(cnt for y, cnt in L.items() if y > 0 and y * y > N2)
    return 1 - F(8 * hits, 1 << len(w))


def gk_bound(w, k):
    N = sum(x * x for x in w)
    head, tail = w[:k], w[k:]
    Q = sum(x * x for x in tail)
    if Q == 0:
        return None
    A0 = [math.isqrt((x * x * SC * SC) // N) for x in head]
    slo = math.isqrt((Q * SC * SC) // N)
    shi = slo + 1
    m = tail[0]
    j = C.isqrt_ceil(-((-(m * m * D * D)) // Q))
    Lk = sum(tail)
    sq_lo = F(math.isqrt(Q << 80), 1 << 40)
    e = C.K_S * F(sum(x ** 3 for x in tail)) / (Q * sq_lo) / 8
    ones, act, phisum = 0, 0, 0
    for sg in product((1, -1), repeat=k):
        sw = sum(s * x for s, x in zip(sg, head))
        r = Lk + sw                       # T >= L_k  <=> sqrt(2N) >= L_k + sigma.w
        if r <= 0 or r * r <= 2 * N:
            continue
        r2 = sw - Lk                      # T < -L_k <=> sqrt(2N) < sigma.w - L_k
        if r2 > 0 and r2 * r2 > 2 * N:
            ones += 1
            continue
        act += 1
        # lower bound of T in 2^-S units: R2LO - upper(sigma.a)
        up = sum((A + 1) if s > 0 else -A for s, A in zip(sg, A0))
        nlo = C.R2LO - up
        phisum += ONE - C.phi_lo(C.lo_idx(nlo, slo, shi) - j)
    return 1 - F(8, 1 << k) * (ones + F(phisum, ONE) + act * e)


def fams():
    for K in (20, 30, 40):
        for J in (K // 2, K // 3, K // 4):
            for p in range(1, 9):
                for q in (0, K, 4 * K, K * K // 2, K * K):
                    yield (K, K, K) + (J,) * p + (1,) * q
                    yield (K, (4 * K) // 5, (3 * K) // 5) + (J,) * p + (1,) * q


def main():
    hsh = hashlib.sha256()
    viol = 0
    rows = []
    for w in fams():
        ex = exact_slack_full(w)
        best = (None, None)
        for k in range(3, min(len(w) - 1, 12) + 1):
            b = gk_bound(w, k)
            if b is None:
                continue
            if ex < b:
                print("BOUND VIOLATED", w[:12], len(w), k, float(ex), float(b))
                viol += 1
            if best[0] is None or b > best[0]:
                best = (b, k)
        b3 = gk_bound(w, 3)
        pr = prior(w)
        rows.append((w, ex, b3, best, pr["prev"]))
        hsh.update(("%s %s %s %s\n" % (w[:4] + (len(w),), ex, best[0], best[1])).encode())
        if ex < 0:
            viol += 1

    def short(w):
        out, i = [], 0
        while i < len(w):
            jj = i
            while jj < len(w) and w[jj] == w[i]:
                jj += 1
            out.append("%d^%d" % (w[i], jj - i) if jj - i > 1 else str(w[i]))
            i = jj
        return "(" + ",".join(out) + ")"
    n = len(rows)
    c3 = sum(1 for r in rows if r[2] is not None and r[2] >= 0)
    ck = sum(1 for r in rows if r[3][0] is not None and r[3][0] >= 0)
    newk = [r for r in rows if r[3][0] is not None and r[3][0] >= 0 and not (r[2] is not None and r[2] >= 0)]
    newk_prev = [r for r in newk if not r[4]]
    print("vectors %d; G3 (k=3) covers %d; best G_k (3<=k<=12) covers %d; G_k but not G3: %d, of which not prior: %d"
          % (n, c3, ck, len(newk), len(newk_prev)))
    for r in newk_prev[:12]:
        print("  %s n=%d exact %.5f G3 bound %.4f best G_k bound %.4f at k=%d"
              % (short(r[0]), len(r[0]), float(r[1]), float(r[2]) if r[2] is not None else float("nan"),
                 float(r[3][0]), r[3][1]))
    cov = [r for r in rows if r[3][0] is not None and r[3][0] >= 0]
    if cov:
        wst = min(cov, key=lambda r: r[1])
        print("min exact slack among G_k-covered: %.6f at %s" % (float(wst[1]), short(wst[0])))
        nb = min(cov, key=lambda r: r[3][0])
        print("smallest nonnegative best bound: %.3e (k=%d) exact %.6f at %s"
              % (float(nb[3][0]), nb[3][1], float(nb[1]), short(nb[0])))
    print("violations:", viol, " digest", hsh.hexdigest())
    sys.exit(1 if viol else 0)


if __name__ == "__main__":
    main()
