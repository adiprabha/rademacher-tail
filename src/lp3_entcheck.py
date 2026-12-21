"""Falsification test of the Haagerup p->2+ consequence used by the ENT row:
for a Rademacher sum S with E S^2 = q > 0:  E[S^2 log(S^2/q)] <= (2 - gamma - log 2) q.
Exact rational brackets of every log (src.lp3_entropy.log_br); upper bound of LHS vs lower
bound of c.   python3 -m src.lp3_entcheck MAXENTRY MAXLEN
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations_with_replacement

from src.lp3_entropy import log_br, LN2, GAMMA_LO
from src.lp3_fakes import rad_law

GAMMA_HI = Fr(5772156649015329, 10 ** 16)
C_LO = 2 - GAMMA_HI - LN2[1]


def main():
    M, N = int(sys.argv[1]), int(sys.argv[2])
    n, worst = 0, None
    for k in range(1, N + 1):
        for ws in combinations_with_replacement(range(1, M + 1), k):
            law = rad_law(ws)
            q = sum(w * w for w in ws)
            up = Fr(0)
            for v, p in law.items():
                if v:
                    up += p * v * v * log_br(v * v / q)[1]
            r = up / q
            assert r <= C_LO, (ws, float(r))
            n += 1
            if worst is None or r > worst[0]:
                worst = (r, ws)
    print(f"{n} lists (entries 1..{M}, length 1..{N}): max E[S^2 log(S^2/q)]/q <= {float(worst[0]):.10f} at {worst[1]}"
          f" < c_lo = {float(C_LO):.12f}; 0 violations")


if __name__ == "__main__":
    main()
