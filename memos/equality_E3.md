# Equality in the large-a₃ region: (E3). Probability worker, round 6

**Verdict.** E3 is **REDUCED**, not proved. No counterexample was found. Status: Lemmas 1–3, Lemma T, Theorem A and Corollary C are **PROPOSED**. Theorem A is CONDITIONAL on E for vectors with fewer nonzero coordinates (E2 and E3 at smaller N, i.e. a simultaneous induction with the E2 worker). The cases N = 3 and N = 4 are PROPOSED and unconditional. Everything else is NUMERICAL / EXACT-FINITE on the ranges given below. HINTS.md was not opened.

## Definitions
Let a₁ ≥ … ≥ a_N > 0 be a unit vector with N ≥ 4 and σ = a₁+a₂+a₃ ≥ √2. Set u = σ − √2, so u ∈ [0, a₃) by step 1 of audit_N2, and h = a₃ − u.
- Y = Σ_{i≥4} aᵢεᵢ.
- t_I = 2A_I − u, where A_I is the sum of aᵢ over the head indices in I ⊆ {1,2,3}.
- S₆ = Σ_{I ∉ {∅,{3}}} Pr(Y > t_I).
- Stopping events E are as in audit_N2 Stage 1: the first m ≥ 4 whose prefix y = Σ_{4≤i≤m} aᵢεᵢ satisfies y ≥ u.
- For each E: Y′ = Σ_{i>m} aᵢεᵢ, the shifted vector c_E = (a₁−y, a₂−y, a₃−y, a_{m+1..N}), the threshold θ_E = √2 − 2y (which is ≥ √2‖c_E‖), p_E = Pr(c_E·ε > θ_E) and τ_I = t_I − y − 2(|I|−1)y.
- L_E = Σ_{|I|≥2} Pr(τ_I < Y′ ≤ t_I − y). This is the loss in comparison (iii).
- c₀(E) = Pr(u−y ≤ Y′ ≤ 2a₃−u−y).
- For a real vector b, a threshold θ ≥ √2‖b‖, and top pair p₁ ≥ p₂ (the two largest |bᵢ|): C_b(θ) = Pr(|Z| ≤ θ−p₁−p₂), where Z is the sum over the other coordinates.
- **E for b** means: Pr(b·ε > √2‖b‖) = 1/8 ⇒ C_b(√2‖b‖) = 0.

## Claims and proofs
**L1.** c₀ = Pr(u ≤ Y ≤ 2a₃−u).
*Proof.* |a₃ε₃+Y| ≤ a₃−u. Take ε₃ = −1, which gives u ≤ Y ≤ 2a₃−u. Take ε₃ = +1 and reflect Y → −Y, which gives the same condition. ∎

**L2 (exact defect identity).** 1 − 8·tail = c₀ − S₆ = Σ_E Pr(E)·[(1−8p_E) + L_E], and every bracketed term is ≥ 0. Consequently, tail = 1/8 ⟺ p_E = 1/8 and L_E = 0 on every stopping event.
*Proof.*
1. Reflection gives 8·tail = 1 − Pr(Y≥u) + Σ_{I≠∅} Pr(Y>t_I).
2. Because t_{3} = 2a₃−u is the least nonempty threshold, Pr(Y≥u) = c₀ + Pr(Y>t_{3}). So 1 − 8·tail = c₀ − S₆.
3. Every t_I with I ≠ ∅ is > u, so {Y ≥ u} and every {Y > t_I} lie in the disjoint union of the stopping events. On E, Y = y + Y′.
4. Expand 8p_E over the 8 head rows. Use τ_∅ = y−u and reflect: Pr(Y′>y−u) = 1 − c₀(E) − Pr(Y′ > 2a₃−u−y). For |I| = 1, τ_I = t_I − y exactly. This gives 8p_E = 1 − c₀(E) + S₆(E) + L_E.
5. Average over E. Finally, p_E ≤ Pr(c_E·ε > √2‖c_E‖) ≤ 1/8 by C-FINAL, and L_E ≥ 0 because y ≥ 0. ∎

**L3.** For the pair (a₁−y, a₂−y) of c_E at θ_E, the window is θ_E − (a₁−y) − (a₂−y) = h. The central mass for that pair equals c₀(E) (same computation as L1). Also c₀ = Σ_E Pr(E)·c₀(E).

**Lemma T (threshold transfer).** Let b ≠ 0, θ ≥ θ₀ = √2‖b‖, Pr(b·ε>θ) = 1/8, and suppose E holds for b. Then C_b(θ) = 0.
*Proof.*
1. Cauchy–Schwarz gives θ₀ ≥ p₁+p₂, so the C-0013 identity holds at both θ and θ₀: 8·Pr(b·ε>θ) = 1 − C_b(θ) + ΣT(θ). Each Tⱼ is non-increasing in θ.
2. Then 1/8 = Pr(θ) ≤ Pr(θ₀) ≤ 1/8 (the last step is C-FINAL), so Pr(θ₀) = 1/8 and E gives C_b(θ₀) = 0.
3. The identity at θ₀ then forces ΣT(θ₀) = 0. Hence C_b(θ) = ΣT(θ) ≤ ΣT(θ₀) = 0. ∎

**Theorem A (CONDITIONAL).** Assume E for every vector with ≤ N−1 nonzero coordinates. If some stopping event has C_{c_E}(θ_E) > 0, then tail < 1/8. In particular this holds if some E with c₀(E) > 0 is *top-pair*, meaning a₂−y ≥ max(|a₃−y|, a_{m+1}).
*Proof.* c_E has ≤ N−1 nonzero coordinates (audit_N2). If it has ≤ 2, then p_E = 0. Otherwise Lemma T gives p_E < 1/8, and L2 finishes. For a top-pair event, L3 identifies C_{c_E}(θ_E) with c₀(E). Ties in the top pair do not change C. ∎

**Corollary C (CONDITIONAL).** Under the same assumption, c₀ > 0 together with a₂ ≥ u + 2a₄ gives tail < 1/8.
*Proof.* Every event is top-pair. Indeed y ≤ u + a_m ≤ u + a₄, so a₂−y ≥ a₄ ≥ a_{m+1}. Also |a₃−y| ≤ a₂−y: either y ≤ a₃, or y − a₃ < a₄ because a₃ > u. Some E has c₀(E) > 0 by L3. ∎
At the boundary u = 0 (a₃ = h): m = 4 and y = a₄. The event ε₄ = + has c₀(E) ≥ Pr(|Y′| ≤ a₄) > 0, since greedy signs give |Y′| ≤ a₅. So E3 holds whenever a₂ − a₄ ≥ a₅ (CONDITIONAL).

**N = 3 and N = 4 (unconditional, PROPOSED).**
- N = 3: c₀ > 0 ⟺ u = 0, and then the all-plus row equals √2 exactly, so tail = 0.
- N = 4: c₀ > 0 ⟺ u ≤ a₄. In that case Pr(Y≥u) = 1/2, and no nonempty row fires, because t_I ≥ 2a₃−u > a₄. So **tail = 1/16**.
- E holds for every vector with ≤ 3 nonzero coordinates.

## The exact gap
Call G the set of in-region vectors with N ≥ 5 and c₀ > 0 for which **every** stopping event has C_{c_E}(θ_E) = 0. On G, E3 is equivalent (by L2) to the existence of one event with p_E < 1/8 or L_E > 0. I have no argument for this, so it is open.

## Tests (exact integer / ℚ(√2Q) arithmetic; src/r6P_e3.py, final sha256 d9279417…; runs.jsonl lines 808–849)
**(a) Exhaustive E3** (logs/r6P_exh_*): every vector satisfied E3, with no counterexample. The maximum tail with c₀ > 0 is always 1/8 − 2^{-N}. The c₀ = 0 vectors all have tail exactly 1/8, which incidentally checks E1 on these ranges.

| (N, M) | region vectors | of which c₀ > 0 | worst c₀ > 0 vector | its tail |
|---|---|---|---|---|
| (4, 60) | 571,751 | 265,366 | — | 1/16 |
| (5, 30) | 271,847 | 216,380 | [30,30,30,25,25] | 3/32 |
| (6, 20) | 159,370 | 153,125 | [20,20,20,19,13,8] | 7/64 |
| (7, 14) | 54,833 | 54,284 | — | 15/128 |
| (8, 11) | 21,413 | 21,360 | [11,11,11,3,1,1,1,1] | 31/256 |

**(b) Intermediate claims.**
- L1–L4 and the N = 3 and N = 4 claims: 1,012 instances, 429 of them equality cases (logs/r6P_lemmas_s6.out).
- The L2 identity per event, L_E ≥ 0 and p_E ≤ 1/8, the norm bound, Lemma T/Theorem A on top-pair events, and Corollary C: 3,862 events on 1,513 instances (r6P_events_s6), plus exhaustive event runs (r6P_evexh_{4_30,5_16,6_11,7_8,8_6}).
- Coverage classes (r6P_cov_*, same ranges as (a)):
  - Theorem A's criterion covers **all** c₀ > 0 vectors for N = 4, 5 and 8.
  - N = 6, M = 20: 701 vectors are in G. N = 7, M = 14: 61 are in G.
  - Every vector in G had some L_E > 0 (class "L"). No class P or X occurred.
- Boundary u = 0, N ≤ 8, entries ≤ 12: 416 vectors, all with c₀ > 0 and tail < 1/8, all covered by Theorem A (r6P_boundary.out).

**(c) Perturbations of the equality families** (×1000 ± {1,2,5,20}, 19,974 in-region draws; r6P_near_s7): the largest tail with c₀ > 0 is 1/8 − 1·2^{-N} for N = 4, 5, 6, e.g. [1994,1020,1012,1010,986,36] with tail 7/64.

## Worst examples
- [91,55,55,55,41,9] (in G). Its only event is y = 55, with c_E ≅ (41,36,9), a three-weight equality vector, so p_E = 1/8. Strictness (tail 7/64) comes **only** from L_E > 0.
- [11,11,11,10,8,4]. The event y = 10 has c₀(E) > 0, p_E = 1/8 and L_E = 0, with c_E ≅ (8,4,1,1,1), which lies in the (K₁,K₂,1^k) family. So **per-event strictness is false**: a proof must use other events, here y = 2 with p_E = 0.

**Falsification test.** Find an in-region vector with c₀ > 0 for which every event has p_E = 1/8 and L_E = 0 (class X). Run `python3 -m src.r6P_e3 covexh N M` for larger N.

**Next step.** Prove that on G some event has L_E > 0. The data say G ⊆ {a₂ ≈ a₃ ≈ a₄, with the tail summing to about a₄}. Alternatively, choose a shift that preserves the top pair.

**Not checked.**
- N > 8, and entries beyond the ranges above.
- A general proof for N = 5. Coverage there is complete numerically but not proved.
- No independent rederivation.

**Deviations.**
1. The first runs of `events` and `evexh 6 11` / `7 8` died on an over-strong assertion ("some c₀-event is strict"), which is false (see the worst examples). They were rerun, and the outputs were overwritten.
2. The runlog output hashes cover the empty stdout. The file hashes are those listed above.
3. src/r6P_e3.py was extended after the exhaustive runs. The `exh` code is unchanged.
4. For about 15 s, two processes (boundary and cov) ran at once.
5. Nothing was added to claims.jsonl.
