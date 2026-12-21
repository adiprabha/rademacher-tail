# E3′, pass 2 (geometry worker, round 6). Status: E3′ NOT proved. It is reduced to a cone statement. No counterexample was found.

Written 23:13Z onward (`date -u`; started 23:07Z). Read: CLAUDE.md, TARGET.md, memos/packet_round6.md (both parts), equality_analysis.md, equality_E3.md, director_inclusive.md, audit_N2.md Stage 1. HINTS.md was not opened. No network. One core. Status labels: everything below is PROPOSED (one author, not rederived); the computations are EXACT-FINITE.

**Notation.** As in packet_round6, plus:
- S(x) = {ε : x·ε > √2‖x‖} is the strict tail set.
- An *equality vector* is one with N ≥ 3 and |S(x)| = 2^(N−3).
- φ_ε(x) = x·ε − √2‖x‖.
- For a tail set P: D_P = {x : φ_ε(x) > 0 for all ε ∈ P}.
- F_pq = {ε : ε_p = ε_q = +}.
- For any pair p, q with x_p, x_q ≥ 0: h_pq = √2‖x‖ − x_p − x_q, and c₀^pq = Pr(|R_pq| ≤ h_pq), where R_pq is the signed sum of the other coordinates.

## 1. What is proved (PROPOSED; uses C-FINAL and the identity C-0013 only)

**L1 (cone).** Let a be an equality vector with P = S(a). Then D_P is an open convex cone containing a, and S(x) = P for every x ∈ D_P.
*Proof.* Each φ_ε is continuous, concave (‖·‖ is convex) and positively homogeneous. So {φ_ε > 0} is an open convex cone, and so is the finite intersection D_P. For x ∈ D_P we have S(x) ⊇ P, and C-FINAL gives |S(x)| ≤ 2^(N−3) = |P|. ∎

**L2 (pair identity).** Let x be an equality vector and p, q a pair with x_p, x_q ≥ 0. Then c₀^pq(x) = 0 ⇔ S(x) ⊆ F_pq.
*Proof.* Cauchy–Schwarz gives h_pq ≥ 0, so the derivation of C-0013 applies to any pair:
8·tail = 1 − c₀^pq + 8·2^(−N)·|S(x) \ F_pq|.
The (++) term is reflected using h_pq ≥ 0. The other three sign classes of (ε_p, ε_q) count exactly the tail patterns outside F_pq. With tail = 1/8 the identity reads c₀^pq = 8·2^(−N)·|S \ F_pq|. ∎

**L3 (component transfer).** Let a be a sorted, positive equality vector with N ≥ 4 and P = S(a). Suppose some x ∈ D_P has c₀^pq(x) = 0 for some pair p, q, after flipping signs so that x_p, x_q ≥ 0 (with signs σ_p, σ_q). Then c₀(a) = 0 for the top pair (1, 2).
*Proof.*
1. By L1 and L2 at x, P ⊆ {ε_p = σ_p, ε_q = σ_q}.
2. *Up-set.* If ε ∈ P and ε_k = −, then raising ε_k to + adds 2a_k > 0, so the new pattern is in P. Hence σ_p = σ_q = +.
3. *Shifting.* If i < j, ε ∈ P, ε_i = − and ε_j = +, then swapping the two values adds 2(a_i − a_j) ≥ 0, so the swapped pattern is in P.
4. *Case 1 ∉ {p, q}.* An ε ∈ P with ε₁ = − swaps (1, p) into a pattern of P with ε_p = −, which is impossible. So P ⊆ {ε₁ = ε_p = ε_q = +}. Both sets have 2^(N−3) elements, so they are equal. If also 2 ∉ {p, q}, the same swap argument gives P ⊆ {ε₂ = +}. That contradicts P = {ε₁ = ε_p = ε_q = +} when N ≥ 4. So 2 ∈ {p, q}.
5. *Case 1 ∈ {p, q} and 2 ∉ {p, q}.* Swapping (2, q) gives P ⊆ {ε₂ = +}.
6. In every case P ⊆ F₁₂, and L2 at a gives c₀(a) = 0. ∎

**Corollary 4 (reduction).** Assume Conjecture E for vectors with ≤ N−1 nonzero coordinates. Let a be a counterexample to E3′: an equality vector with c₀ > 0. Put P = S(a). Then D_P is an open convex cone of equality vectors with the following properties.
- (i) c₀^pq(x) > 0 for every x ∈ D_P and every pair (L3).
- (ii) D_P contains no point at which "tail = 1/8 ⇒ c₀ = 0" is already proved: n ≥ 3, or v ≥ 10, or n = 0 with v ≤ 1/4 (equality_analysis §3–4), or Corollary C / Theorem A of equality_E3 (conditional on IH). Such a point would have c₀ = 0, and L3 would then give c₀(a) = 0.
- (iii) D_P misses every hyperplane {x_k = 0}. At such a point x, flipping ε_k preserves S(x) = P, so x is an equality vector with N−1 nonzero coordinates. IH gives c₀(x) = 0, and then L3 applies.
- (iv) *(flip)* P is not invariant under ε ↦ ε with ε_k negated, for any k. If it were, the reflection a′ of a in x_k = 0 would lie in D_P, the midpoint (a + a′)/2 would lie in D_P ∩ {x_k = 0}, and (iii) would be contradicted.
- (v) *(swap)* If P is invariant under exchanging coordinates i and j, then D_P contains a point with x_i = x_j (same averaging argument).

So **E3′ (and with it all of Conjecture E) is equivalent, under IH, to: for every equality vector a, the convex cone D_{S(a)} meets {c₀ = 0} ∪ (any proved strictness region)**. Equivalently: every tail set P with |P| = 2^(N−3) and D_P ≠ ∅ satisfies P ⊆ F_pq for some pair.

**L5 (ray monotonicity).** Let x_p, x_q ≥ 0 and suppose the other coordinates are not all zero. Put x_t = x + t(e_p + e_q). For t > 0, φ_ε(x_t) is strictly increasing in t if ε ∈ F_pq and strictly decreasing otherwise.
*Proof.* The derivative is (ε_p + ε_q) − √2(x_p + x_q + 2t)/‖x_t‖. Cauchy–Schwarz, strict because the other coordinates are nonzero, gives 0 < √2(x_p + x_q + 2t)/‖x_t‖ < 2. ∎

*Consequences for a counterexample, (p, q) = (1, 2).*
- The ray x_t leaves D_P at a finite t*. As t → ∞, a pattern ε ∈ P \ F₁₂ has φ_ε(x_t)/‖x_t‖ → (ε₁ + ε₂)/√2 − √2 < 0.
- The unnormalised window h_t = (d² + 2Q)/(√2‖x_t‖ + x₁ + x₂ + 2t) is strictly decreasing, while the residual is unchanged. So n(x_t) is non-decreasing.
- By 4(ii), n(x_t) ≤ 2 on [0, t*).
- Therefore the ray must exit, through a pattern of P \ F₁₂ reaching the boundary, before the third residual entry exceeds h_t.

## 2. Negative findings (EXACT-FINITE)

**(a) Openness alone cannot finish.** Every condition defining a counterexample is open: tail = 1/8 (by O1), c₀ > 0 (by L2 and L3 it is a property of P), a₃ > h, and "every L_E = 0, p_E = 1/8". So genericity removes coincidences but cannot by itself produce a contradiction.

Genericity would close E3′ if G (the vectors where Theorem A's criterion fails) lay inside a tie set. A nearby generic vector would then satisfy Theorem A's criterion and have tail < 1/8, which contradicts local constancy of the tail. **That hope is false.**
- All 701 G-vectors with N = 6, M ≤ 20 have ties a₂ = a₃ = a₄ (or a₃ = a₄). My count, 701, reproduces the first worker's.
- Perturbing them (×1000 ± 20) leaves them in G for 1799 of 1980 vectors with all entries distinct (M = 12), and for 2702 of 2960 (M = 16).

So G has non-empty interior.

**(b) Other heads do not help.** The stopping lemma's proof works for any head {1, 2, k} with a₁ + a₂ + a_k ≥ √2, with the other residual entries exposed in decreasing order. The c₀ in the defect identity is unchanged, because the window √2 − a₁ − a₂ does not depend on k. I re-checked steps 1–5 of audit_N2 for this case: a_k > u_k, t_I ≥ 2a_k − u_k > u_k, y − u ≤ a_m, s ≥ y(y − u), and σ + (first exposed) ≤ 2.

Theorem A's criterion with head {1, 2, k}, k ≥ 4, rescued **0** of the 1799 generic perturbed G-vectors (N = 6) and **0** of 268 (N = 7).

## 3. Tests (all exact integer arithmetic; logged in logs/runs.jsonl via src.runlog)

- **src/r6G_cone.py** (sha256 12e1edee…), seeds 20261221 and 7, 6000 random vectors each plus 13 fixed ones (N = 4..9, including the G examples [91,55,55,55,41,9] and [20,20,20,19,13,8]). Output files: logs/r6G_cone_s20261221.out (24ebca26…) and logs/r6G_cone_s7.out (36221194…).
  - Instances: 12,026. Equality vectors: 2,568.
  - O1: no boundary patterns.
  - L2/L3: c₀ = 0 ⇔ P ⊆ F₁₂ ⇔ P is a pair-split set.
  - L5: 14.2M exact ray steps.
  - Flip test 4(iv)/(iii): 4,831 cases. Swap test (v): 11,979. Convexity L1: 7,641 combinations.
  - **0 violations. 0 equality vectors with c₀ > 0.**
  - Weakness: only 11 distinct equality tail sets occurred.
- **src/r6G_heads.py** (9fef8801…), exhaustive:
  - (5, 24): 76,274 vectors with c₀ > 0 and a₃ > h; G = 0.
  - (6, 20): 152,977; G = 701.
  - (7, 12): 21,450; G = 40.
  - No G-vector at these sizes has distinct entries. Alternative heads rescue none of them.
- **src/r6G_pert.py and src/r6G_pert2.py:** the perturbation runs in §2. Output hashes: logs/r6G_pert_6_12.out 86ab67af…, logs/r6G_pert_6_16.out f3981bfb…, logs/r6G_pert2_6_12.out d9b5fca6…, logs/r6G_pert2_7_11.out c2c6c21c….

## 4. Exact remaining gap

**(E3‴)** Let a be any sorted positive vector with N ≥ 5, 1 ≤ n ≤ 2, v < 10, c₀ > 0 and tail = 1/8 (generic), with P = S(a). Show that the open convex cone D_P contains a point x with n(x) ≥ 3, or v(x) ≥ 10, or one satisfying Theorem A's criterion.

Natural first try, not completed: compare the exit time t* of the ray in L5 with the first t at which h_t < a₅. The test: on equality vectors with c₀ = 0, measure how far rays and segments extend inside D_P (no c₀ > 0 equality vector is available, so this can only probe the geometry).

**Worst example.** [11988, 11016, 10996, 10984, 6987, 4011] (a perturbation of [12,11,11,11,7,4]). It lies in G, has distinct entries, and no head rescues it. Exact count: |S| = 7 < 8 = 2^(N−3), i.e. tail 7/64, but no proof covers it. All 1,799 generic perturbed N = 6 G-vectors have |S| = 7; all 268 N = 7 ones have |S| = 12 < 16 (src/r6G_tailchk.py d4468d4e…, logs/r6G_tailchk_6_12.out 59d881fb…, logs/r6G_tailchk_7_11.out 9d4b831c…).

**Falsification test.** Search for an equality vector with c₀ > 0 by hill-climbing |S(x)| over the G interior. `python3 -m src.r6G_cone SEED COUNT` flags any such vector as "COUNTEREXAMPLE CANDIDATE".

**Not checked.**
- No independent rederivation.
- N ≥ 8 (heads run).
- E2′ was not considered.

**Deviations.**
- r6G_heads.py was edited between its first and second runs (distinct-entry counters added). The unlogged exploratory runs (6 8), (6 12) and (7 12) preceded the logged ones.
- This memo runs longer than one page because it contains full proofs.
