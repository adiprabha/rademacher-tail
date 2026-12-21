# Audit of external Theorem 3 (T3) — auditor B3 (fresh), Phase 5 Task 4d

**Verdict: CHECKED (proposed for the registry; the reviewer is auditor B3, not the author).** I rederived every step from the statement and reproduced every constant in exact rationals with rigorous exp enclosures. No counterexample was found. **first_disputed_step: none.** One line has its justification left out (line 2176, see below). The director's suggested repair for it is **confirmed**: I had derived the same bound on my own during Step A, before the suggestion arrived.

Source: memos/external_round3.md lines 2112-2433 (Theorem 3), plus §1 lines 568-611 (eq. (10)) and line 540 (eq. (9)). This is an external document, treated as data.

## Definitions and precise claim
The unit vector a has a1 >= a2 >= |a_i| (i >= 3). The signs are iid uniform. R = sum_{i>=3} a_i e_i. h = sqrt2 - a1 - a2 > 0. n = #{i>=3 : |a_i| > h}. v = h^-2 * sum_{i>=3, |a_i|<=h} a_i^2. **If n >= 3 or v >= 10, then Pr(sum a_i e_i > sqrt2) <= 1/8** (non-strict). Equivalently (9): Pr(|R|<=h) >= sum_{i=2..4} Pr(|R|>t_i) with t = (h, h+2a2, h+2a1, h+2a1+2a2). Equality is attained under the hypothesis (see below), so "<=" cannot be made strict.

## Order and deviations
Step A ran blind from 19:52 to 20:23 UTC (31 min), and the document was opened at 20:23. My blind derivation of the identity, (23), (24), (25) and the balanced-signing bound x <= Delta+eta used only the formulas quoted in the director's prompt. The director's repair message arrived after my own Case II bound had been derived (and before the document was opened). No other deviations.

## Step-by-step table
| # | Step (doc line) | Result |
|---|---|---|
| 1 | (9) reduction (540). Condition on e1,e2, then use symmetry of R. | Rederived blind. Matches. |
| 2 | (10): 2hH = h^2+d^2+2V; t2 = V/h+(d-h)^2/2h, t3 = V/h+(d+h)^2/2h, t4 = (2V+d^2)/h (589-601) | Rederived. Scaled: T2 = s^2+(1-δ)^2/2, T3 = s^2+(1+δ)^2/2, T4 = 2s^2+δ^2, with s^2 = v+L+Delta (2144) and δ = d/h >= 0. |
| 3 | Identity for F'(t) (2162-2171) | Rederived by conditioning on Y_i. 1/cosh(tw_i) appears exactly once. |
| 4 | "positive difference needs an endpoint in [x-1,x+1]" (2174) | True. Straddling both ends needs 2w_i > 2, which is impossible since w_i <= 1 (w_i = 1 also works). "Probability <= 2p_x" means E[1{|Y_i+w-x|<=1} + 1{|Y_i-w-x|<=1}] = 2p_x under the law of Y_i. |
| 5 | Line 2176, Case Y_i > x+1: factor <= 2e^{t(x+1)} | **Justification omitted in the document. Repair suggested via the director. Auditor's independent verdict: confirmed.** A nonzero difference forces Y_i - w < x+1, since f = 1 on [x+1,∞). So e^{tY_i}/cosh(tw) <= e^{t(x+1)} * e^{tw}/cosh(tw) <= 2e^{t(x+1)} (t >= 0). Since Y_i - w > x-1, the difference is (x+1+w-Y_i)/2 < w/2. Case Y_i <= x+1: factor <= e^{t(x+1)}/cosh <= e^{t(x+1)} and difference <= w (f is 1/2-Lipschitz). In both cases the integrand is <= w e^{t(x+1)} (1_{A+} + 1_{A-}). Then (1/2) sum w_i * w_i * 2p_x e^{t(x+1)} = v p_x e^{t(x+1)}, and tanh(tw) <= tw (t >= 0, F >= 0) gives (23) **with exactly the stated constant**. |
| 6 | (24) and its corollaries (2185-2198) | Rederived. E[Yf(Y)] = E[1_{Y>0} Y(f(Y)-f(-Y))]. g >= 0, and g(y) = y for y >= x+1 (x >= 0). |
| 7 | (25) and C_eta (2200-2214) | Rederived. d/dt(e^{-vt^2/2}F) <= v p_x e^{t(x+1)-vt^2/2}, then F(D) bound, then Q(T) <= e^{-DT}F(D) (T >= x+1). The terms e^{-DDelta}e^{tDelta} <= 1 and e^{-DDelta}(1+v) <= 1+v give exactly C_eta. All signs are correct. |
| 8 | Balanced signing (2216-2236) | Rederived. Balanced |Z| = abs(sum ε(b-1) + (n mod 2 term)) <= sum(b-1) + η, and b-1 < b^2-b. So **every** balanced assignment, the minimiser included, has x <= Delta+η. 2C(2r-1,r) = C(2r,r). Pr(abs(Y+z)<=1) = p_{abs(z)} by symmetry of Y. |
| 9 | (26) | Rederived. With j negatives Z <= L-2j. T2 >= s^2, T3 >= s^2+1/2 (needs a1 >= a2), T4-Z >= 2v+L+2Delta+2j >= v+Delta+2j+n (L > n). |
| 10 | Case v >= 10 (2249-2271) | Rederived. Also needs x+1 <= Delta+2 <= T. 2C(1+e^{-1/2}+e^{-n}) <= 1, and B_n >= 2^{n/2} > (1+e^{-2})^n. |
| 11 | (27) and the pointwise inequality (2283-2318) | Rederived. Line 2290 ("immediately from (24)") is terse: it uses g(y) = y on y > T >= x+1 and T >= v, so Q(T) <= vp/T <= p. The corollary v p/(x+1) would not suffice. Line 2316 leaves out the case y <= x-1, where the LHS is 0 because x-1 <= Delta <= T. Both are true. |
| 12 | (28) | Rederived term by term: j=0 thresholds 2,3 give 4p via (27), and the rest come from (25) with q = e^{-2D}. |
| 13 | Constant tables, I table, Bernstein, brackets, G_n (2336-2431) | **All 55 rational checks PASS** (src/audB3_tables.py). The η=1 Bernstein maximum equals exactly 61/5 (tight). Brackets: 5.963, 5.945, 5.895, 5.958 < 6. G_5 = 14.14 and G_6 = 16.48, both < 20. G_n < B_n checked directly for n = 5..200, and the G_{n+2} < 2G_n argument verified. |

## Falsifier (exact, src.poly / binomials; thresholds by integer squares)
- Exhaustive weights 1..8, length 3..12 (125925 multisets; 1925 satisfy the hypothesis): **0 counterexamples**. 215 equality cases, all with n >= 3, e.g. (2,2,1,1,1), (3,2,1,1,1), (4,4,2,1,1,1) [n=4], (5,5,2,2,1).
- Structured (a,b;c^m,1^k) with a<=30, m=3..6, k<=40; (a,a;c,d,e,1^k); and (a,b[,2,2],1^k) with k<=120. Of these, 396332 satisfy the hypothesis (93412 with v>=10): **0 counterexamples**. 28909 equality cases, all n >= 3, none with v >= 10. (7,7,3,3,3,1) gives exactly 1/8 with n=3, h-mass 0.
- (a,b,1^k) with a<=60 and k up to 3000: 0 counterexamples. **Worst v>=10 example: (37,37,1^148), Pr ≈ 0.116816.**
- Random sampling (seeds 7, 11; 360k samples): 0 counterexamples.
- Equality mechanism seen: no Y-mass in the window, so p = 0, and the bound forces all three tails to be 0.
- (23): 18248 random cases plus an adversarial grid (NUMERICAL, 50-digit Decimal): 0 violations, maximum ratio 0.975 (t = 0). (25): 2790 instances verified rigorously (rational lower bound on the RHS), maximum ratio 0.254.
- End to end (exhaustive w<=7, len<=10, plus (a,a;c,c,c,1^k)): 3758 vectors. Both 2^n Pr(abs(R)<=h) >= B_n p and 2^n * (three tails) <= bound_n * p hold exactly. Maximum ratio 1/3.

## Runs (logs/runs.jsonl line, output sha256 prefix)
354 fals exh 8 12 a545e985 · 361/383 fals struct fd6af4e2/908eb430 · 362 ineq (seed 1) 3df67d77 · 380/392 fals rand (seeds 7/11) 78ada728/ba722cea · 387/390 fam 019144f2/9a0ac288 · 402 tail 39998822 · 441 tables a605da87 · 443 e2e 41e5079c.

## Draft claims.jsonl record
{"id":"C-T3","statement":"Unit a, a1>=a2>=|a_i| (i>=3), h=sqrt2-a1-a2>0, n=#{i>=3:|a_i|>h}, v=h^-2*sum_{i>=3,|a_i|<=h}a_i^2. If n>=3 or v>=10 then Pr(sum a_i e_i > sqrt2) <= 1/8 (non-strict; equality attained, e.g. (2,2,1,1,1),(7,7,3,3,3,1)).","assumptions":["iid uniform signs","finite n","h>0"],"boundaries":"All real vectors with n>=3 or v>=10; no lattice assumption. NOT covered: n<=2 and v<10.","status":"CHECKED","author":"external (memos/external_round3.md Thm 3)","reviewer":"auditor B3","dependencies":[],"first_disputed_step":null,"provenance":"memos/audit_T3.md; src/audB3_tables.py run hash a605da870823b0b7...; line 2176 justification supplied (director suggestion, independently confirmed)","next_test":"Second fresh reviewer (Fable) per director; extend the v>=10 falsifier beyond (a,b,1^k).","created":"2026-12-21","updated":"2026-12-21"}

## Next step
An independent second reviewer. Falsification test: an exact search near v = 10 with n <= 2 and non-unit small weights (2s and 3s mixed), where C_eta(1,v) is closest to 1/6.
