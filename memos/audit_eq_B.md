# Audit EB (round 6, Group B: B1–B8, O1, O2)

## Stage 1 (blind)

Files read before freezing: CLAUDE.md, TARGET.md, memos/packet_round6.md (whole), memos/audit_N2.md down to the line before "**FROZEN**", plus src/runlog.py lines 1–40 (usage only). I opened nothing else. HINTS.md was not opened.

Notation as in packet Part 2. Region: N ≥ 4, σ₃ ≥ √2, u = σ₃ − √2 ∈ [0, a₃), h = a₃ − u > 0. R = a₃ε₃ + Y. Head pattern I is the set of head indices with sign −1, so the head sum is σ₃ − 2A_I, and σ₃ − 2A_I + Y > √2 ⇔ Y > t_I. Also t_I ≥ 2a₃ − u > u ≥ 0 for I ≠ ∅, and t_∅ = −u.
Stopping fact (rederived): if ε₄ = −1 then y = −a₄ < 0 ≤ u, so no stop at m = 4. So m = 4 forces y = a₄. For m > 4 the previous prefix is < u. Hence u ≤ y ≤ u + a_m ≤ u + a₄, and y ≥ 0.

**B1. PROVED-BLIND.** Y is symmetric and independent of ε₃, so c₀ = Pr(|a₃ + Y| ≤ h) = Pr(−2a₃ + u ≤ Y ≤ −u) = Pr(u ≤ Y ≤ 2a₃ − u). The last step flips Y → −Y. The interval is nonempty since u < a₃.

**B2. PROVED-BLIND.** 8·tail = Σ_I Pr(Y > t_I). Row ∅: Pr(Y > −u) = Pr(Y < u) = 1 − Pr(Y ≥ u), which is exact with atoms. Row {3}: Pr(Y ≥ u) − Pr(Y > 2a₃ − u) = c₀ by B1, since u ≤ 2a₃ − u. Hence 1 − 8·tail = c₀ − S₆, where S₆ counts the six rows {1}, {2}, {1,2}, {1,3}, {2,3}, {1,2,3}. Those are all rows except ∅ and {3}.
- *Containment.* {Y ≥ u} and every {Y > t_I} with I ≠ ∅ (since t_I > u) force the full prefix y_N = Y ≥ u. So a stop occurs.
- *Disjointness.* Stopping events are first-passage prefixes. Two distinct ones are incompatible, because one cannot be a proper prefix of the other.
- *Paths that never stop.* These have Y < u and contribute to none of the quantities.
- *Decomposition.* On E we have Y = y + Y′, with Y′ independent of E and symmetric. So c₀ − S₆ = Σ_E Pr(E)·β_E, where β_E = Pr(Y′ ≥ u − y) − Σ_{I≠∅} Pr(Y′ > t_I − y).
- *Expanding p_E.* Expand over the head signs of c_E. The head sum is σ₃ − 2A_I − (3 − 2|I|)y, so c_E·ε > θ_E ⇔ Y′ > τ_I = t_I + y − 2|I|y. This gives τ_∅ = y − u and τ_I = t_I − y for |I| = 1. For |I| ≥ 2, τ_I ≤ t_I − y because y ≥ 0.
- *Per-event identity.* 8p_E = [1 − Pr(Y′ ≥ u − y)] + Σ_{I≠∅} Pr(Y′ > t_I − y) + L_E, i.e. β_E = (1 − 8p_E) + L_E.
- *Signs of the terms.* L_E ≥ 0 trivially. 1 − 8p_E ≥ 0 by C-FINAL applied to c_E: θ_E ≥ √2‖c_E‖ makes {c_E·ε > θ_E} ⊆ {c_E·ε > √2‖c_E‖}, and the latter has probability ≤ 1/8. If c_E = 0 then p_E = Pr(0 > θ_E) = 0, since θ_E > 0. C-FINAL is used only here, and it really needs θ_E ≥ √2‖c_E‖.
- *Conclusion.* Every Pr(E) > 0 and both bracket terms are ≥ 0, so tail = 1/8 ⇔ every event has p_E = 1/8 and L_E = 0. If there are no events (u > Σ_{i≥4}aᵢ), both sides are 0, the condition is vacuous, and tail = 1/8.

**B3. PROVED-BLIND.** θ_E − (a₁−y) − (a₂−y) = √2 − a₁ − a₂ = h. The central mass for this pair is Pr(|(a₃−y)ε₃ + Y′| ≤ h). By the same symmetry steps as in B1 it equals Pr(u − y ≤ Y′ ≤ 2a₃ − u − y) = c₀(E). Also {u ≤ Y ≤ 2a₃−u} ⊆ {Y ≥ u} = ⊔ E, so c₀ = Σ_E Pr(E)c₀(E). The pair need not be the top pair of |c_E|; B3 is about this pair only.

**B4. PROVED-BLIND.**
1. Set θ₀ = √2‖b‖ ≤ θ. Then {b·ε > θ} ⊆ {b·ε > θ₀}. With C-FINAL this gives 1/8 ≤ Pr(b·ε > θ₀) ≤ 1/8.
2. So the two events coincide up to null sets, and on the finite cube that means exactly. E then gives C_b(θ₀) = 0.
3. Suppose C_b(θ) > 0. Then some signing z of the non-top coordinates has |z| ≤ θ − p₁ − p₂. It also has |z| > θ₀ − p₁ − p₂, since C_b(θ₀) = 0.
4. Flip all non-top signs to get z ≥ 0, and sign the top pair as sign(b_{i₁}), sign(b_{i₂}). This gives b·ε = p₁ + p₂ + z ∈ (θ₀, θ], a pattern in {> θ₀} \ {> θ}. Contradiction.

Note: monotonicity alone points the wrong way (C_b(θ) ≥ C_b(θ₀)), and that is why step 3 is needed. The four-tail identity at θ is valid: θ ≥ √2‖b‖ ≥ √2·√(p₁²+p₂²) ≥ p₁ + p₂. The proof does not need it, though. Ties: C_b depends only on the multiset of |b_i| outside one top pair, so the choice among tied coordinates is immaterial.

**B5. PROVED-BLIND (conditional on E for ≤ N−1 nonzero coordinates).**
- *Main claim.* Let E have C_{c_E}(θ_E) > 0, and suppose tail = 1/8. B2 gives p_E = 1/8. So c_E ≠ 0, and c_E has ≤ N − 1 nonzero coordinates.
- *Hypothesis E applies to c_E.* E is invariant under sign flips of coordinates, and Pr and C are built from |c_i| and symmetric signs. Negative entries a₃ − y < 0 are therefore harmless. It is also invariant under adding or deleting zero coordinates: a zero in Z changes nothing, and if c_E has fewer than 2 nonzero entries then Pr(c·ε > √2‖c‖) = 0 ≠ 1/8, so E holds vacuously.
- *Contradiction.* B4 with b = c_E and θ = θ_E ≥ √2‖c_E‖ gives C_{c_E}(θ_E) = 0, a contradiction. So tail ≠ 1/8, and tail < 1/8 by C-FINAL.
- *"In particular" claim.* a₂ − y ≥ max(|a₃−y|, a_{m+1}) (with a_{N+1} := 0) gives a₁ − y ≥ a₂ − y ≥ 0, and these are the top two absolute values of c_E. By B3, C_{c_E}(θ_E) = c₀(E) > 0.

**B6. PROVED-BLIND (same condition).**
- *Main claim.* c₀ > 0 together with B3 gives an event with c₀(E) > 0. From y ≤ u + a₄:
  - a₂ − y ≥ a₂ − u − a₄ ≥ a₄ ≥ a_{m+1};
  - a₂ − y ≥ a₃ − y;
  - 2y ≤ 2u + 2a₄ < a₂ + a₃, using a₂ ≥ u + 2a₄ and a₃ > u. Hence a₂ − y > y − a₃.

  B5 applies.
- *At u = 0.* Greedy signing (always oppose the current partial sum) gives |Σ_{i≥5} aᵢεᵢ| ≤ a₅ ≤ a₄.
  - Take the event E₊ = {ε₄ = +1}, with m = 4 and y = a₄. There is a Y′ with |Y′| ≤ a₄ ≤ 2a₃ − a₄, so c₀(E₊) > 0. That also gives c₀ > 0 automatically.
  - The condition of B5 for E₊ reads a₂ − a₄ ≥ max(a₃ − a₄, a₅), i.e. a₂ − a₄ ≥ a₅.
  - N = 4: a₅ := 0, so it always holds.

**B7. PROVED-BLIND.**
- *Central mass.* N = 3, so Y ≡ 0. a₁ + a₂ < √2 (Cauchy–Schwarz plus a₃ > 0), so u < a₃. Hence c₀ = Pr(|a₃ε₃| ≤ a₃ − u) = [u ≤ 0] = [u = 0].
- *Tail.* Only the all-plus pattern can exceed √2:
  - one minus sign gives ≤ a₁ + a₂ − a₃ < √2;
  - two or more minus signs give ≤ a₁ ≤ 1.

  The all-plus pattern exceeds √2 iff u > 0. So u = 0 ⇒ tail = 0, and u > 0 ⇒ tail = 1/8.

**B8. PROVED-BLIND.** Y = a₄ε₄. c₀ = ½[u ≤ a₄ ≤ 2a₃ − u] + ½[u ≤ −a₄] = ½[u ≤ a₄], since a₄ ≤ a₃ < 2a₃ − u and −a₄ < 0 ≤ u. Rows:
- ∅: Pr(a₄ε₄ > −u) = ½ + ½[a₄ < u].
- I ≠ ∅: t_I ≥ 2a₃ − u > a₃ ≥ a₄, so the row is 0.

So u ≤ a₄ gives 8·tail = ½, i.e. tail = 1/16, and u > a₄ gives tail = 1/8. Both boundaries are included in the first case:
- u = a₄: the atom is counted in c₀ and the strict row excludes it;
- u = 0.

**O1. PROVED-BLIND.**
1. *Setup.* tail = 1/8 forces a ≠ 0. Suppose a·ε* = √2‖a‖ and let f(x) = x·ε* − √2‖x‖. This is C¹ near a, with ∇f(a) = ε* − √2a/‖a‖.
2. *The gradient is nonzero.* ∇f(a) = 0 would need |a_i| = ‖a‖/√2 for every i, so ‖a‖² = n‖a‖²/2, i.e. n = 2. This is exactly where ≥ 3 coordinates is needed. A zero coordinate a_i also makes ∇f ≠ 0, through ε*_i = ±1.
3. *Perturb.* Take δ = ∇f(a). Then f(a + tδ) > 0 for small t > 0, and the finitely many strict patterns stay strict. So Pr((a+tδ)·ε > √2‖a+tδ‖) ≥ 1/8 + 2^{−n}, which contradicts C-FINAL.
4. *Consequences.* At an equality vector every pattern satisfies a·ε ≠ √2‖a‖, and these finitely many strict inequalities persist nearby. So the tail set is locally constant and the equality set is open (in ℝⁿ∖{0}, n fixed). If a central pattern had |R| = h, flip the residual signs so that R = +h and put ε₁ = ε₂ = +1. That pattern has sum a₁ + a₂ + h = √2, a boundary pattern, so it is excluded.

**O2. PROVED-BLIND.**
1. *Separation.* conv B′ is a compact polytope (empty if B′ = ∅). If √2a ∉ conv B′, strict separation gives δ with δ·(ε − √2a) > 0 for all ε ∈ B′.
2. *Perturbation.* f_ε(x) = x·ε − √2‖x‖ has ∇f_ε(a) = ε − √2a at ‖a‖ = 1. So every ε ∈ B′ becomes strict at a + tδ for small t > 0, and strict patterns stay strict.
3. *Conclusion.* C-FINAL gives tail(a) + |B′|2^{−N} ≤ 1/8. Taking B′ = B(a) gives the inclusive form.
4. *Examples (exact).*

| Vector | Threshold | Strict tail | B | Inclusive tail | √2a vs conv B |
|---|---|---|---|---|---|
| (4,1,1) | 6 | 0 | {+++} | 1/8 | (4,1,1)/3 ≠ (1,1,1), not in the hull (consistent) |
| (1,1) | 2 | 0 | {++} | 1/4 | √2a = (1,1) ∈ B |
| (2,1,1,1,1) | 4 | 1/32 | 4 patterns (+, one minus among the 1's) | 5/32 | their average is (1,½,½,½,½) = √2a, in the hull |
| eight equal weights | sign sum > 4 | 9/256 | 28 patterns (sign sum 4) | 37/256 | their average is ½·1 = √2a, in the hull |

### Exact tests (src/r6EB_check.py, sha256 e7d31d00…2d9f; one core)

All comparisons are of the form n vs √(2Q) with n an integer, decided by n > 0 and n² vs 2Q. Fractions are used throughout.

- **B1–B3.** `python3 -m src.runlog --range "B1-B3: ..." --seed 1 -- python3 -m src.r6EB_check b123 1 2000`, 23:10:20Z.
  - Vectors: 300 special in-region vectors and 455 random ones (N = 4..12). The special vectors include [11,11,11,10,8,4], [91,55,55,55,41,9], (15,15,5,2), (313,217,104,32,32), (7,7,3,3,3,1), (5,5,5,1)-type, ties [2,2,2,2], and every (K1,K2,1^k) with K ≤ 12, k ≤ 8, in the region with a₃ ≥ h.
  - Events: 2001 stopping events, 225 equality vectors, 530 with c₀ > 0, 654 events with a tie at the top pair.
  - Checks: B1, both forms of B2 (c₀ − S₆, and the event sum, each with per-event bracket = (1−8p_E) + L_E), the B2 iff, B3 (window, c₀(E) = pair central mass, Σ), the facts 0 ≤ y−u ≤ a_m, θ_E > 0, 2‖c_E‖² ≤ θ_E² and nnz ≤ N−1, and 8p_E ≤ 1. Everything passed.
  - Consistency of the B5/B6 conclusions: whenever some C_{c_E}(θ_E) > 0 (527 vectors) or the B6 hypothesis held (258 vectors), the tail was < 1/8. In 3 vectors c₀ > 0 but no event had C > 0 (B5 is only sufficient). Every equality vector had c₀ = 0 and no boundary pattern (O1).
  - An earlier logged run of the same command at 23:10:11Z aborted on B1. The cause was a comparator bug in *my* code (≥ instead of ≤ against r in c₀); I fixed it before the passing run.
- **B7/B8.** `... -- python3 -m src.r6EB_check b78`, 23:10:27Z.
  - N = 3, entries ≤ 40: 9877 in-region vectors, 19 with u = 0; c₀ > 0 ⇔ u = 0 ⇔ tail = 0, otherwise tail = 1/8.
  - N = 4, entries ≤ 25: 19662 in-region vectors, 9964 with u ≤ a₄ (tail = 1/16) and 50 exactly at u = a₄.
  - Passed.
- **O2 (and O1).** `... --seed 2 -- python3 -m src.r6EB_check o2 2 20000`, 23:10:31Z.
  - 20000 random vectors, N = 2..12, entries ≤ 4. 2220 had boundary patterns, and 1329 had inclusive tail > 1/8. All 1329 were placed in conv B by exact phase-1 simplex (Bland's rule, Fractions) on Σλ_ε·rε = 2a, Σλ = 1.
  - 0 failures, and no N ≥ 3 vector with strict tail = 1/8 and a boundary pattern.
  - The LP also reproduced the 4 examples above, including the negative (4,1,1).

**Stage 1 frozen** at `date -u` = Mon Dec 21 23:11:32 UTC 2026. sha256 of the Stage 1 text (bytes 1–11539 of this file) = 9e3690f5aa79dbfa398d9b4f3eb6bf75832fe6161525d93347a2b2c2179fdf07. Everything below was written afterwards.

## Stage 2
Read after the freeze: memos/equality_E3.md, memos/director_inclusive.md, and the tails of logs/r6P_exh_*.out.

### (a) Line-by-line comparison

| Stmt | Worker / director | Verdict | first_disputed_step |
|---|---|---|---|
| B1 | L1 | agree | null |
| B2 | L2 | agree. Two cases are left implicit: c_E = 0 (p_E = 0 because θ_E > 0) and paths that never stop; both are harmless. | null |
| B3 | L3 | agree | null |
| B4 | Lemma T | differs-but-correct (see below) | null |
| B5 | Theorem A | agree; slightly compressed (see below) | null |
| B6 | Corollary C | differs-but-correct (see below) | null |
| B7 | N = 3 | agree | null |
| B8 | N = 4 | agree | null |
| O1 | director | differs-but-correct (see below) | null |
| O2 | director | agree (same separation and perturbation) | null |

- **B4.** The worker uses the four-tail identity at θ₀ and at θ, getting ΣT(θ₀) = 0 and then C_b(θ) = ΣT(θ) ≤ ΣT(θ₀) = 0. Each T_j is non-increasing in θ, and the identity is valid since θ ≥ θ₀ ≥ p₁ + p₂. My proof is a direct pattern argument instead.
- **B5.** In "Otherwise Lemma T gives p_E < 1/8", Lemma T is used in contrapositive form, together with C-FINAL. The case of ≤ 2 nonzero coordinates is handled correctly: |c₁| + |c₂| ≤ √2‖c‖. Negative entries of c_E are not discussed explicitly; E is sign-invariant, so this is harmless.
- **B6.** The worker proves the stronger statement that *every* event is top-pair: y − a₃ ≤ u + a₄ − a₃ < a₄ ≤ a₂ − y. That is correct. I used only the one event needed.
- **O1.** The director takes w = ε, so g′(0) = N − 2 > 0. This is cleaner than my gradient-nonzero argument and equivalent to it.
- **Extra claim (outside my list).** The worker states "E holds for every vector with ≤ 3 nonzero coordinates". I checked it: it follows from B7 together with tail = 0 for ≤ 2 coordinates. It makes B5 unconditional at N = 4, consistent with B8.

### (b) C-0080(i) re-run

Command: `python3 -m src.runlog --range "C-0080(i) rerun ..." -- python3 -m src.r6EB_check exh N M`. Outputs are in logs/r6EB_exh_N_M.out. Every in-region vector with c₀ > 0 had tail < 1/8, and every one with c₀ = 0 had tail exactly 1/8 (bad = [] in every run).

| (N, M) | in-region | c₀ > 0 | c₀ = 0 | max tail with c₀ > 0 |
|---|---|---|---|---|
| (4, 40) | 118467 | 56808 | 61659 | 1/16 at [40,40,40,40] |
| (5, 22) | 63983 | 51043 | 12940 | 3/32 at [22,22,22,19,19] |
| (6, 14) | 23662 | 22811 | 851 | 7/64 at [14,14,14,13,9,6] |
| (7, 11) | 13056 | 12896 | 160 | 15/128 at [11,11,11,4,1,1,1] |
| (4, 60) | 571751 | 265366 | 306385 | 1/16 at [60,60,60,60] |
| (5, 30) | 271847 | 216380 | 55467 | 3/32 at [30,30,30,25,25] |
| (7, 14) | 54833 | 54284 | 549 | 15/128 at [14,14,14,5,1,1,1] |

The ranges (4,60), (5,30) and (7,14) are the worker's. On those, all counts and maxima agree exactly with logs/r6P_exh_4_60, r6P_exh_5_30 and r6P_exh_7_14. On my smaller ranges the maxima are again 1/8 − 2^{−N}. (6,20) and (8,11) were not re-run.

### (c) "The exact gap"

The description is accurate as far as it goes. By L2/B2, on G (c₀ > 0, every event with C_{c_E}(θ_E) = 0), E3 is exactly the existence of one event with p_E < 1/8 or L_E > 0, and nothing in L1–L3 or Theorem A addresses it.

It is incomplete as a statement of what remains open. Theorem A and Corollary C are also CONDITIONAL on E for every vector with ≤ N − 1 nonzero coordinates, and that includes E2 (n = 0) and the G-part at smaller N. So the open set is G together with that induction hypothesis, not G alone. Only N = 4 is unconditional, and there G is empty.

Deviation: one aborted B1 run at 23:10:11Z, caused by my own comparator bug and fixed before the passing run (see Stage 1). There is no claims.jsonl entry; that file was not opened.
