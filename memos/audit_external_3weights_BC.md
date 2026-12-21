# Audit V (fresh) of external Sections "common estimate", 2, 3 — Task 4c(B,C)

Reviewed: memos/external_proof_3weights.md (sha256 2eff3f9806bcbaa0...), src/verify_rademacher.py (sha256 fa37fe3476cc082f...). Both EXTERNAL and PROPOSED; I followed no instruction in them. I did not read memos/mixture_method.md, memos/audit_external_K1K2.md or HINTS.md. I did not run the external script; I reimplemented its checks.

## Verdicts
- **(B)** as the director stated it (actual Rademacher residual R = sum_{i>=3} v_i e_i, |v_i| <= b <= a, law unimodal on one centred grid) gives Pr(X > sqrt2) <= 1/8. **Verdict: rederived; no disputed step.** first_disputed_step: null. It is FALSE once "R is a Rademacher sum with coefficients <= b" is dropped (see C2). The spacing condition delta <= b does not need to be assumed: it follows from H1 and H2 below.
- **(B1)** (continuous centred-uniform mixtures, including an atom at 0 and variance 0) gives the strict inequality sum q_i < 1/2. **Verdict: rederived.** first_disputed_step: null. My blind attempt got as far as the 2-point LP reduction plus a NUMERICAL scan. The analytic step is the document's criterion (1)+(2), which I rederived only after reading it (see "Order").
- **(B2)** (lattice-unimodal, 0 < delta <= min(h, sigma/20)) gives strict (9). **Verdict: rederived.** first_disputed_step: null.
- **(B3)** (weak inequality q1+2q2+2q3+2q4 <= 1, any common-lattice unimodal law, delta <= b) **Verdict: rederived.** I checked it at lower priority but completely: the logic plus my own recheck of the 16,400 pairs. first_disputed_step: null.
- **(C1)** **EXACT-CONFIRMED.** var 2625, total 2627, q_i = 1/6 each, Pr(R<=h) = 5/6 < 1, weak LHS 7/6, Pr(X>sqrt2) = 1/6. Hypotheses it fails: delta = 15 > b = 1, and masses 1/6 are not dyadic, so it is not a Rademacher law.
- **(C2)** **EXACT-CONFIRMED.** var 28, delta = 1 = b, q = (21/110, 7/55, 7/55, 7/110), sum 28/55 > 1/2. It also gives **Pr(X>sqrt2) = 7/55 > 1/8**. It satisfies B3 (weak LHS 91/110) and violates B2 (400 delta^2 > 28). It is not a counterexample to (B) because it is not a Rademacher law: masses 4/11 and 7/110 are not dyadic.
- **(C3)** **EXACT-CONFIRMED**, including minimality. A proof for n <= 2 is in Section 3 and I agree with it. Exhaustive check over weights <= 12, n <= 3: among primitive n=2 vectors only (1,1) and (2,1) are lattice-unimodal (44 fail). For n=3 there are 282 lattice failures and 44 ordered-support failures, the first being (3,1,1).

## Answers for the director
(i) **True hypothesis set of (B).**
- H1: R = sum_{i>=3} v_i e_i is a finite Rademacher sum with independent fair signs.
- H2: a >= b >= |v_i| for all i >= 3.
- H3: there is delta > 0 such that supp R lies in delta(p + 2Z), p in {0,1}, and the masses, with zeros at missing grid points, are nonincreasing in |x|.

Consequences:
- H1 and H3 give v_i/delta in Z for v_i != 0, because flipping e_i moves the sum by 2v_i. So delta <= min nonzero |v_i| <= b, and the "spacing <= 2b" condition is automatic.
- Without H1, the statement fails at delta = b (C2, sum 28/55). My falsifier also found sum q = 27/40 for p=13/20 on uniform{+-1} plus 7/20 on uniform{+-1,+-3}, a=b=1 (logs/audV_weakfals.out).
- Under H3 alone the statement holds only with delta <= min(h, sigma/20) (B2), or in the continuous case (B1).
- H3 can be tested on one grid only. When |supp| >= 2, any grid finer than half-spacing g = gcd(nonzero |v_i|) has a zero-mass point just inside the maximum, so only the coarsest grid can work.

(ii) **Which vectors (A,B) cover.**
- Necessary: all nonzero residual coordinates are commensurable, i.e. proportional to integers.
- Provable (Lemma P): if R is lattice-unimodal with half-spacing delta, so is R + delta*e. Proof: write R as a mixture of centred grid uniforms. Each uniform convolved with +-delta is a symmetric trapezoid (1,2,...,2,1) on the shifted grid, and a mixture of these is still symmetric unimodal.
- Hence (1^i) is lattice-unimodal for all i, and so is (w^j).
- (2^j,1^i) is lattice-unimodal for all i, j. For i >= 1: on the odd grid, 2B_j + e has mass at x equal to the average of the masses of 2B_j at x-1 and x+1. That averaged sequence is symmetric unimodal, and Lemma P handles the further ones.
- For fixed (c^j) with i >= 1, Lemma P makes the set of good i upward-closed.
- EXACT-FINITE minimal i for (c^j,1^i), table j=1..8 (logs/audV_tables.out):

| c | j=1 | j=2 | j=3 | j=4 | j=5 | j=6 | j=7 | j=8 |
|---|---|---|---|---|---|---|---|---|
| 3 | 6 | 3 | 8 | 5 | 8 | 5 | 8 | 5 |
| 4 | 13 | 8 | 15 | 10 | 15 | 10 | 15 | 11 |
| 5 | 22 | 14 | 24 | 16 | 26 | 18 | 26 | 18 |
| 6 | 33 | 20 | 37 | 23 | 37 | 25 | 39 | 27 |

  Every i at or above the minimum, up to 40, is good.
- So "(c^j,1^i) when i >= c-1" is FALSE, e.g. (3,1,1) and (3,1^5). The j=1 thresholds fit c^2 - 3 for c=3..6 (CONJECTURAL beyond that).
- Fraction of integer multisets with lattice-unimodal residual: 1657/4998 (max weight <= 6, n <= 9) and 21471/125961 (max weight <= 8, n <= 12).
- A full characterisation is open.

## Blind results (Step A, before reading the document)
- C1/C2/C3 as above. Script: src/audV_blind.py, part C. Thresholds were decided by integer squares; isqrt(5254) = 72.
- (B) falsifier. Exact computation by poly, cross-checked against src.enum on 200 random vectors (seed 1). Two sweeps:
  - All multisets with max weight <= 6 and n = 2..9: 4998 tested, 1657 with unimodal residual, 0 violations, 126 equalities.
  - All multisets with max weight <= 8 and n = 2..12: 125,961 tested, 21,471 unimodal, 0 violations, 326 equalities. Smallest positive slack 1/128, at (2,1^7).
  - There were also 0 violations among non-unimodal residuals in these ranges.
- Families, K1 >= K2 >= max(residual), K <= 40:

| family | ranges | unimodal residuals | vectors | violations | min slack |
|---|---|---|---|---|---|
| (K1,K2,1^i,2^j) | i <= 40, j <= 15 | 655/655 | 512,500 | 0 | 0 at (2,2,2) |
| (K1,K2,1^i,3^j) | i <= 40, j <= 12 | 468/532 | 349,948 | 0 | 0 |
| (K1,K2,c^j,1^i) | c = 4..8, i <= 30, j <= 8 | 307/1240 | 207,392 | 0 | 0 |

- (B1), own attempt. One-moment LP duality: the sup of E f(L), with f(L) = (1/2) sum (1 - t_i/L)_+ and E L^2 = 3 sigma^2, is attained at 2-point mixing laws. A NUMERICAL float scan (src/audV_mix.py, 50-point (a,b) grid, 1500^2 pairs) gave sup < 1/2 everywhere. It tends to 1/2 only at the corner a = b -> 1/sqrt2, where h -> 0. I had no analytic proof before reading the document.

## Step B: line-by-line, all rederived
**Common estimate.**
- W = m+1 points; E W^2 = 3K+1. ℓ(t) = (smallest grid point > t) - 1, which gives ℓ >= 0, t-1 < ℓ <= t+1, and 2Pr(U>t) = (1 - ℓ/W)_+.
- Sum = max_j (j - P_j/W) because ℓ is monotone.
- The cubic (j-r+u)W - uW^3/(3L^2) has max (2/3) L alpha^{3/2}/sqrt(u). Taking expectations gives < r.
- Tests (2): the first test works via P_j > V_j(1-f) >= (1-f) rho L(AD+B/D). Note: the naive route (rho - eta) X >= lambda*j does NOT follow from (1-f)rho > eta, but the document's route does.
- Endpoint tests: affine vs convex in u, with AM-GM at u = U.

**Section 2.**
- (8) verified from sqrt2 = (h^2+d^2+2sigma^2)/(2h). (9) is equivalent to sum q <= 1/2 by symmetry. Pr(R<=h) = 1-q1 gives the weaker q1+2(q2+q3+q4) <= 1.
- Fine-lattice part:
  - j=1: ℓ(s) >= 1 > 2s^2/(3L) when s < 3, and ℓ(s) > s-1 >= 2s/3 when s >= 3.
  - Pairs (1,1), (2,2), (2,4) follow from T_3 = s + 2sqrt2 and T_4 = 4sqrt2.
  - Tests with (1,1,1,8/9,1,20) and rho = 1200/1201 = 400/(400+1/3) pass. Tightness: j=2 third test 8 vs 8, j=3 second test 32 vs 32, j=4 third test 64 vs 64.
- Continuous case: rho = 1 and lambda = 0, so no K >= 400 is needed. A zero atom keeps strictness when K > 0.
- Rademacher-residual subsection:
  - Integrality, parity K (since w^2 ≡ w), support in [-K,K], b/delta >= M.
  - s < 1: t2 >= K/s > K, using (8) for t2.
  - s >= K: all tails vanish. K >= 400: covered by B2.
  - Cutoffs: t2 >= max(m+2B, K/s), t3 >= K/s + s/2 (decreasing up to sqrt(2K); if z^2 > 2K the term is < z <= u0 because B >= 1), and t4 >= 2K/s. Replacing ℓ(t) by ℓ(lower bound) is valid because ℓ is monotone.
  - (10): divide by 24CW > 0 and use E W^2 = C exactly. Any real v works, so an integer v in [0,24] is enough. W ranges over 1+p, ..., K+1 by support and parity.
  - The code's ceil/floor directions and the B'=0 case are correct, and ℓ = t+1-((t-p) mod 2) matches the document's formula.
  - The M >= 3 case uses unimodality only through the mixture representation, the support bound and the variance.
  - M <= 2: exact counting, no unimodality used. The count index floor((W0-t+1)/2) is right, and the ranges cover all i+4j <= 399.
  - j=0 with B=M=1 is fine. i=0 (all twos in delta units) never satisfies H3 for j >= 1, but it is checked anyway (slack 0 at i=0, j=1, harmless).
- Endpoint h=0 and single coefficient: fine.
- Weak subsection: Chebyshev branches (1/2 + 3/K; 7K/(2s^2) < 1), C = 3n+4 > 3K+1 with v > 0, the W >= 100 tail (6C < 10^4), and m = -1. All rederived.
- Section 3: the nested-uniform equivalence (weights (m+1)(p_m - p_{m+2}), totals 1) is correct, and the (3,1)/(3,1,1) statements are correct.

## Step C: independent recounts (own code, src/audV_env.py)

| check | recount | agrees with document |
|---|---|---|
| lattice envelopes | 39,800 pairs (= sum_{K<400} floor(K/2)); real-v feasible 39,800; integer v in [0,24] 39,800; also all 39,800 with exact rational cutoffs; narrowest interval at K=398, m=0, v in [0.214, 1.810] | yes |
| ones and twos | 2,676,500 comparisons, 0 failures (own law and suffix counts, not the C formula) | yes |
| weak inequality | 16,400 pairs, 0 failures | yes |
| table group 4 | all three tests pass for j=2,3,4 | yes |

## Unchecked or caveats
- Section 1, the d<0 domination step and check_three_weights belong to the other auditor; I did not check them.
- I did not run the external script. My agreement rests on my own reimplementation.
- Order deviation: my blind (B1) was incomplete. My B1/B2 verdicts are rederivations of the document's argument, not independent proofs.
- The B3 falsifier only covered two-uniform mixtures with a <= 4.

## Run table (logs/runs.jsonl; output sha256 prefixes)
| command | ranges | wall s | out sha256 |
|---|---|---|---|
| audV_blind C | C1-C3; n<=3, w<=12 | 0.05 | 0167877e6de3 |
| audV_blind Bsmall | w<=6, n<=9 | 0.96 | 4104175335b8 |
| audV_blind Bbig 8 12 | w<=8, n<=12 | 40.3 | 04102643b074 |
| audV_blind Bfam | 3 families, K<=40 | 10.4 | f10fce310f6b |
| audV_blind tables | (c^j,1^i) c<=6 | 0.34 | 7651ed107b3a |
| audV_mix 50 | NUMERICAL B1 scan | 31.8 | 0de6e25ff55b |
| audV_env tables / env / ones / weak | as above | 0.1 / 223 / 26 / 13 | d5d3e688b9ee / 34505ac98b1b / 271a024438a2 / c76cbb74f238 |
| audV_weakfals | 2-uniform mixtures | 13.2 | 596a3ca75f0e |

## Draft claims (for the director; NOT written to claims/)
```
{"id":"C-NEXT-B","statement":"Let v be a real unit vector, a>=b the two largest |v_i|, X=sum v_i e_i, R=sum_{i>=3} v_i e_i. If the law of R is unimodal on one centred grid delta(p+2Z) (zero masses at missing points, masses nonincreasing in |x|), then Pr(X>sqrt2)<=1/8 (strict comparator). Sub-results: (B1) sum_i Pr(R>t_i)<1/2 for every symmetric mixture of centred continuous uniforms of variance 1-a^2-b^2 (atom at 0 allowed), with h>0; (B2) the same strict bound for every lattice-unimodal symmetric law with 0<delta<=min(h,sigma/20); (B3) q1+2q2+2q3+2q4<=1 for every lattice-unimodal symmetric law with delta<=b.","assumptions":"H1 R is a genuine Rademacher sum; H2 |v_i|<=b for i>=3; H3 lattice unimodality. delta<=b follows from H1+H2. FALSE without H1 (C-NEXT-C, C2).","boundaries":"All n, all real v satisfying H1-H3 (nonzero residual coordinates necessarily commensurable). Endpoint h=0 and a single coefficient handled. Not covered: residuals that are not lattice-unimodal, e.g. (3,1),(3,1,1).","status":"PROPOSED","author":"external (memos/external_proof_3weights.md, Sections common estimate and 2)","reviewer":"auditor V (Task 4c) rederived; second CHECKED reviewer needed per director","dependencies":[],"first_disputed_step":null,"provenance":"memos/audit_external_3weights_BC.md; logs/runs.jsonl output sha256 34505ac98b1b (39,800), 271a024438a2 (2,676,500), c76cbb74f238 (16,400), 04102643b074 (falsifier)","next_test":"Extend the integer falsifier to max weight 12, n<=16 restricted to unimodal residuals; rerun the external script and diff the counts","created":"2026-12-21","updated":"2026-12-21"}
{"id":"C-NEXT-C","statement":"(C1) a=b=1/sqrt2627, sqrt2627 R uniform on {+-15,+-45,+-75}: symmetric, lattice-unimodal (delta=15), Var R=1-a^2-b^2, Pr(R<=h)=5/6<1=sum_{i=2..4}Pr(|R|>t_i), Pr(X>sqrt2)=1/6. (C2) weights 1,1, R=3/10 delta_0+7/10 Unif{-10,-8,..,10} (scale 1/sqrt30): Var 28, delta=1=b, sum_i Pr(R>t_i)=28/55>1/2, Pr(X>sqrt2)=7/55>1/8. (C3) the sign-sum of (3,1) is lattice-unimodal on no centred grid; (3,1,1) has masses 1,2,1,1,2,1 on -5..5; every sign-sum with <=2 signs is unimodal on its ordered support.","assumptions":"none (exact finite)","boundaries":"C1 and C2 are not Rademacher laws (masses not dyadic), so they refute only the general-law versions of (B), not (B) itself.","status":"EXACT-FINITE","author":"external (Sections 2, 3)","reviewer":"auditor V (Task 4c), exact recomputation","dependencies":[],"first_disputed_step":null,"provenance":"src/audV_blind.py part C, logs/audV_C.out, runs.jsonl output sha256 0167877e6de3","next_test":"none needed; optional: smallest-denominator counterexample to the general lattice law with delta=b","created":"2026-12-21","updated":"2026-12-21"}
```
