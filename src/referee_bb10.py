"""Referee: exact-rational branch and bound proving P5 (C-0037) is disjoint from
Barritz Sec. 10 region {a8 >= 3/10} (hence also from Thm 8.1, a8^2 >= 43/400).

Reduction (proved in memos/novelty_table.md): with a1>=a2>=a3>=a4>=...>=a8>=m=3/10,
L3 = sum_{i>=4} a_i >= Lmin := max(Q3/a4, a4 + 4m), Q3 = 1-a1^2-a2^2-a3^2, and the
P5 sum S(L) = sum_{levels T < L} (L - T + 2 a4) is nondecreasing in L.  So it is
enough that S(Lmin) > 2h on the feasible set
  {m <= a4 <= a3 <= a2 <= a1, a1^2+a2^2+a3^2+a4^2 <= 1-4m^2}.
Boxes in (a1,a2,a3,a4) are split until an interval lower bound of S(Lmin) - 2h is
> 0 or the box is infeasible.  All arithmetic in Fractions; sqrt2 enclosed by
rationals checked by squaring.  Usage: python3 -m src.referee_bb10 [m_num m_den]
"""
from fractions import Fraction as F
import sys
import hashlib

S2L, S2H = F(141421356237, 10**11), F(141421356238, 10**11)
assert S2L * S2L < 2 < S2H * S2H


def lower_margin(b, m):
    (l1, u1), (l2, u2), (l3, u3), (l4, u4) = b
    # feasibility
    if u1 < l2 or u2 < l3 or u3 < l4:
        return "infeasible"
    lo_ss = l1 * l1 + l2 * l2 + l3 * l3 + l4 * l4
    if lo_ss > 1 - 4 * m * m:
        return "infeasible"
    h_hi = S2H - l1 - l2
    Q3_lo = 1 - u1 * u1 - u2 * u2 - u3 * u3
    Lmin_lo = max(Q3_lo / u4, l4 + 4 * m)
    hl = S2L - u1 - u2
    hu = h_hi
    levels = [(hl + 2 * l2 - u3, hu + 2 * u2 - l3), (hl + 2 * l1 - u3, hu + 2 * u1 - l3),
              (hl + 2 * l2 + l3, hu + 2 * u2 + u3), (hl + 2 * l1 + l3, hu + 2 * u1 + u3),
              (hl + 2 * l1 + 2 * l2 - u3, hu + 2 * u1 + 2 * u2 - l3),
              (hl + 2 * l1 + 2 * l2 + l3, hu + 2 * u1 + 2 * u2 + u3)]
    S_lo = F(0)
    for (tl, th) in levels:
        if th < Lmin_lo:
            S_lo += Lmin_lo - th + 2 * l4
    return S_lo - 2 * h_hi


def main():
    m = F(3, 10)
    if len(sys.argv) == 3:
        m = F(int(sys.argv[1]), int(sys.argv[2]))
    top = F(61, 100)
    stack = [((m, top), (m, top), (m, top), (m, top))]
    proved = infeas = 0
    worst = None
    nodes = 0
    while stack:
        b = stack.pop()
        nodes += 1
        r = lower_margin(b, m)
        if r == "infeasible":
            infeas += 1
            continue
        if r > 0:
            proved += 1
            if worst is None or r < worst[0]:
                worst = (r, b)
            continue
        widths = [u - l for (l, u) in b]
        i = max(range(4), key=lambda j: widths[j])
        if widths[i] < F(1, 10**6):
            print("FAILED box", [(float(l), float(u)) for l, u in b], float(r))
            return 1
        l, u = b[i]
        mid = (l + u) / 2
        for half in ((l, mid), (mid, u)):
            nb = list(b)
            nb[i] = half
            stack.append(tuple(nb))
    out = f"m={m} nodes={nodes} proved={proved} infeasible={infeas} min_margin={float(worst[0]):.6g} at {[(float(l), float(u)) for l, u in worst[1]]}"
    print(out)
    print("sha256", hashlib.sha256(out.encode()).hexdigest())
    print("RESULT: P5 disjoint from {a8 >= m} : PROVED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
