# Route (ii): interval LP with exact rational dual certificates (Phase 3, 2026-12-21)

**Definitions.** Reduction E / condition S as in C-0013. Scale h = 1: x = Q/h², μ = m/h, A = max(1+2μ, x), B = max(1+2μ, x+½), C = max(1+4μ, 2x),
g(r) = 1{r>A}+1{r>B}+1{r>C} − 1{r≤1}. Then S at (R,h) ⇔ E g(|R|/h) ≤ 0. **Peel** the largest step: R = mε + R′, where R′ is a Rademacher sum with variance q = x − μ² and steps ≤ m, and s = |R′|.
Given s, |R| = s+m or |s−m| with probability ½ each (R′ is symmetric and independent of ε). So E φ(|R|) = E (φ(s+m)+φ(|s−m|))/2 for every φ.

**Constraints used (all on the law of s).** (V) E s² = x − μ² (identity). (F) E s⁴ ≤ 3q² (E R′⁴ = 3q² − 2Σw⁴). (T1) Pr(|R| ≤ √x) ≥ ½ and (T2) Pr(s ≤ √q) ≥ ½: Tomaszewski, **Keller–Klein**.
**Lemma R (reflection; proved here, not yet used in certificates).** For any Rademacher sum with steps ≤ m and reals α, ℓ, u with ℓ > 2m, u ≥ α+ℓ−2m and α+u+ℓ > 0:
Pr(R ∈ [u, u+ℓ−2m]) ≤ Pr(R ∈ [α, α+ℓ)). *Proof:* put c = (α+u+ℓ−2m)/2 ≤ u and τ = first j ≥ 0 with S_j ≥ c (τ exists on the event). Then S_τ ∈ [c, c+m); for τ = 0 this uses c > −m.
Flipping all signs after τ is an involution, and it sends S_n to 2S_τ − S_n ∈ [α, α+ℓ). ∎ (α = −h, ℓ = 2h gives Pr(|R| ∈ [u, u+2h−2m]) ≤ 2p for m < h.)

**Claim LP-1 (certified region).** For each of the 303 cells K = [x₀,x₁]×[μ₀,μ₁] marked OK in logs/lp_cert_VFT.out (union in the table below), every finite Rademacher residual R and every h > 0
with (Q/h², m/h) ∈ K satisfy S. By C-0013, Pr(X > √2‖X‖) ≤ 1/8 then holds for every X = aε₁ + bε₂ + R with a ≥ b ≥ m, h = √2‖X‖ − a − b > 0 and (Q/h², m/h) ∈ K.
**Status: CONDITIONAL** on Keller–Klein. 103 cells carry a Tomaszewski multiplier (t1 or t2 > 0). The other **200 cells use only V and F and the peel identity: PROPOSED**. Both depend on the unreviewed verifier src/lp_cert.py.
**Proof.** For each cell the certificate is exact rationals (α, β, y₄, t₁, t₂) with y₄, t₁, t₂ ≥ 0. Over the cell, ḡ_K, ψ_K, χ_K are step functions in s whose indicator sets are enlarged outward,
so ḡ_K ≥ (g(s+m)+g(|s−m|))/2 and ψ_K, χ_K dominate the T1 and T2 indicators for every (x,μ) ∈ K. The certificate satisfies
Φ(s) = α + βs² + y₄s⁴ − t₁ψ_K − t₂χ_K − ḡ_K ≥ 0 for all s ≥ 0. This is checked exactly piece by piece between rational breakpoints, as a quadratic in s² minimised exactly. Breakpoints are checked as points.
The certificate also satisfies α + max(βv_lo, βv_hi) + 3y₄v_hi² − (t₁+t₂)/2 ≤ 0, with v = x − μ² over K and √ bounds rounded outward.
Hence E g ≤ α + βE s² + y₄E s⁴ − t₁Eψ_K − t₂Eχ_K ≤ 0. Float HiGHS only *proposes* the duals: it is rationalised, α is shifted by the exact deficit, and the result is re-verified.
Command `python3 -m src.lp_cert --xmax 6 --xstep 1/4 --mumax 2 --mustep 1/8 --refine 2`, logs/runs.jsonl 2026-12-21T06:00:17Z, certificate digest 76e802d9…26fa6, 7.2 min.
Sanity check: `python3 -m src.lp_validate 4 6` takes every integer list with entries ≤ 4 and length ≤ 6, and h = k/4. On the 6927 (residual, h, cell) hits every constraint, the majorant and the whole chain E g ≤ bound ≤ 0 hold exactly (output sha 928cf6a5…).

**Claim LP-0 (variance only, all residuals; PROPOSED, elementary).** If Q ≤ min(h², (h+2b)²/2, (h+2a)²/3, (h+2a+2b)²/4), the target holds.
Use (E) with the exact cuts h+2b, h+2a, h+2a+2b and the pointwise bound 1{r>h} + Σ 1{r>cut_k} ≤ λr² with λ = max(1/h², 2/(h+2b)², 3/(h+2a)², 4/(h+2a+2b)²).
At b = 0 this reduces to C-0004 (a ≥ 2√2/3).

**Translation to the gap 0.0826 < a_max < 2√2/3. This closes NO full sub-interval.** For each a in the gap, let b → 0 with the residual made of tiny steps. Then μ ≤ b/h → 0 and x → (1−a²)/(√2−a)², which is > ½ on the whole gap.
For μ < 3/32 no cell with x ≥ ½ is certified (the table gives X(μ) ≈ ¼–7/16 there). What is covered for a given a is every (b, R) with (Q/h², m/h) in the table, i.e. residuals whose steps are moderately coarse.
For example, at a = 0.9 with small b (x ≈ 0.72), the covered residuals have 3/16 ≲ m/h ≲ 5/8. Three regimes stay open: the fine-step regime μ ≲ 3/16 with ½ < x < 9 (Berry–Esseen or diffuse-reflection territory; the other worker covers μ ≤ ½, x ≥ 9); the coarse middle band (e.g. μ ≈ ½–1 with x ≈ 3/2–3); and μ > 3/2.
The p = 0 case (C-0014) and C-0004 cut no further slice of the gap.

**Worst example (fake law, EXACT, `python3 -m src.lp_fake`).** Take (x, μ) = (3/2, ½) in a failing cell; S holds there for every real residual tested (C-0016). Let R = ½ε + R′ with |R′| = 11/20 w.p. 461/840 and 31/20 w.p. 379/840.
The law of |R| is {1/20: 461/1680, 21/20: ½, 41/20: 379/1680}. It satisfies V (E s² = 5/4), F (2.65 ≤ 75/16), T1 (1301/1680) and T2 (461/840), with A = B = 2 and C = 3. **H(A)+H(B)+H(C) − p = 99/560 > 0.**
It is a perturbed real sum R′ = (21/20)ε₂ + ½ε₃, whose step 21/20 exceeds m = ½. **Violated valid property:** R′ has steps ≤ m. One proved consequence is E R′⁴ ≥ 3q² − 2m²q = 65/16, while the fake gives 2.65.
**Iteration (float, NOT evidence, logs/lp_peel.out).** Adding that lower 4th-moment bound only lowers the value to 0.231, because a far atom of mass 5·10⁻⁴ repairs it. Adding Hoeffding Pr(s ≥ v) ≤ 2e^{−v²/2q} as well still leaves 0.199.
In the fine-step regime the float maximiser at (¾, 1/10) is |R′| ∈ {0, 1.4}. It violates Lemma R with α = ½, ℓ = 0.3 (an empty nearer window).

**First missing implication.** A quantitative "edge mass" bound for sums with steps ≤ m. A Rademacher R′ with steps ≤ m and variance q cannot put mass ≈ ½ near |R′| ≈ 3m. Concretely, Pr(|R′| ≥ v) must be bounded by a step-resolved (Bernoulli-comparison) function of (v/m, q/m²) and not by moments. Moments plus Hoeffding provably cannot supply it (the fake above survives them).

**Sources read.** arXiv:2006.16834 abstract page (Keller & Klein, *Proof of Tomaszewski's Conjecture on Randomly Signed Sums*, v4 3 Aug 2021): for Σa_i² = 1, Pr[|X| ≤ 1] ≥ ½, inclusive. https://arxiv.org/abs/2006.16834, fetched 2026-12-21. Full text not read; segment-comparison Thm 3.1 not used.

**Falsification test.** Independently re-verify any OK cell from its printed rationals: piecewise check of Φ ≥ 0 plus the objective inequality. Also run src/lp_validate with larger ranges: any assertion failure means a constraint or majorant bug.

**Next step.** Add Lemma R for R′ (windows longer than 2μ₁) and the 4th-moment lower bound to the exact certifier. Alternatively, peel a second step (R′ = m′ε + R″, m′ ≤ m; 3-D cells). Then re-test the (3/2, ½) and (¾, 1/10) fakes first.

## Table: certified x-range for each μ strip (union of OK cells; CONDITIONAL; x < μ² is empty)
| μ strip | certified x | μ strip | certified x |
|---|---|---|---|
| [0,1/32] | [0,1/4] | [3/4,25/32] | [1/2,25/16] ∪ [49/16,57/16] |
| [1/32,1/16] | [0,5/16] | [25/32,13/16] | [1/2,27/16] ∪ [49/16,15/4] |
| [1/16,3/32] | [0,7/16] | [13/16,27/32] | [1/2,7/4] ∪ [49/16,63/16] |
| [3/32,1/8] | [0,1/2] | [27/32,7/8] | [1/2,29/16] ∪ [25/8,65/16] |
| [1/8,5/32] | [0,9/16] | [7/8,29/32] | [3/4,31/16] ∪ [25/8,17/4] |
| [5/32,3/16] | [0,5/8] | [29/32,15/16] | [3/4,2] ∪ [25/8,71/16] |
| [3/16,7/32] | [0,11/16] | [15/16,31/32] | [3/4,17/8] ∪ [25/8,37/8] |
| [7/32,1/4] | [0,3/4] | [31/32,1] | [3/4,35/16] ∪ [25/8,77/16] |
| [1/4,9/32] | [0,13/16] | [1,33/32] | [9/8,29/16] |
| [9/32,5/16] | [0,7/8] | [33/32,17/16] | [19/16,15/8] |
| [5/16,3/8] | [0,15/16] | [17/16,35/32] | [5/4,2] |
| [3/8,7/16] | [0,1] | [35/32,9/8] | [21/16,33/16] |
| [7/16,1/2] | [0,17/16] | [9/8,37/32] | [23/16,17/8] |
| [1/2,17/32] | [0,9/8] | [37/32,19/16] | [3/2,9/4] |
| [17/32,5/8] | [0,19/16] → [0,5/4] | [19/16,5/4] | [13/8,37/16] → [27/16,39/16] |
| [5/8,21/32] | [1/4,21/16] ∪ [47/16,3] | [5/4,11/8] | [29/16,5/2] → [35/16,11/4] |
| [21/32,3/4] | [1/4,11/8]→[1/4,3/2] ∪ [47/16,25/8]→[3,55/16] | [11/8,3/2] | [37/16,23/8] → [45/16,3] |
Uncovered cells: every FAIL line of logs/lp_cert_VFT.out (4079), summarised in logs/uncovered.md. Exploration tables (float): logs/lp_explore.out, logs/lp_peel.out.
