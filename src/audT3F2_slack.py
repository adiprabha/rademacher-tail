"""Auditor T3-F2: NUMERICAL (float) exploration of the slack in the constants of Theorem 3's proof.
Nothing here is used for a decision of the audit; it only answers 'where is the slack / could the
hypothesis be weakened within the same method'.   Run: python3 -m src.audT3F2_slack
"""
from math import exp, comb


def C(eta, D, v, nstep=600):
    hstep = D / nstep
    s = 0.0
    for k in range(nstep + 1):
        t = k * hstep
        wgt = 1 if k in (0, nstep) else (4 if k % 2 else 2)
        s += wgt * exp((1 + eta) * t - v * t * t / 2)
    return exp((D * D / 2 - D) * v) * (1 + v + v * s * hstep / 3)


def B(n):
    r = (n + 1) // 2
    return comb(2 * r, r)


def first_case_total(n, D, v):
    """bound for 2^n * (RHS of (9)) / p in the 'v >= 10' argument, without rounding 1+e^{-D/2}+e^{-nD} up to 3."""
    eta = n % 2
    q = exp(-2 * D)
    return 2 * C(eta, D, v) * (1 + q) ** n * (1 + exp(-D / 2) + exp(-n * D))


def bracket(n, D, v):
    eta = n % 2
    q = exp(-2 * D)
    return 4 + 2 * C(eta, D, v) * (((1 + q) ** n - 1) * (1 + exp(-D / 2)) + (1 + q) ** n * exp(-n * D))


def main():
    print("NUMERICAL (float) exploration; not a proof.")
    print("\n1. True sup of C_eta(D,v) on the two table rows vs the document's constants")
    for eta, bound in ((0, 9.0), (1, 12.2)):
        best = max((C(eta, 2.0, k / 200.0), k / 200.0) for k in range(0, 701))
        print("   sup_{0<=v<=3.5} C_%d(2,v)   ~ %.4f at v=%.3f   (document: %.4f)" % (eta, best[0], best[1], bound))
    for eta, bound in ((0, 3.0), (1, 3.875)):
        best = max((C(eta, 1.5, 3.5 + k / 100.0), 3.5 + k / 100.0) for k in range(0, 4001))
        print("   sup_{v>=3.5}    C_%d(3/2,v) ~ %.4f at v=%.3f   (document: %.4f)" % (eta, best[0], best[1], bound))
    print("   C_0(1,10) ~ %.5f, C_1(1,10) ~ %.5f   (document: < 1/6 = 0.16667 via e^{-5}(1+90/4) = 0.15834)"
          % (C(0, 1.0, 10.0), C(1, 1.0, 10.0)))

    print("\n2. Case n >= 3: bracket of (28) with the TRUE C, divided by B_n (document's D: 2 for v<=3.5, 3/2 beyond)")
    for n in range(3, 11):
        best = max((bracket(n, 2.0 if k <= 350 else 1.5, k / 100.0) / B(n), k / 100.0) for k in range(0, 3001))
        print("   n=%2d  sup_v bracket/B_n ~ %.4f at v=%.2f   (B_n=%d)" % (n, best[0], best[1], B(n)))
    print("   n=2 cannot be reached by this route: the term 4 from (27) alone exceeds B_2 = 2; n=1: B_1 = 2 < 4.")

    print("\n3. Case 'v >= v0' for n = 0,1,2: least v0 (step 0.01) such that the first-case bound <= B_n for all v in [v0, 60]")
    for n in (0, 1, 2, 3, 4):
        eta = n % 2
        for label, Ds in (("D=1 (document)", [1.0]), ("best D in {0.5,0.6,..,3.0}", [0.5 + 0.1 * i for i in range(26)])):
            v0 = None
            k = 6000
            while k >= 0:
                v = k / 100.0
                ok = v >= eta + 1 and min(first_case_total(n, D, v) for D in Ds) <= B(n)
                if not ok:
                    break
                v0 = v
                k -= 1
            print("   n=%d  %-28s least v0 ~ %s" % (n, label, v0))
    print("   (v >= eta+1 is also needed so that every threshold in (26) is >= x+1.)")
    print("   At v = 10, D = 1:  first-case bound / B_n = %s"
          % ", ".join("n=%d: %.4f" % (n, first_case_total(n, 1.0, 10.0) / B(n)) for n in range(0, 7)))


if __name__ == "__main__":
    main()
