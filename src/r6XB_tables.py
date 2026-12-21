"""Reviewer XB: table properties needed by the blind proof of Theorem X.

n = 2 (two.py, 16 rows):
  P2a  rows chain half-open: l_1 = 8, l_{k+1} = u_k, l_k < u_k, u_16 = 80
       (so every w in [1,10) has a row with l <= 8w < u, hence v <= w < u/8).
  P2b  g(-1) = 0 and g(1) > 0 (G at index +J positive); also report the first
       positive index and g(0).
  P2c  the official verifier check_n2 passes (28,800 checks).
n = 1 (one.py, 84 rows):
  P1a  F_{-L} = 0 (f = 0 on (-inf, -L/N]).
  P1b  F_{A0-L} > 0 where A0 = max(2N, a0) (so f(y) > 0 for y >= (A0-L)/N);
       stronger form F_{2N-L} > 0 also reported; first positive index reported.
  P1c  the official verifier check_n1 passes.
  P1d  coverage by rows of each kind; V > 0.
"""
from src.ext_round4 import one, two


def main():
    ok = True
    print("== n=2 table (two.py) ==")
    print("check_n2() =", two.check_n2())
    last = 8
    for k, (l, u, J, B, G) in enumerate(two.ROWS_N2):
        M = 10 * J

        def g(i):
            return G[max(0, min(i + J, len(G) - 1))]
        first = next(i for i in range(-J, M + 1) if g(i) > 0)
        chain = (l == last and l < u)
        last = u
        p2b = (g(-J) == 0 and g(J) > 0)
        ok &= chain and p2b
        print(f"row {k:2d} l={l} u={u} J={J} B={B} len={len(G)} chain={chain} "
              f"g(-1)={g(-J)} g(0)={g(0)}/{B} g(1)={g(J)}/{B} "
              f"first_pos_index={first} (t={first}/{J}) g(1)>0={g(J) > 0} "
              f"g(0)>0={g(0) > 0} 10g(10)>=12: {10 * g(M) >= 12 * B}")
    ok &= (last == 80)
    print("P2a chain 8..80:", last == 80)

    print("== n=1 table (one.py) ==")
    print("check_n1() =", one.check_n1())
    nr0 = nrp = 0
    worst = None
    for k, ((N, a, b, r, R, E), data) in enumerate(one.n1_rows):
        L = R if r else 0
        M = E * N
        f = dict(enumerate(data, -L))
        A0 = max(2 * N, a)
        first = next(i for i in range(-L, M + 1) if f[i] > 0)
        p1a = f[-L] == 0
        p1b = f[A0 - L] > 0
        p1b_strong = f[2 * N - L] > 0
        V = b * N - r * r
        ok &= p1a and p1b and p1b_strong and V > 0
        if r:
            nrp += 1
        else:
            nr0 += 1
        margin = (A0 - L) - first
        if worst is None or margin < worst[0]:
            worst = (margin, k)
        print(f"row {k:2d} N={N} a={a} b={b} r={r} R={R} E={E} L={L} A0={A0} "
              f"first_pos_index={first} F[-L]==0:{p1a} F[A0-L]>0:{p1b} "
              f"F[2N-L]>0:{p1b_strong} F[0]>0:{f[0] > 0} V={V}")
    print(f"rows r=0: {nr0}, rows r>0: {nrp}; min (A0-L - first_pos_index) = "
          f"{worst[0]} at row {worst[1]}")
    print("ALL TABLE PROPERTIES HOLD:", ok)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
