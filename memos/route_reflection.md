# Route (i): reflection / transport injection, diffuse regime (Phase 3)

Worker: route (i), Opus, 2026-12-21, hints visible (HINTS_STATUS.md released: true).
**Status: PROPOSED** for Theorem R (all of its parts). The proof is complete in my judgement. No independent auditor has rederived it yet.

## One-page core

**Definitions.** R = Σ_{i=1}^n w_i ε_i is a finite Rademacher sum with real w_i. The law is symmetric, so we may take w_i ≥ 0. Q = Σ w_i² > 0, m = max w_i, h > 0, z = √Q/h. H(x) = Pr(|R| > x) (strict). p = Pr(|R| ≤ h) (inclusive). A, B, C are as in S. T(z) = 2e^{−z²/2} + 2e^{−(z+1/(2z))²/2} + 2e^{−2z²}. T₀(z) = 2e^{−z²/2}(1+e^{−1/2}) + 2e^{−2z²} ≥ T(z). For 0 ≤ c < 1 put s_K = 1+2K(1−c) for K ≥ 0, s_{−1} = 0, and
g_c(p) = Σ_{K≥0} (s_K² − s_{K−1}²)(1 − (2K+1)p)⁺. This function is continuous, piecewise linear, and strictly decreasing on [0,1].

**Theorem R (PROPOSED).** Let 0 ≤ c < 1 and z₀ > 0, and suppose m ≤ c·h and √Q ≥ z₀·h. Then S holds: p ≥ H(A)+H(B)+H(C). This is proved in three cases.
- (R-hand) The case c = 1/2, z₀ = 3. More generally, any c ∈ [0,1) and Z ≥ 3/2 with 4(2Z+2−3c)·T₀(Z) ≤ 3(1−c). Here S holds strictly. Hand-checkable: at (1/2, 3) the left side is 0.928 ≤ 1.5.
- (R-cert) The pairs (c, z₀) in the table below. Each is certified by the exact-rational grid check of Lemma 7 on [z₀, Z(c)], plus (R-hand) for z ≥ Z(c).

| c | 1/100 | 1/10 | 1/4 | 1/3 | 1/2 | 2/3 | 3/4 | 9/10 | 99/100 |
|---|---|---|---|---|---|---|---|---|---|
| z₀ (certified) | 2.40 | 2.42 | 2.47 | 2.51 | **2.60** | 2.72 | 2.82 | 3.13 | 3.85 |
| Z(c) (hand lemma) | 2.63 | 2.65 | 2.70 | 2.73 | 2.82 | 2.95 | 3.04 | 3.33 | 4.01 |

The region for a larger c contains the condition m ≤ c'h for every c' < c, so the table can be read as a union.

**Corollary (target).** Let a be a unit vector with sorted magnitudes |a₁| ≥ |a₂| ≥ |a₃| ≥ …. Put Q = 1−a₁²−a₂² > 0 and h = √2−|a₁|−|a₂|. If |a₃| ≤ c·h and √Q ≥ z₀·h for a pair (c, z₀) covered above, then Pr(Σa_iε_i > √2) ≤ 1/8. Proof: S(R,h) implies (E) at the vector's own feasible d by C-0013 (E7), and (E) is equivalent to the target (E1).

**Proof skeleton.** The full proof is below. L1: the reflection map is an involution and gives an interval transfer. L2: Pr(R∈[u,u+w]) ≤ Pr(R∈[−h,h)) for u ≥ h and 0 < w ≤ 2(h−m). L3: covering plus Chebyshev gives p > 3(1−c)/(4(2z+2−3c)). L4: the bathtub bound z² ≥ g_c(p). L5: Hoeffding gives H(A)+H(B)+H(C) ≤ T(z) ≤ T₀(z). L6: the tail lemma. L7: the grid lemma.

**Where it breaks.**
1. **m ≥ h.** The overshoot window [ℓ, ℓ+m) is then at least as long as the target window, and no window w > 0 is allowed. The comparison itself then fails: for R = ±m with h < m we have p = 0, but Pr(R ∈ [u, u+0]) = 1/2 at u = m ≥ h. This is the lattice regime. There C-0014 only handles h ≤ r.
2. **z below about 2.4, even as m/h → 0.** Two losses cause this. Hoeffding's 2e^{−z²/2} is about 7× the Gaussian tail at z = 2.5. The bathtub bound p ≳ (1−c)/(√3 z) is about 2.8× below the Gaussian p ≈ 0.80/z. In the Gaussian limit at z = 2.4, p ≈ 0.323 while the tail sum is ≈ 0.025 (float evaluation, not logged). So the obstruction is a quantitative loss of the method, not a failure of S.

**Coverage in a_max terms.** Any covered vector has |a₁| ∈ [a_lo(z₀), a_hi(z₀)], where k = 1+2z₀², a_lo = (√2/2)(k−2)/k, and a_hi = (√2 − h* + √(2√2h* − k h*²))/2 with h* = (√2−√(2/(k+1)))/k. This gives:
- z₀ = 3: |a₁| ∈ [0.6327, 0.8363];
- z₀ = 3.13: |a₁| ∈ [0.6384, 0.8323];
- z₀ = 2.40: |a₁| ∈ [0.5942, 0.8583].

All of these lie strictly inside the gap 0.0826 < a_max < 2√2/3 ≈ 0.943. The region is not a full a_max band: it needs two large coefficients with a₁+a₂ close to √2 and a residual with small steps.

**Newly covered explicit family.** Take a = (s, s, r, …, r)/norm with n copies of r and real s. Put x = √2−2s in unit scale. By (R-cert) with (c, z₀) = (9/10, 313/100), the family is covered whenever
√2/(0.81n + 1/2) ≤ x ≤ √2/(z₀² + 1/2) = 0.13734…,
which is nonempty iff n ≥ 13. Since z² = √2/x − 1/2 and (r/h)² = z²/n, the conditions are exactly z ≥ z₀ and r ≤ 0.9h.
- n = 13..16 is already covered by C-0016, because S is scale invariant and r^n is proportional to 1^n.
- **n ≥ 17 with real s is new.** It is not covered by C-0001 (n ≤ 11) or by C-0005: Σ|a_i| grows like √n while √2 + 2a_max stays bounded, so C-0005 fails for all large n. C-0006 and C-0011 need a small a_max. Integer scans cover only countably many points.
- With (1/2, 3), n ≥ 36 is required.

Exact spot checks (src/refl_family.py): (65,65,12^13) lies in the (9/10, 313/100) region. Its exact target value is 1191/16384 and its S slack is 857/2048. (200,200,8^300) lies in the (1/2, 3) region; its target value is ≈ 0.0970 and its S slack is ≈ 0.2235.

**Falsification tests (all exact, all passed).**
- `src/refl_check.py` P1: the reflection map is an involution, τ is preserved, R′ = 2S_τ − R, and ℓ ≤ S_τ < ℓ+m. Tested on 1,278 lists (entries 0..4, length ≤ 8, two step orders, every level in ½ℤ): 3,021,828 checks, 0 failures.
- P2 (L2): 5,343,716 (list, h, u) checks, 0 failures. The tightest case is 1^400 at h = u = 3/2 (c = 2/3), with slack 0.0002. L2 is nearly sharp on lattices.
- P3 (L3, sharpened form, rerun with `--p3only`): 352,394 checks, 0 failures.
- P4 (L4): 153,719 checks, 0 failures. The smallest ratio Q/(h²g_c(p)) is 1.138, at (4,4) with h = 15/2.
- P5 (S in the regime m ≤ h/2, Q ≥ 9h², quarter-integer h): 5,442 checks, 0 failures. The smallest slack is 0.0797 (1^399, h = 11/4).

Lists used in P2–P5: all lists with entries 1..4 and length ≤ 12, 1^n (n ≤ 400), 2^n (n ≤ 150), 3^k2^k1^k (k ≤ 40), and (t,1^n), (t,t,1^n). For L > 80 the h and u grids are thinned.

**Worst example for the chain.** The certified margin min g_c(T̄)/z² over the grids is 1.0012, at c = 1/4 near z₀ = 2.47. That is where the numeric certificate is tightest. Among actual residuals, L2 is nearly tight on 1^n with m/h = 2/3.

**Sources read.** HINTS.md, memos/audit_reductionE.md, memos/audit_QrL.md, logs/worst_S.md, src/s_test.py, src/poly.py, src/runlog.py, claims/claims.jsonl (statements only), logs/uncovered.md, memos/probability.md (grep only). No external source was fetched. Hoeffding's inequality is proved inline (L5), so nothing is cited.

**Next step.**
- (a) Lower z₀. Replace Hoeffding by a Gaussian-comparison tail bound for Rademacher sums, of the form Pr(R ≥ x) ≤ C·Φ̄(x/√Q); recalled as Bentkus–Dzindzalieta, not read here, so CONDITIONAL until the source is read. Also replace the bathtub by a central-mass lower bound of the right order 0.8/z. Either change should reach z₀ ≈ 2. Neither reaches z < 1, where the max(h+2m, ·) parts of the cutoffs matter.
- (b) First missing implication beyond Theorem R. S for m ≥ h with Q/h² large: we would need Pr(R∈[u,u+w]) ≤ p (or a fractional version) when the overshoot window exceeds the target window. L2 is false there in general (see the example above). Next falsification test: run P2 with m ≥ h on the S-tight lists (c^5,x) from logs/worst_S.md.

**Runs (logs/runs.jsonl).**
| utc | command | output sha256 | wall |
|---|---|---|---|
| 05:51:49 | `python3 -m src.refl_check` (P1–P5; P3 in the weaker 3(1−c)/(8(z+1)) form) | aca09c65… | 93 s |
| 05:55:08 | `python3 -m src.refl_check --p3only` | 62f8d762… | 6 s |
| 05:55:14 | `python3 -m src.refl_cert` (the certified table) | e4be2593… | 7 s |
| 05:55:54 | `python3 -m src.refl_family` | 31b9c775… | 0.2 s |

The src tree hash differs between the first run and the others: the P3 formula was edited and `--p3only` was added; P1, P2, P4 and P5 are unchanged. Two earlier unlogged trial runs of refl_check and refl_cert (about 4.5 CPU-min) printed identical P1/P2/P4/P5 counts. Total CPU was about 9 minutes on 1 core.

---

## Full proof

Throughout, R = Σ_{i=1}^n w_i ε_i with w_i ≥ 0. Replacing w_i by |w_i| and ε_i by sgn(w_i)ε_i does not change the law. Also Q > 0 (so m > 0) and h > 0. Probabilities are counts over the 2^n equally likely sign vectors.

### L1 (reflection map)
**Statement.** Fix any ordering of the steps, say the given index order; the argument works for every ordering. Let S_0 = 0 and S_k = Σ_{i≤k} w_iε_i. Fix a level ℓ > 0 and let τ(ε) = min{k ≥ 1 : S_k ≥ ℓ}, with τ = ∞ if there is no such k.
- (i) On {τ ≤ n}: ℓ ≤ S_τ < ℓ + m.
- (ii) Define Φ(ε) by ε′_i = ε_i for i ≤ τ and ε′_i = −ε_i for i > τ. Then Φ maps {τ ≤ n} to itself, τ∘Φ = τ, Φ∘Φ = id, and R(Φε) = 2S_τ − R(ε).
- (iii) Consequently, for every set I ⊆ [ℓ, ∞):
  #{ε : R(ε) ∈ I} ≤ #{ε : R(ε) ∈ J}, where J = {2s − x : s ∈ [ℓ, ℓ+m), x ∈ I}.

**Proof.**
- (i) S_τ ≥ ℓ by definition. If τ = 1, then S_0 = 0 < ℓ. Otherwise S_{τ−1} < ℓ by minimality. Hence S_τ = S_{τ−1} + w_τ ε_τ ≤ S_{τ−1} + m < ℓ + m.
- (ii) Φ leaves ε_1..ε_τ unchanged, so S_1..S_τ are unchanged. Hence τ(Φε) = τ(ε) and S_τ is unchanged. Applying Φ twice flips the tail twice, so Φ∘Φ = id. Finally R(Φε) = S_τ − (R − S_τ) = 2S_τ − R.
- (iii) If R(ε) ∈ I then S_n = R ≥ ℓ, so τ ≤ n. By (ii), Φ restricted to {R ∈ I} is injective, being the restriction of an involution. Its image lies in {R ∈ J} by (i) and (ii). ∎

Ties and atoms: τ uses "≥ ℓ", so a path that lands exactly on ℓ stops there, and (i) still holds. Zero steps are allowed. The overshoot bound is strict (< ℓ+m) because S_{τ−1} < ℓ.

### L2 (interval comparison)
**Statement.** Let m < h, 0 < w ≤ 2(h − m) and u ≥ h. Then
Pr(R ∈ [u, u+w]) ≤ Pr(R ∈ [−h, h)) ≤ p.
By symmetry the same bound holds for Pr(R ∈ [−u−w, −u]).

**Proof.** Put ℓ = (u + w − h)/2.
- ℓ > 0, because u ≥ h gives ℓ ≥ w/2 > 0.
- ℓ ≤ u, because this is equivalent to w − h ≤ u, and w − h ≤ h − 2m < h ≤ u.

So I = [u, u+w] ⊆ [ℓ, ∞), and L1(iii) applies. For s ∈ [ℓ, ℓ+m) and x ∈ [u, u+w] we have 2s − x ≥ 2ℓ − u − w = −h. We also have 2s − x < 2ℓ + 2m − u = w − h + 2m ≤ h. So J ⊆ [−h, h). ∎

With c ∈ [0,1) and m ≤ ch, the choice w := 2(1−c)h satisfies w ≤ 2(h−m) and w > 0. (For c = 1/2 and z₀ = 3 this is the hint's w = h, u ≥ h, level u/2.)

**Covering.** Put y_K = h + Kw = h·s_K for K ≥ 0. Then [−y_K, y_K] is covered by [−h, h] together with the 2K intervals ±[h + jw, h + (j+1)w], j = 0..K−1. By L2 each of these has probability ≤ p. So

 (Cov) Pr(|R| ≤ y_K) ≤ (2K+1)·p for every K ≥ 0.

### L3 (covering + Chebyshev)
**Statement.** p > 3(1−c)/(4(2z + 2 − 3c)), and in particular p > 0.

**Proof.** If 2z ≤ 1, take K = 0. Otherwise take K = ⌈(2z−1)/(2(1−c))⌉. In both cases y_K = h(1 + 2K(1−c)) ≥ 2zh = 2√Q. By Chebyshev, Pr(|R| ≥ 2√Q) ≤ Q/(4Q) = 1/4, so Pr(|R| ≤ y_K) ≥ Pr(|R| < 2√Q) ≥ 3/4. By (Cov), (2K+1)p ≥ 3/4.
- If K ≥ 1: K < (2z−1)/(2(1−c)) + 1, so 2K + 1 < (2z − 1 + 3(1−c))/(1−c) = (2z + 2 − 3c)/(1−c).
- If K = 0: 2K + 1 = 1 < (2z + 2 − 3c)/(1−c). This holds because 2z + 2 − 3c − (1 − c) = 2z + 1 − 2c > 0.

Dividing gives the claim. ∎ At c = 1/2 the bound is 3/(4(4z+1)), the hint's bound.

### L4 (bathtub)
**Statement.** Q ≥ h²·g_c(p), i.e. z² ≥ g_c(p).

**Proof.** The layer-cake formula for the nonnegative variable R² gives Q = E R² = ∫_0^∞ Pr(R² > σ)dσ = ∫_0^∞ 2y Pr(|R| > y) dy. Take y ∈ (y_{K−1}, y_K] with y_{−1} = 0. Then Pr(|R| > y) ≥ Pr(|R| > y_K) ≥ 1 − (2K+1)p by (Cov), and also Pr(|R| > y) ≥ 0. Integrating over each piece gives
Q ≥ Σ_K (y_K² − y_{K−1}²)(1 − (2K+1)p)⁺ = h² g_c(p).
All terms are nonnegative because s_K is increasing (c < 1). The sum is finite because p > 0 (L3). ∎

g_c is strictly decreasing on [0,1]: the K = 0 term is (1−p)⁺ with coefficient s_0² = 1, and the other terms are nonincreasing. For c = 1/2, g(p) = Σ_{odd j < 1/p} j(1 − jp).

### L5 (Hoeffding and the cutoffs)
**Statement.** H(A) + H(B) + H(C) ≤ T(z) ≤ T₀(z).

**Proof.** First, cosh x = Σ x^{2k}/(2k)! ≤ Σ x^{2k}/(2^k k!) = e^{x²/2}, since (2k)! ≥ 2^k k!. So for λ > 0:
E e^{λR} = Π cosh(λw_i) ≤ e^{λ²Q/2}.
By Markov, Pr(R > x) ≤ Pr(R ≥ x) ≤ e^{−λx + λ²Q/2}. Taking λ = x/Q gives Pr(R > x) ≤ e^{−x²/(2Q)} for x ≥ 0. By symmetry, H(x) = 2Pr(R > x) ≤ 2e^{−x²/(2Q)}.

Next, A ≥ Q/h = z√Q, B ≥ Q/h + h/2 = (z + 1/(2z))√Q and C ≥ 2Q/h = 2z√Q. H is nonincreasing, so H(A)+H(B)+H(C) ≤ T(z).

Finally, (z + 1/(2z))² = z² + 1 + 1/(4z²) ≥ z² + 1. So the middle term is at most 2e^{−z²/2}e^{−1/2}, which gives T ≤ T₀. ∎

### L6 (tail lemma; proves R-hand)
**Statement.** If 0 ≤ c < 1, Z ≥ 3/2 and 4(2Z+2−3c)T₀(Z) ≤ 3(1−c), then S holds strictly whenever m ≤ ch and z ≥ Z.

**Proof.** Put β = 2 − 3c ∈ (−1, 2] and f(z) = (2z+β)T₀(z). Its two pieces are decreasing for z ≥ 3/2:
- d/dz[(2z+β)e^{−z²/2}] = e^{−z²/2}(2 − z(2z+β)), and z(2z+β) ≥ z(2z−1) ≥ 3 > 2;
- d/dz[(2z+β)e^{−2z²}] = e^{−2z²}(2 − 4z(2z+β)) < 0.

Also 2z + β > 0. So for z ≥ Z, by L5 and L3:
H-sum ≤ T₀(z) ≤ f(Z)/(2z+β) ≤ 3(1−c)/(4(2z+β)) < p. ∎

**Numeric check at (1/2, 3).** 4·(13/2)·T₀(3) ≤ 26·(2·0.011136·1.6066 + 2·10⁻⁷) ≤ 0.931 ≤ 1.5. The inputs are e^{4.5} ≥ e⁴·e^{1/2} > 54.5·1.648 > 89.8, so e^{−4.5} < 0.011136, and e^{−1/2} < 0.6066. The exact rational value in refl_cert is 0.92804… ≤ 3/2.

### L7 (grid lemma; proves R-cert)
**Statement.** Let 1 ≤ z_0 < z_1 < … < z_N = Z and let T̄_i ≥ T(z_i) be rationals with g_c(T̄_i) ≥ z_{i+1}² for every i. Then S holds whenever m ≤ ch and z ∈ [z_0, Z].

**Proof.** T is decreasing for z > 1/√2, since z², (z + 1/(2z)) and 2z² all increase there. Take z ∈ [z_i, z_{i+1}]. Then H-sum ≤ T(z) ≤ T(z_i) ≤ T̄_i by L5. Suppose p < T̄_i. Note T̄_i < 1, because g_c(T̄_i) ≥ z_{i+1}² > 0. Since g_c is strictly decreasing on [0,1],
g_c(p) > g_c(T̄_i) ≥ z_{i+1}² ≥ z²,
which contradicts L4. So p ≥ T̄_i ≥ H-sum. ∎

**Implementation (src/refl_cert.py).**
- The bound e^{−x} ≤ 1/Σ_{k≤60} x^k/k! is valid because the partial sum of e^x is at most e^x for x ≥ 0. It is rounded up to denominator 10^40.
- The mesh is 1/1000. z₀ is searched in segments of 1/100, going down from Z(c).
- Z(c) is the least multiple of 1/100 above 3/2 that satisfies L6 exactly.
- All comparisons are exact Fractions.

### Proof of Theorem R
Given (c, z₀) and (R, h) with m ≤ ch and z ≥ z₀:
- if z ≥ Z(c), apply L6;
- if z₀ ≤ z < Z(c), apply L7 with the certified grid.
For (1/2, 3), L6 alone suffices, since 3 ≥ Z(1/2) = 2.82. ∎

### Hint audit
The hint's sketch is correct at (c, z₀) = (1/2, 3):
- level u/2 ⇔ ℓ = (u+w−h)/2 with w = h;
- image [−h, 2m) ⊆ [−h, h];
- p ≥ 3/(4(4z+1));
- tails ≤ 2e^{−z²/2}(1 + e^{−1/2}) + 2e^{−2z²} ≤ 4e^{−z²/2}.

At z = 3: 0.0444 < 0.0577. I made three improvements:
- the window width is 2(h−m) rather than h, which extends the result to any c < 1;
- the bathtub (L4) replaces single-point Chebyshev;
- an exact grid certificate replaces the crude comparison.
