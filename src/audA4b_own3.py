"""Auditor A4b, Stage 1: second, deliberately crude and self-contained certificate for my own
minorant.  Uses NO function from audA4b_lib: only 3.1415 < pi < 3.1416, 1.41421 < sqrt2 < 1.41422
(both checked below from first principles), short Taylor sums, integers and Fractions.

    python3 -m src.audA4b_own3
"""
from fractions import Fraction as F

C = [392908, 665891, 130561, -186026, -121755, 103354, 74726, -40893, -65878, 47100]


def main():
    # sqrt2: squares
    s_lo, s_hi = F(141421, 100000), F(141422, 100000)
    assert s_lo ** 2 < 2 < s_hi ** 2
    # pi: Archimedes-free check via Machin with 8 / 3 terms, alternating brackets
    def atan_inv(q, n):          # partial sums S_{n-1}, S_n of arctan(1/q)
        s = [F(0)]
        for k in range(n + 1):
            s.append(s[-1] + F((-1) ** k, (2 * k + 1) * q ** (2 * k + 1)))
        return min(s[-1], s[-2]), max(s[-1], s[-2])
    a5, a239 = atan_inv(5, 8), atan_inv(239, 3)
    p_lo_true, p_hi_true = 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]
    p_lo, p_hi = F(31415, 10000), F(31416, 10000)
    assert p_lo < p_lo_true and p_hi_true < p_hi
    l_lo, l_hi = p_lo / (2 * s_hi), p_hi / (2 * s_lo)          # lambda = pi/(2 sqrt2)
    assert F(111068, 100000) < l_lo and l_hi < F(111073, 100000)
    l_lo, l_hi = F(111068, 100000), F(111073, 100000)

    def cos_low(x):              # 1 - x^2/2 + x^4/24 - x^6/720 + x^8/40320 - x^10/3628800
        assert 0 <= x and x * x <= 2      # terms decrease, series alternates, last term negative
        return 1 - x**2 / 2 + x**4 / 24 - x**6 / 720 + x**8 / 40320 - x**10 / 3628800

    def exp_neg_up(u):           # e^{-u} <= 1 / sum_{k<=60} u^k/k!   (u >= 0)
        assert u >= 0
        s, t = F(0), F(1)
        for k in range(61):
            s += t
            t = t * u / (k + 1)
        return 1 / s

    total = F(C[0], 10 ** 6)
    for j in range(1, 10):
        if j <= 5:
            assert j * l_hi < 2 * p_lo                       # t < 2 pi
            hi = exp_neg_up((j * l_lo) ** 2 / 2)
            x = j * l_hi / 4
            lo = cos_low(x) ** 16 if (x * x <= 2 and cos_low(x) > 0 and 2 * x < p_lo) else F(0)
        else:
            assert j * l_lo > 2 * p_hi and j * l_hi < 4 * p_lo
            s = 4 * p_lo - j * l_hi
            hi = exp_neg_up(s * s / 2)
            lo = -hi
        use = lo if C[j] > 0 else hi
        total += F(C[j], 10 ** 6) * use
        print(f"j={j} use {'lo' if C[j] > 0 else 'hi'} = {float(use):.10e}")
    tail = 2 * exp_neg_up(F(9))
    final = total - tail
    assert final > F(7561, 10000)
    print(f"crude certificate: sum >= {float(total):.8f}, tail <= {float(tail):.8f}, "
          f"final >= {float(final):.8f} > 0.7561 (comparison exact; floats only printed)")


if __name__ == "__main__":
    main()
