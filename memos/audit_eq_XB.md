# Audit XB of Theorem X (C-0084): strictness for n = 1, 2 and v < 10

Reviewer XB (Fable), 2026-12-21. Stage 1 is blind: read only CLAUDE.md, TARGET.md, memos/packet_round6.md, memos/external_round4.md lines 1–130 and 205–414, src/ext_round4/one.py, two.py, and (grep only, lines 128–134, 188) memos/audit_r4_G2b.md. Not opened in Stage 1: equality_E3*.md, claims.jsonl, decisions/escalations logs, any r6X_* / r6XA_* file, HINTS.md.

## Stage 1

**Statement.** a₁ ≥ … ≥ a_N > 0 unit, h = √2 − a₁ − a₂ > 0, n ∈ {1,2} residual entries > h, v = W/h² < 10. Claim: ΣT > 0 ⇒ c₀ > ΣT.

**Verdicts.** n = 2: PROVED-BLIND. n = 1: PROVED-BLIND. Inputs used: (I1) the certificate inequalities of sections 4–5 as audited, (I2) C-FINAL (only in n = 2, small shifted variance), (I3) table facts P2a, P2b, P1a, P1b below (verified on all rows, logs/r6XB_tables.out). No counterexample.

All quantities below are in units of h (divide by h).

### n = 2 (first)

Variables: a ≥ b ≥ c₁ ≥ c₂ > 1; Y = small-sign sum, steps ≤ 1, Var Y = v; x = c₁ − c₂ ≥ 0, L = c₁ + c₂, Δ = c₁² + c₂² − L > 0, U = v + Δ, d = a − b; t₂ = 1 + 2b = L + U + (d−1)²/2, t₃ = 1 + 2a, t₄ = t₃ + 2b (rederived from (1+a+b)² = 2(a² + b² + c₁² + c₂² + v)). Q(t) = Pr(Y > t), P_z = Pr(|Y − z| ≤ 1).

*What c₀ and ΣT are.* Conditioning on the signs of c₁, c₂ and using Y ~ −Y: c₀ = (P_x + P_L)/2 and ΣT = ½ Σ_{i=2,3,4} Σ_{z∈(L,x,−x,−L)} Q(t_i − z). Put D = P_x + P_L − Σ₁₂ Q = 2(c₀ − ΣT). The smallest of the 12 cutoffs is t₂ − L = 1 + 2b − L ≥ 1 + x, so

  (0) ΣT > 0 ⇔ Q(t₂ − L) > 0 ⇔ y* := max Y > t₂ − L ≥ 1 + x.

*No small entries (v = 0, includes N = 4).* Y ≡ 0 and all cutoffs are ≥ 1 > 0, so ΣT = 0: the hypothesis of Theorem X is empty. (c₀ may be 0 or > 0; nothing to prove.)

*Branch A: v > 0, v + x² ≤ 1.* Chain:
 (A1) D ≥ P_x − Σ₁₂Q (drop P_L ≥ 0; strict iff P_L > 0 — not needed).
 (A2) P_x ≥ 1/2. From C-FINAL applied to (small entries, x, s), s = √(v + x²): ½Pr(W > s) ≤ Pr(W + sε′ > 2s) ≤ 1/8 with W = Y + xε, so Pr(|W| ≤ s) ≥ 1/2, and s ≤ 1, P_x = Pr(|W| ≤ 1). Not strict in general. Valid for x = 0 (zero coordinate).
 (A3) sorted cutoffs s_j ≥ √(jv), j = 1..12 (rechecked: s₁ ≥ 1 + x ≥ √v; all but t₂ − L, t₃ − L are ≥ 3; t₃ − L ≥ v + ½ ≥ √(2v); three are ≥ 5; v ≤ 1).
 (A4) N(Y) := #{j : s_j < Y} ≤ #{j ≥ 1 : j < Y₊²/v}. For Y > 0 the right side is ⌈Y²/v⌉ − 1 < Y²/v: **strict pointwise on {Y > 0}**; for Y ≤ 0 both sides are 0.
 (A5) E Y₊²/v = 1/2 exactly (symmetry of Y, E Y² = v).
 Since v > 0 gives Pr(Y > 0) > 0 and Y has finitely many atoms, Σ₁₂Q = E N(Y) < 1/2 ≤ P_x. Hence **D > 0 for every vector of Branch A with v > 0**, whether or not ΣT > 0. The strict link is (A4); it needs only v > 0. Boundary v + x² = 1 is in Branch A (closed), so it is strict by this argument. Ties (x = 0) need nothing special.

*Branch B: v > 0, v + x² ≥ 1 (v < 10).* r = c₂ − 1 > 0, w = max(1, v). Facts (rederived): U − (L−1) = v − 1 + (c₁−1)² + (c₂−1)² > 0; U > x + w; L > x + 2. Chain:
 (B1) Q(t₂ − L) − P_L ≤ Q(max(t₂ − L, L + 1)) (closed window [L−1, L+1], t₂ − L ≥ L − 1). Slack = P_L or Pr(L−1 ≤ Y ≤ t₂−L); not needed.
 (B2) after (B1), subtracting x, the 12 cutoffs dominate 𝒮(w) entrywise under the matching (max(t₂−L, L+1) − x, t₃−L−x, t₂−2x, t₂, t₃−2x, t₃, t₄−L−x, t₂+L−x, t₃+L−x, t₄−2x, t₄, t₄+L−x) ≥ 𝒮(w) (each rechecked by hand). So Σ Q ≤ E N_w(Y − x). Not strict in general.
 (B3) Row choice: by P2a pick the row with l ≤ 8w < u. Then N_w ≤ N_{l/8} pointwise and **v ≤ w < u/8 strictly**. (v < 10 is used exactly here; if v < 1 then w = 1, row 0, u/8 = 11/8 > v.)
 (B4) (S2) for that row, integrated over the pairs (Y_i − x ± b_i) with weights b_i²/v (the uniform endpoint has the law of Y − x): with k(t) = t g(t) + H_l(t),
   E k(Y − x) ≥ (u/(8v)) · E[Y g(Y − x)].
  Keeping the factor instead of discarding it:
   **E H_l(Y − x) ≥ x·E g(Y − x) + (u/(8v) − 1)·E[Y g(Y − x)]**, both terms ≥ 0.
 (B5) E[Y g(Y − x)] = ½ E[(Y − Y′)(g(Y − x) − g(Y′ − x))] (Y′ an independent copy, E Y = 0); every term ≥ 0 since g is nondecreasing, and it is > 0 iff g(· − x) is non-constant on the support of Y.
 Conclusion: D ≥ P_x − E N_w(Y−x) ≥ E H_l(Y − x) ≥ (u/(8v) − 1)·E[Y g(Y − x)]. If ΣT > 0 then by (0) the top atom has y* − x > 1, so g(y* − x) ≥ g(1) > 0 (P2b), while the bottom atom −y* − x < −1 has g = 0 (G₋J = 0). So g(· − x) is non-constant on the support, E[Y g(Y−x)] > 0, and u/(8v) > 1: **D > 0.** The strict link is (B4)+(B5); it works for x = 0 and x > 0 alike. (For x > 0 the term x·E g(Y−x) > 0 gives a second, independent strict link, valid also at v = 10.)

*Things asked to be settled.* c₁ = c₂ / tie a₃ = a₄: x = 0, covered in both branches (A4 resp. B4–B5). Boundary v + x² = 1: Branch A. Ties a₂ = a₃ or equal small entries: irrelevant to every step. a_i = h (step exactly 1) allowed in Y. Induction in "small shifted variance": replaced by C-FINAL (I2), so no hypothesis on shorter vectors is needed. v < 10 is needed only in (B3) for x = 0 (at v = 10, x = 0 my argument gives no strict link).

*Table facts used (two.py, all 16 rows, own code):* P2a rows chain half-open l₁ = 8, l_{k+1} = u_k, l_k < u_k, u₁₆ = 80. P2b G₋J = 0 and G_J > 0 (g(1) > 0) in every row (in fact G₀ > 0 in every row; first positive index is −J+1 or −J+2 except rows 13, 14 where it is 0). check_n2() = 28800.

### n = 1

Variables: a ≥ b ≥ c > 1, Y small sum (steps ≤ 1, variance v), ℓ = c − 1 > 0, U = c² + v, z = Y − ℓ; t₂ = 1 + 2b = U + (d−1)²/2, t₃ = 1 + 2a, t₄ = t₃ + 2b.

*What c₀ and ΣT are.* c₀ = Pr(0 ≤ z ≤ 2); ΣT = Σ_{i} [Pr(z > t_i − c − ℓ) + Pr(z > t_i + c − ℓ)]. Smallest threshold τ := t₂ − c − ℓ = 2 + 2(b − c) ≥ A = max(2, v). So

  (0′) ΣT > 0 ⇔ z* := max z > τ ≥ max(2, v).

*No small entries (N = 3).* z ≡ −ℓ < 0: ΣT = 0 (and c₀ = 0). Empty hypothesis.

*Chain.* Let w = largest small step > 0; pick any table row whose closed rectangle contains (v, w).
 (C1) c₀ − ΣT ≥ E H(z), H = 1_{[0,2]} − Σ_{t∈T} 1{z > t} (thresholds ≥ A, B, C and +2c ≥ +2; rechecked). Not strict in general.
 (C2) r = 0 rows: X = Y, λ = ℓ, y = z, J ≤ H pointwise: E H(z) ≥ E J(y). r > 0 rows: Y = X + wε, λ = ℓ + R/N − w, y = X − λ, J(y) ≤ H(y + R/N) + H(y + R/N − 2w): E H(z) ≥ ½ E J(y). Not strict in general.
 (C3) Certificate: E[X f(y)] ≤ Var X · E g(y) ≤ (V/N²) E g(y) ≤ E[y f(y) + J(y)], so **E J(y) ≥ λ·E f(y)**, with λ ≥ ℓ > 0 in both row kinds (R/N − w ≥ 0). This is where ℓ = c − 1 > 0 (n = 1 means c strictly above h) enters: it makes λ strictly positive.
 (C4) strict link: E f(y) > 0 as soon as the top atom y* of y has f(y*) > 0. Top atom: r = 0: y* = z*; r > 0: y* = max X − λ = (max Y − w) − ℓ − R/N + w = z* − R/N. With L = 0 resp. R: y* = z* − L/N > (A₀ − L)/N by (0′), since A₀/N = max(2, a₀/N) ≤ max(2, v). Table fact P1b: F_{A₀−L} > 0, so f(y*) ≥ F_{A₀−L}/10⁹ > 0 (f nondecreasing).
 Conclusion: if ΣT > 0 then c₀ − ΣT ≥ E H(z) ≥ κ·E J(y) ≥ κ·λ·E f(y) ≥ κ·ℓ·Pr(y = y*)·f(y*) > 0, κ = 1 (r = 0) or ½ (r > 0). **Strict.** v ≤ 10 suffices (rows cover the closed range), so v = 10 is included for n = 1.

*Both row kinds.* For r = 0 rows P1b also follows from the certificate itself (for y > A₀/N ≥ 2: J(y) ≤ −1, so y f(y) ≥ 1); for r > 0 rows it does not follow in general (on (A₀−R, 2N+2r−R] the score J can be 0), so it is a genuine table property; verified directly for all 84 rows. The empty X (one small entry, r > 0 row) is harmless: then ΣT = 0.

*Table facts used (one.py, all 84 rows: 15 with r = 0, 69 with r > 0, own code):* P1a F₋L = 0. P1b F_{A₀−L} > 0, A₀ = max(2N, a₀); the stronger F_{2N−L} > 0 also holds in all rows; the minimum over rows of (A₀ − L) − (first positive index) is 12 grid steps (row 9). check_n1() = (84, 1034734).

### Where each inequality of sections 4–5 is strict (summary)

| link | strict when | forced by ΣT > 0? |
|---|---|---|
| n=2 A: counting N(Y) < Y₊²/v | v > 0 | yes (and even without ΣT > 0) |
| n=2 A: P_x ≥ 1/2, drop P_L | not in general | no |
| n=2 B: (B1), (B2), N_w ≤ N_{l/8} | not in general | no |
| n=2 B: factor u/(8v) kept, E[Y g(Y−x)] > 0 | v < u/8 and g(·−x) non-constant on supp Y | yes, for v < 10 |
| n=2 B: x·E g(Y−x) | x > 0 and Pr(Y − x > first positive point of g) > 0 | yes if x > 0 |
| n=1: (C1), (C2) | not in general | no |
| n=1: λ·E f(y) | λ ≥ ℓ > 0 and f(y*) > 0 | yes |

### Exact tests (own code, all logged in logs/runs.jsonl; outputs logs/r6XB_*.out)

Code: src/r6XB_lib.py (integer squaring tests; exact field Q(√m), m = 2Σaᵢ²), src/r6XB_tables.py, src/r6XB_fals.py, src/r6XB_chain.py. All vectors are integer; every decision is exact. Floats are used only to propose integer vectors.

(i) Conclusion of Theorem X.
- Random, n = 2, length 4..12 (all lengths present): 3,500 vectors (seed 203), **1,818 with ΣT > 0**, 1,291 with a₃ = a₄ (934 of them with ΣT > 0), 219 minimal centres (c₀ = 2^(3−N); all have ΣT = 0): 0 violations. [logs/r6XB_rand_n2_s203.out]
- Random, n = 1, length 4..12: 3,500 vectors (seed 204), **2,153 with ΣT > 0**, 117 minimal centres (all ΣT = 0): 0 violations. [logs/r6XB_rand_n1_s204.out]
- Earlier runs with the first version of the generator (also logged): seed 201 (n = 2, 3,500, 1,839 with ΣT > 0), seed 202 (n = 1, 3,500, 2,204 with ΣT > 0): 0 violations.
- Named vectors [logs/r6XB_named.out]: [11,11,11,10,8,4] is n = 1 (big 11; small 10, 8, 4), counts of 16: c₀ 6, T₂ 2, T₃ 2, T₄ 0, tail 7/64; [91,55,55,55,41,9] and [11988,11016,10996,10984,6987,4011] are n = 2, counts c₀ 4, T₂ 2, T₃ = T₄ = 0, tail 7/64. All three have ΣT > 0 and c₀ > ΣT.
- Identity 8·tail = 1 − c₀ + ΣT confirmed by full enumeration on every tested vector of length ≤ 10 and on all exhaustive vectors.

(ii) Every link of the Stage-1 proof, exactly (src/r6XB_chain.py; each bullet of the chains above is an assertion in the code, including: c₀ = (P_x+P_L)/2 resp. Pr(0 ≤ z ≤ 2); ΣT as the sum of the 12 resp. 6 one-sided tails; (0), (0′); threshold identities; (A2)–(A5) pointwise; (B1), (B2) matching, row choice, (B4) both forms, (B5) sign, (S2) itself at the actual pairs when ≤ 6 small entries; (C1)–(C4), λ ≥ ℓ > 0, Var X ≤ V/N², y f + J ≥ 0 at atoms, f(top atom) > 0).
- n = 2: 1,503 instances (seed 313): Branch A 228 (72 with ΣT > 0), Branch B 1,230 (795 with ΣT > 0), v = 0: 45; **all 16 rows hit**; **391 instances with x = 0 and ΣT > 0** (355 in Branch B); 54,944 (S2) pairs; 0 failures. Earlier run seed 311: 1,503 instances, 16/16 rows, 417 with x = 0 and ΣT > 0, 0 failures.
- n = 2 exhaustive chain: all 4,880 (N = 6, ≤ 12) and 1,528 (N = 7, ≤ 9) in-region vectors; includes 6 vectors exactly on the boundary v + x² = 1 (both branches run on them); 0 failures.
- n = 1: 1,501 instances (seed 314), 960 with ΣT > 0, 66 of 84 rows hit (15 r = 0, 51 r > 0); directed run (seed 41) 672 instances, **84 of 84 rows hit** (15 r = 0, 69 r > 0), 294 with ΣT > 0, strict link exercised in 59 rows; exhaustive chain 3,761 + 1,946 instances; 0 failures. Every row containing (v, w) is evaluated for each instance.

(iii) Exhaustive (src/r6XB_fals.py exh): N = 6, entries ≤ 12: 12,376 sorted vectors, 8,641 in region (n = 1: 3,761; n = 2: 4,880), 704 with ΣT > 0, 697 minimal centres; N = 7, entries ≤ 9: 6,435 vectors, 3,474 in region (1,946; 1,528), 1,246 with ΣT > 0, 71 minimal centres. **No vector with c₀ > 0 and c₀ = ΣT; no vector with c₀ < ΣT.** [logs/r6XB_exh_6_12.out, logs/r6XB_exh_7_9.out]

Table facts: logs/r6XB_tables.out (ALL TABLE PROPERTIES HOLD: True).

**Worst example.** [91,55,55,55,41,9] (n = 2, x = 0, Branch B; counts of 16: c₀ = 4, T₂ = 2, tail 7/64) has c₀ − ΣT = 2^(3−N), the smallest positive value the granularity allows (pattern counts are even). So the strict inequality has no uniform margin beyond one pattern pair. No instance with c₀ > 0 and c₀ = ΣT.

**Falsification test.** A sorted integer vector with n ∈ {1,2}, v < 10, ΣT > 0 and #central = #T₂+#T₃+#T₄ (exact, by squaring) would refute; searched in (i) and (iii): none.

**Not covered / stuck.** Nothing stuck. Not covered by my argument: n = 2, x = 0, v = 10 exactly (outside Theorem X).

**Stage 1 frozen.** `date -u`: Mon Dec 21 23:49:56 UTC 2026. sha256 of this memo up to and including the line above ("Not covered / stuck"): `d392351ce138e16098546a2572c804007d85afb0c6980a6083522912c55fc6f8` (hash of the file content before this paragraph; also in logs/r6XB_freeze.txt).

## Stage 2 (after the freeze): memos/equality_E3_escalation.md checked line by line

Read after the freeze: memos/equality_E3_escalation.md (86 lines). Its code src/r6X_e3.py and logs were not opened or re-run.

**Verdicts for the memo's proof. n = 1: VERIFIED. n = 2: VERIFIED.** No step is wrong; no repair is needed. Two attributions and one wording are noted below.

n = 1 (memo section 2).
- Step 1 (c₀ = Pr(0 ≤ z ≤ 2), ΣT over six true thresholds, least τ₁ ≥ A, c₀ − ΣT = E H*(z) ≥ E H(z)): correct as written (= my (C1), (0′)).
- Step 2 (row, κ, E H ≥ κ E J, E J ≥ λ E f, λ ≥ ℓ > 0 in both row kinds): correct as written (= (C2), (C3)).
- Step 3 (top atom): z_max > τ₁ ≥ A ≥ A₀/N; y_max = z_max − L/N for both row kinds (r > 0: (σ − w) − λ = σ − ℓ − R/N); N·y_max > A₀ − L ≥ i₀ + 1, so f(y_max) ≥ F_{i₀+1}/S > 0: correct as written. The index comparison with the table is exactly TF-A. Same argument as my (C4) (my P1b is TF-A in the form F_{A₀−L} > 0).

n = 2 (memo section 3).
- Step 1: correct.
- Step 2 (strict counting): correct. m ≥ 1 ⇒ Y > s_m ≥ √(mv) ⇒ m < Y₊²/v; Pr(m ≥ 1) > 0 ⇔ ΣT > 0. **E Y₊²/v = 1/2 is exact** (Y symmetric, Y² = Y₊² + Y₋²). **P_x ≥ 1/2 is available**: C-FINAL for the vector (small entries, x, s), s² = v + x² ∈ (0, 1], whose norm is √2·s and threshold 2s, gives Pr(W > s) ≤ 1/4, hence Pr(|W| ≤ 1) ≥ Pr(|W| ≤ s) ≥ 1/2 and P_x = Pr(|W| ≤ 1); this replaces the induction of lines 321–331 and is allowed input (I2). My Stage-1 route differs only in where strictness is taken (Pr(Y > 0) > 0 instead of Pr(m ≥ 1) > 0).
- Step 3(a) (P_x > 0): correct. U − x − v and U − x − 1 identities hold; t₂ − L > x + 1; the one-flip-at-a-time chain lands in (x − 1, x + 1] because the decrements are ≤ 2 and −Y_max < x − 1.
- Step 3(b) (identity and factor): correct. The exact form of (S2) (lines 375–376) is (u/8)·(g(z) − g(y))/(z − y) ≤ (k(z) + k(y))/2 with k = t·g + H_l, for all 0 < z − y ≤ 2; summing with weights b_i² gives E[Y g(Y−x)] ≤ (8v/u)·K, and E H_l = K − E[Y g] + x·E g ≥ (1 − 8v/u)K + x·E g. Keeping the factor is legitimate: (S2) for the row does not involve v; v enters only through Σ b_i² = v. When v < 1 one has w = 1, the row is (8, 11), and 8v/u < 8/11. The row with l ≤ 8w < u exists for w ∈ [1, 10) (TF-B(iii)).
  Attribution: "k ≥ 0 everywhere" is not a statement of Section 5; it is TF-B(ii) together with the cell-bound argument of lines 396–403 (A_i/(JB) ≤ k on cell i; k = 0 left of −1; k ≥ 10g(10) − 12 ≥ 0 right of 10). It is true: verified directly on all 736 cells, and it is also implied by check_n2 (the diagonal corner test a = i, b = i+1 reads uJ²(G_{i+1} − G_i) ≤ 8A_i with G nondecreasing).
- Step 3(c): correct. For w ≥ 1 the least entry of 𝒮(l/8) is l/8 + 1/2 ≥ 3/2, so H_l = 1 on [−1, 1] and k(t) = 1 + t·g(t) ≥ 1 − g(0) there (t ≥ 0: t·g ≥ 0; t < 0: t·g(t) ≥ −g(t) ≥ −g(0)); elsewhere k ≥ 0. Hence K ≥ (1 − g(0))P_x, max g(0) = 7/25.
- Conclusion D ≥ (1 − 8v/u)(1 − g(0))P_x > 0: correct.

The memo's strict link for case 3 (K > 0 through P_x > 0) differs from mine (E[Y g(Y−x)] > 0 through non-constancy of g on the support, needing g(1) > 0). Both are valid; they are two independent proofs of the same case.

Table facts (own code src/r6XB_stage2.py, own formulas, tables loaded from one.py / two.py; logs/r6XB_s2_tables.out):
- TF-A on all 84 rows: i₀ + L < A₀, zero set of F an initial segment, F_M > 0: TRUE; min(A₀ − L − i₀) = 13 (matches); 69 rows with r > 0 have i₀ ≤ −1; 15 rows with r = 0 have i₀ ≤ 1 (matches memo section 4).
- TF-B on all 16 rows: (i) max g(0) = 7/25, g(−1) = 0; (ii) A_i ≥ 0 on all 736 cells; (iii) tiling 8..80; (iv) cuts = 8·𝒮(l/8): TRUE.

Memo chain as written, exact (logs/r6XB_s2_chain_s411.out, r6XB_s2_exh_6_12.out, r6XB_s2_exh_7_9.out): 1,500 random n = 2 instances (case 2: 235, 83 with ΣT > 0; case 3: 1,214, 748 with ΣT > 0, 324 of them x = 0; 16/16 rows) and all 4,880 + 1,528 exhaustive n = 2 vectors: every inequality of memo section 3 holds (k ≥ 0 at atoms, k ≥ 1 − g(0) on the window, E[Yg] ≤ (8v/u)K, E H_l ≥ (1 − 8v/u)K + x E g, K ≥ (1 − g(0))P_x, P_x ≥ 2^(−k), D > P_L in case 2). 0 failures. The memo's n = 1 step 3 is identical to my (C4) and was tested in Stage 1.

Side claims.
- "N ≥ 4 is not needed": right. n = 2 forces N ≥ 4; n = 1 with N = 3 has no small entries, so ΣT = 0 and the hypothesis is empty.
- "For n = 1 the proof also covers v = 10": right. The n = 1 argument uses only that some closed table rectangle contains (v, w), and the rectangles cover v ≤ 10; v < 10 is never used.
- n = 2 at v = 10: for x = 0 neither proof applies (the memo says so). For x > 0 my Stage-1 chain still gives strictness at v = 10 through x·E g(Y−x) > 0 (not needed for Theorem X).
- Stronger than proved / loose wording: (1) memo section 4, "(1,1,1) and (15,15,5,2) have v = 0, hence ΣT = 0 = c₀": v = 0 gives only ΣT = 0; c₀ = 0 is a separate fact for these two vectors (exact counts in logs/r6XB_s2_spot.out; e.g. (15,15,5,5) has v = 0, ΣT = 0 and c₀ = 1/2). (2) memo section 7 gives the n = 2 margin (1 − 8v/u)(1 − g(0))P_x as if general; it is the case-3 margin only. (3) "Section 5 gives … k ≥ 0 everywhere": see the attribution above. None of these affects Theorem X.
- Not verified: the memo's own test counts (section 6), its code, the auxiliary remark "G_i ≥ 0 forces F_i > 0 wherever D_i ≤ −1", and the unused "Lemma P".

**Sources read.** Repository files only (no network): CLAUDE.md, TARGET.md, memos/packet_round6.md, memos/external_round4.md lines 1–130 and 205–414, src/ext_round4/one.py and two.py, memos/audit_r4_G2b.md by grep only (the matching lines 128–134, 188, 216, 231, 239 were displayed, truncated; correction to the Stage-1 header, which lists only 128–134 and 188; memos/audit_r4_G2a.md was not opened), and after the freeze memos/equality_E3_escalation.md. All on 2026-12-21. HINTS.md not opened.

**Next step.** If reviewer XA's blind verdict agrees, C-0084 meets the CHECKED rule (two rederivations from the statement). It stays conditional on Sections 4–5 as audited, on C-FINAL, and on the table facts P2a, P2b, P1a, P1b / TF-A, TF-B. Conjecture E would then rest on E2′ (n = 0, 1/4 < v < 10).

**Deviations.** (1) The memo exceeds one page (full chain of inequalities and Stage 2 requested). (2) src/r6XB_fals.py (generator options) and src/r6XB_chain.py (modes `rows`, `exh`) were extended before the freeze after the first runs; the first runs (seeds 201, 202, 311, 312) remain in logs/runs.jsonl and all headline counts are from runs with the final code (seeds 203, 204, 313, 314, 41, exh). (3) Nothing was committed or pushed by me; nothing was added to claims/claims.jsonl. (4) No network. One core. Freeze 23:49:56Z; Stage 2 finished 23:54Z (`date -u`).
