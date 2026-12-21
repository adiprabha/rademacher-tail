"""R4-G3b end-to-end confirmation, independent of the scripts' enclosure logic.

For random integer vectors a_1 >= a_2 >= a_3 >= ... satisfying the hypotheses of G3.1 / G3.2
(c_* <= 3/10 & s >= 3/10, or 3/10 < c_* <= 347/1000 & s >= 7/20; s < 2), flagged by n = #{i>=3: a_i > h}:
  1. exact four-tail sum  sum_i Pr(|R| > T_i)  (integer DP, exact comparison with sqrt(2Q));
  2. leaf of the stored region tree containing (s, r)  [a hit in a SKIPPED leaf, or a leaf with c < c_*, is a violation];
  3. leaf thresholds t_i <= true thresholds T_i / sigma (rigorous);
  4. certificate value  1e-9 sum_j C_j phi(j omega) + 2 sum_i exp(-(2pi/omega - min(t_i,4))^2/2), phi rigorous;
  5. checks  tail sum <= certificate value <= script bound for the leaf < 1.

    python3 -m src.r4G3b_e2e [seed] [n_vectors]
"""
import random
import sys
from fractions import Fraction as F
from math import isqrt

sys.dont_write_bytecode = True

from src.r4G3b_iv import PI_LO, PI_HI, exp_iv, sqrt_iv, phi_iv
from src.r4G3b_code import SPEC, leaves, H


def tails_exact(res, Q2, offs):
    """res: residual integer steps; returns sum over the offsets A of Pr(|R| > A + sqrt(Q2)) as a Fraction.
    |R| = m > A + sqrt(Q2)  <=>  m - A > 0 and (m - A)^2 > Q2."""
    n = len(res)
    slot = 8 * ((n + 8) // 8 + 1)
    P = 1
    tot = 0
    for a in res:
        P = P + (P << (2 * a * slot))
        tot += a
    raw = P.to_bytes((2 * tot + 1) * slot // 8 + 8, "little")
    sb = slot // 8
    cnt = {}
    for idx in range(0, 2 * tot + 1):
        cval = int.from_bytes(raw[idx * sb:(idx + 1) * sb], "little")
        if cval:
            cnt[abs(idx - tot)] = cnt.get(abs(idx - tot), 0) + cval
    assert sum(cnt.values()) == 1 << n
    total = 0
    for A in offs:
        for m, cv in cnt.items():
            dlt = m - A
            if dlt > 0 and dlt * dlt > Q2:
                total += cv
    return F(total, 1 << n)


def gen_vector(rng):
    N = rng.randint(9, 34)
    mode = rng.choice(["equal", "random", "bigsmall", "two", "nearcap"])
    if mode == "equal":
        res = [rng.randint(3, 30)] * N
    elif mode == "random":
        m = rng.choice([3, 8, 20, 40])
        res = [rng.randint(1, m) for _ in range(N)]
    elif mode == "bigsmall":
        nb = rng.randint(1, 12)
        b = rng.randint(10, 40)
        res = [b + rng.randint(-1, 1) for _ in range(nb)] + [rng.randint(1, 6) for _ in range(N)]
    elif mode == "two":
        b = rng.randint(5, 30)
        res = [b] * rng.randint(4, 14) + [max(1, b // rng.randint(2, 5))] * rng.randint(0, 16)
    else:
        k = rng.randint(9, 14)
        b = rng.randint(20, 45)
        res = [b] * k + [rng.randint(1, 4) for _ in range(rng.randint(0, 10))]
    res.sort(reverse=True)
    res = res[:36]
    QR = sum(a * a for a in res)
    sig = QR ** 0.5
    if res[0] / sig > 0.347:
        return None
    s = rng.choice([rng.uniform(0.3, 0.6), rng.uniform(0.3, 2.0), rng.uniform(0.5, 1.2)])
    r = rng.choice([0.0, rng.uniform(0, 0.2), rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(1, 3)])
    h = s * sig
    Dl = r * h
    Sg = (Dl * Dl + 2 * QR - h * h) / (2 * h)
    a1 = int(round((Sg + Dl) / 2))
    a2 = int(round((Sg - Dl) / 2))
    if a2 < res[0] or a1 < a2:
        return None
    return [a1, a2] + res


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    nvec = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    rng = random.Random(seed)
    print("R4-G3b end-to-end; seed", seed, "target vectors", nvec)
    data = {}
    for kind in ("61", "62"):
        sp = SPEC[kind]
        lv, sk = leaves(kind)
        sp["mod"].values.clear()
        sp["mod"].tree(sp["mod"].CERTS)
        vals = list(sp["mod"].values)
        assert len(vals) == len(lv)
        data[kind] = (lv, sk, vals)
    st = dict(done=0, n0=0, npos=0, k61=0, k62=0, far=0, viol=0, amb=0, sbig=0,
              min_slack=F(10), max_tail=F(0), max_cert=F(0), min_gap=F(10))
    hit = set()
    viol = []
    tries = 0
    while st["done"] < nvec and tries < 400 * nvec:
        tries += 1
        v = gen_vector(rng)
        if v is None:
            continue
        a1, a2, res = v[0], v[1], v[2:]
        QR = sum(a * a for a in res)
        Q = a1 * a1 + a2 * a2 + QR
        Q2 = 2 * Q
        a3 = res[0]
        # c_* and domain
        if a3 * a3 * 10 ** 6 > 347 * 347 * QR:
            continue
        kind = "61" if a3 * a3 * 100 <= 9 * QR else "62"
        r2lo, r2hi = sqrt_iv(Q2)
        slo_, shi_ = sqrt_iv(QR)
        h_lo, h_hi = r2lo - a1 - a2, r2hi - a1 - a2
        if h_lo <= 0:
            continue
        s_lo, s_hi = h_lo / shi_, h_hi / slo_
        smin = SPEC[kind]["l0"]
        if s_lo < smin:
            continue
        # exact tails; thresholds in integer units: h, sqrt(2Q)-(a1-a2), sqrt(2Q)+(a1-a2), sqrt(2Q)+a1+a2
        offs = (-(a1 + a2), -(a1 - a2), (a1 - a2), a1 + a2)
        tail = tails_exact(res, Q2, offs)
        n_big = sum(1 for a in res if (a + a1 + a2) ** 2 > Q2)         # a > h  <=>  a + a1 + a2 > sqrt(2Q)
        if s_lo >= 2:
            st["sbig"] += 1
            if tail > 1:
                viol.append(("S>=2 tail>1", v))
            continue
        if s_hi > 2:
            continue
        d0 = a1 - a2
        r_lo, r_hi = d0 / h_hi, d0 / h_lo
        lv, sk, vals = data[kind]
        found = None
        for i, x in enumerate(lv):
            if not (x["l"] <= s_lo and s_hi <= x["u"]):
                continue
            if x["far"]:
                if r_lo >= 1:
                    found = i
                    break
            elif x["p"] <= r_lo and r_hi <= x["q"]:
                found = i
                break
        if found is None:
            inskip = any((not far) and l <= s_lo and s_hi <= u and p <= r_lo and r_hi <= q for l, u, p, q, far in sk)
            if inskip:
                viol.append(("ADMISSIBLE VECTOR IN SKIPPED LEAF", v))
                st["viol"] += 1
            else:
                st["amb"] += 1
            continue
        x = lv[found]
        val = vals[found]
        om = SPEC[kind]["om"]
        okv = True
        # leaf c must dominate c_*
        if a3 * a3 > x["c"] ** 2 * QR:
            viol.append(("LEAF c < c_*", v, str(x["c"])))
            okv = False
        # thresholds: t_i <= T_i/sigma
        true_lo = [h_lo / shi_, (r2lo - d0) / shi_, (r2lo + d0) / shi_, (r2lo + a1 + a2) / shi_]
        for ti, tl in zip(x["t"], true_lo):
            if ti > tl:
                viol.append(("LEAF threshold above true threshold", v, float(ti), float(tl)))
                okv = False
        groups = {}
        for a in res:
            groups[a] = groups.get(a, 0) + 1
        groups = sorted(groups.items(), reverse=True)
        c_lo = c_hi = F(0)
        for j, C in enumerate(x["C"]):
            pl, ph = phi_iv(groups, j * om)
            if C >= 0:
                c_lo += F(C, H) * pl
                c_hi += F(C, H) * ph
            else:
                c_lo += F(C, H) * ph
                c_hi += F(C, H) * pl
        al_lo = al_hi = F(0)
        for ti in x["t"]:
            tc = min(ti, F(4))
            al_hi += 2 * exp_iv(-(2 * PI_LO / om - tc) ** 2 / 2)[1]
            al_lo += 2 * exp_iv(-(2 * PI_HI / om - tc) ** 2 / 2)[0]
        cert_lo, cert_hi = c_lo + al_lo, c_hi + al_hi
        if tail > cert_lo:
            viol.append(("TAIL > CERTIFICATE", v, float(tail), float(cert_lo)))
            okv = False
        if cert_hi > F(val, H * H):
            viol.append(("CERTIFICATE > SCRIPT BOUND", v, float(cert_hi), val / H / H))
            okv = False
        if val >= H * H or tail > 1:
            viol.append(("BOUND >= 1", v))
            okv = False
        if not okv:
            st["viol"] += 1
        st["done"] += 1
        st["n0" if n_big == 0 else "npos"] += 1
        st["k" + kind] += 1
        st["far"] += int(x["far"])
        hit.add((kind, found))
        st["min_slack"] = min(st["min_slack"], cert_lo - tail)
        st["min_gap"] = min(st["min_gap"], F(val, H * H) - cert_hi)
        st["max_tail"] = max(st["max_tail"], tail)
        st["max_cert"] = max(st["max_cert"], cert_hi)
        if st["done"] % 500 == 0:
            print("  ... %d vectors, violations %d" % (st["done"], len(viol)), flush=True)
    print("vectors checked", st["done"], "(tries %d)" % tries, "| n=0:", st["n0"], "| n>=1:", st["npos"],
          "| sec 6.1 domain:", st["k61"], "| sec 6.2 domain:", st["k62"], "| on r>=1 line:", st["far"],
          "| distinct leaves hit:", len(hit), "| s>=2 (second moment, tail<=1 checked):", st["sbig"],
          "| boundary-ambiguous skipped:", st["amb"])
    print("max exact tail sum %.6f ; max certificate value %.6f ; min (certificate - tail) %.3e ; min (script bound - certificate) %.3e"
          % (float(st["max_tail"]), float(st["max_cert"]), float(st["min_slack"]), float(st["min_gap"])))
    print("VIOLATIONS:", len(viol))
    for z in viol[:30]:
        print("   ", z)
    print("RESULT:", "tail <= certificate <= script bound < 1 on every vector" if not viol else "SEE ABOVE")


if __name__ == "__main__":
    main()
