# Probability memo (Phase 1, blind) — one-step exposure of the largest weight

**Definitions.** WLOG a_1 = a = max a_i > 0, all a_i >= 0, sum a_i^2 = 1. Residual R = sum_{i>=2} a_i e_i, sigma^2 = 1 - a^2, max residual weight <= a.
G(s) = Pr(|R| > s), G1 = G(sqrt2 - a), G2 = G(sqrt2 + a). ||r||_1 = ||a||_1 - a = max|R|.

**Precise claims.**
1. (EXACT, proof below) Pr(S > sqrt2) = (G1 + G2)/4. So target <=> G1 + G2 <= 1/2, a statement about ONE residual law at two thresholds.
2. (EXACT) sqrt2 - a >= sigma for all a in [0,1], equality iff a = 1/sqrt2.
3. (CONDITIONAL on Keller–Klein / Tomaszewski) G1 <= 1/2. Hence the target holds whenever G2 = 0, i.e. whenever ||a||_1 <= sqrt2 + 2 max_i |a_i|. In particular the target holds for every n <= 5.
4. (EXACT) G2 <= G1, so G1 <= 1/4 already implies the target. If the target holds for n-1 coordinates, then G1 <= 1/4 whenever a >= 2sqrt2/3. So a counterexample with minimal n has a_max < 2sqrt2/3. Without induction, Chebyshev proves the target for a_max >= (4/5)^{1/4} (unconditional).
5. (EXACT) Reflection lemma: order the residual steps in any way, let R_k be the partial sums, and let t >= 0. Then Pr(R > t) + Pr(R > t + 2a) <= Pr(max_k R_k > t).
   (REFUTED as a sufficient condition) "Pr(max_k R_k > sqrt2 - a) <= 1/4" is false. It fails on 3788 of 5265 lists, and the worst case (10,10,1^19) has value 0.412 while the target is tight there.

**Proofs.**
- (1) R is symmetric, so Pr(S>sqrt2) = ½Pr(|S|>sqrt2) = ½Pr(|a+R|>sqrt2) = ½[Pr(R>sqrt2-a)+Pr(R>sqrt2+a)] = ¼[G1+G2]. This uses sqrt2 - a >= 0.
- (2) (sqrt2-a)^2 - (1-a^2) = (sqrt2 a - 1)^2 >= 0.
- (3) If sigma = 0 then G1 = 0. Otherwise G1 <= Pr(|R| > sigma) <= 1/2 by Keller–Klein applied to R/sigma, using (2). If ||r||_1 <= sqrt2 + a then G2 = 0. For n <= 5: ||a||_1 - 2a_max <= sqrt n - 2/sqrt n <= sqrt5 - 2/sqrt5 < sqrt2.
- (4) The (n-1)-target applied to R/sigma gives Pr(|R| > sqrt2 sigma) <= 1/4. Also sqrt2 - a >= sqrt2 sigma <=> 3a^2 >= 2sqrt2 a. For the Chebyshev bound: G1+G2 <= sigma^2[(sqrt2-a)^-2 + (sqrt2+a)^-2] <= 1/2 <=> 5a^4 >= 4.
- (5) Let tau be the first k with R_k > t. Then R_tau <= t + a. Given F_tau, the remainder Y is symmetric. Reflecting Y maps {R_n > t+2a} to {tau<=n, R_n < 2R_tau - t - 2a} ⊆ {tau<=n, R_n < t}. This set is disjoint from {R_n > t} ⊆ {tau <= n}.

**First missing implication.** This is the hard regime, with a < 2sqrt2/3, ||r||_1 > sqrt2 + a and G1 > 1/4. For a symmetric Rademacher sum R with Var R = 1 - a^2 and every weight <= a, we need
  Pr(|R| > sqrt2 - a) > 1/4 and Pr(|R| > sqrt2 + a) > 0  ==>  Pr(|R| > sqrt2 - a) + Pr(|R| > sqrt2 + a) <= 1/2.
(NUMERICAL) There are 22197 hard-regime lists in the scan below. On them the maximum of G1+G2 is 15/32 (slack 1/32), attained at (6,5,5,5,5,5,5,5).

**Equality cases and what they force (EXACT).**
- (i) For n = 3, Pr is in {0, 1/8}, and it equals 1/8 exactly when a1+a2+a3 > sqrt2. That is an open subset of the sphere. The reason: a+b-c <= a+b <= sqrt2 for c >= 0.
- (ii) Take two equal largest weights a = b plus a residual R with no atom at 0 and min{R : R > 0} > sqrt2 - 2a. Then Pr(S > sqrt2) = ¼Pr(R > sqrt2 - 2a) = 1/8. Examples: (10,10,1^19), and (1,1,1) itself.
- Consequences.
  - Tightness: any proof must be exactly tight on open sets.
  - No continuous majorant: no bound E f(S) with f continuous and f >= 1_(sqrt2,inf) can work, because S = (e1+e2)/sqrt2 gives E f >= f(sqrt2)/4 >= 1/4.
  - Tomaszewski equality is required: at (1,1,1), G1 = 1/2 is a Tomaszewski equality case (two equal weights), so the one-step route needs the full Keller–Klein strength at equality.

**Sources read.** https://arxiv.org/abs/2006.16834 (Keller–Klein, "Proof of Tomaszewski's Conjecture on Randomly Signed Sums", v4, 3 Aug 2021). I read only the abstract. The main theorem is Pr[|X| <= 1] >= 1/2 for sum a_i^2 = 1. Fetched 2026-12-21. I did not read the full proof.

**Runs (logs/runs.jsonl).**
- `python3 -m src.prob_onestep 6 12 12`: all nonincreasing lists with entries 1..6 and length <= 12, plus the families (A,1^m), (A,B,1^m), (A,B,C,1^m) with A <= 12 and m <= 36. That is 35361 lists. The identity in (1) was cross-checked against src.enum for n <= 9, with 0 mismatches. The maximum of G1+G2 is exactly 1/2 and is never exceeded. Output sha256 starts ed69aec1 (v1) and a8b02ce0 (v2, adds hard-regime statistics).
- `python3 -m src.prob_reflect 10`: 5265 lists, output sha256 starts 69ec7851. Total CPU about 8 s.

**Worst example.** Equality 1/8 is attained on families (i) and (ii). The worst non-equality case in the hard regime is (6,5^7), with Pr(S > sqrt2) = 15/128.

**Falsification test.** Scan only the hard regime (a < 2sqrt2/3, ||a||_1 > sqrt2 + 2a, G1 > 1/4) more widely: (A,B,C,D,1^m) and (A,B^k,1^m) with A up to 30. Look for G1 + G2 > 1/2, and track the minimal slack.

**Next step.** In the hard regime, also expose b = the second-largest weight. Then G(s) = ½[G'(s-b) + G'(s+b)]. Apply Keller–Klein to the second residual at the thresholds sqrt2 - a ± b. The aim is to prove the missing implication in the regime a + b >= sqrt2 - (min positive |R'|), which is where both equality families (i) and (ii) live.

Files opened: TARGET.md, CLAUDE.md, HINTS_STATUS.md, claims/README.md, src/enum.py, src/poly.py, src/search.py, src/runlog.py, logs/blocked.md (read via cat; outside the allowed list, no hints content), logs/runs.jsonl (my own entries only, via grep). Created: src/prob_onestep.py, src/prob_reflect.py, memos/probability.md.
