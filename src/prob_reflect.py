"""Test of the (false) sufficient condition from the reflection bound:
    Pr(max_k R_k > sqrt2 - a) <= 1/4,
R_k partial sums of the residual (weights w[1:], taken in nonincreasing order),
a = w[0]/W.  Also reports max over the family of Pr(S > sqrt2) via (G1+G2)/4 and
max of G1+G2 restricted to G2 > 0.  Exact integer DP with an absorbing state.
Usage: python3 -m src.prob_reflect M   (families (A,1^m), (A,B,1^m), A,B<=M, m<=8M)
"""
import sys
import hashlib
from fractions import Fraction

from src.prob_onestep import onestep


def pr_max_exceeds(w):
    w1, res = int(w[0]), [int(x) for x in w[1:]]
    W2 = sum(int(x) ** 2 for x in w)

    def over(r):
        return r + w1 > 0 and (r + w1) ** 2 > 2 * W2

    dist = {0: 1}
    absorbed = 0
    for x in res:
        new = {}
        absorbed *= 2
        for r, c in dist.items():
            for y in (r + x, r - x):
                if over(y):
                    absorbed += c
                else:
                    new[y] = new.get(y, 0) + c
        dist = new
    return Fraction(absorbed, 2 ** len(res))


def main():
    M = int(sys.argv[1])
    h = hashlib.sha256()
    worst = (Fraction(-1), None)
    viol = 0
    best_g2pos = (Fraction(-1), None)
    cnt = 0
    for A in range(1, M + 1):
        for B in range(0, A + 1):
            for m in range(0, 8 * M + 1):
                w = (A,) + ((B,) if B else ()) + (1,) * m
                if max(w[1:] or (0,)) > A:
                    continue
                cnt += 1
                p = pr_max_exceeds(w)
                g1, g2, _, _ = onestep(w)
                h.update(("%s:%s\n" % (",".join(map(str, w)), p)).encode())
                if p > Fraction(1, 4):
                    viol += 1
                    if p > worst[0]:
                        worst = (p, w, g1 + g2)
                if g2 > 0 and g1 + g2 > best_g2pos[0]:
                    best_g2pos = (g1 + g2, w)
    print("lists:", cnt)
    print("violations of Pr(max R_k > sqrt2-a) <= 1/4:", viol)
    print("worst (p, w, G1+G2):", worst)
    print("max G1+G2 among G2>0:", best_g2pos)
    print("sha256:", h.hexdigest())


if __name__ == "__main__":
    main()
