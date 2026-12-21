"""Region maps for the mixture lemma in the (x, mu) plane of condition S (h = 1). Exact.

Mode U  (residual R symmetric unimodal, continuous; or lattice with span 2*nu after the
         shift t -> t - nu, s2 -> s2 + nu^2/3):
         levels 1, A, B, C (minus nu), s2 = x (+ nu^2/3), target tau = 1  [sum of 4 strict tails <= 1/2].
Mode P  (R = mu*e + U, U symmetric unimodal, independent):
         levels 1 +- mu, A +- mu, B +- mu, C +- mu (minus nu), s2 = x - mu^2 (+ nu^2/3), tau = 2.
A = max(x, 1+2mu), B = max(x+1/2, 1+2mu), C = max(2x, 1+4mu).

Cell certificate on [x0,x1] x [mu0,mu1], uniformly in nu in [0, nu0]: every level is replaced by an exact
lower bound over the cell, s2 by an exact upper bound; sorted partial sums of lower bounds are lower bounds
of sorted partial sums.  Then one rational u with 9 tau u L_j^2 >= 4 s2 (j - tau + tau u)^3 for all j
(whenever j > tau(1-u)) certifies the cell.

usage: python3 -m src.mix_region MODE nu0 xstep mustep xmax
"""
import sys
import json
from fractions import Fraction as F


def ok(u, lows, s2, tau):
    lows = sorted(lows)
    if lows[0] < 0:
        return False
    L = F(0)
    for j, t in enumerate(lows, start=1):
        L += t
        rhs_base = j - tau + tau * u
        if rhs_base <= 0:
            continue
        if 9 * tau * u * L * L < 4 * s2 * rhs_base ** 3:
            return False
    return True


def find_u(lows, s2, tau, grid=256):
    if s2 <= 0:
        return F(1) if min(lows) >= 0 else None
    for i in range(1, grid + 1):
        u = F(i, grid)
        if ok(u, lows, s2, tau):
            return u
    return None


def cell_data(mode, x0, x1, m0, m1, nu0):
    A = max(x0, 1 + 2 * m0)
    B = max(x0 + F(1, 2), 1 + 2 * m0)
    C = max(2 * x0, 1 + 4 * m0)
    if mode == "U":
        lows = [F(1), A, B, C]
        s2 = x1
        tau = 1
    else:
        # lower bounds of t - mu over the cell: t - mu with t in {1, A, B, C}
        lows = [1 - m1,
                max(x0 - m1, 1 + m0),            # A - mu = max(x - mu, 1 + mu)
                max(x0 + F(1, 2) - m1, 1 + m0),  # B - mu
                max(2 * x0 - m1, 1 + 3 * m0),    # C - mu
                1 + m0, A + m0, B + m0, C + m0]
        s2 = x1 - m0 * m0
        tau = 2
    lows = [l - nu0 for l in lows]
    s2 = s2 + nu0 * nu0 / 3
    return lows, s2, tau


def certify_cell(mode, x0, x1, m0, m1, nu0):
    lows, s2, tau = cell_data(mode, x0, x1, m0, m1, nu0)
    if min(lows) < 0:
        return None
    return find_u(lows, s2, tau)


def main():
    mode = sys.argv[1]
    nu0 = F(sys.argv[2])
    xs = F(sys.argv[3])
    ms = F(sys.argv[4])
    xmax = F(sys.argv[5])
    mumax = F(1) if mode == "P" else F(sys.argv[6]) if len(sys.argv) > 6 else F(1)
    out = []
    m0 = F(0)
    while m0 < mumax:
        m1 = m0 + ms
        row = []
        x0 = F(0)
        while x0 < xmax:
            x1 = x0 + xs
            if m0 * m0 > x1 if mode == "U" else m1 * m1 > x1 + 0:  # mu^2 <= x (R has a step mu)
                pass
            u = certify_cell(mode, x0, x1, m0, m1, nu0)
            row.append((x0, x1, u))
            x0 = x1
        # summarise certified x-intervals in this strip
        ivs = []
        for (a, b, u) in row:
            if u is not None:
                if ivs and ivs[-1][1] == a:
                    ivs[-1][1] = b
                else:
                    ivs.append([a, b])
        out.append({"mu0": str(m0), "mu1": str(m1), "cert_x": [[str(a), str(b)] for a, b in ivs]})
        print("mu in [%s,%s]: certified x in %s" % (m0, m1, " U ".join("[%s,%s]" % (a, b) for a, b in ivs) or "none"))
        m0 = m1
    print(json.dumps({"mode": mode, "nu0": str(nu0), "xstep": str(xs), "mustep": str(ms)}))


if __name__ == "__main__":
    main()
