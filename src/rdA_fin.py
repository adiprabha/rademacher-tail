"""Auditor X blind rederivation of statement (A): exact finite check, uniform in K1, K2.

Reformulation (memos/rederive_A.md, step R1): with s = sqrt2*N - K1 - K2, c = K3,
    8*Pr(X > sqrt2 N) = 1 - Q + R,
    Q = Pr(-s-c <= S <= s-c),   R = sum of the 6 tails Pr(S > t_i), t_i = sqrt2 N - L_i,
    L_i in {K1-K2+-c, -K1+K2+-c, -K1-K2+-c}.
(A) <=> R <= Q, and (R == Q => Q == 0).  R == 0 whenever t3 = s+2K2-c >= k.
Enumerates every (K1,K2,c) with t3 < k (proved finite in the memo) and checks exactly.
All arithmetic is integer: S > sqrt(M) - L  <=>  S + L >= isqrt(M) + 1   (M = 2N^2).

usage: python3 -m src.rdA_fin KMAX [KMIN]
"""
import sys
from math import comb, isqrt


def run(kmax, kmin=0):
    worst = None          # min over instances with R > 0 of (Q - R)/2^k  as a fraction (num, den)
    n_inst = 0
    n_eq = 0
    for k in range(kmin, kmax + 1):
        D = 1 << k
        # count[x] = number of sign vectors with S >= x, x integer in [-k-2, k+2]
        ge = {}
        acc = 0
        for x in range(k + 2, -k - 3, -1):
            if (x + k) % 2 == 0 and -k <= x <= k:
                acc += comb(k, (x + k) // 2)
            ge[x] = acc

        def G(x):  # #{S >= x}
            if x > k:
                return 0
            if x < -k:
                return D
            return ge[x]
        for c in range(1, k):
            for K2 in range(c, (k + c + 1) // 2 + 1):
                K1 = K2
                # stopping rule: s >= (sqrt2-1)K1 - K2 >= 0.4142*K1 - K2, so t3 >= 0.4142 K1 + K2 - c;
                # once 0.41*K1 + K2 - c >= k (i.e. 41*K1 >= 100*(k - K2 + c)) we have t3 >= k.
                while 41 * K1 < 100 * (k - K2 + c):
                    M = 2 * (K1 * K1 + K2 * K2 + c * c + k)
                    r = isqrt(M)
                    # t3 = s + 2K2 - c ; S > t3  <=>  S + (K1 - K2 + c) >= r + 1
                    if r + 1 - (K1 - K2 + c) <= k:      # t3 < k possible -> R may be > 0
                        Ls = [K1 - K2 + c, K1 - K2 - c, -K1 + K2 + c, -K1 + K2 - c, -K1 - K2 + c, -K1 - K2 - c]
                        R = sum(G(r + 1 - L) for L in Ls)
                        # Q: S + K1 + K2 + c <= r  and  -S + K1 + K2 - c <= r
                        hi = r - K1 - K2 - c
                        lo = -(r - K1 - K2 + c)
                        Q = G(lo) - G(hi + 1) if hi >= lo else 0
                        n_inst += 1
                        tot = 2 * D * 0  # unused
                        if R > Q or (R == Q and Q > 0):
                            print("FAIL", k, K1, K2, c, "R", R, "Q", Q, flush=True)
                        if Q == 0:
                            n_eq += 1
                        if R > 0:
                            m = (Q - R, D)
                            if worst is None or m[0] * worst[1] < worst[0] * m[1]:
                                worst = (m[0], m[1], k, K1, K2, c)
                    K1 += 1
        print("k", k, "instances_so_far", n_inst, "worst", worst, flush=True)
    print("DONE kmax", kmax, "instances", n_inst, "Q==0 instances(t3<k)", n_eq, "worst (Q-R)/2^k", worst)


if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 0)
