"""Reviewer XA: table properties used in the strictness proof (all rows, integers only).

  python3 -m src.r6XA_tab
"""
from src.ext_round4 import one, two


def n1():
    worst = None
    kinds = {0: 0, 1: 0}
    for (N, a, b, r, R, E), F in one.n1_rows:
        L = R if r else 0
        M = E * N
        assert len(F) == M + L + 1 and F[0] == 0
        Z = max(i for i, t in enumerate(F, -L) if t == 0)       # last zero of F
        A0 = max(2 * N, a)
        # (P1) F_i > 0 for every i > 2N - L  (hence for every i > A0 - L), and F_M > 0
        assert Z <= 2 * N - L <= A0 - L and Z < M and F[-1] > 0, (N, a, b, r, R, E)
        assert all(F[i + L] > 0 for i in range(2 * N - L + 1, M + 1))
        # stronger facts actually observed
        assert Z <= (1 if r == 0 else -1)
        kinds[int(r > 0)] += 1
        gap = (2 * N - L - Z, N)
        if worst is None or gap[0] * worst[1] < worst[0] * gap[1]:
            worst = gap
    print("n=1: %d rows (r=0: %d, r>0: %d): F_i>0 for all i>2N-L and F_M>0 on every row;"
          " last zero index Z<=1 (r=0), Z<=-1 (r>0); least margin (2N-L-Z)/N = %d/%d"
          % (len(one.n1_rows), kinds[0], kinds[1], worst[0], worst[1]))


def n2():
    last = 8
    for l, u, J, B, G in two.ROWS_N2:
        assert l == last < u
        last = u
        assert G[0] == 0 and G == sorted(G) and B > 0 and len(G) >= 2
        p1 = min(i for i, t in enumerate(G) if t > 0)          # list position; grid point -1 + p1/J
        # (P2) g(t) > 0 for every t > -1 + (p1-1)/J ; need this point <= 1 (then g>0 on t>1)
        assert p1 - 1 <= 2 * J, (l, u)
        assert p1 <= 2                                          # observed: g>0 on t > -1 + 1/J
        assert len(G) - 1 >= 2 * J or G[-1] > 0                 # g(1) > 0
        gval1 = G[min(2 * J, len(G) - 1)]
        assert gval1 > 0
    assert last == 80
    print("n=2: %d rows: consecutive boxes l/8..u/8 from 1 to 10 (so every w in [1,10) lies in a row with l<=8w<u);"
          " G[0]=0 (g=0 on t<=-1), first positive numerator at list position <=2 (g>0 for t>-1+1/J), g(1)>0 on every row"
          % len(two.ROWS_N2))


if __name__ == "__main__":
    print("check_n1:", one.check_n1())
    print("check_n2:", two.check_n2())
    n1()
    n2()
