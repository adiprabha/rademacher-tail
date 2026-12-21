"""RB Stage 2: exact check of audit_N2 (iii) stopping proof, own code.
Integer weights; S = sqrt(D), D = 2W.  Numbers p + q*S with integer p, q; sign exact."""
import random, sys
from collections import Counter
from itertools import product
from src.r5RB_tests import gen_X, boundary_X, dist, ge_s2


def sgn(p, q, D):                      # sign of p + q*sqrt(D)
    if q == 0:
        return (p > 0) - (p < 0)
    if p >= 0 and q >= 0:
        return 1 if (p or q) else 0
    if p <= 0 and q <= 0:
        return -1
    lhs, rhs = p * p, q * q * D        # compare |p| with |q| sqrt D
    if lhs == rhs:
        return 0
    big_p = lhs > rhs
    return (1 if p > 0 else -1) if big_p else (1 if q > 0 else -1)


def check(a, fails, stats):
    N = len(a); W = sum(x * x for x in a); D = 2 * W
    s1, s2, s3 = a[:3]; sig = s1 + s2 + s3          # u = sig - S  -> (sig, -1)
    heads = [I for k in range(4) for I in __import__('itertools').combinations(range(3), k)]
    A = {I: sum(a[i] for i in I) for I in heads}
    # t_I = 2A_I - u = (2A_I - sig) + S
    def F(name, ok):
        stats[name] += 1
        if not ok:
            fails[name] += 1
    F("1_a3_gt_u", sgn(s3 - sig, 1, D) > 0)
    for I in heads:
        if I:
            F("1_tI_gt_u_ge0", sgn(2 * A[I] - 2 * sig, 2, D) > 0 and sgn(sig, -1, D) >= 0)
    rest = a[3:]
    Rd = dist(rest)
    # reflection identity  P(R > -u) == 1 - P(R >= u)
    tot = 2 ** len(rest)
    lhs = sum(m for r, m in Rd.items() if sgn(r + sig, -1, D) > 0)       # r > -u  <=> r + sig - S > 0
    geu = sum(m for r, m in Rd.items() if sgn(r - sig, 1, D) >= 0)      # r >= u
    F("2_reflection", lhs == tot - geu)
    star_lhs = sum(m for r, m in Rd.items() for I in heads if I and sgn(r - 2 * A[I] + sig, -1, D) > 0)
    # enumerate stopping events over prefixes
    stopped_ge = 0; stopped_hits = 0
    def rec(m, y, weight_exp):          # m = next index (0-based within rest), y prefix sum
        nonlocal stopped_ge, stopped_hits
        if m == len(rest):
            return
        for e in (1, -1):
            yy = y + e * rest[m]
            if sgn(yy - sig, 1, D) >= 0:                    # y >= u : stop at index m
                event(m, yy, weight_exp + 1)
            else:
                rec(m + 1, yy, weight_exp + 1)
    def event(mi, y, k):
        nonlocal stopped_ge, stopped_hits
        stats["events"] += 1
        am = rest[mi]
        F("3_y_minus_u_ge0", sgn(y - sig, 1, D) >= 0)
        F("3_y_minus_u_le_am", sgn(y - sig - am, 1, D) <= 0)
        pre = rest[:mi + 1]
        s = sum(x * x for x in pre); Sm = sum(pre)
        F("3_s_ge_amSum", s >= am * Sm)
        F("3_amSum_ge_amy", am * Sm >= am * y)
        F("3_amy_ge_y(y-u)", sgn(am * y - y * (y - sig), y, D) >= 0)   # am*y - y*(y - sig + S)
        F("3_s2_minus_2y_pos", sgn(-2 * y, 1, D) > 0)
        c = [s1 - y, s2 - y, s3 - y] + rest[mi + 1:]
        c2 = sum(x * x for x in c)
        F("4_c2_formula", c2 == (s1*s1+s2*s2+s3*s3) - 2*y*sig + 3*y*y + sum(x*x for x in rest) - s)
        F("4_c2_le_mid", 1 * W - 2 * y * sig + 2 * y * y + 0 >= c2 - 0 if False else
          sgn(W - 2 * y * sig + 2 * y * y + y * sig - c2, -y, D) >= 0)      # 1-2y sig+2y^2+u y  (u y = y sig - y S)
        F("4_mid_le_final", sgn((W - 2*y*sig + 2*y*y + y*sig) - (W + 2*y*y), -y + 2*y, D) <= 0)
        F("4_c2_le_(S-2y)^2/2", sgn(W + 2 * y * y - c2, -2 * y, D) >= 0)
        F("4_nnz_le_N-1", sum(1 for x in c if x != 0) <= N - 1)
        cd = dist(c); ct = 2 ** len(c)
        ih = sum(m for z, m in cd.items() if z > 0 and z * z > 2 * c2)       # IH event at sqrt2|c|
        F("4_IH_instance", 8 * ih <= ct)
        hit = sum(m for z, m in cd.items() if sgn(z + 2 * y, -1, D) > 0)     # z > S - 2y
        F("4_mono", hit <= ih)
        F("4_8row_le1", 8 * hit <= ct)
        Rp = dist(rest[mi + 1:]); rt = 2 ** len(rest[mi + 1:])
        # tau_I = 2A_I - u + (1-2|I|) y = (2A_I - sig + (1-2|I|)y) + S ; t_I - y = (2A_I - sig - y) + S
        for I in heads:
            tp = 2 * A[I] - sig + (1 - 2 * len(I)) * y
            if I:
                F("4_tau_le_t-y", tp <= 2 * A[I] - sig - y)
        sumI = sum(m for r, m in Rp.items() for I in heads if I and sgn(r - (2*A[I] - sig - y), -1, D) > 0)
        ge = sum(m for r, m in Rp.items() if sgn(y + r - sig, 1, D) >= 0)
        le = sum(m for r, m in Rp.items() if sgn(r - y + sig, -1, D) <= 0)   # R' <= y - u
        F("4_sym_identity", ge == le)
        F("4_event_ineq", sumI <= ge)
        stopped_hits += sumI * 2 ** (len(rest) - k - len(rest[mi + 1:]))
        stopped_ge += ge * 2 ** (len(rest) - k - len(rest[mi + 1:]))
    rec(0, 0, 0)
    F("5_sum_matches", stopped_hits == star_lhs)
    F("5_star", star_lhs <= geu and stopped_ge <= geu)
    direct = sum(m for z, m in dist(a).items() if z > 0 and z * z > D)
    F("tail_le_1_8", 8 * direct <= 2 ** N)


def main(n, seed):
    rng = random.Random(seed)
    inst = [x for x in boundary_X() if ge_s2(sum(x[:3]), sum(v * v for v in x))]
    inst += [[2, 2, 2, 2], [3, 3, 3, 3], [46, 27, 26, 5], [6, 6, 4, 2], [3, 3, 3, 1, 1, 1, 1, 1, 1]]
    nb = len(inst)
    fails = Counter(); stats = Counter()
    for a in inst:
        check(a, fails, stats)
    i = 0
    while stats["events"] < n or i < 300:
        check(gen_X(rng), fails, stats); i += 1
    print("instances", nb + i, "boundary-built", nb, "stopping events", stats["events"])
    print("checks", dict(stats))
    print("failures", dict(fails))


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
