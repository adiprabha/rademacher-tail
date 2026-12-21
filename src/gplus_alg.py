"""Exact algebra checks for Lemma ZB2 (memos/route_gplus.md section 2).

Rational-function identities are verified by exact evaluation at more points than the degree of
the cleared numerator (so a pass is a proof of the identity), with derivatives taken exactly
from the polynomial coefficients.
 (A1) q(w) = (w^3+5w)/(w^4+6w^2+3):        -1 + w q - q'  == -24/(w^4+6w^2+3)^2
 (A2) q2(s) = (s^2+2)/(s^3+3s):             1 - s q2 + q2' == -6/(s^2 (s^2+3)^2)
 (A3) (2+w^2) - (3+w^2) w q(w)              == 6/(w^4+6w^2+3)
 (A4) (2+s^2) - (3+s^2) s q2(s)             == 0
 (A5) (2+s^2) - (3+s^2) s * s/(1+s^2)       == 2/(1+s^2)
 (A6) (w^3+5w)(1+w^2) - w(w^4+6w^2+3)       == 2w   (so q >= w/(1+w^2) for w >= 0: Gordon)
 (A7) K(u) = (a^2-u^2)/(4a):  (a-|u|)/2 - (a-|u|)^2/(4a) == K(u), and int_{-a}^{a} K = a^2/3
Run: python3 -m src.gplus_alg
"""
from fractions import Fraction as F


def poly_eval(c, x):
    return sum(ci * x ** i for i, ci in enumerate(c))


def deriv(c):
    return [i * c[i] for i in range(1, len(c))]


def rat_deriv(n, d, x):
    """(n/d)'(x) exactly."""
    return (poly_eval(deriv(n), x) * poly_eval(d, x) - poly_eval(n, x) * poly_eval(deriv(d), x)) / poly_eval(d, x) ** 2


def main():
    pts = [F(k, 7) for k in range(1, 30)]
    n1, d1 = [0, 5, 0, 1], [3, 0, 6, 0, 1]
    n2, d2 = [2, 0, 1], [0, 3, 0, 1]
    ok = True
    for w in pts:
        q = poly_eval(n1, w) / poly_eval(d1, w)
        D1 = poly_eval(d1, w)
        a1 = -1 + w * q - rat_deriv(n1, d1, w) == F(-24) / D1 ** 2
        q2 = poly_eval(n2, w) / poly_eval(d2, w)
        a2 = 1 - w * q2 + rat_deriv(n2, d2, w) == F(-6) / (w ** 2 * (w ** 2 + 3) ** 2)
        a3 = (2 + w * w) - (3 + w * w) * w * q == F(6) / D1
        a4 = (2 + w * w) - (3 + w * w) * w * q2 == 0
        a5 = (2 + w * w) - (3 + w * w) * w * w / (1 + w * w) == F(2) / (1 + w * w)
        a6 = (w ** 3 + 5 * w) * (1 + w * w) - w * D1 == 2 * w
        ok &= a1 and a2 and a3 and a4 and a5 and a6
        if not (a1 and a2 and a3 and a4 and a5 and a6):
            print("FAIL at", w, a1, a2, a3, a4, a5, a6)
    for a in (F(1), F(3, 7), F(5, 2)):
        for u in [F(k, 11) * a for k in range(-11, 12)]:
            ok &= (a - abs(u)) / 2 - (a - abs(u)) ** 2 / (4 * a) == (a * a - u * u) / (4 * a)
        ok &= (F(2) * a ** 3 - F(2) * a ** 3 / 3) / (4 * a) == a * a / 3
    print("points:", len(pts), "(numerator degrees <= 12)  ALL IDENTITIES:", ok)


if __name__ == "__main__":
    main()
