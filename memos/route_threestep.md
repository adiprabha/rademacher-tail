# Route: three-step reduction E3 for the lattice regime m >= h (Phase 4, probability)

Opus worker, 2026-12-21, hints visible. No external source fetched. Keller–Klein, Berry–Esseen and Hoeffding are **not** used in anything proved here. Nothing here is CHECKED: no independent reviewer has rederived it yet.

## One-page core

**Definitions.** X = aε₁ + bε₂ + cε₃ + R₃, with a, b, c ≥ 0 and R₃ = Σ_{i≥4} w_iε_i, w_i ≥ 0.
- m₃ = max w_i, L₃ = Σ w_i, Q₃ = Σ w_i².
- t = √2‖X‖ = √(2(a²+b²+c²+Q₃)), s = a+b+c, h = t−a−b (h ≥ 0 by Cauchy–Schwarz), g = s−t = c−h.
- Window W = [c−h, c+h] and π = Pr(R₃ ∈ W).
- Six thresholds T_σ = t − σ·(a,b,c), one for each sign pattern σ ∉ {+++, ++−}:
  T_b = h+2b−c, T_a = h+2a−c, T_bc = h+2b+c, T_ac = h+2a+c, T_ab = h+2a+2b−c, T_abc = h+2a+2b+c.
- Σ6 = Σ_σ Pr(R₃ > T_σ). All events are strict.
- If a ≥ b ≥ c, then T_b ≤ min(T_a, T_bc), and max(T_a, T_bc) ≤ T_ac ≤ T_ab ≤ T_abc.
- The lattice regime m ≥ h of the two-step setting is h ≤ c, i.e. s ≥ t. In unit scale this is a₁+a₂+a₃ ≥ √2.

**E3 (identity, PROPOSED; exact-checked).** For every real configuration, with no ordering needed:

  **1 − 8·Pr(X > t) = π − Σ6.**

So TARGET ⇔ **Pr(c−h ≤ R₃ ≤ c+h) ≥ Σ6**. Equivalently,
Σ_{σ≠+++} Pr(R₃ > t−σ·(a,b,c)) ≤ Pr(R₃ ≥ s−t).

Two corrections to the task sketch:
- The right side is Pr(R₃ ≥ g), which is **≤ ½** when g > 0, not ≥ ½. So "LHS ≤ ½" is *not* sufficient: that derivation has a sign error.
- The ++− term is always absorbed exactly, because Pr(R₃ ≥ g) − Pr(R₃ > T_c) = π with T_c = c+h. Only six terms remain.

E3 is Reduction E (C-0013) conditioned on ε₃: p(h) = π, and H(h+2b) = Pr(R₃>T_b) + Pr(R₃>T_bc), and so on.

**Theorem T1 (forced pair, PROPOSED, elementary).** If L₃ ≤ T_b, then TARGET holds. In unit scale this reads ‖a‖₁ ≤ √2 + 2|a_(2)|.

**Theorem T2 (packing reflection, PROPOSED, unconditional).** Let a ≥ b ≥ c ≥ m₃ and A = {σ : T_σ < L₃}. If
  **Λ := Σ_{σ∈A} (L₃ − T_σ + 2m₃) ≤ 2h**,
then Σ6 ≤ π, so TARGET holds. T1 is the case A = ∅.
- *Region (unit vector, sorted magnitudes):* a = |a₁|, b = |a₂|, c = |a₃|, m₃ = |a₄|, L₃ = Σ_{i≥4}|a_i|, h = √2−a−b, T_σ = √2 − x_σ with x_σ ∈ {a−b+c, −a+b+c, a−b−c, −a+b−c, −a−b+c, −a−b−c}.
- T2 is non-vacuous only when m₃ < h. It is valid in every regime, but it is aimed at h ≤ c.
- *Explicit family.* Equal heads (c,c,c) with k tail steps δ, where 3c²+kδ² = 1 and c ≥ √2/3. T2 covers it iff (k+2)δ ≤ 2√2 − 3c. T1, which equals C-0005 when a = b, covers only kδ ≤ √2 − c. T2 strictly enlarges this whenever h = √2−2c > 2δ.
  - Integer members: (7,7,7,1¹¹) (n = 14, slack 229/2048) and (14,14,14,1²¹) (n = 24, slack 82157/2097152).
  - Neither is covered by C-0001, C-0004, C-0005 (CONDITIONAL), C-0014, C-0018 or C-0019.
  - In integer scale (K,K,K,1^k), T2 adds k ∈ (t−K, 2t−3K−2], about (1.45K, 1.90K].

**Lemma C (chain, PROPOSED).** Every interval [x, x+2m₃] ⊆ [−L₃, L₃] has positive R₃-mass. Hence if m₃ ≤ h and L₃ ≥ c+h, then π > 0.

**Equality cases in E3 language.**
- Equality means π = Σ6.
- When Σ6 = 0, equality ⇔ π = 0. There are exactly two ways this can happen:
  - **subcube type:** L₃ < c−h = g. Then R₃ never reaches ±g, +++ always hits, and nothing else hits. Examples: (1,1,1) and (K,K,K)+short tail.
  - **fixed=2 type:** supp R₃ jumps over W, with L₃ ≤ T_b. By Lemma C this needs h < m₃. Examples: (a,a,1^m) with m odd and m ≤ 2a; there c = 1, R₃ = 1^{m−1} is even and W ∌ even integers.
- *Near misses that "lose one pattern"* have deficit π−Σ6 equal to one tail configuration. For example, (12,12,12,1⁸) has Σ6 = 0 and π = 2⁻⁸: only the all-plus tail lands in W.
- **Conjecture EQ (CONJECTURAL; EXACT-FINITE evidence):** equality forces Σ6 = 0, i.e. ≥ 2 forced coordinates. Evidence: 4,693 lattice equality cases in my run, all with Σ6 = 0, and 878,730,990 cases in constructions_phase3.

**Worst examples.**
- T2-covered, smallest slack: (14,14,14,1²¹), 1−8Pr = 82157/2097152 ≈ 0.039.
- Lattice and uncovered by every unconditional result: (14,13,11,1²⁴), slack 1258349/16777216 ≈ 0.075. It is not covered by C-0005 either.

**Falsification tests (exact, passed).**
1. `python3 -m src.three_e3` checks E3 and T1/T2 on 401,206 integer vectors, 164,981 of them in the lattice regime, with 0 violations. It asserts:
   - the σ-sum identity against a direct count from the full law, plus src.poly for n ≤ 16;
   - deficit = π−Σ6 on every vector;
   - T1/T2 ⇒ π ≥ Σ6;
   - Lemma C.
   Log: logs/runs.jsonl 2026-12-21T06:31:47Z, out sha a8722a89…d5699, src 6fd31582…, 67 s.
2. `python3 -m src.three_pack` tests the packing inequality itself, a statement stronger than TARGET. The κ = 2 overshoot passes on 3,260 instances. The κ = 1 control fails on 268 instances (first (5,1,1,1,1,1)) and κ = 0 fails on 1,694, so the test bites. Log: 2026-12-21T06:34:20Z, out sha c78cbdcb…1846.
3. Variance-only route **REFUTED as a method.** (a,b,c,h) = (1,1,1,4/5) forces Q₃ = 23/25. The symmetric law |R₃| ∈ {0, 2} with Pr(|R₃| = 2) = 23/100 meets the variance, but π = 0 and Σ6 ≥ 23/100. Any Chebyshev/Cantelli certificate on E R₃² alone therefore fails in this regime. The missing information is step structure (Lemma C or Q ≥ rL).

**What remains open inside m ≥ h.** In unit scale, a₁² < 8/9, n ≥ 12, h > r (outside C-0014), and Λ > 2h. Two parts:
- (i) **fine long tails:** m₃ < h but L₃ − T_b ≫ h, e.g. (K,K,K,1^k) for 1.9K ≲ k ≤ 1.5K². C-0005 covers part of this conditionally, for L₃ ≤ T_a.
- (ii) **deep lattice:** m₃ ≥ h, i.e. a₄ ≥ √2−a₁−a₂. There no packing is possible.

On tested integers, everything in (i) and (ii) has slack ≥ 0.075, so the open part is not near-extremal in range.

**First missing implication.** A ratio bound for Rademacher sums with steps ≤ m₃ < h: Pr(R₃ > g+2h+δ) ≤ κ·Pr(g ≤ R₃ ≤ g+2h) with κ < 1/2 once δ ≥ 2(b−c) and the tail is long (L₃ − T_b ≫ h). Reflection gives only "each window of length 2(h−m₃) beyond W is ≤ π", which charges π once per window.

**Next step.**
- (1) A multi-reflection with nested stopping times (reflect, then re-reflect at a second level) so that several tail windows land disjointly in W.
- (2) For (i) with m₃ ≪ √Q₃: π ≥ Gaussian window − 2·0.5606·m₃/√Q₃ (Tyurin, as cited in C-0006; not re-read by me), with tails by Hoeffding. Float check: this is useless at (14,13,11,1²⁴) (2Δ ≈ 0.23 > π ≈ 0.075), so it is meaningful only for k₃ in the thousands.
- (3) Extend `three_e3` to K ≤ 40 with tails 1^k, k ≤ 400.

---

## Full proofs

**Lemma 1 (E3 identity).** Let a, b, c ≥ 0, R₃ be symmetric, and t ≥ 0 with t² = 2(a²+b²+c²+E R₃²). Then 1 − 8Pr(X>t) = Pr(c−h ≤ R₃ ≤ c+h) − Σ6.

*Proof.* (ε₁,ε₂,ε₃) is uniform on 8 patterns and independent of R₃. So 8Pr(X>t) = Σ_σ Pr(R₃ > t−σ·v), with v = (a,b,c).
- **+++:** Pr(R₃ > −g) = 1 − Pr(R₃ ≤ −g) = 1 − Pr(R₃ ≥ g), by R₃ =ᵈ −R₃. This holds for every real g.
- **++−:** the threshold is t−a−b+c = c+h = g+2h.
- The **other six** thresholds are T_σ by direct substitution of t = h+a+b.

Since h ≥ 0, we have g ≤ g+2h, and Pr(R₃ ≥ g) − Pr(R₃ > g+2h) = Pr(g ≤ R₃ ≤ g+2h) = π. Therefore 8Pr = 1 − π + Σ6.

h ≥ 0 because t² ≥ 2(a²+b²) ≥ (a+b)². Endpoints: π is inclusive at both ends and every tail is strict. Both follow from the strict comparator X > t. ∎

*Ordering of thresholds (a ≥ b ≥ c).* T_a − T_b = 2(a−b) ≥ 0. T_bc − T_b = 2c. T_ac − T_bc = 2(a−b). T_ac − T_a = 2c. T_ab − T_ac = 2(b−c). T_abc − T_ab = 2c. Also T_b − (c+h) = 2(b−c) ≥ 0, so **every T_σ ≥ c+h**, the right end of W.

**Theorem T1.** If L₃ ≤ T_b, then R₃ ≤ L₃ ≤ T_b ≤ T_σ for all six σ. So Σ6 = 0 ≤ π. In unit scale, L₃ ≤ √2−a+b−c ⇔ a+b+c+L₃ ≤ √2 + 2b. ∎

**Lemma R0 (reflection; route_reflection.md L1, restated for R₃).** Order the steps arbitrarily, take S₀ = 0 and S_k the partial sums, a level ℓ > 0, and τ = min{k : S_k ≥ ℓ}. Then on {τ ≤ k₃}:
- ℓ ≤ S_τ < ℓ+m₃, because S_{τ−1} < ℓ and each step is ≤ m₃;
- flipping every sign after τ is an involution Φ with τ∘Φ = τ;
- R₃∘Φ = 2S_τ − R₃.

Hence for every I ⊆ [ℓ, ∞), Φ is injective on {R₃ ∈ I}, with values in {2y − x : y ∈ [ℓ,ℓ+m₃), x ∈ I}. ∎

**Theorem T2.** Let N = |A|. If N = 0, apply T1. Otherwise list A as σ₁..σ_N, put λ_k = L₃ − T_{σ_k} > 0, α₁ = c−h, α_{k+1} = α_k + λ_k + 2m₃ and ℓ_k = (α_k + L₃)/2. The hypothesis says α_{N+1} ≤ c+h.

The following hold for each k:
- (i) ℓ_k > 0, since α_k + L₃ > (c−h) + T_b ≥ (c−h) + (c+h) = 2c ≥ 0.
- (ii) ℓ_k ≤ T_{σ_k}, since α_k + λ_k ≤ α_{N+1} ≤ c+h ≤ T_{σ_k}. Hence I_k := (T_{σ_k}, L₃] ⊆ [ℓ_k, ∞).
- (iii) Lemma R0 maps {R₃ ∈ I_k} injectively into the set of sign vectors with R₃ ∈ [2ℓ_k − L₃, 2ℓ_k + 2m₃ − T_{σ_k}) = [α_k, α_{k+1}). The upper end is strict because S_τ < ℓ+m₃ and x > T.

The intervals [α_k, α_{k+1}) are disjoint and lie in [c−h, c+h]. Since R₃ ≤ L₃, we have {R₃ > T_{σ_k}} = {R₃ ∈ I_k}. Therefore Σ6 = Σ_k Pr(R₃ ∈ I_k) ≤ Σ_k Pr(R₃ ∈ [α_k, α_{k+1})) ≤ π. Lemma 1 then gives TARGET.

Zero steps, atoms and real weights are all allowed: nothing used integrality. The exact test (three_pack) checks the intermediate inequality Σ6 ≤ Pr(R₃ ∈ [α₁, α_{N+1})) under the weaker hypothesis α_{N+1} ≤ T_b. ∎

*Family computation.* For a = b = c with tail δ^k: x_σ ∈ {c, c, −c, −c, −c, −3c}. Suppose L₃ ∈ (√2−c, √2+c]. Then A consists of the two patterns with T = √2−c, and Λ = 2(L₃ − √2 + c + 2δ) ≤ 2(√2−2c) ⇔ L₃ + 2δ ≤ 2√2 − 3c. Moreover 2√2 − 3c ≤ √2 + c because c ≥ √2/4, so the case assumption on L₃ is consistent.

**Lemma C.** Put v_j = −L₃ + 2(w₁+…+w_j). Each v_j is attained, by making the first j signs + and the rest −. Also v₀ = −L₃, v_{k₃} = L₃, and v_j − v_{j−1} = 2w_j ≤ 2m₃.

For x ∈ [−L₃, L₃−2m₃], let j be the first index with v_j ≥ x. If j = 0, then v₀ = x. Otherwise v_j ≤ v_{j−1} + 2m₃ < x + 2m₃. Either way v_j ∈ [x, x+2m₃].

Application: take x = c+h−2m₃. Then x ≥ c−h because m₃ ≤ h. Also x ≥ −L₃, because c ≥ m₃ gives x ≥ −m₃ ≥ −L₃. Finally x + 2m₃ = c+h ≤ L₃. So π ≥ Pr(R₃ ∈ [x, x+2m₃]) > 0. ∎

*Corollary (equality, m₃ ≤ h).* Suppose Σ6 = 0 and π = 0. If L₃ ≥ c+h, Lemma C gives π > 0, a contradiction; so L₃ < c+h. Then R₃ never lies in W and R₃ < c+h, so R₃ < c−h always, i.e. L₃ < g: the subcube type. A fixed=2 equality therefore needs h < m₃, i.e. |a₄| > √2 − |a₁| − |a₂| in unit scale. ∎

## Coverage table (lattice vectors h ≤ c in the three_e3 run; integer scale)
| set | count |
|---|---|
| lattice vectors | 164,981 |
| T1 / T2 | 61,769 / 70,016 |
| T2 not covered by C-0001, C-0004 or C-0014 | 24,792 |
| T2 not covered by those or by C-0005 (CONDITIONAL) | 419 |
| covered by no unconditional result | 82,869 (min slack 0.075) |
| equality cases / of which Σ6 > 0 | 4,693 / 0 |

C-0018 (Theorem R) and C-0019 (LP-0) never apply when h ≤ c: Q ≥ c² > h² for LP-0, and m = c ≥ h for Theorem R. LP-1 cells with m/h ∈ [1, 3/2] were not evaluated.

One extra unlogged rerun of three_e3 (about 70 s) was made only to print the header. Total CPU was about 3 minutes.
