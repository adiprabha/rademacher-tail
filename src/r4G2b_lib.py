"""R4-G2b shared helpers: parse the external row tables WITHOUT executing the external scripts,
exact arithmetic in Q(sqrt D), and the certificate functions written from the TEXT of
memos/external_round4.md sections 4-5 (not copied from one.py / two.py).
"""
import ast
from fractions import Fraction as Fr
from math import isqrt

ONE_PY = "src/ext_round4/one.py"
TWO_PY = "src/ext_round4/two.py"
SCALE = 10 ** 9


def load_n1_rows():
    src = open(ONE_PY).read()
    i = src.index("n1_rows = [") + len("n1_rows = ")
    j = src.index("\nif __name__")
    return ast.literal_eval(src[i:j].strip())


def load_n2_rows():
    src = open(TWO_PY).read()
    i = src.index("ROWS_N2 = [") + len("ROWS_N2 = ")
    j = src.index("\ndef check_n2")
    return ast.literal_eval(src[i:j].strip())


# ------------------------------------------------------------------ exact numbers p + q*sqrt(D)
class Surd:
    __slots__ = ("p", "q", "D")

    def __init__(self, p, q, D):
        self.p = Fr(p)
        self.q = Fr(q)
        self.D = D

    def _c(self, o):
        if isinstance(o, Surd):
            return o
        return Surd(o, 0, self.D)

    def __add__(self, o):
        o = self._c(o)
        return Surd(self.p + o.p, self.q + o.q, self.D)

    __radd__ = __add__

    def __neg__(self):
        return Surd(-self.p, -self.q, self.D)

    def __sub__(self, o):
        o = self._c(o)
        return Surd(self.p - o.p, self.q - o.q, self.D)

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        return Surd(self.p * o.p + self.q * o.q * self.D, self.p * o.q + self.q * o.p, self.D)

    __rmul__ = __mul__

    def inv(self):
        den = self.p * self.p - self.q * self.q * self.D
        if den == 0:
            raise ZeroDivisionError
        return Surd(self.p / den, -self.q / den, self.D)

    def __truediv__(self, o):
        o = self._c(o)
        return self * o.inv()

    def sign(self):
        p, q = self.p, self.q
        if q == 0:
            return (p > 0) - (p < 0)
        if p == 0:
            return (q > 0) - (q < 0)
        if p > 0 and q > 0:
            return 1
        if p < 0 and q < 0:
            return -1
        s = p * p - q * q * self.D          # sign of p^2 - q^2 D
        if s == 0:
            return 0
        if p > 0:                            # q < 0: positive iff p^2 > q^2 D
            return 1 if s > 0 else -1
        return -1 if s > 0 else 1            # p < 0 < q

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __le__(self, o):
        return (self - o).sign() <= 0

    def __gt__(self, o):
        return (self - o).sign() > 0

    def __ge__(self, o):
        return (self - o).sign() >= 0

    def __eq__(self, o):
        return (self - o).sign() == 0

    def __hash__(self):
        raise TypeError

    def floor(self):
        # floor(p + q sqrtD): start from an integer-sqrt approximation, then correct exactly
        qn, qd = self.q.numerator, self.q.denominator
        # q*sqrt(D) = sign * sqrt(qn^2 D)/qd
        approx = Fr(isqrt(qn * qn * self.D), qd)
        if qn < 0:
            approx = -approx
        k = (self.p + approx).__floor__()
        while self < k:
            k -= 1
        while self >= k + 1:
            k += 1
        return k

    def __float__(self):
        return float(self.p) + float(self.q) * self.D ** 0.5

    def __repr__(self):
        return f"({self.p}+{self.q}*sqrt({self.D}))"


def floor_any(x):
    if isinstance(x, Surd):
        return x.floor()
    return Fr(x).__floor__()


# ------------------------------------------------------------------ n = 1 row object (from the text of section 4)
class Row1:
    def __init__(self, head, data):
        N, a0, b0, r, R, E = head
        self.N, self.a0, self.b0, self.r, self.R, self.E = N, a0, b0, r, R, E
        self.L = R if r > 0 else 0
        self.M = E * N
        self.V = b0 * N - r * r
        self.F = {i - self.L: val for i, val in enumerate(data)}
        A0 = max(2 * N, a0)
        B0 = max(Fr(2 * N), Fr(a0) + Fr(N, 2))
        C0 = max(B0 + 2 * N, Fr(2 * a0 + N))
        self.T0 = [Fr(A0), B0, C0, Fr(A0 + 2 * N), B0 + 2 * N, C0 + 2 * N]
        if r == 0:
            self.T = list(self.T0)
        else:
            self.T = [q - R for q in self.T0] + [q + 2 * r - R for q in self.T0]
        self.len_data = len(data)
        self._G = None

    # J as a function of the real number Ny (document line 265)
    def J(self, Ny):
        N, r, R, L = self.N, self.r, self.R, self.L
        val = 0
        if Ny >= -L and Ny <= 2 * N + 2 * r - L:
            val += 1
        if r > 0 and Ny >= R and Ny <= 2 * N - R:
            val += 1
        for q in self.T:
            if Ny > q:
                val -= 1
        return val

    def D_text(self, i):
        N, r, R, L = self.N, self.r, self.R, self.L
        return int(i < 2 * N + 2 * r - L) + int(r > 0 and R <= i < 2 * N - R) - sum(1 for q in self.T if q <= i)

    def G(self):
        if self._G is None:
            L, M, N, F = self.L, self.M, self.N, self.F
            G = {-L - 1: 0}
            for i in range(-L, M):
                G[i] = min(i * F[i], i * F[i + 1]) + N * SCALE * self.D_text(i)
            G[M] = M * F[M] - N * SCALE * len(self.T)
            self._G = G
        return self._G

    def cell(self, Ny):
        """index of the cell containing the real number Ny: -L-1 (left exterior), -L..M-1, M (right exterior)."""
        k = floor_any(Ny)
        if k < -self.L:
            return -self.L - 1
        if k >= self.M:
            return self.M
        return k

    def f_times_S(self, Ny):
        """S * f(y) at real Ny (piecewise linear, constant outside)."""
        k = self.cell(Ny)
        if k < -self.L:
            return 0
        if k >= self.M:
            return self.F[self.M]
        return self.F[k] + (Ny - k) * (self.F[k + 1] - self.F[k])

    def g_times_VS_over_N(self, Ny):
        """(V S / N) * g(y) = G_cell."""
        return self.G()[self.cell(Ny)]


# ------------------------------------------------------------------ n = 2 row object (from the text of section 5)
def S_tuple(w):
    """the tuple S(w) of document line 355."""
    return [max(3, w), w + Fr(1, 2), w + 2, w + 2, w + Fr(5, 2), w + Fr(5, 2), 2 * w + 2,
            w + 4, w + Fr(9, 2), 2 * w + 4, 2 * w + 4, 2 * w + 6]


class Row2:
    def __init__(self, row):
        l, u, J, B, G = row
        self.l, self.u, self.J, self.B = l, u, J, B
        self.M = 10 * J
        self.raw = list(G)
        full = list(G) + [G[-1]] * (self.M + J + 1 - len(G))
        self.Gn = {i - J: val for i, val in enumerate(full)}       # numerators, index -J..M
        self.S = S_tuple(Fr(l, 8))

    def Gext(self, i):
        if i < -self.J:
            return self.Gn[-self.J]
        if i > self.M:
            return self.Gn[self.M]
        return self.Gn[i]

    def cell(self, t):
        k = floor_any(t * self.J)
        if k < -self.J:
            return -self.J - 1
        if k >= self.M:
            return self.M
        return k

    def g_times_B(self, t):
        k = self.cell(t)
        if k < -self.J:
            return self.Gn[-self.J]
        if k >= self.M:
            return self.Gn[self.M]
        return self.Gn[k] + (t * self.J - k) * (self.Gn[k + 1] - self.Gn[k])

    def H(self, t):
        val = 1 if (t >= -1 and t <= 1) else 0
        for s in self.S:
            if t > s:
                val -= 1
        return val

    def A(self, i):
        J, B, M = self.J, self.B, self.M
        if i == -J - 1:
            return 0
        if i == M:
            return M * self.Gn[M] - 12 * J * B
        ind = 1 if -J <= i < J else 0
        cnt = sum(1 for s in self.S if J * s < i + 1)
        return i * self.Gn[i + (1 if i < 0 else 0)] + J * B * (ind - cnt)
