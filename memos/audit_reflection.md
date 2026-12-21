# Audit G — Theorem R (reflection / diffuse regime)

Files opened (UTC 2026-12-21): 05:58 TARGET.md, CLAUDE.md, HINTS_STATUS.md (released: true). Step 1 below was written 05:58–05:59, before any worker file was opened. Then: 05:59:40 memos/route_reflection.md; 05:59:50 src/refl_cert.py; 05:59:55 src/refl_check.py, src/refl_family.py; 05:59:59 memos/audit_reductionE.md, claims C-0001/5/13/16 (grep). HINTS.md was not opened.

## Step 1. Rederivation from the statement alone

Notation as in the statement. Put ℓ := 2(h − m), z := √Q/h, and assume m ≤ c·h, c < 1.

**L1 (reflection injection).** Let u ≥ h − 2m and I = [u, u+ℓ] (closed). Then Pr(R ∈ I) ≤ Pr(R ∈ [−h, h)) ≤ p(h). The same holds for −I, by symmetry.
*Proof.* Fix any order of the steps; S_0 = 0, S_j = Σ_{i≤j} w_i ε_i. Set λ := (u + ℓ − h)/2 = (u + h − 2m)/2. Then λ ≤ u because u ≥ h − 2m, and λ > 0 whenever u > 2m − h (see the note). If R ∈ I then S_k = R ≥ u ≥ λ, so τ := min{j : S_j ≥ λ} exists, and τ ≥ 1 because S_0 = 0 < λ. Since S_{τ−1} < λ and |w_τ| ≤ m, S_τ ∈ [λ, λ + m) (strict on the right). Flip all signs after τ: R' = 2S_τ − R. Then R' ≥ 2λ − (u+ℓ) = −h and R' < 2λ + 2m − u = h. The new path coincides with the old one up to τ, so its first passage time to [λ, ∞) is again τ; the map is therefore an involution on {paths that reach λ}, hence injective on {R ∈ I}. Uniform measure on {±1}^k is preserved. ∎
Note: λ > 0 needs u > h − 2m or m < h/2. With the windows below (u ≥ h) λ ≥ h − m > 0 always.

**L2 (covering + second moment).** Let X ≥ h and J := ⌈(X − h)/ℓ⌉. Then [−X, X] ⊂ [−h, h] ∪ ⋃_{j<J} ±[h + jℓ, h + (j+1)ℓ]; each window has u = h + jℓ ≥ h − 2m, so by L1 Pr(|R| ≤ X) ≤ (1 + 2J)·p(h). Chebyshev with X = 2√Q gives Pr(|R| ≤ X) ≥ Pr(|R| < X) ≥ 3/4. With ℓ ≥ 2(1−c)h: 1 + 2J ≤ 3 + (2z − 1)/(1 − c) = (2z + 2 − 3c)/(1 − c). Hence
  p(h) ≥ 3(1 − c) / (4(2z + 2 − 3c)).                       (P)
(Hoeffding with X = t√Q in place of Chebyshev gives (1 − 2e^{−t²/2})/(1+2J); t = 2, c = 1/2 gives p(h) ≥ (1 − 2e^{−2})/(1 + 4z).)

**L3 (right-hand side).** H is non-increasing and A ≥ Q/h, B ≥ Q/h + h/2, C ≥ 2Q/h, so H(A)+H(B)+H(C) ≤ H(Q/h) + H(Q/h + h/2) + H(2Q/h) — no need to resolve the max. Hoeffding Pr(|R| ≥ x) ≤ 2exp(−x²/(2Q)), and (Q/h + h/2)² ≥ Q²/h² + Q, give
  RHS ≤ 2e^{−z²/2} + 2e^{−z²/2}e^{−1/2} + 2e^{−2z²} = T₀(z).

**L4 (all z ≥ Z).** With b = 2 − 3c ∈ (−1, 2]: d/dz[(2z+b)e^{−z²/2}] = e^{−z²/2}(2 − z(2z+b)) < 0 for z ≥ 3/2 (z(2z+b) ≥ 1.5·2 = 3), and d/dz[(2z+b)e^{−2z²}] = e^{−2z²}(2 − 4z(2z+b)) < 0. So 4(2z + 2 − 3c)T₀(z) is decreasing on [3/2, ∞) and the hypothesis at z = Z propagates to all z ≥ Z. Combining (P), L3: S(R, h) holds. This is exactly the R2 inequality, so **I independently obtain R2 (closed-form version) and hence R1**: at c = 1/2, Z = 3, 4·6.5·T₀(3) ≈ 0.928 ≤ 1.5 (rigorous rational enclosure: see Step 2, L6 bullet). Margin is large; no float is load-bearing.

Remarks from the rederivation: (i) the max in A/B/C never needs evaluating; (ii) ties/atoms: L1 gives image in [−h, h) so atoms at ±h never hurt; windows are closed so the covering is exact at junctions; (iii) the argument never uses k ≥ some bound, works for k = 1 (then m = √Q ≤ h/2 contradicts z ≥ 3/2 anyway).
(Step 1 scope: I did not derive the bathtub bound L4 or the grid lemma L7; those are checked in Step 2 only.)

## Step 2. Line-by-line check of memos/route_reflection.md (line numbers are that file's)

- **L1 (l.79–91)**: identical to my L1 (level ℓ, τ with "≥", overshoot S_τ < ℓ+m strict, tail-flip involution, τ∘Φ = τ). CONFIRMED.
- **L2 (l.93–104)**: ℓ = (u+w−h)/2 > 0 since u ≥ h; ℓ ≤ u since w−h ≤ h−2m < u; image in [−h, h). Same as mine, restricted to u ≥ h (sufficient for the covering). CONFIRMED. Exact test A3 is exhaustive in u (every u ≥ h with an endpoint on an atom): 1,386,560 windows, 0 failures; tightest 1^150, h = 5/4, u = 2 (slack 8.6e−4 of the cube), so L2 is near-sharp on lattices, as they say.
- **(Cov) and L3 (l.106–117)**: same as my L2 with Chebyshev at 2√Q; K = ⌈(2z−1)/(2(1−c))⌉, 2K+1 < (2z+2−3c)/(1−c). CONFIRMED. Small wording point: l.9 says g_c is strictly decreasing "on [0,1]". g_c(0) = +∞, so it should read (0,1]. This is harmless, because L3/L4 force p > 0.
- **L4 (l.119–126)**: Q = ∫₀^∞ 2y Pr(|R|>y) dy; on (y_{K−1}, y_K], Pr(|R|>y) ≥ 1 − (2K+1)p by (Cov). Each piece integrates to (y_K² − y_{K−1}²). CONFIRMED (I rederived it after reading). Exact test A4: (Cov) 422,033 checks, L3 109,199, L4 109,199, 0 failures.
- **L5 (l.128–137)**: cosh x ≤ e^{x²/2}, Chernoff, then monotonicity of H with A ≥ Q/h, B ≥ Q/h + h/2, C ≥ 2Q/h. Same as my L3. CONFIRMED.
- **L6 (l.139–149)**: the same monotonicity computation as my L4. The hand numerics at l.149 check out: e⁴e^{1/2} > 54.5·1.648 > 89.8; e^{−1/2} < 0.6066; 26·(2·0.011136·1.6066 + 2·10⁻⁷) < 0.931. CONFIRMED. With my own exponential enclosures (alternating Taylor polynomial of even degree at x/2^k, then squaring, rounding up; no code shared with refl_cert) I get the exact upper bound 0.928042 ≤ 3/2.
- **L7 (l.151–156)**: T decreases for z > 1/√2 (z + 1/(2z) increases there), and g_c decreases. For z ∈ [z_i, z_{i+1}], p < T̄_i would give g_c(p) > g_c(T̄_i) ≥ z_{i+1}² ≥ z², contradicting L4. CONFIRMED. The grid is not a pointwise sample: consecutive cells share their endpoints, and on z ≥ Z(c) L6 is analytic. So R3(d) is closed for all z ≥ z₀, with no gap.
- **refl_cert.py**: expneg_up is a valid upper bound (the partial sum of e^x is ≤ e^x; the rounding is a ceiling). Segments of [z₀, Z] are contiguous and g_c in refl_check.py:118 is correct. I recomputed the grid independently (A2: own exp bounds, own g, own loop). Every table pair passes, and the minimum margins agree: c = 1/4 gives 1.001198, the tightest, matching their 1.0012.
- **Corollary (l.22) / R4**: unit vector, a = |a₁| ≥ b = |a₂| ≥ m = |a₃|, t = √2, h = √2 − a − b, Q = 1 − a₁² − a₂² > 0 (Q = 0 is handled by E0). The vector's own d = a − b is feasible, so C-0013 (E7, then E1) applies. CONFIRMED. Family (l.37–42): from E2 with d = 0, z² = √2/x − 1/2 and (r/h)² = z²/n. Both endpoints are correct, and the condition is nonempty iff n ≥ 13. The sorting s ≥ r holds automatically, since s ≥ (√2 − 0.1374)/2 > 0.63 > 0.124 ≥ r. That should be stated. On novelty versus C-0005 I can vouch: Σ|aᵢ| ≤ √2 + 2s ⇔ √n ≤ (z² + 1/2)/z, and on z ≤ 0.9√n this fails for every n ≥ 6. I did not check C-0006/C-0011, or the a₁-interval coverage at l.30–33.
- **Exact spot checks (A6, poly.hit_counts, strict count)**. All are inside the (9/10, 3.13) region (exact test) and all are ≤ 1/8: (65,65,12^13) gives 1191/16384, matching their value; (7,7,1^17) gives 10307/131072; (7,7,1^20) and (8,8,1^20) give 108083/1048576 and 26997/262144; (8,8,1^24) and (10,10,1^24) give 1760295/16777216 and 1759145/16777216. A5 (S checked directly at rational h inside the vouched regions): 841 checks, 0 failures.

Worst example: tightest certified margin min g_c(T̄)/z² = 1.0012 at c = 1/4, z ≈ 2.47. A mesh or exponent error of about 0.1% there would break that pair, but not R1.
Falsification test for any future change: run A3 (exhaustive-u window comparison) and A2 (grid) again after the change.

Run: `python3 -m src.runlog ... -- python3 -m src.audit_refl`, logs/runs.jsonl 2026-12-21T06:04:21Z, wall 80 s, output sha256 6719e4e3…, src/audit_refl.py sha256 8eaadce5…, TOTAL failures = 0. One unlogged identical trial run (85 s) preceded it.

## Verdicts
- **R1** (c = 1/2, z ≥ 3): CONFIRMED, rederived independently from the statement (Step 1). **Verdict: CHECKED.**
- **R2, closed form** (4(2Z+2−3c)T₀(Z) ≤ 3(1−c), Z ≥ 3/2): CONFIRMED, rederived. **CHECKED.**
- **R2, grid pairs**: I vouch for all 9 pairs (1/100, 2.40), (1/10, 2.42), (1/4, 2.47), (1/3, 2.51), (1/2, 2.60), (2/3, 2.72), (3/4, 2.82), (9/10, 3.13), (99/100, 3.85). L4 and L7 were verified line by line and the certificate was recomputed independently. **CHECKED.** No other "intermediate" pairs exist in the memo.
- **R3 (a)–(d)**: all CONFIRMED, endpoints included: the image is [−h, h), the windows are closed, H is strict, p is inclusive, and monotonicity is analytic beyond Z(c). **CHECKED.**
- **R4 translation + family conditions**: CONFIRMED. **CHECKED.** The a₁-interval coverage claims (l.30–33) and novelty against C-0006/C-0011 were not checked: PROPOSED, first_disputed_step none, not examined.
