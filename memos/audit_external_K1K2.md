# Audit T (Phase 5, Task 4b): external proof, family (K1, K2, 1^k)

Auditor T, 2026-12-21. Under review: memos/external_proof_K1K2.pdf, sha256 0ab89679cb3537d7eb2a70fd1d9587b0cecf2ab271a26df585b7d27e2b9f5034, pp. 1-5 (read via pdftotext). No other source read. I did not open memos/route_family.md, memos/audit_family.md, src/fam_*.py, src/audR_fam.py or HINTS.md.

## Verdicts
- Sec. 1 (reduction, (2), (3), threshold order, k = 0): CHECKED.
- Sec. 2 (equality regime, integrality, vanishing tails, Q(d) by parity): CHECKED.
- Sec. 3 (mixture, (4), (5), reduction to (6)): CHECKED. One typo, nothing disputed: the maximiser is r = h*sqrt((j-1+u)/u). The rendered "h√(j−1+u)/u" is ambiguous, but the stated maximum value is right.
- Sec. 4 (k >= 400): CHECKED line by line. Every table entry and the rational 157192/12981609 recomputed.
- Sec. 5 (cutoffs, (9), T_k, (10), case coverage): CHECKED.
- Sec. 6 (finite check): REPLAYED with independent code. 39,800 checks, 0 failures.
- THEOREM (Pr(X > √2) <= 1/8 on (K1, K2, 1^k)): proof complete, self-contained, no external result used. Status I recommend: CHECKED (one independent reviewer, this audit).
- Equality claim (iff k odd and B^2 + 2k <= 2A): CHECKED, both directions. Also confirmed EXACT-FINITE on the sweep below.
- first_disputed_step: none.

## Definitions
A = K1+K2, B = K1-K2, H = sqrt(A^2+B^2+2k) = √2 N, t = (H-A, H-B, H+B, H+A), Q(t) = Pr(S > t), d = t1.
Precise claim: sum_i Q(t_i) <= 1/2, with equality iff k is odd and d < 1, and d < 1 iff B^2+2k <= 2A.

## Step A, blind (written to scratchpad before opening the PDF)
I derived the four-tail reduction and the identities t1 t4 = B^2+2k, t2 t3 = A^2+2k and t2 = d+2K2.

Equality regime. d < 1 iff B^2+2k <= 2A (integers). In that regime I showed t2 >= k by a direct algebraic route: k <= x := A - B^2/2, and x(x+2B-2) <= A^2 because (B-1)^2+1 > 0. So Q(d) = 1/2 for k odd, < 1/2 for k even, and 0 for k = 0.

I did NOT prove the strict inequality for d >= 1 blind. Markov on S^2 fails near d ≈ 1 with k large. The PDF gets t2 >= k/d > k more directly.

## Step B, checks that needed care
- (5) for t >= 1. Let n be the largest integer <= t with the parity of k. Then n >= 0 and the points above t are n+2, ..., m, so 2Pr = (m-n)/(m+1) = 1 - l/R, which is <= 0 when n >= m. This covers lattice t and the cases m = 0 and m = 1. I checked it exactly for all k <= 40 and all t in (1/4)Z ∩ [1, k+3]: 50,720 checks. In the same run: w_m >= 0, sum w_m = 1, mixture law = law of S (including m = 0 for even k), and sum w_m R^2 = 3k+1.
- Prefix-max identity: the l_i are nondecreasing, so the terms (1 - l_i/R) are nonincreasing and their positive part sums to the largest prefix sum.
- Reduction to (6). f(r) = (j-1+u) r - u r^3/(3h^2) is concave on r >= 0, with max (2/3) h (j-1+u)^{3/2} u^{-1/2}. So (6) gives strictness pointwise for every real R >= 1 and j >= 1. For j = 0 the right side 1 - u + uR^2/(3h^2) is > 0. Its expectation is exactly 1, so 2ΣQ < 1.
- Sec. 4, j = 1. When d < 3 < h we have D < 1, so 2uh/3 = 2d^2/(3h) < 0.3 holds with equality in the first step. uh <= d holds in both branches of u = min(D^2, 1).
- Sec. 4, factors. The factor 1200/1201 is also applied to the a_j D term, which is harmless because it is <= 1. "L_j > V_j - j >= (19/20) V_j" needs V_j >= 20j, which follows from V_j >= j√k and k >= 400.
- (8) is used non-strictly. It has equality cases: j = 2 at u = 1 (8ab = j^3 = 8 and 2(a+b)^2 = 8), and j = 4 at D = 1 (8ab = 64). That is enough because (7) is strict.
- Sec. 5 coverage. The PDF's own sentence "If d >= k, all four tails vanish" handles d >= k. For 1 <= d < k, m = greatest integer <= d with the parity of k, so k%2 <= m <= k-2. That is exactly range(k%2, k, 2): it includes m = 0 (k even, 1 <= d < 2) and m = 1. For k = 1 the loop is empty, and d >= 1 = k means all tails vanish.
- Sec. 5 cutoffs. Each c_i <= t_i holds whenever K2 >= 1 and B >= 0. In the c3 branch with b^2 > 2k, k/b + b/2 < b <= c2.
- T_k index: #terms = floor((k-a+1)/2).

## Step C, exact runs (logs/runs.jsonl; code src/audT_ext.py, written independently, not copied from the PDF)
- sec6, 1 <= k < 400 (logs/audT_sec6.out, out sha 88393d37...): 39,800 checks, 0 failures. The smallest margin (2^(k-1) - total)/2^k is 153/8192 ≈ 0.01868, at (k, m) = (13, 1) with cutoffs (4, 5, 8).
- sweep, 1 <= K2 <= K1 <= 60, 0 <= k <= 4K1^2 (logs/audT_sweep60.out, out sha f253349c...): 13,397,430 triples, 0 violations, 0 equality mismatches in either direction, 14,346 equalities. The smallest value of 1/8 - Pr among non-equality triples is ≈ 0.006431, at (60, 60, 240).
  - Threshold rule: y > H iff y >= isqrt(H^2) + 1.
  - Cross-checked against full enumeration for K1 <= 5, k <= 10: 165 triples, 0 mismatches (logs/audT_brute.out).
- slack, k >= 400, K1 = K2 = K, k near 2K and 4K (logs/audT_slack.out, logs/audT_slack_d1.out). These runs asserted the exact identity E max_j(j - L_j/R) = 2ΣQ, and it held on every d >= 1 row. The 60-digit Decimal results are NUMERICAL:
  - min_j L_j / RHS(6) is 1.0546 at k = 400 and stays ≈ 1.06. The binding case is always j = 3, and the limit is 3/(2√2) ≈ 1.0607.
  - The true 2ΣQ reaches 0.98739 at K = 2000, k = 4002.

## Worst example
K1 = K2 = K, k = 2K+2 (k even, d just above 1): 2ΣQ → 1 as K → ∞ (0.98739 at K = 2000). So the strict inequality has no uniform margin. The proof survives this because (6) keeps a ≈ 6% factor while the expectation identity is exact.

## Falsification test
Find any (K1, K2, k) with d >= 1 and 2·count >= 2^k, where count = #{signs : y > H}. None in the sweep. Extending the sweep to K1 <= 120 costs about 4x the runtime of the K1 <= 60 run.

## Not checked
- Rendering artefacts of the PDF beyond the text layer (formulas reconstructed from pdftotext; all were re-derived).
- k > 4K1^2 was not swept exactly. It is covered only by the proof, through Sec. 4 for k >= 400 and Sec. 5/6 below that.
- Whether the mixture method extends beyond this family (the duality task, not this audit).

## Next step
File the claim as CHECKED by auditor T (claims/ not edited by me). Pass the j = 3 bottleneck (ratio 3/(2√2)) to the mixture_method memo as the known slack of the four-tail second-moment bound.
