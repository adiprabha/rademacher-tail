# Packet, round 6: equality cases (director, 2026-12-21)

Notation. Sorted nonnegative unit vector a₁ ≥ a₂ ≥ … ≥ a_N > 0, h = √2 − a₁ − a₂, residual R = Σ_{i≥3} aᵢεᵢ, d = a₁ − a₂. Central mass c₀ = Pr(|R| ≤ h) (closed). Far tails T₂ = Pr(|R| > √2 − d), T₃ = Pr(|R| > √2 + d), T₄ = Pr(|R| > 2√2 − h) (strict).

Known and usable (registry ids):
- Identity (C-0013): 8·Pr(Σ aᵢεᵢ > √2) = 1 − c₀ + T₂ + T₃ + T₄. So the target is c₀ ≥ T₂ + T₃ + T₄ ("(9)"), and the tail equals 1/8 iff c₀ = T₂ + T₃ + T₄.
- The theorem (C-FINAL): Pr(Σ aᵢεᵢ > √2‖a‖) ≤ 1/8 for every real vector. It may now be used as a known result, for any vector.
- The stopping lemma and its proof (C-0071; memos/audit_N2.md, Stage 1): for a₁ + a₂ + a₃ ≥ √2, N ≥ 4.

Conjecture E (registry C-0057): the tail equals 1/8 if and only if c₀ = 0.

Split used in this round:
- (E1) c₀ = 0 ⇒ tail = 1/8.
- (E2) n = 0 (every aᵢ ≤ h for i ≥ 3; N ≥ 3 or N = 2): c₀ > 0 always, and the claim is tail < 1/8 strictly.
- (E3) a₃ ≥ h and c₀ > 0 ⇒ tail < 1/8 strictly.

---

# Part 2 (added 23:05Z): statements for the round-6 reviewers. Statements only; no proofs here.

Common notation. a₁ ≥ … ≥ a_N > 0, Σaᵢ² = 1, h = √2 − a₁ − a₂, d = a₁ − a₂, R = Σ_{i≥3} aᵢεᵢ, s = Σ_{i≥3} aᵢ, Q = Σ_{i≥3} aᵢ². Big entries: B = {i ≥ 3 : aᵢ > h}, n = |B|, values b_l. Small entries: the other residual entries (aᵢ ≤ h; aᵢ = h counts as small), σ = their sum, W = their sum of squares, v = W/h². c₀ = Pr(|R| ≤ h); T₂ = Pr(|R| > √2 − d), T₃ = Pr(|R| > √2 + d), T₄ = Pr(|R| > √2 + a₁ + a₂); ΣT = T₂ + T₃ + T₄. "tail" = Pr(Σaᵢεᵢ > √2). Known (C-0013): 8·tail = 1 − c₀ + ΣT.

## Group A (reviewer EA)

- **A1 (path lemma).** Let Z be the value of some signing of the big entries. If |Z| ≤ σ + h, then some signing of all residual entries (extending it) has |R| ≤ h.
- **A2.** Some signing of the big entries has |Z| ≤ h·(n mod 2) + Σ_l (b_l − h).
- **A3 (empty centre ⇒ equality, direct).** If h > 0 and c₀ = 0, then s < Q/h ≤ √2 − d; hence T₂ = T₃ = T₄ = 0 and tail = 1/8 exactly. (To be proved without the theorem C-FINAL and without any computer-assisted input.)
- **A4 (short vectors).** h ≥ 0 always, with h = 0 iff N = 2 and a₁ = a₂. For N ≤ 2 (and for h = 0): c₀ = 1 and tail = 0. For N = 3: tail ∈ {0, 1/8}, and tail = 1/8 iff c₀ = 0 iff a₁ + a₂ + a₃ > √2.
- **A5 (granularity).** For N ≥ 3, c₀ and each T_j are integer multiples of 2^(3−N); hence 1/8 − tail is an integer multiple of 2^(−N), and c₀ > 0 implies c₀ ≥ 2^(3−N).
- **A6 (strictness where Theorem 3 applies).** Let h > 0 and (n ≥ 3 or v ≥ 10). Then ΣT ≤ κ·c₀ for some κ < 1 (κ may depend on n; κ ≤ 0.869 when v ≥ 10). Consequently, in this region, tail = 1/8 iff c₀ = 0. Allowed inputs: the lemma statements T1–T10 of memos/packet_round5.md (each proved blind twice), and the passage from the original units to that packet's Setup T (divide by h), which you must rederive.
- **A7 (n = 0).** If n = 0 and N ≥ 3, then c₀ > 0; moreover c₀ ≥ 1/(1 + 2v). (Allowed input for the second part: T1–T3 of packet_round5.)
- **A8.** If n = 0, N ≥ 3 and v ≤ 1/4, then tail < 1/8 strictly.
- **A9.** For integers A ≥ 1 the vector (A, A, 1^(2A+1)) (normalised) has n = 0, ΣT = 0 and 8·tail = 1 − Pr(|S_{2A+1}| = 1), S_m a sum of m signs. Hence sup of the tail over n = 0 vectors is 1/8 and no uniform margin below 1/8 exists on n = 0.
- **A10 (reduction).** Conjecture E (tail = 1/8 ⇔ c₀ = 0, all N, all unit vectors) holds provided:
  (E2′) for every unit vector with N ≥ 4, n = 0 and 1/4 < v < 10: c₀ > ΣT;
  (E3′) for every unit vector with N ≥ 4, n ∈ {1, 2}, v < 10 and c₀ > 0: c₀ > ΣT.
  (Allowed: A1–A8.) Check that every vector is assigned to exactly the cases claimed, including a₃ = h, v = 1/4, v = 10, N ≤ 3, h = 0.

## Group B (reviewer EB)

Region: N ≥ 4 unless stated, σ₃ := a₁ + a₂ + a₃ ≥ √2, u := σ₃ − √2 (so h = a₃ − u). Y = Σ_{i≥4} aᵢεᵢ. For I ⊆ {1,2,3}: A_I = Σ_{i∈I} aᵢ, t_I = 2A_I − u. S₆ = Σ_{I ∉ {∅,{3}}} Pr(Y > t_I). Stopping events: expose ε₄, ε₅, … in order; stop at the first m ≥ 4 with prefix y = Σ_{4≤i≤m} aᵢεᵢ ≥ u; an event E is a sign prefix (ε₄..ε_m) at which this first happens. For an event E: Y′ = Σ_{i>m} aᵢεᵢ; c_E = (a₁−y, a₂−y, a₃−y, a_{m+1}, …, a_N); θ_E = √2 − 2y; p_E = Pr(c_E·ε > θ_E); τ_I = t_I − y − 2(|I|−1)y; L_E = Σ_{|I|≥2} Pr(τ_I < Y′ ≤ t_I − y); c₀(E) = Pr(u − y ≤ Y′ ≤ 2a₃ − u − y). For a real vector b ≠ 0 with two largest absolute values p₁ ≥ p₂, a threshold θ ≥ √2‖b‖ and Z the signed sum of the other coordinates: C_b(θ) = Pr(|Z| ≤ θ − p₁ − p₂). "E for b" means: Pr(b·ε > √2‖b‖) = 1/8 ⇒ C_b(√2‖b‖) = 0. Known and usable: the theorem C-FINAL (tail ≤ 1/8 for every real vector); the identity C-0013 (valid at any threshold θ ≥ p₁ + p₂ with the obvious changes); the stopping lemma's facts (memos/audit_N2.md Stage 1): 0 ≤ u < a₃, θ_E > 0, √2‖c_E‖ ≤ θ_E, c_E has at most N − 1 nonzero coordinates.

- **B1.** c₀ = Pr(u ≤ Y ≤ 2a₃ − u).
- **B2 (defect identity).** 1 − 8·tail = c₀ − S₆ = Σ_E Pr(E)·[(1 − 8p_E) + L_E], with 1 − 8p_E ≥ 0 and L_E ≥ 0 for every event. Hence tail = 1/8 iff p_E = 1/8 and L_E = 0 for every stopping event.
- **B3.** For the pair (a₁−y, a₂−y) of c_E at threshold θ_E the window θ_E − (a₁−y) − (a₂−y) equals h, the corresponding central mass equals c₀(E), and c₀ = Σ_E Pr(E)·c₀(E).
- **B4 (threshold transfer).** Let b ≠ 0, θ ≥ √2‖b‖, Pr(b·ε > θ) = 1/8, and suppose E holds for b. Then C_b(θ) = 0.
- **B5 (conditional).** Assume E for every vector with at most N − 1 nonzero coordinates. If some stopping event has C_{c_E}(θ_E) > 0, then tail < 1/8. In particular this holds if some event with c₀(E) > 0 has a₂ − y ≥ max(|a₃ − y|, a_{m+1}).
- **B6 (conditional).** Under the same assumption: c₀ > 0 and a₂ ≥ u + 2a₄ imply tail < 1/8. At u = 0: c₀ > 0 holds automatically and a₂ − a₄ ≥ a₅ suffices.
- **B7 (N = 3).** In the region, c₀ > 0 iff u = 0, and then tail = 0.
- **B8 (N = 4).** In the region, c₀ > 0 iff u ≤ a₄, and then tail = 1/16.
- **O1 (director's remark; no boundary patterns at equality).** Let a be a real vector with at least 3 coordinates and Pr(a·ε > √2‖a‖) = 1/8. Then no sign vector ε has a·ε = √2‖a‖. Consequently the set of equality vectors is open, the set of sign vectors in the tail is locally constant on it, and at an equality vector with c₀ > 0 all central patterns satisfy |R| < h strictly. (Allowed: C-FINAL.)
- **O2 (director's remark; inclusive form).** For a real unit vector a let B(a) = {ε : a·ε = √2}. If √2·a ∉ conv B(a) (in particular if B(a) = ∅), then Pr(a·ε ≥ √2) ≤ 1/8. More generally, for any B′ ⊆ B(a) with √2·a ∉ conv B′: Pr(a·ε > √2) + |B′|·2^(−N) ≤ 1/8. Examples to check exactly: (4,1,1) (B is one pattern; inclusive tail 1/8); (1,1) (inclusive 1/4; √2a ∈ conv B); (2,1,1,1,1) (inclusive 5/32; in the hull); eight equal weights (37/256; in the hull). (Allowed: C-FINAL.)

---

# Part 3 (added 23:18Z): statements for reviewer EC (cone lemmas of the second pass). Statements only.

Notation. For x ∈ R^N and a sign vector ε: φ_ε(x) = x·ε − √2‖x‖; S(x) = {ε : φ_ε(x) > 0} (the tail set); an *equality vector* has |S(x)| = 2^(N−3). For a set P of sign vectors, D_P = {x : φ_ε(x) > 0 for all ε ∈ P}. For a pair p ≠ q: F_pq = {ε : ε_p = ε_q = +}; for x with x_p, x_q ≥ 0: h_pq = √2‖x‖ − x_p − x_q, Z_pq = Σ_{i∉{p,q}} x_iε_i, c₀^pq(x) = Pr(|Z_pq| ≤ h_pq). (For a sorted nonnegative vector, c₀ = c₀^12.) Known and usable: C-FINAL (|S(x)| ≤ 2^(N−3) for every x); the identity C-0013; statements O1, O2 of Part 2.

- **C1 (cone).** If a is an equality vector and P = S(a), then D_P is an open convex cone containing a, and S(x) = P for every x ∈ D_P.
- **C2 (pair identity).** Let x be an equality vector and p, q a pair with x_p, x_q ≥ 0. Then c₀^pq(x) = 0 ⇔ S(x) ⊆ F_pq.
- **C3 (transfer).** Let a be a sorted, strictly positive equality vector with N ≥ 4 and P = S(a). If some x ∈ D_P has c₀^pq(x) = 0 for some pair (after flipping signs of coordinates so that x_p, x_q ≥ 0), then c₀(a) = 0 for the top pair (1,2).
- **C4 (consequences; conditional).** Assume the equality criterion (tail = 1/8 ⇒ c₀ = 0 for the top pair) for all vectors with at most N−1 nonzero coordinates. Let a be a sorted positive equality vector with N nonzero coordinates and c₀(a) > 0, P = S(a). Then: (i) c₀^pq(x) > 0 for every x ∈ D_P and every pair; (iii) D_P misses every coordinate hyperplane {x_k = 0}; (iv) P is not invariant under negating coordinate k, for any k; (v) if P is invariant under exchanging coordinates i and j then D_P contains a point with x_i = x_j.
- **C5 (ray).** Let x_p, x_q ≥ 0 with the other coordinates not all zero, x_t = x + t(e_p + e_q), t > 0. Then φ_ε(x_t) is strictly increasing in t if ε ∈ F_pq and strictly decreasing otherwise. For a sorted positive x and (p,q) = (1,2), the window h_t = √2‖x_t‖ − (x_t)_1 − (x_t)_2 is strictly decreasing in t.
- **C6 (any head).** In the stopping lemma (memos/audit_N2.md Stage 1) and in the defect identity B2 of Part 2, the head {1,2,3} may be replaced by {1,2,k} for any k ≥ 3 with a₁ + a₂ + a_k ≥ √2, the remaining residual coordinates being exposed in decreasing order; the central mass c₀ in the identity is unchanged.
- **C7 (dual form; director's remark).** For a set P of sign vectors: D_P ≠ ∅ ⇔ dist(0, conv P) > √2. Hence C-FINAL is equivalent to: every set of more than 2^(N−3) sign vectors in {−1,1}^N has a convex combination of Euclidean norm at most √2.

---

# Part 4 (added 23:36Z): statement for reviewers XA and XB (strictness for n = 1 and n = 2). Statement only.

Notation of Part 2. **Theorem X.** Let a₁ ≥ … ≥ a_N > 0 be a unit vector with h > 0, n ∈ {1, 2} (exactly one or two residual coefficients strictly above h) and v < 10. If T₂ + T₃ + T₄ > 0, then c₀ > T₂ + T₃ + T₄. (Consequently, in this region: c₀ > 0 ⇒ c₀ > ΣT, and tail = 1/8 ⇔ c₀ = 0.)

Allowed inputs. (I1) Sections 4 and 5 of memos/external_round4.md (lines 205–414): every statement and inequality proved there, as audited in memos/audit_r4_G2a.md and memos/audit_r4_G2b.md, and the tables in src/ext_round4/one.py (84 rows) and src/ext_round4/two.py (16 rows) with their verifiers. Those sections prove c₀ ≥ ΣT in this region; the task is strictness. (I2) The theorem C-FINAL for any vector. (I3) Any property of the tables that you verify yourself on all rows with your own code. Not needed, but allowed: Parts 2–3 of this packet.

---

# Part 5 (added 23:55Z): statement for reviewer EASM (assembly of the equality theorem). Statements only.

Notation of Part 2 (sorted unit vector with N nonzero coordinates; h, d, R, n, v, c₀, ΣT; "small" means aᵢ ≤ h, so a₃ = h counts as n = 0).

**Theorem E.** For every real vector a ≠ 0: Pr(Σ aᵢεᵢ > √2‖a‖) = 1/8 if and only if, after replacing the coordinates by their absolute values, dropping zeros, sorting and normalising, c₀ = Pr(|R| ≤ h) = 0. Equivalent forms to be proved as well: (E-i) every sign pattern in the tail has + on the two largest coordinates (after the sign normalisation); (E-ii) no signed sum of the residual coordinates lies in [−h, h]; and in that case Σ_{i≥3} aᵢ < √2 − (a₁ − a₂), the tail set is exactly {ε₁ = ε₂ = +, R > 0}, and no sign pattern lies on the boundary Σ aᵢεᵢ = √2‖a‖.

Components (each reviewed separately; use them as given):
- (K-a) A3, A4 of Part 2: c₀ = 0 ⇒ tail = 1/8 for h > 0; the cases N ≤ 3 and h = 0.
- (K-b) A6: if h > 0 and (n ≥ 3 or v ≥ 10) then ΣT ≤ κ·c₀ with κ < 1.
- (K-c) A7, A8: n = 0, N ≥ 3 ⇒ c₀ > 0; n = 0, N ≥ 3, v ≤ 1/4 ⇒ tail < 1/8.
- (K-d) (M): n = 0 and 1/4 ≤ v ≤ 10 ⇒ Pr(|R| > h) + ΣT ≤ 1 − 3·10⁻⁶.
- (K-e) Theorem X of Part 4: h > 0, n ∈ {1,2}, v < 10 and ΣT > 0 ⇒ c₀ > ΣT.
- The identity C-0013: 8·tail = 1 − c₀ + ΣT; the theorem C-FINAL; O1 and C2 of Parts 2–3.

**Correction (director, 2026-12-22 00:07Z).** In Part 5, (E-i) is NOT an equivalent form of the criterion: it is equivalent to ΣT = 0 and follows from equality, but (1,1,1,1) satisfies it with tail 1/16. Found by reviewer EASM (memos/audit_eq_assembly.md). (E-ii) is the criterion itself.
