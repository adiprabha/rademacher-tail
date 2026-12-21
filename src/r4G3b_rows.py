"""R4-G3b: sec 6.2 simultaneous rows — the script's table versus my own evaluation of the TEXT formulas.

For every c in {310,320,330,340,347}/1000, every slice row (k, f) and every frequency j = 1..15 the script's
enclosure (a, b) = conditional_extension.fourier(c)[row][j] is compared with rigorous outer evaluations of
  TAYLOR   (doc lines 526-534)   when the text's test is certainly available (single lobe, b > 0),
  FALLBACK (doc lines 536-542)   which is valid for every configuration of the row at every frequency.
Necessary condition for "code implements text":  script >= TAYLOR-enclosure or script >= FALLBACK-enclosure,
and it must contain FALLBACK whenever the text's test is certainly NOT available.
The slice list itself (S, T per (k, f)) is rebuilt independently and its coverage of
(sqrt k - 35/1000, min(sqrt k, k c)] is checked exactly.

    python3 -m src.r4G3b_rows
"""
import importlib
import sys
from fractions import Fraction as F
from math import isqrt

sys.dont_write_bytecode = True

from src.r4G3b_iv import PI_LO, PI_HI, cos_iv, exp_iv, sqrt_iv, ipow, dn, up
from src import r4G3b_blind as blind

ext = importlib.import_module("src.ext_round4.conditional_extension")
H = 10 ** 9
OM = F(151, 200)
D_LO, D_HI = PI_LO / (30 * OM), PI_HI / (30 * OM)
TOL = F(1, 10 ** 15)


def row1_U(q, c):
    _, sq = sqrt_iv(q)
    if q > 16:
        return min(q * c, sq)
    _, s2 = sqrt_iv(q * (1 - D_LO * D_LO))
    return min(q * c, max(sq - F(35, 1000), s2))


def Ebound(t, q, U):
    e = t * t + q * PI_LO ** 2 - 2 * PI_HI * t * U
    return min(exp_iv(-e / 2)[1], F(1))


def fallback(t, c, k, S, T):
    if t * c < PI_LO / 2:
        L, _ = blind.low_bounds(t, c)
        ch = cos_iv(t * S / k)[1]
        U = up(ipow((ch, ch), k)[1] * exp_iv(-t * t * (1 - S * S / k) / 2)[1])
        return L, U
    best = {0: F(0), 1: F(0)}
    for q in range(0, k):
        b = Ebound(t, q, row1_U(q, c))
        best[q & 1] = max(best[q & 1], b)
    b = Ebound(t, k, T)
    best[k & 1] = max(best[k & 1], b)
    return -best[1], best[0]


def taylor(t, c, k, S, T):
    """returns (status, lo, hi); status in {'yes','no','uncertain'} = availability of the text's test"""
    g_lo, g_hi = sqrt_iv(1 - S * S / k)
    m0_lo, m0_hi = max(S / k - g_hi, D_LO), max(S / k - g_lo, D_HI)
    m1_lo, m1_hi = min(T / k + g_lo, c), min(T / k + g_hi, c)
    st_lo, st_hi = min(g_lo, D_LO), min(g_hi, D_HI)
    if t * m1_hi < PI_LO / 2:
        region = "below"
    elif t * m0_lo > PI_HI / 2:
        region = "above"
    elif t * m1_lo >= PI_HI / 2 and t * m0_hi <= PI_LO / 2:
        return "no", None, None
    else:
        return "uncertain", None, None
    # b
    if t * st_hi >= PI_LO / 2:
        bs_lo = F(0)
        bs_hi = cos_iv(t * st_lo)[1] if t * st_lo < PI_HI / 2 else F(0)
    else:
        bs_lo, bs_hi = cos_iv(t * st_hi)[0], cos_iv(t * st_lo)[1]
    if region == "below":
        b_lo = min(bs_lo, cos_iv(t * m1_hi)[0])
        b_hi = min(bs_hi, cos_iv(t * m1_lo)[1])
        mu_min = cos_iv(t * T / k)[0]                 # min over mu of cos(t mu)
        mu_max = cos_iv(t * S / k)[1]
        sg = 1
    else:
        c0 = cos_iv(t * m0_lo, t * m0_hi)
        c1 = cos_iv(t * m1_lo, t * m1_hi)
        b_lo = min(bs_lo, -c0[1], -c1[1])
        b_hi = min(bs_hi, -c0[0], -c1[0])
        a0 = cos_iv(t * S / k)
        a1 = cos_iv(t * T / k)
        mu_min = min(-a0[1], -a1[1])
        mu_max = F(1) if (t * S / k <= PI_HI and t * T / k >= PI_LO) else max(-a0[0], -a1[0])
        sg = (-1) ** k
    if b_hi <= 0:
        return "no", None, None
    if b_lo <= 0:
        return "uncertain", None, None
    mu_min = max(mu_min, F(0))
    low = dn(ipow((mu_min, mu_min), k)[0] * exp_iv(-t * t * (1 - S * S / k) / (2 * b_lo * b_lo))[0])
    vmin = max(F(0), 1 - T * T / k)
    upp = up(ipow((mu_max, mu_max), k)[1] * exp_iv(-t * t * vmin / 2)[1])
    return ("yes", low, upp) if sg > 0 else ("yes", -upp, -low)


def main():
    print("R4-G3b sec 6.2 rows: script table vs text formulas")
    total = dict(cells=0, taylor_ok=0, fallback_ok=0, both=0, neither=0, unsafe_taylor=0, uncertain=0,
                 script_fallback_where_taylor=0)
    bad = []
    cover_ok = True
    mine = {}
    for ci in (310, 320, 330, 340, 347):
        c = F(ci, 1000)
        rows = ext.fourier(c)
        n = 1
        r1 = [(F(1), F(1))]
        for j in range(1, 16):
            t = j * OM
            if t * c < PI_LO / 2:
                r1.append(blind.low_bounds(t, c))
            else:
                best = {0: F(0), 1: F(0)}
                for q in range(0, 53):
                    best[q & 1] = max(best[q & 1], Ebound(t, q, row1_U(q, c)))
                r1.append((-best[1], best[0]))
        mine[c] = [r1]
        for k in range(1, 17):
            g = F(isqrt(k * H * H) + 1, H)             # sqrt k < g <= sqrt k + 1e-9
            assert (g - F(1, H)) ** 2 <= k < g * g
            prevS = None
            topT = None
            lowS = None
            for f in range(35):
                S = g - F(1, H) - F(f + 1, 1000)
                T = min(k * c, g - F(f, 1000))
                if S > T:
                    continue
                if topT is None:
                    topT = T
                if prevS is not None and T < prevS:
                    cover_ok = False                    # gap between consecutive slices
                prevS = S
                lowS = S
                row = rows[n]
                n += 1
                myrow = [(F(1), F(1))]
                mine[c].append(myrow)
                for j in range(1, 16):
                    t = j * OM
                    a, b = F(row[j][0], H), F(row[j][1], H)
                    total["cells"] += 1
                    fl, fu = fallback(t, c, k, S, T)
                    st, tl, tu = taylor(t, c, k, S, T)
                    myrow.append((tl, tu) if st == "yes" else (fl, fu))
                    in_fb = a <= fl + TOL and b >= fu - TOL
                    in_ta = st == "yes" and a <= tl + TOL and b >= tu - TOL
                    if st == "uncertain":
                        total["uncertain"] += 1
                    if in_fb and in_ta:
                        total["both"] += 1
                    elif in_ta:
                        total["taylor_ok"] += 1
                    elif in_fb:
                        total["fallback_ok"] += 1
                        if st == "yes":
                            total["script_fallback_where_taylor"] += 1
                    else:
                        total["neither"] += 1
                        bad.append((ci, k, f, j, st, float(a), float(b), float(fl), float(fu),
                                    None if tl is None else float(tl), None if tu is None else float(tu)))
                    if st == "no" and not in_fb:
                        total["unsafe_taylor"] += 1
            # coverage of (sqrt k - 35/1000, min(sqrt k, k c)] by the slices that exist
            need_top = min(k * c, g)                     # >= min(kc, sqrt k)
            if (k * c + F(35, 1000)) ** 2 > k:           # k c > sqrt k - 35/1000: slices are needed
                if topT is None or topT < need_top or lowS is None or (lowS + F(35, 1000)) ** 2 > k:
                    cover_ok = False
        assert n == len(rows), (n, len(rows))
        print("  c = %s: %d rows" % (c, len(rows)), flush=True)
    for kx in total:
        print("  %-30s %d" % (kx, total[kx]))
    # ---- independent certificate values for the 120 regions of sec 6.2 from MY row table
    from src.r4G3b_code import leaves, SPEC
    lv, _ = leaves("62")
    ext.values.clear()
    ext.tree(ext.CERTS)
    vals = list(ext.values)
    worst = F(0)
    nbad = 0
    maxgap = F(-10)
    for x, val in zip(lv, vals):
        alias = F(0)
        for ti in x["t"]:
            tc = min(ti, F(4))
            alias += 2 * exp_iv(-(2 * PI_LO / OM - tc) ** 2 / 2)[1]
        best = max(sum(F(z, H) * (r[j][0] if z < 0 else r[j][1]) for j, z in enumerate(x["C"])) for r in mine[x["c"]])
        v = best + alias
        worst = max(worst, v)
        maxgap = max(maxgap, v - F(val, H * H))
        if v >= 1 or v > F(val, H * H) + TOL:
            nbad += 1
    print("independent sec 6.2 certificate values (my row table, %d regions): max %.9f < 1: %s ; regions where mine exceeds the script's value: %d (max mine-script %.3e)"
          % (len(lv), float(worst), worst < 1, nbad, float(maxgap)))
    print("slices cover (sqrt k - 35/1000, min(sqrt k, k c)] without gaps for every k <= 16 and c:", cover_ok)
    print("cells where the script contains neither the Taylor nor the fallback enclosure of the text:", len(bad))
    for z in bad[:25]:
        print("   ", z)
    print("RESULT:", "script table consistent with the text formulas (safe direction everywhere)"
          if (not bad and cover_ok and total["unsafe_taylor"] == 0 and nbad == 0) else "SEE ABOVE")


if __name__ == "__main__":
    main()
