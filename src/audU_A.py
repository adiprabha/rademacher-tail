"""Auditor U, Task 4c(A), Step A: independent blind exact verifier for statement (A).

X = (a e1 + b e2 + c e3 + S)/N, N^2 = a^2+b^2+c^2+k, a>=b>=c>=1, S = sum of k signs.
Pr(X > sqrt2) * 8 * 2^k = sum over sigma in {+-a+-b+-c} of #{patterns: S + sigma > sqrt(Y)},
Y = 2 N^2.  m > sqrt(Y) for integer m  <=>  m >= isqrt(Y)+1 (m>0 automatic as isqrt(Y)>=0).
So count = #{S >= m0 - sigma}, m0 = isqrt(Y)+1;  S = k-2j >= m  <=>  j <= floor((k-m)/2).
Checks: total <= 2^k (i.e. Pr <= 1/8) and (total == 2^k) <=> criterion
    s < dist(c, {-k,...,k step 2}),  s = sqrt(Y) - a - b,
evaluated two ways: (i) nearest walk point by direct search, exact (s < d <=> sqrt(Y) < a+b+d);
(ii) the closed form (c>k and s<c-k) or (c<=k, c+k odd, s<1).

usage: python3 -m src.audU_A AMAX KEXTRA KMULT
   box: 1<=c<=b<=a<=AMAX, 0<=k<=KMULT*a^2+KEXTRA.
"""
import sys
from fractions import Fraction
from math import isqrt


def lt_sqrt(Y, m):
    """sqrt(Y) < m exactly (m integer)."""
    return m > 0 and Y < m * m


def run(AMAX, KEXTRA, KMULT):
    kmax = KMULT * AMAX * AMAX + KEXTRA
    n_cases = n_eq = n_viol = n_crit_mismatch = n_form_mismatch = 0
    min_margin = None
    argmin = None
    eq_examples = []
    c_gt_k_cases = k0_cases = 0
    for k in range(kmax + 1):
        # prefix sums P[i] = sum_{j<=i} C(k,j)
        P = []
        cur = 0
        binom = 1
        for j in range(k + 1):
            cur += binom
            P.append(cur)
            binom = binom * (k - j) // (j + 1)
        full = 1 << k

        def tail(m):  # #{S >= m}
            if m > k:
                return 0
            if m <= -k:
                return full
            return P[(k - m) // 2]

        # a range: KMULT*a^2+KEXTRA >= k
        amin = 1
        while KMULT * amin * amin + KEXTRA < k:
            amin += 1
        for a in range(amin, AMAX + 1):
            for b in range(1, a + 1):
                for c in range(1, b + 1):
                    Y = 2 * (a * a + b * b + c * c + k)
                    m0 = isqrt(Y) + 1
                    tot = 0
                    for sg in (a + b + c, a + b - c, a - b + c, a - b - c,
                               -a + b + c, -a + b - c, -a - b + c, -a - b - c):
                        tot += tail(m0 - sg)
                    n_cases += 1
                    if c > k:
                        c_gt_k_cases += 1
                    if k == 0:
                        k0_cases += 1
                    # criterion (i): nearest walk point distance d
                    if c >= k:
                        d = c - k
                    else:
                        d = 0 if (c + k) % 2 == 0 else 1
                    crit = lt_sqrt(Y, a + b + d)          # s < d
                    # brute-force d for small k as extra cross-check
                    if k <= 60:
                        dd = min(abs(c - (k - 2 * j)) for j in range(k + 1))
                        if dd != d:
                            n_form_mismatch += 1
                    # criterion (ii) closed form
                    form = (c > k and lt_sqrt(Y, a + b + c - k)) or \
                           (c <= k and (c + k) % 2 == 1 and lt_sqrt(Y, a + b + 1))
                    if form != crit:
                        n_form_mismatch += 1
                    if tot > full:
                        n_viol += 1
                        print("VIOLATION", a, b, c, k, tot, full, flush=True)
                    elif tot == full:
                        n_eq += 1
                        if len(eq_examples) < 12:
                            eq_examples.append((a, b, c, k))
                        if not crit:
                            n_crit_mismatch += 1
                            print("EQ but criterion false", a, b, c, k, flush=True)
                    else:
                        if crit:
                            n_crit_mismatch += 1
                            print("criterion true but strict", a, b, c, k, flush=True)
                        mg = (full - tot) / full / 8.0
                        if min_margin is None or mg < min_margin:
                            min_margin = mg
                            argmin = (a, b, c, k, Fraction(full - tot, 8 * full))
        if k % 500 == 0:
            print("k", k, "cases so far", n_cases, flush=True)
    print("box: 1<=c<=b<=a<=%d, 0<=k<=%d*a^2+%d" % (AMAX, KMULT, KEXTRA))
    print("cases", n_cases, "of which c>k:", c_gt_k_cases, "k=0:", k0_cases)
    print("violations (Pr>1/8):", n_viol)
    print("equality cases:", n_eq, "first:", eq_examples)
    print("criterion mismatches (both directions):", n_crit_mismatch)
    print("closed-form vs nearest-point mismatches:", n_form_mismatch)
    if argmin:
        a, b, c, k, fr = argmin
        print("min strict margin 1/8-Pr = %.6e at (a,b,c,k)=(%d,%d,%d,%d) exact denom bits %d"
              % (min_margin, a, b, c, k, fr.denominator.bit_length()))


if __name__ == "__main__":
    AMAX, KEXTRA, KMULT = (int(x) for x in sys.argv[1:4])
    run(AMAX, KEXTRA, KMULT)
