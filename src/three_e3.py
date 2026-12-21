"""Three-step reduction E3: exact checks on integer vectors (exact ints only).

X = a e1 + b e2 + c e3 + R3, a >= b >= c >= m3 (largest step of R3), all weights
nonnegative integers, t = sqrt(T2) with T2 = 2*sum w^2, s = a+b+c, h = t-a-b.

E3 identity (to be checked):
    2^(n-3) - #hits = #{R3 in [c-h, c+h]} - sum_{6 sigma} #{R3 > T_sigma},
    T_sigma = t - x_sigma, x_sigma in {a-b+c, -a+b+c, a-b-c, -a+b-c, -a-b+c, -a-b-c}.
Window: R3 >= c-h <=> s - R3 <= t ;  R3 <= c+h <=> R3 + a + b - c <= t.

Also tested (all exact):
  * T1   : L3 <= T_b                         (forced pair)  => target
  * T2   : sum_{active} (L3 - T_sigma + 2 m3) <= 2h          => target  (packing)
  * CHAIN: m3 <= h and L3 >= c + h  =>  window count > 0
  * EQ   : equality (deficit 0) => six-tail count 0          (conjecture)
  * coverage by known claims: C-0004, C-0005 (P1), C-0014 (h <= r), C-0001 (n <= 11)

Run: python3 -m src.three_e3 [quick]
"""
import sys
import hashlib
from math import comb
from itertools import combinations_with_replacement

from src import poly


def le_t(y, T2):          # y <= t
    return y <= 0 or y * y <= T2


def lt_t(y, T2):          # y < t
    return y < 0 or y * y < T2


def gt_t(y, T2):          # y > t
    return y > 0 and y * y > T2


def block_dist(blocks):
    """law of sum w eps over blocks [(w, k)] as dict value -> count (total 2^sum k)."""
    d = {0: 1}
    for w, k in blocks:
        bd = {w * (k - 2 * i): comb(k, i) for i in range(k + 1)}
        nd = {}
        for v, cv in d.items():
            for u, cu in bd.items():
                nd[v + u] = nd.get(v + u, 0) + cv * cu
        d = nd
    return d


def analyse(a, b, c, tail_blocks):
    tail_blocks = [(w, k) for w, k in tail_blocks if w > 0 and k > 0]
    assert a >= b >= c >= 1
    m3 = max([w for w, _ in tail_blocks], default=0)
    assert c >= m3
    k3 = sum(k for _, k in tail_blocks)
    n = 3 + k3
    L3 = sum(w * k for w, k in tail_blocks)
    Q3 = sum(w * w * k for w, k in tail_blocks)
    T2 = 2 * (a * a + b * b + c * c + Q3)
    s = a + b + c
    D = block_dist(tail_blocks)
    # direct hit count from the full law (independent path)
    full = block_dist([(a, 1), (b, 1), (c, 1)] + tail_blocks)
    hits = sum(cnt for v, cnt in full.items() if gt_t(v, T2))
    if n <= 16:
        expanded = [a, b, c] + [w for w, k in tail_blocks for _ in range(k)]
        assert poly.hit_counts(expanded)[0] == hits
    # sigma-sum identity
    sig = 0
    for e1 in (1, -1):
        for e2 in (1, -1):
            for e3 in (1, -1):
                x = e1 * a + e2 * b + e3 * c
                sig += sum(cnt for v, cnt in D.items() if gt_t(v + x, T2))
    assert sig == hits, (a, b, c, tail_blocks, sig, hits)
    xs = [a - b + c, -a + b + c, a - b - c, -a + b - c, -a - b + c, -a - b - c]
    win = sum(cnt for v, cnt in D.items() if le_t(s - v, T2) and le_t(v + a + b - c, T2))
    tails = sum(cnt for x in xs for v, cnt in D.items() if gt_t(v + x, T2))
    deficit = 2 ** k3 - hits
    assert deficit == win - tails, (a, b, c, tail_blocks, deficit, win, tails)
    lattice = T2 <= s * s                       # h <= c
    # T1: L3 <= T_b  <=> L3 + a - b + c <= t
    T1 = le_t(L3 + a - b + c, T2)
    # T2 packing
    act = [x for x in xs if gt_t(L3 + x, T2)]   # T_sigma < L3 <=> t < L3 + x
    K = len(act) * (L3 + 2 * m3) + sum(act) + 2 * (a + b)
    mult = len(act) + 2
    T2ok = K <= 0 or K * K <= mult * mult * T2
    if T2ok or T1:
        assert win >= tails, ("THEOREM VIOLATION", a, b, c, tail_blocks)
    # chain fact
    if m3 > 0 and le_t(a + b + m3, T2) and le_t(a + b - c + L3, T2) is False:
        pass
    if m3 > 0 and le_t(a + b + m3, T2) and not lt_t(L3 + a + b - c, T2):
        # m3 <= h  and  L3 >= c + h  (t <= L3 + a + b - c)
        assert win > 0, ("CHAIN VIOLATION", a, b, c, tail_blocks)
    eq_tail = (deficit == 0 and tails > 0)
    # coverage by known claims
    S1 = s + L3
    C4 = 9 * a * a >= 4 * T2                    # a^2 >= (8/9) sum w^2
    P1 = le_t(S1 - 2 * a, T2)
    absvals = {abs(c - v) for v in D}
    r = min(absvals)
    C14 = T2 <= (a + b + r) ** 2                # h <= r
    N11 = n <= 11
    return dict(n=n, deficit=deficit, win=win, tails=tails, k3=k3, lattice=lattice,
                T1=T1, T2=T2ok, C4=C4, P1=P1, C14=C14, N11=N11, eq_tail=eq_tail,
                hits=hits, Q3=Q3, L3=L3, m3=m3)


def families(quick=False):
    M, Ln = (5, 9) if quick else (7, 12)
    for length in range(3, Ln + 1):
        for comb_ in combinations_with_replacement(range(M, 0, -1), length):
            w = list(comb_)
            a, b, c = w[0], w[1], w[2]
            blocks = {}
            for x in w[3:]:
                blocks[x] = blocks.get(x, 0) + 1
            yield "exh", a, b, c, sorted(blocks.items(), reverse=True)
    H = 8 if quick else 14
    K = 16 if quick else 40
    for a in range(1, H + 1):
        for b in range(1, a + 1):
            for c in range(1, b + 1):
                for j in range(1, c + 1):
                    for k in range(1, K + 1):
                        yield "head1", a, b, c, [(j, k)]
                    if j >= 2:
                        for k in range(1, 13 if not quick else 6):
                            for l in range(1, 13 if not quick else 6):
                                yield "head2", a, b, c, [(j, k), (1, l)]


def main():
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    stats = {}
    worst = []
    tight = []
    worstU = []
    dig = hashlib.sha256()
    seen = set()
    tot = 0
    for fam, a, b, c, tb in families(quick):
        key = (a, b, c, tuple(tb))
        if key in seen:
            continue
        seen.add(key)
        R = analyse(a, b, c, tb)
        tot += 1
        dig.update(repr((key, R["deficit"], R["win"], R["tails"])).encode())
        if not R["lattice"]:
            continue
        cov_known = R["C4"] or R["P1"] or R["C14"] or R["N11"]
        cov_uncond = R["C4"] or R["C14"] or R["N11"]
        for nm in ("T1", "T2", "C4", "P1", "C14", "N11", "eq_tail"):
            stats[nm] = stats.get(nm, 0) + (1 if R[nm] else 0)
        stats["lattice"] = stats.get("lattice", 0) + 1
        stats["deficit0"] = stats.get("deficit0", 0) + (R["deficit"] == 0)
        stats["T2_not_T1"] = stats.get("T2_not_T1", 0) + (R["T2"] and not R["T1"])
        stats["T2_new_vs_known"] = stats.get("T2_new_vs_known", 0) + (R["T2"] and not cov_known)
        stats["T2_new_vs_uncond"] = stats.get("T2_new_vs_uncond", 0) + (R["T2"] and not cov_uncond)
        unc = not (cov_known or R["T2"])
        uncU = not (cov_uncond or R["T2"] or R["T1"])
        stats["uncovered_uncond"] = stats.get("uncovered_uncond", 0) + uncU
        from fractions import Fraction as _F
        slk = _F(R["deficit"], 2 ** R["k3"])
        if R["tails"] > 0:
            lab = "+".join(nm for nm in ("T2", "P1", "C14", "N11", "C4") if R[nm]) or "NONE"
            tight.append((slk, a, b, c, tb, lab))
        if uncU:
            worstU.append((slk, a, b, c, tb))
        stats["uncovered"] = stats.get("uncovered", 0) + unc
        if unc:
            # deficit in probability: (win - tails)/2^k3 = 1 - 8 Pr
            from fractions import Fraction
            sl = Fraction(R["deficit"], 2 ** R["k3"])
            worst.append((sl, a, b, c, tb, R["win"], R["tails"], R["k3"]))
    worst.sort()
    print("vectors analysed:", tot, " (identity + E3 equivalence asserted on all)")
    for k in sorted(stats):
        print(f"  {k}: {stats[k]}")
    print("worst uncovered (slack = 1 - 8Pr = (win - tails)/2^k3):")
    for wv in worst[:15]:
        sl, a, b, c, tb, win, tails, k3 = wv
        print(f"  slack={float(sl):.5f} ({sl}) heads=({a},{b},{c}) tail={tb} win={win} tails={tails} 2^k3={2**k3}")
    tight.sort()
    print("tightest lattice vectors with six-tail count > 0 (slack, heads, tail, covered-by):")
    for x in tight[:12]:
        print(f"  {float(x[0]):.5f} ({x[0]}) ({x[1]},{x[2]},{x[3]}) {x[4]} {x[5]}")
    worstU.sort()
    print("worst lattice vectors NOT covered unconditionally (T1/T2/C4/C14/N11):")
    for x in worstU[:8]:
        print(f"  {float(x[0]):.5f} ({x[0]}) ({x[1]},{x[2]},{x[3]}) {x[4]}")
    print("digest", dig.hexdigest())


if __name__ == "__main__":
    main()
