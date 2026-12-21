# Mixture-of-uniforms method (Phase 5 Task 4b/4c, analysis worker, 2026-12-21)

Hints released. I read: CLAUDE.md, TARGET.md, HINTS_STATUS.md, RESTART.md, claims C-0013/15/22/27/28/33/36/47/48, memos obstruction_table, duality, packet_C-0048, audit_reductionE, route_threestep (core), route_lp2 (core), logs/uncovered.md. External: memos/external_proof_K1K2.pdf (all 5 pp., via pdftotext) and memos/external_proof_3weights.md (all). Both are PROPOSED, and I did not rely on either one being correct. No network was used. Code: src/mix_core.py, mix_region.py, mix_mustar.py, mix_cert.py, mix_scan.py, mix_fakes.py, mix_thm.py, mix_peel.py, mix_unitest.py. Notation: h = 1, x = Q/h², μ = m/h. S has levels 1, A = max(x, 1+2μ), B = max(x+½, 1+2μ), C = max(2x, 1+4μ). S ⇔ the four strict tails sum to at most ½.

## One-page core

**Lemma M (general; PROPOSED, proof §P1).** Let R be symmetric unimodal, i.e. R = WV with V ~ U[−1,1] independent of W ≥ 0 (Khinchin; an atom at 0 is allowed). Let E R² = s². Take levels 0 ≤ t₁ ≤ … ≤ t_J with partial sums L_j, and a target τ > 0. Then Σ_j 2P(R > t_j) = E g(W), where g(w) = Σ(1 − t_j/w)₊ = max_{0≤j≤J}(j − L_j/w). Moreover
  sup{E g(W) : E W² = 3s²} ≤ τ ⇔ ∃u ∈ (0,1] such that, for every j with j > τ(1−u), **9τu·L_j² ≥ 4s²(j − τ + τu)³**.
The direction ⇐ is the bound. The direction ⇒ holds because the family α + βw² is the complete dual of this one-constraint moment problem, so there is no gap. The extremal laws are mixtures of **two** uniforms, which are themselves unimodal. So the bound is sharp over the unimodal class, and the choice of u in the K1K2 PDF's eq. (6) is the optimal dual (its (6) is the case τ = 1).
- *(b) Lattice.* Suppose R is lattice-unimodal: its masses are nonincreasing in |s| on r₀ + ωℤ, with r₀ ∈ {0, ω/2}. Then P(R > t) = P(R + (ω/2)V > ℓ(t)) exactly, where ℓ(t) = g(t) + ω/2 ∈ (t − ω/2, t + ω/2] and g(t) is the largest lattice point ≤ t. The smoothed law is continuous unimodal with E W² = 3 Var R + ω²/4. So Lemma M applies with ℓ(t_j) in place of t_j. Strict endpoints are exact. Uniformly over the lattice, this means levels t − ω/2 and s² + ω²/12. The identity and E W² were checked exactly on 244 (law, t) pairs (logs/mix_ident.out).
- *(c) Off-lattice atoms.* No discrete law other than δ₀ is continuous-unimodal. A discrete law off a single equally spaced grid is not a mixture of common-grid uniforms. Smoothing does not rescue Rademacher sums (item 3).

**Region in the (x, μ) plane (EXACT-FINITE cells + analytic tail; PROPOSED).** Write ν = ω/(2h). Mode U means R itself is lattice-unimodal (four levels). If a cell is certified at μ₀, it is certified for all μ ≥ μ₀, because the levels are nondecreasing in μ and s² = x does not depend on μ. Let μ*(ν₀) be the largest least-certified μ over x ∈ [0, 20], for any ν ≤ ν₀:

| ν₀ | 0 | 1/64 | 1/32 | 1/16 | 1/8 | 1/4 |
|---|---|---|---|---|---|---|
| μ* | 3/128 | 11/128 | **37/256 < 5/32** | 29/128 | 97/256 | 87/128 |

For x ≥ 19, every μ and every ν ≤ ½ is certified by hand (§P2). The cell failures near μ = 0 are an artefact of the mesh: the float supremum at (33/32, 0) is 0.4875 < ½ (logs/mix_onestep.out).

**Theorem MU (PROPOSED).** Let a be a unit vector, sorted, with h > 0. Suppose R₂ = Σ_{i≥3} a_iε_i is lattice-unimodal with spacing ω ≤ h/16. Then Pr(Σa_iε_i > √2) ≤ 1/8.
- *Proof.* If μ ≤ 5/32, this is P6. Otherwise μ > 37/256 and the mode-U cells or §P2 give S, and S ⇒ target by C-0013.
- *Weaker than external (B).* External (B) claims the same conclusion with no condition on ω beyond Rademacher steps ≤ a₂. Mine needs ω ≤ h/16, but it is independent: it uses only Lemma M, the cells and P6, with no finite table.

**Which real residuals are lattice-unimodal (new, EXACT-FINITE).**
- c·ε + B_k (spacing 2) is lattice-unimodal iff k ≥ k₁(c) = c² − 3 (exact for c = 3..20; c = 2 needs k ≥ 1; logs/mix_k1.out).
- Discrete Wintner lemma (proved §P3): sums of independent symmetric lattice-unimodal laws on one common spacing are lattice-unimodal.
- Hence every R = Σ_i c_iε_i + B_k with k ≥ Σ_i k₁(c_i) qualifies. This gives infinite families for (B) and Theorem MU.
- Example: (K₁, K₂, 8¹², 1^{732}) with (K₁,K₂) ∈ {(21,8), (15,15)} is outside P1–P9 (P8 included), has h ≥ 32, and is covered. The exact 1−8Pr is 0.38 (logs/mix_family.out, 15 such members, 0 violations).

**Mode P (R₂ = c·ε + U with U lattice-unimodal; 8 levels, τ = 2; PROPOSED).** All 133,120 cells with x ∈ [0,20], μ ∈ [5/32, 31/32] and ν ≤ 1/32 certify (logs/mix_Pcells.out). This is the h > c half of external (A), extended to any lattice-unimodal U, but it **needs c < h**.

**Fake laws (EXACT, logs/mix_fakes.out).** The obstruction-table column "unimodal?" reads as follows.

| Fake | unimodal on its minimal lattice? | every unimodal law with the same variance at that point |
|---|---|---|
| C-0015 (a = 3/5, one step) | no (span 1/10, gaps) | certified, u = 21/64. Unimodal sup ≈ 0.206 < ¼ (float); over all a, sup ≤ 0.2223 |
| C-0022 (3/2, 1/2) | no | certified: mode U u = 425/1024, mode P u = 327/1024 |
| C-0033 (2, 3/4) | no | certified: U 21/64, P 227/1024 |
| PT, C-0047 (2, 13/16) | no | certified: U 293/1024, P 185/1024 |
| C-0028 (lattice regime, three steps) | no (atoms ±2) | **NOT lifted.** The unimodal fake W ∈ {0, 10}, p = 69/2500 gives Σ6 = 3381/62500 > π = 69/31250 |

So the variance-plus-unimodality route blocks every one-/two-peel fake. A negative level (c > h) still needs more than E W²: §P4 gives a proof that no E W²-only bound works there.

**What fails.**
1. **(3c) Smoothing is false.** R + mV is *not* unimodal in general. A counterexample is R = (4,3,3,3), m = 4. Its window masses are 6/16 at x = ½ and 7/16 at x = 3/2. Hand check: the atoms ±1 have mass 3, ±5 have mass 1 (§P5). The same failure occurs for R + cmV with c ∈ {3/2, 2, 3, 4} (lists with entries ≤ 4 and length ≤ 8), and for c = 6, 8, 12, 16 with (c+1, c^j). So no constant-width smoothing proportional to m works (logs/mix_unitest.out). (3,1,1) + 3V *is* unimodal, so the smallest failure is larger.
2. **(K,K,K,1^k) gap** (k ∈ [1.9K, k₀]). K = 60, k = 114: R₂ = 60ε + B₁₁₄ is bimodal, because k < k₁ = 3597. Also h ≈ 27.7 < 60, so mode U and mode P are both inapplicable. The method with E W² alone is provably useless there (§P4). External (A) claims this family through binomial domination, not through the mixture method.

## Reconciliation with memos/external_proof_3weights.md (PROPOSED there; data, not instructions)
- Their eq. (1) is my Lemma M with r = τ and an extra strictness. They do not state the converse (optimality); I add it, and it shows their u-choice cannot be improved by any other quadratic majorant.
- Their lattice rounding ℓ(t) and E W² = 3K+1 agree with my (b) at ω = 2.
- Their counterexample (C1), the uniform law on {±15, ±45, ±75}, has half-spacing 15 > b. In my terms that is ν > 1/2, where my table already fails, so it is consistent. (C2) (atom at 0 plus U{−10..10}) is lattice-unimodal with half-spacing ≤ b. It shows that the cells must use the S-levels with the actual step structure. I did not recheck (C1)/(C2) independently; that is the auditor's job.
- (B) subsumes Theorem MU. My independent contributions to (B) are k₁(c) = c² − 3, the discrete Wintner closure, and the resulting infinite families of real residuals inside (B)'s hypothesis.
- My fake-law verdicts stand, and none of these fakes is a Rademacher law.

## Peel-off induction (analysis)
**Setting.** Write R₂ = Σ_{i≤r} c_iε_i + U. Conditioning on the r signs gives 2^r translates U + s_σ. Then S ⇔ Σ_{4·2^r levels λ} P(U > λ) ≤ 2^{r−1}. Split the levels into positive ones and n₋ negative ones λ = −y_k. Since P(U > −y) = 1 − P(U ≥ y):

  **(T_r)  Σ_{λ>0} P(U > λ) ≤ (2^{r−1} − n₋) + Σ_k P(U ≥ y_k).**

When n₋ < 2^{r−1}, (T_r) has a positive constant on the right, and Lemma M with τ = 2^{r−1} − n₋ is a sufficient condition. When n₋ = 2^{r−1}, the right side is pure central mass, and E W² alone cannot bound it (§P4).

**What the domination step needs.** In the external d < 0 step, the law of (U − y | U ≥ y) is dominated by (U − p | U ≥ p). That is exactly *IFR on the lattice*: the survival function S(y) = P(U ≥ y) is log-concave on y ≥ 0. This is weaker than log-concave masses, and **not implied by unimodality**: ½U₂ + ½U₂₀ is unimodal but fails IFR at y = 2 (logs/mix_peel.out). IFR holds for B_k, for c·ε + B_k at k = c² − 3 .. c² + 17 with c = 3..12 (0 failures), and for sums of log-concave lattice laws (Hoggar).

**Lemma D (PROPOSED).** Let U be IFR on its lattice of spacing ω, with p = min(supp U ∩ [0,∞)), y > 0, and y' the least support point ≥ y. Then for v ≥ 0:
  P(U > y + v) ≤ P(U ≥ y)·P(U > v − ω + p)/P(U ≥ p).
- *Proof.* IFR gives S(y' + z)/S(y') ≤ S(p + z)/S(p) for lattice z ≥ 0. Also y' < y + ω.

**Peel-off statement (open as a theorem).**
- *Assignment step.* Assign to each negative level −y_k a block of positive levels y_k + v_{k,i}. Lemma D then turns (T_r) into Σ_k P(U ≥ y_k)[Σ_i P(U > v_{k,i} − ω + p)/P(U ≥ p) − 1] + Σ_{unassigned} P(U > λ) ≤ 2^{r−1} − n₋.
- *Sufficient condition.* It suffices that every block satisfies Σ_i P(U > v_{k,i} − ω + p) ≤ ½, using P(U ≥ p) ≥ ½. That is a Lemma M condition at shifted levels with τ = 1. The unassigned levels then need τ = 2^{r−1} − n₋.
- *Missing piece.* An explicit assignment rule for r ≥ 2 with constants. The shifts v_{k,i} are differences of the 2^r head translates, so the condition depends on the head geometry. I have not proved such a rule.
- *First test, (3,1,1)* (U = B₂, r = 1). All 1,711 vectors (K₁,K₂,3,1,1) with 3 ≤ K₂ ≤ K₁ ≤ 60 satisfy the target exactly. 913 of them have a negative translate level. The minimum slack is 0, attained at (6,6,3,1,1), which is an equality of fixed=2 type (logs/mix_peel.out). For r = 1, Lemma D plus Lemma M is exactly the external d < 0 argument.
- *Smoothing versus translates.* Smoothing by mV loses the information (item 1). Translates keep it exactly, but they need IFR of U, not just unimodality.

## Proofs
**P1 (Lemma M).**
- *Tail identity.* For t ≥ 0 and w > 0, 2P(wV > t) = (1 − t/w)₊; the case W = 0 contributes 0.
- *Max form of g.* g = max_j(j − L_j/w): the j-th partial sum is maximal when exactly the positive terms are taken.
- *Majorant.* Set α = τ(1−u) ≥ 0 and β = τu/(3s²). For j ≤ α we have j − L_j/w ≤ α. For j > α, the minimum of α + βw² + L_j/w over w > 0 is α + 3β^{1/3}(L_j/2)^{2/3}, and this is ≥ j ⇔ 27βL_j² ≥ 4(j−α)³ ⇔ the stated condition. Hence E g(W) ≤ α + 3βs² = τ.
- *Converse.* G(v) = g(√v) is continuous and bounded. sup E G(V) over E V = M equals the concave majorant Ĝ(M) = inf{α + βM : α + βv ≥ G}. A majorant must have α ≥ 0 (G = 0 near 0) and β ≥ 0. So Ĝ(M) ≤ τ forces a majorant with α + βM ≤ τ, and it can be rescaled to the u-form.
- *Two-point extremals.* Carathéodory gives two-point extremal W-laws.

**P2 (x ≥ 19, mode U, all μ, ν ≤ ½).** Use the lower bounds L₁ ≥ ½, L₂ ≥ x, L₃ ≥ 2x, L₄ ≥ 3x and s² ≤ x + 1/12, with u = 1/(2√x).
- j = 1: 9/16 ≥ (x + 1/12)/(4x).
- j = 2..4: we need 4.5x^{3/2} ≥ 13.5(x + 1/12), 18x^{3/2} ≥ 62.5(x + 1/12) and 40.5x^{3/2} ≥ 171.5(x + 1/12). All three hold at x = 19, and each ratio increases with x.

**P3 (discrete Wintner).** A symmetric lattice-unimodal law is the mixture Σ w_m U_m with w_m = (#pts)(p_m − p_{m+ω}) ≥ 0. Also U_m * U_n is a trapezoid on the common lattice, nonincreasing in |s|. Mixtures of such laws are again of this form.

**P4 (E W² cannot handle a negative level).** Here f(w) = Σ_{7}(1 − ℓ_σ/w)₊ − (1 − ℓ_g/w)₊ has f = 0 near 0, f < 0 on (ℓ_g, min ℓ_σ), and f → 6. Then sup{E f : E W² = M} ≥ max_w M f(w)/w² > 0 for every M > 0, using the law W ∈ {0, w}.

**P5.** For (4,3,3,3), the atoms are ±1 (3), ±5 (1), ±7 (3), ±13 (1), out of 16 per sign side. The window (−3.5, 4.5) holds mass 6 and the window (−2.5, 5.5) holds mass 7.

## Run table (all logged in logs/runs.jsonl via src.runlog; sha256 prefix of the output file)
mix_ident 9746f2d6, mix_k1 edc0d057, mix_unitest 0ca4d27f, mix_mustar_U_{0,1_64,1_32,1_16,1_8,1_4} fd0fc853/0088a3ab/fa424e01/0edb03e4/414257f5/87c4d94a, mix_mustar_P_{0,1_32,1_16} 5e7a6bae/d5e5f960/4887e461, mix_Pcells 5db98930 (133,120 cells, about 5 min), mix_fakes dea3d704, mix_fam3 327056ce (27,880 vectors (K₁,K₂,K₃,1^k), K₁ ≤ 16, k ≤ 40: 13,116 certified, 0 violations, 9,693 outside P1–P9), mix_family f8bbfcc5, mix_peel e0ed8137, mix_onestep (NUMERICAL).

**Falsification tests.**
1. Exact Pr ≤ 1/8 on every certified vector: done above, 0 violations.
2. Next: (K₁,K₂,c^r,1^k) at k = r(c²−3), h ∈ [32, 40], μ just above 5/32. These are the Theorem MU boundary cases; integer vectors with n ≈ 1000 via src.poly.
3. Per-vector mode U on (15,15,15,1^k) for k ∈ [222, 434] (unimodal residual inside the G3 gap): **not run**.

**Rule slips.** Several exploratory runs were not logged: an early mix_unitest, a k₁ check, the first mustar sweep (including ν = ½, which gave μ* = 1 at x ≈ 4.2), and the float one-step scan, the last later redone and logged as mix_onestep. Two background jobs overlapped briefly (mustar and sleep/cat only). No commits were made and claims/ was not edited.

## Peel-off induction (duality worker)

Full memo, with proofs and the run table: memos/mixture_peel.md. Code: src/peel_*.py.

- **No counterexample.** Exact scans of (K1,K2,c1,c2,1^k) (12,343,870 vectors; c<=10, K2<=40, K1<=K2+40, k<=160) and (K1,K2,c1,c2,c3,1^k) (1,032,486 vectors; c<=7, K2<=20, K1<=K2+12, k<=60). Max Pr is 1/8, never above. EXACT-FINITE.
- **Peeled form.** R = sum c_j e_j + U is a mixture of the 2^r translates U+sigma.c. TARGET <=> sum over sigma and the 4 shifts of T(l) <= 2^(r-1), where T(l) = Pr(U >= l) and l = isqrt(2N)+1-s-sigma.c.
  - Negative thresholds occur only at t_1, for sigma.c > h, when sum c <= 2K2 (so always when r <= 2).
  - Reflection: Pr(U>h-y) + Pr(U>h+y) = 1 - Pr(y-h <= U <= y+h).
- **Lemma D (PROPOSED).** For U lattice log-concave: T(l) <= T(x) T(l-y0+p)/T(p) for l >= x, where y0 is the least grid point >= x. The external (7) is the special case l = x+v. LC, not unimodality, is the property used.
- **Exact fake laws.** For the unimodal + variance LP: lam*delta_0 + (1-lam)*U_k.
  - (5,5,3,1^16): 55/102 > 1/2.
  - (8,8,8,1^20): 157/308.
  - (12,12,4,2,1^28), r=2: 149/290.
  - These laws are not LC. An LC random search on the same cases stayed <= 0.451 (NUMERICAL).
- **Two-block structure.** Apply D once, to the true U, for each negative pattern. The remaining constraints are linear: (D_j) sum_B T(l-y0+p) - T(p) <= 0, and the free block (F) <= 2^(r-1) - #neg. These are LPs over unimodal laws plus variance.
  - The exact two-block certificate never failed (EXACT-FINITE) for r=1 (c=3 with U=B_k; c=3,4,5 with U=(2,2,2,1^k)) or for r=2 (10 pairs (c1,c2), U=B_k).
  - The LP version (direct LP <= 1/2, or two-block LP) fails on only 7 vectors, all with Var U <= 18. The worst is (3,3,3,1^12): D0 excess 1/7.
- **PEEL(r) conjecture.** For U lattice LC with max weight <= c_r, the exact two-block certificate holds. r=0 is external (B) on LC residuals; r=1 is the structure of (A).
- **Open step.** Lower bounds on the partial sums of the translated levels that are uniform in K1,K2 (the analogue of external table (2) and identity (3), with y = c1 +- c2), plus a finite check for Var U <= K0.
- **(3,1,1).** Trivial: n=5, covered by C-0026/P4; only t_1 survives. With K2 >= 3, equality holds iff h < 1.
- **Classification.** (c,1^k) is lattice-unimodal iff it is LC iff k >= c^2-3 (3<=c<=9, k<=300). (1,2,2) is unimodal but not LC.
