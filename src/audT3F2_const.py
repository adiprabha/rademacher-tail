"""Auditor T3-F2: exact recomputation of every numerical constant in the proof of Theorem 3
(memos/external_round3.md lines 2249-2433).  All decisions are comparisons of Fractions; e^q is
enclosed by my own rational Taylor enclosure (not the document's formula, which is checked separately).
Floats appear only in the printed 'approx' columns.

Run:  python3 -m src.audT3F2_const
"""
from fractions import Fraction as Fr
from math import comb

FAIL = []


def exp_enc(q, terms=45):
    """Rigorous (lo, hi) with lo <= e^q <= hi for a Fraction q, |q| < 20.
    For q >= 0: partial sum S_N <= e^q <= S_N + q^{N+1}/((N+1)! (1 - q/(N+2)))  (geometric tail, q < N+2)."""
    q = Fr(q)
    if q < 0:
        lo, hi = exp_enc(-q, terms)
        return (1 / hi, 1 / lo)
    assert q < 20 < terms + 2
    s = Fr(0)
    term = Fr(1)
    for i in range(terms + 1):
        s += term
        term = term * q / (i + 1)
    rem = term / (1 - q / (terms + 2))
    return (s, s + rem)


def E_lo(q):
    return exp_enc(q)[0]


def E_hi(q):
    return exp_enc(q)[1]


def check(name, cond, detail=""):
    print("%-58s %s %s" % (name, "OK  " if cond else "FAIL", detail))
    if not cond:
        FAIL.append(name)


def B(n):
    r = (n + 1) // 2
    return comb(2 * r, r)


def main():
    # ---- self-test of my enclosure against known digits of e (as an integer ratio)
    lo, hi = exp_enc(Fr(1))
    e_digits = Fr(27182818284590452353602874713526624977572, 10 ** 40)
    check("enclosure self-test: e in [lo,hi], width < 1e-40", lo <= e_digits + Fr(1, 10 ** 40) and hi >= e_digits
          and hi - lo < Fr(1, 10 ** 40))

    print("\n== A. Case v >= 10 (lines 2249-2271)")
    check("A1 e^{2/10} <= 5/4  (so v e^{2/v} <= 5v/4 for v>=10)", E_hi(Fr(1, 5)) <= Fr(5, 4), "e^0.2~%.6f" % float(E_hi(Fr(1, 5))))
    check("A2 e^5 > 141", E_lo(5) > 141, "e^5~%.4f" % float(E_lo(5)))
    val = (1 + Fr(9, 4) * 10) * exp_enc(-5)[1]
    check("A3 e^{-5}(1+9*10/4) < 1/6", val < Fr(1, 6), "~%.6f vs %.6f" % (float(val), 1 / 6))
    # d/dv [e^{-v/2}(1+9v/4)] = e^{-v/2}(7/4 - 9v/8) < 0 for v > 14/9
    check("A4 derivative factor 7/4 - 9v/8 < 0 at v=10 (linear, decreasing)", Fr(7, 4) - Fr(9, 8) * 10 < 0)
    x = 1 + exp_enc(-2)[1]
    check("A5 (1+e^{-2})^2 < 2", x * x < 2, "1+e^-2~%.6f" % float(x))
    check("A6 B_n^2 >= 2^n for n=0..400", all(B(n) ** 2 >= 2 ** n for n in range(401)))
    check("A6' B_{n+2} >= 2 B_n for n=0..400", all(B(n + 2) >= 2 * B(n) for n in range(401)))
    # the step 'twice the three-tail sum <= (1+e^-2)^n p' needs 2 C (1+e^{-1/2}+e^{-n}) <= 1 ; with C<1/6 and bracket<=3
    worst = 2 * val * (1 + E_hi(Fr(-1, 2)) + 1)
    check("A7 2*C*(1+e^{-1/2}+e^{-n}) <= 1 with C<=A3 value, n=0 worst", worst <= 1, "~%.6f" % float(worst))
    # exact C_eta(1,10) for information (float exploration below in section G)

    print("\n== B. Table of I_eta(i/2), stated trapezoid bound (lines 2353-2380)")
    M = {0: [Fr(13, 2), Fr(41, 10), Fr(29, 10), Fr(11, 5), Fr(9, 5), Fr(3, 2), Fr(13, 10), Fr(6, 5)],
         1: [Fr(28), Fr(151, 10), Fr(9), Fr(59, 10), Fr(21, 5), Fr(16, 5), Fr(13, 5), Fr(11, 5)]}
    for eta in (0, 1):
        for i in range(8):
            v = Fr(i, 2)
            f = [E_hi(Fr((1 + eta) * j, 3) - v * j * j / 18) for j in range(7)]
            U = E_hi(v / 72) / 6 * (f[0] + 2 * sum(f[1:6]) + f[6])
            # fine rigorous upper bound with 240 sub-intervals (same chord argument, excess v*l^2/8) for the slack column
            nfine = 240
            ell = Fr(2, nfine)
            g = [E_hi((1 + eta) * (k * ell) - v * (k * ell) ** 2 / 2, ) for k in range(nfine + 1)]
            Ufine = E_hi(v * ell * ell / 8) * ell / 2 * (g[0] + 2 * sum(g[1:nfine]) + g[nfine])
            # rigorous lower bound: concave exponent => exponent >= chord >= min endpoint on each cell
            gl = [E_lo((1 + eta) * (k * ell) - v * (k * ell) ** 2 / 2) for k in range(nfine + 1)]
            Lfine = ell * sum(min(gl[k], gl[k + 1]) for k in range(nfine))
            check("B  I_%d(%d/2) <= %s via stated 6-panel bound" % (eta, i, M[eta][i]), U <= M[eta][i],
                  "stated-bound=%.5f  true in [%.5f, %.5f]  table=%.4f" % (float(U), float(Lfine), float(Ufine), float(M[eta][i])))

    print("\n== C. Bernstein coefficients for 1+v+v I_eta(v) on [i/2,(i+1)/2], D=2 row (lines 2382-2396)")
    row1 = {0: Fr(9), 1: Fr(61, 5)}
    for eta in (0, 1):
        mx = Fr(0)
        for i in range(7):
            Mi, Mj = M[eta][i], M[eta][i + 1]
            b0 = 1 + Fr(i) * (1 + Mi) / 2
            b1 = 1 + (Fr(i + 1) * (1 + Mi) + Fr(i) * (1 + Mj)) / 4
            b2 = 1 + Fr(i + 1) * (1 + Mj) / 2
            # my own expansion: 1 + ((i+s)/2) (1 + Mi(1-s) + Mj s) == b0(1-s)^2 + 2 b1 s(1-s) + b2 s^2 at 5 points (degree 2)
            for s in (Fr(0), Fr(1, 3), Fr(1, 2), Fr(3, 4), Fr(1)):
                direct = 1 + (Fr(i) + s) / 2 * (1 + Mi * (1 - s) + Mj * s)
                bern = b0 * (1 - s) ** 2 + 2 * b1 * s * (1 - s) + b2 * s ** 2
                assert direct == bern, (eta, i, s)
            mx = max(mx, b0, b1, b2)
            print("   eta=%d i=%d  b0=%s b1=%s b2=%s" % (eta, i, b0, b1, b2))
        check("C  sup_{0<=v<=7/2} C_%d(2,v) <= %s" % (eta, row1[eta]), mx <= row1[eta], "max Bernstein coeff = %s" % mx)

    print("\n== D. Row v >= 7/2, D = 3/2 (lines 2345-2351)")
    check("D1 e^{1/7} < 7/6", E_hi(Fr(1, 7)) < Fr(7, 6), "~%.6f" % float(E_hi(Fr(1, 7))))
    check("D2 e^{4/7} < 9/5", E_hi(Fr(4, 7)) < Fr(9, 5), "~%.6f" % float(E_hi(Fr(4, 7))))
    em = exp_enc(Fr(-21, 16))[1]                       # e^{(D^2/2-D)v} at v=7/2, D=3/2 : exponent -3v/8 = -21/16
    c0 = em * (1 + Fr(7, 2) + Fr(3, 2) * Fr(7, 2) * Fr(7, 6))
    c1 = em * (1 + Fr(7, 2) + Fr(3, 2) * Fr(7, 2) * Fr(9, 5))
    check("D3 C_0(3/2,7/2) <= e^{-21/16}(1+7/2+(21/4)(7/6)) <= 3", c0 <= 3, "~%.5f" % float(c0))
    check("D4 C_1(3/2,7/2) <= e^{-21/16}(1+7/2+(21/4)(9/5)) <= 31/8", c1 <= Fr(31, 8), "~%.5f vs 3.875" % float(c1))
    # monotonicity of phi(v) = e^{-3v/8}(1+v+(3/2) v e^{c/v}), c=(1+eta)^2/2:
    # phi'(v) e^{3v/8} = (5/8 - 3v/8) + e^{c/v} (3/2 - 3c/(2v) - 9v/16); both brackets < 0 for v >= 7/2 (c >= 0)
    check("D5 5/8-3v/8 < 0 and 3/2-9v/16 < 0 at v=7/2 (both decreasing in v; -3c/(2v) <= 0)",
          Fr(5, 8) - Fr(3, 8) * Fr(7, 2) < 0 and Fr(3, 2) - Fr(9, 16) * Fr(7, 2) < 0)

    print("\n== E. Final substitutions into (28) (lines 2410-2419)")
    check("E1 e^{-4} <= 1/54  (1+q <= 55/54, D=2)", E_hi(-4) <= Fr(1, 54), "e^4~%.4f" % float(E_lo(4)))
    check("E2 e^{-3} <= 1/20  (1+q <= 21/20, D=3/2)", E_hi(-3) <= Fr(1, 20), "e^3~%.4f" % float(E_lo(3)))
    check("E3 1+e^{-1} <= 11/8 (D=2)", 1 + E_hi(-1) <= Fr(11, 8))
    check("E4 1+e^{-3/4} <= 3/2 (D=3/2)", 1 + E_hi(Fr(-3, 4)) <= Fr(3, 2))
    check("E5 e^{-6} <= 1/400 (n=3,D=2 and n=4,D=3/2)", E_hi(-6) <= Fr(1, 400), "e^6~%.3f" % float(E_lo(6)))
    check("E6 e^{-9/2} <= 1/80 (n=3,D=3/2)", E_hi(Fr(-9, 2)) <= Fr(1, 80), "e^4.5~%.3f" % float(E_lo(Fr(9, 2))))
    check("E7 e^{-8} <= 1/2000 (n=4,D=2)", E_hi(-8) <= Fr(1, 2000), "e^8~%.2f" % float(E_lo(8)))
    rows = [("n=3,D=2  ", 4 + Fr(122, 5) * (Fr(11, 8) * (Fr(55, 54) ** 3 - 1) + Fr(55, 54) ** 3 / 400), 2 * row1[1], Fr(122, 5)),
            ("n=3,D=3/2", 4 + Fr(31, 4) * (Fr(3, 2) * (Fr(21, 20) ** 3 - 1) + Fr(21, 20) ** 3 / 80), 2 * Fr(31, 8), Fr(31, 4)),
            ("n=4,D=2  ", 4 + 18 * (Fr(11, 8) * (Fr(55, 54) ** 4 - 1) + Fr(55, 54) ** 4 / 2000), 2 * row1[0], Fr(18)),
            ("n=4,D=3/2", 4 + 6 * (Fr(3, 2) * (Fr(21, 20) ** 4 - 1) + Fr(21, 20) ** 4 / 400), 2 * Fr(3), Fr(6))]
    for name, val, twoC, twoCdoc in rows:
        check("E8 %s: 2C matches table (%s) and bound < 6" % (name, twoCdoc), twoC == twoCdoc and val < 6,
              "= %s ~ %.6f" % (val, float(val)))
    check("E9 B_3 = B_4 = 6, B_5 = B_6 = 20, B_0=1, B_1=B_2=2", (B(3), B(4), B(5), B(6), B(0), B(1), B(2)) == (6, 6, 20, 20, 1, 2, 2))
    # sharper: the bracket with exact exponentials (enclosures) instead of the rounded rationals
    for n, D, C, eta in ((3, Fr(2), row1[1], 1), (3, Fr(3, 2), Fr(31, 8), 1), (4, Fr(2), row1[0], 0), (4, Fr(3, 2), Fr(3), 0)):
        q = E_hi(-2 * D)
        br = 4 + 2 * C * (((1 + q) ** n - 1) * (1 + E_hi(-D / 2)) + (1 + q) ** n * E_hi(-n * D))
        check("E10 bracket with enclosure exps, n=%d D=%s C_%d<=%s  < B_n=%d" % (n, D, eta, C, B(n)), br < B(n), "~%.6f" % float(br))

    print("\n== F. n >= 5 (lines 2421-2431)")
    check("F1 e^{-15/2} <= 1/1000 (n>=5, D=3/2 worst)", E_hi(Fr(-15, 2)) <= Fr(1, 1000), "e^7.5~%.2f" % float(E_lo(Fr(15, 2))))
    check("F2 common constants dominate: 122/5>=max(2C), 21/20>=55/54, 3/2>=11/8",
          Fr(122, 5) >= max(Fr(31, 4), 18, 6) and Fr(21, 20) >= Fr(55, 54) and Fr(3, 2) >= Fr(11, 8))

    def G(n):
        r = Fr(21, 20) ** n
        return 4 + Fr(122, 5) * (Fr(3, 2) * (r - 1) + r / 1000)

    check("F3 G_5 < G_6 < 20", G(5) < G(6) < 20, "G5~%.5f G6~%.5f" % (float(G(5)), float(G(6))))
    # G_n = c0 + c1 r^n with r = 21/20:  2 G_n - G_{n+2} = c0 + c1 (2 - r^2) r^n ; c1 (2-r^2) > 0 and value at n=0 > 0
    c1c = Fr(122, 5) * (Fr(3, 2) + Fr(1, 1000))
    c0c = 4 - Fr(122, 5) * Fr(3, 2)
    assert all(G(n) == c0c + c1c * Fr(21, 20) ** n for n in range(12))
    check("F4 2G_n - G_{n+2} = c0 + c1(2-r^2) r^n > 0 for all n>=0 (coefficient > 0, value at n=0 > 0)",
          c1c * (2 - Fr(21, 20) ** 2) > 0 and c0c + c1c * (2 - Fr(21, 20) ** 2) > 0,
          "c0=%s c1(2-r^2)=%s" % (c0c, c1c * (2 - Fr(21, 20) ** 2)))
    check("F5 direct: G_n < B_n for n=5..400", all(G(n) < B(n) for n in range(5, 401)))
    # B_{n+2}/B_n = 2(2r+1)/(r+1) >= 2 with r = ceil(n/2)
    check("F6 B_{n+2}/B_n = 2(2r+1)/(r+1) for r=1..300", all(Fr(comb(2 * r + 2, r + 1), comb(2 * r, r)) == Fr(2 * (2 * r + 1), r + 1) for r in range(1, 301)))

    print("\n== G. Independent route to the D=2 row (NOT the document's method): interval sweep in v")
    # On [v1,v2] (v2-v1 = 1/40): I_eta decreasing in v, so C_eta(2,v) = 1+v+v I_eta(v) <= 1 + v2 (1 + I_eta(v1)),
    # with I_eta(v1) bounded above by a 24-panel chord/trapezoid bound (excess v l^2/8, l = 1/12).
    for eta in (0, 1):
        worst = Fr(0)
        wv = None
        npan = 24
        ell = Fr(2, npan)
        for k in range(140):
            v1, v2 = Fr(k, 40), Fr(k + 1, 40)
            g = [E_hi((1 + eta) * (j * ell) - v1 * (j * ell) ** 2 / 2) for j in range(npan + 1)]
            Iup = E_hi(v1 * ell * ell / 8) * ell / 2 * (g[0] + 2 * sum(g[1:npan]) + g[npan])
            val = 1 + v2 * (1 + Iup)
            if val > worst:
                worst, wv = val, v2
        check("G  sup_{0<=v<=7/2} C_%d(2,v) <= %s by interval sweep (140 cells)" % (eta, row1[eta]), worst <= row1[eta],
              "rigorous sup bound ~%.4f (cell ending v=%s)" % (float(worst), wv))
    # Same for the D=3/2 row on [7/2, 12] (beyond 12 the analytic envelope of section D is far below the constants)
    row2 = {0: Fr(3), 1: Fr(31, 8)}
    for eta in (0, 1):
        worst = Fr(0)
        wv = None
        npan = 18
        ell = Fr(3, 2) / npan
        for k in range(140, 480):
            v1, v2 = Fr(k, 40), Fr(k + 1, 40)
            g = [E_hi((1 + eta) * (j * ell) - v1 * (j * ell) ** 2 / 2) for j in range(npan + 1)]
            Iup = E_hi(v1 * ell * ell / 8) * ell / 2 * (g[0] + 2 * sum(g[1:npan]) + g[npan])
            # e^{-3v/8} decreasing: use v1 there; (1+v+v I) increasing-in-v part: use v2 with I at v1
            val = E_hi(-Fr(3, 8) * v1) * (1 + v2 * (1 + Iup))
            if val > worst:
                worst, wv = val, v2
        env12 = E_hi(-Fr(3, 8) * 12) * (1 + 12 + Fr(3, 2) * 12 * E_hi(Fr((1 + eta) ** 2, 24)))
        check("G  sup_{7/2<=v<=12} C_%d(3/2,v) <= %s by interval sweep; envelope at v=12 below it" % (eta, row2[eta]),
              worst <= row2[eta] and env12 <= row2[eta],
              "rigorous sup bound ~%.4f (cell ending v=%s); envelope(12)~%.4f" % (float(worst), wv, float(env12)))

    print("\n== H. The document's own exponential enclosure (lines 2398-2408), tested against mine")
    ok = True
    for num in range(0, 161):                      # t = 0, 1/20, ..., 8
        t = Fr(num, 20)
        s = Fr(0)
        term = Fr(1)
        for i in range(21):
            s += term
            term = term * t / (i + 1)
        up = s + term / (1 - t / 22)
        lo, hi = exp_enc(t)
        ok &= (s <= hi) and (up >= lo) and (s <= up)
        # consistency: document lower bound must not exceed my upper bound; document upper must not be below my lower
        ok &= (s <= lo + (hi - lo)) and (up >= hi - (hi - lo))
    check("H  doc enclosure S20 <= e^t <= S20 + t^21/(21!(1-t/22)) consistent on t=0..8 step 1/20", ok)

    print("\nRESULT: %s" % ("ALL CHECKS PASSED" if not FAIL else "FAILED: %s" % FAIL))


if __name__ == "__main__":
    main()
