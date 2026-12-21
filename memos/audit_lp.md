# Audit H: route (ii) LP certificates (Phase 3)

Auditor H. Started 2026-12-21 06:04 UTC. Files opened in Step 1 only: TARGET.md, CLAUDE.md (and `ls`/HINTS_STATUS.md for paths).

## Rederivation from statement alone (written before opening memos/route_lp.md or src/lp_*.py)

Notation: h > 0 normalised to 1 where convenient; s1 = h < s2 = h+2b <= s3 = h+2a <= s4 = h+2a+2b (b <= a).
(E) <=> H(s1)+H(s2)+H(s3)+H(s4) <= 1, since p(h) = 1 - H(h) (H strict, p inclusive: complementary).

**Q1 (LP-0).** Pointwise, for r real: N(r) := sum_k 1{|r| > s_k} <= lambda r^2 with lambda = max_k k/s_k^2.
Proof: N is the step function equal to k on (s_k, s_{k+1}] (in |r|); for |r| > s_k we have lambda r^2 > lambda s_k^2 >= k;
for |r| <= h, N = 0 <= lambda r^2. lambda is optimal (r -> s_k^+). Taking expectations, sum_k H(s_k) <= lambda Q,
so lambda Q <= 1, i.e. Q <= min_k s_k^2/k = min(h^2, (h+2b)^2/2, (h+2a)^2/3, (h+2a+2b)^2/4), implies (E).
Endpoints: indicators strict, majorant strict above s_k, so equality Q = min is allowed. Q = 0: R = 0, all H = 0, p = 1; covered.
Only E R^2 = Q is used, so this holds for every real random variable R, not only Rademacher sums. h > 0 required (s_k > 0).
(Ties b = a or b = 0 only merge steps; the formula is unchanged.) Derivation: CONFIRMED independently.

**Q2 set-up.** R = m eps + R', R' symmetric, independent of eps, r := |R'|, q := E r^2 = Q - m^2.
Since R' is symmetric, -m + R' =d -(m + R'), so |R| =d |m + R'|; conditional on r, |m + R'| = m + r or |m - r| each w.p. 1/2
(at r = 0 both equal m). Hence, for thresholds s >= m (true for A, B, C >= h + 2m > m):
H(s) = 1/2 Pr(r > s - m) + 1/2 Pr(r > s + m), because |m - r| > s with s > m forces r > s + m.
p(h) = 1/2 Pr(r <= h - m) + 1/2 Pr(m - h <= r <= m + h) (first term 0 if m > h).
So S(R,h) <=> E phi(r) <= 0 with phi(r) = sum_{s in {A,B,C}} [1/2 1{r > s-m} + 1/2 1{r > s+m}] - 1/2 1{r <= h-m} - 1/2 1{m-h <= r <= m+h}.
Constraints valid for every Rademacher sum R' (possibly empty, R' = 0):
(V) E r^2 = q (definition). (F) E R'^4 = sum w^4 + 3 sum_{i != j} w_i^2 w_j^2 = 3(sum w^2)^2 - 2 sum w^4 <= 3 q^2 (expand, odd moments vanish);
holds with equality 0 = 0 when R' = 0. (T) Keller-Klein: Pr(|R'| <= sqrt q) >= 1/2 for q > 0; q = 0 gives Pr(0 <= 0) = 1. (T) is CONDITIONAL on that theorem.
Weak duality: if for all r >= 0, phi(r) <= y0 + y2 (r^2 - q) + y4 (r^4 - 3q^2) - yT (1{r <= sqrt q} - 1/2) with y4, yT >= 0, y0 <= 0,
then E phi <= y0 <= 0. Whole-cell issue: A, B, C, m, q all move with (x, mu) = (Q/h^2, m/h); a certificate at one point does not
transfer automatically. A sound whole-cell scheme: replace phi by a pointwise upper envelope over the cell (smallest tail thresholds,
largest p-thresholds removed: 1{r <= 1 - mu_hi}, 1{r <= 1 + mu_lo}), and handle q in [x_lo - mu_hi^2, x_hi - mu_lo^2] either by
a certificate per q-endpoint with sign-controlled y2 or by an argument that the dual inequality is monotone/convex in q.

## Step 2: review (files opened 06:05 UTC, after the section above was written)
memos/route_lp.md, src/lp_cert.py, src/lp_validate.py, src/lp_fake.py, logs/lp_cert_VFT.out (head/tail, parsed), memos/audit_reductionE.md (first 40 lines), src/s_test.py (header only), src/runlog.py (args).

**Q1 LP-0.** route_lp.md "Claim LP-0" uses the same λ = max(k/s_k^2) and the same four-term minimum. Matches my derivation, including the strict/inclusive endpoints and Q = 0.
(E) holds for every decomposition (audit_reductionE E1), so b = 0 is allowed. At b = 0 with a unit vector, Q = 1 - a^2 and h = √2 - a, the binding term is h^2/2, which gives a ≥ 2√2/3 (I checked this by hand). That matches the worker's remark about C-0004.
**Verdict Q1: CHECKED** (rederived independently. It needs only E R^2 = Q, so it holds for any symmetric R).

**Q2 (i) constraints.** (V) is an identity. (F) E R'^4 = 3q^2 - 2Σw^4 ≤ 3q^2 (proved above), and R' = 0 is fine. T1 and T2 are Keller–Klein (inclusive ≤), so they are CONDITIONAL. The q = 0 case is trivial. **CONFIRMED.**
(ii) Peel identity. lp_cert.py:6 gives E φ(|R|) = E (φ(s+m) + φ(|s-m|))/2, which is my derivation. The code keeps the branch s < m1 - c without assuming c > m, which is harmless.
The p-term is kept exactly as an inclusive interval [m1-1, m0+1] plus s ≤ 1 - m1. My own computation of T1 from the law of R agrees with the peeled formula on every adversarial hit (assert in audit_lp.py). **CONFIRMED.**
(iii) Whole-cell argument (lp_cert.py:66-101, 136-183).
- The cuts A, B, C are nondecreasing in x and μ, so the code uses them at (x0, μ0).
- Tail sets are enlarged to s > c - μ1, s > c + μ0, s < μ1 - c. The p-sets are shrunk to s ≤ 1 - μ1 and [μ1-1, μ0+1].
- The T-sets are enlarged using ρ1 ≥ √x1 and ρ2 ≥ √(x1 - μ0^2), with sqrt_up asserted.
- Since E s^2 = q ∈ [max(0, x0 - μ1^2), x1 - μ0^2], the code uses β·q ≤ max(β v_lo, β v_hi) and y4·E s^4 ≤ 3 y4 v_hi^2 (y4 ≥ 0, q ≥ 0).
- Breakpoints contain every jump point ≥ 0 of every indicator. On each open piece the quadratic in u = s^2 is minimised over the closure: endpoints plus the vertex, and −∞ is detected when y4 = 0 and β < 0. Every breakpoint is also evaluated as a point.
- After the α shift the code re-asserts Φ ≥ 0 and the objective is ≤ 0.
- Weak duality then gives E g ≤ E Ḡ ≤ α + βq + y4 E s^4 − t1/2 − t2/2 ≤ 0 for every (x, μ) in the closed cell.
I found no gap. **Whole-cell argument CONFIRMED.** I rederived it in Step 1 as the "sound scheme" before reading the code, and the code implements exactly that scheme.
(iv) Independent verifier src/audit_lp.py (sha256 6576a1e4…6a16; imports nothing from lp_cert or lp_validate; reads only the OK lines). It has its own envelope, its own √ rounding (denominator 10^12, not 2^20), its own exact piecewise minimisation and its own convolution for the laws.
Logged run: `python3 -m src.runlog --range "..." -- python3 -m src.audit_lp 4 4`, logs/runs.jsonl 2026-12-21T06:16:45Z, 159 s, output logs/audit_lp.out sha256 a816539a…d1d9. Results:
- **Symbolic piecewise Φ ≥ 0 and objective ≤ 0 verified on all 303/303 cells** (103 T-cells, 200 V+F-only cells, i.e. t1 = t2 = 0, which confirms the 200/103 split).
- Fine grid (Δs = 1/512, plus breakpoints ± 10^-9) and true-parameter checks on 50 selected cells (listed in logs/audit_lp.out line 4). The selection includes the 4 smallest-μ and 4 largest-μ cells, the min-x and max-x boundary cells of every 4th μ strip, every 12th T-cell and every 25th V+F cell.
  The true-parameter check uses 25 rational (x, μ) per cell, corners included, with the true step functions (√ handled by exact squaring) and the objective at the true q. All checks are ≥ 0.
- An earlier unlogged run of the same script with a wider selection (133 cells, 3061 hits, 6.8 min) also passed. It is NOT evidence under CLAUDE.md because it was not logged. I mention it only to record CPU use.
(v) Adversarial check. I used every nonincreasing integer w with entries ≤ 4 and length ≤ 4. The values of h are Z/8 plus the exact cell-edge values h = m/μ0, h = m/μ1 and √(Q/x_edge) when rational.
There were 1214 (residual, h, cell) hits. On every hit V, F, T1 and T2 hold, E g ≤ certificate bound ≤ 0, and S holds. The minimum S slack is 1/8 at w = (4,4,4,4), h = 61/8.
Integer residuals this small are far from the LP extremisers, so this check tests consistency, not sharpness. I used my own convolution instead of s_test (the same role).
**Verdict Q2: the whole-cell argument and the V/F/peel reductions are CHECKED.**
The 303-cell table is **PROPOSED, with 303/303 cells independently re-verified symbolically and 50 on a grid and at true parameters**. The 200 V+F cells are unconditional. The 103 T-cells are CONDITIONAL on Keller–Klein: I did not re-read that source. The worker cites only the abstract page of arXiv:2006.16834, and the inclusive form is needed.
I see no obstacle to raising the 200 V+F cells to CHECKED once the director accepts this independent re-verification.

**Q3 fake law (exact, my code).**
- The masses sum to 1, E s^2 = 5/4 = q, E s^4 = 424719/160000 ≈ 2.654 ≤ 75/16, T1 = 1301/1680 ≥ 1/2 and T2 = 461/840 ≥ 1/2.
- The cuts are A = B = 2 and C = 3. The law of |R| is {1/20: 461/1680, 21/20: 1/2, 41/20: 379/1680}.
- The value is H(A) + H(B) + H(C) − p = 99/560 > 0: p = 461/1680, H(2) = 379/1680 (counted twice, since A = B = 2) and H(3) = 0, so the value is (758 − 461)/1680 = 99/560. Any cell containing (3/2, 1/2) is therefore uncertifiable with these constraints.
- E s^4 < 3q^2 − 2μ^2 q = 65/16.
**CONFIRMED.** What it shows: at (3/2, 1/2) no dual certificate from {V, F, T1, T2} exists, by LP duality (the fake law is feasible with a positive objective). So the FAIL at that cell is a limitation of the constraint set, not a numerical artefact. It says nothing against S, which C-0016 reports holding on real residuals there.
The lower bound E R'^4 ≥ 3q^2 − 2m^2 q follows from Σw^4 ≤ m^2 Σw^2 and is valid.

**Q4 translation.** With b → 0 and a residual of tiny steps, the unit-vector configuration gives h = √2 − a and x = (1 − a^2)/(√2 − a)². x = 1/2 exactly when 3a^2 = 2√2 a, i.e. at a ∈ {0, 2√2/3}, and x > 1/2 strictly in between. Meanwhile μ → 0.
Parsing the OK lines gives a maximum x1 of 7/16 < 1/2 over the cells with μ0 < 3/32. Every a in the gap therefore has configurations (b = m tiny) outside the certified region. **The worker's statement "closes NO full sub-interval" is CONFIRMED.**
The certified set is a set of (x, μ) parameter cells, not an a_max band. **Verdict Q4: CHECKED.**

**Worst example:** the Q3 fake (99/560 excess), plus the min-slack integer hit above. **Falsification test:** run `python3 -m src.audit_lp 6 7` (longer residuals, about 10 min of CPU). Any assertion failure falsifies a cell.
**Next step:** an exact edge-mass constraint (Lemma R for R') added to both certifiers. Then re-test the (3/2, 1/2) cell, whose fake must be excluded.
