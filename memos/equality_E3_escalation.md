# E3′, escalation step: strictness for n ∈ {1, 2} (analysis worker, round 6)

Written 23:33Z–23:36Z, 2026-12-21 (`date -u`; work started 23:19Z). Read: CLAUDE.md, TARGET.md, memos/packet_round6.md (Parts 1–3), equality_E3.md, equality_E3_pass2.md, external_round4.md lines 1–414, the header of audit_r4_G2b.md, src/ext_round4/one.py and two.py. HINTS.md not opened. No network. One core.

**Verdict.** E3′ is **proved for n = 1 and for n = 2**, with **no induction hypothesis** (Conjecture E for shorter vectors is not used). Status: **PROPOSED** (one author, not rederived). No vector with c₀ > 0 and c₀ = ΣT was found in any test. The proof adds one short step to each branch of the audited Sections 4 and 5 of memos/external_round4.md; it is conditional only on those sections being correct as audited (audit_r4_G2a/G2b) and on the two table facts TF-A, TF-B below.

## 1. Statement

**Theorem X.** Let a₁ ≥ … ≥ a_N > 0 be a unit vector with h > 0, n ∈ {1, 2} and v < 10 (notation of packet_round6 Part 2). If ΣT > 0, then c₀ > ΣT.

Consequences. (i) E3′: c₀ > 0 ⇒ c₀ > ΣT (if ΣT = 0 this is the hypothesis; otherwise Theorem X). (ii) In this region c₀ = ΣT forces c₀ = ΣT = 0, so tail = 1/8 ⇔ c₀ = 0. N ≥ 4 is not needed. For n = 1 the proof also covers v = 10.

**Inputs used.** (I1) Sections 4 and 5 of external_round4.md, every inequality as stated there. (I2) C-FINAL for one other vector, only through "P_x ≥ 1/2" (line 330; Keller–Klein would also do). (I3) TF-A, TF-B. **Not used:** O1, O2, B1–B8, C1–C7, the defect identity, any equality statement for shorter vectors.

## 2. Proof for n = 1 (Section 4, lines 205–290)

Units of h. a ≥ b ≥ c > 1; Y = sum of the k small signed steps, the largest being w (0 if k = 0), σ = their sum; ℓ = c − 1; z = Y − ℓ.

1. (line 214) c₀ = Pr(0 ≤ z ≤ 2) and ΣT = Σ_τ Pr(z > τ) over the six true thresholds τ ∈ {t_i − c − ℓ, t_i + c − ℓ : i = 2, 3, 4}. The least is τ₁ = t₂ − c − ℓ ≥ A = max(2, v). With H* the score built on the true thresholds, c₀ − ΣT = E H*(z) ≥ E H(z).
2. (lines 229–270) Take a table row (N, a₀, b₀, r, R, E) whose rectangle contains (v, w). Put L = 0, κ = 1 if r = 0, and L = R, κ = 1/2 if r > 0. Section 4 gives E H(z) ≥ κ·E J(y) and E J(y) ≥ λ·E f(y) with f ≥ 0, where y = z, λ = ℓ (r = 0), or y = X − λ, X = Y minus its largest step, λ = ℓ + R/N − w (r > 0). In both cases **λ ≥ ℓ > 0**: w ≤ R/N, and c > 1 strictly because an entry equal to h is small.
3. (new) Assume ΣT > 0. Then the top atom z_max = σ − ℓ exceeds some true threshold, so z_max > τ₁ ≥ A ≥ A₀/N, where A₀ = max(2N, a₀) (a₀ ≤ Nv). The top atom of y is y_max = z_max − L/N (for r > 0: y_max = (σ − w) − λ = σ − ℓ − R/N) and has probability ≥ 2^(−k). So N·y_max > A₀ − L > i₀ by **TF-A**, where i₀ is the last index with F_{i₀} = 0. f is the nondecreasing interpolation of F_i/S, constant = F_M/S > 0 beyond M, so f(y_max) > 0 and E f(y) > 0. Hence

  c₀ − ΣT ≥ E H(z) ≥ κ·E J(y) ≥ κ·λ·E f(y) > 0. ∎

No small entries (k = 0): z ≡ −ℓ < 0, so c₀ = ΣT = 0, consistent (three equal weights).

## 3. Proof for n = 2 (Section 5, lines 292–411)

Units of h. a ≥ b ≥ c₁ ≥ c₂ > 1, x = c₁ − c₂ ≥ 0, L = c₁ + c₂, r = c₂ − 1 > 0; Y = small sum, k steps b_i ∈ (0, 1], variance v; Q(t) = Pr(Y > t), P_z = Pr(|Y − z| ≤ 1).

1. (lines 311–315) c₀ = (P_x + P_L)/2 and ΣT = ½·Σ_i Σ_z Q(t_i − z). Put D = P_x + P_L − ΣΣQ = 2(c₀ − ΣT). The least of the twelve cutoffs is t₂ − L. Assume ΣT > 0, i.e. Y_max := Σ b_i > t₂ − L; in particular v > 0.

2. **Case v + x² ≤ 1** (lines 319–335). Section 5 shows P_x ≥ 1/2 and, for the sorted cutoffs, s_j ≥ √(jv) ≥ 0. New: the counting bound is strict wherever it counts. If m = #{j : s_j < Y} ≥ 1 then Y > s_m ≥ √(mv), so m < Y₊²/v; if m = 0 then m ≤ Y₊²/v. Since Pr(m ≥ 1) > 0 (this is ΣT > 0), ΣΣQ = E m < E Y₊²/v = 1/2 ≤ P_x, so D > P_L ≥ 0. Whether the shorter vector W + sε′ is an equality case is irrelevant.

3. **Case v + x² ≥ 1, v < 10** (lines 337–411). w = max(1, v) ∈ [1, 10).
 - (a) *P_x > 0.* By line 342, U − x − v = x² + 2r(1 + x + r) > 0 and U − x − 1 = (v + x² − 1) + 2r(1 + x + r) > 0, so t₂ − L = U + (d − 1)²/2 > x + 1 and Y_max > x + 1. Flip the signs of the all-plus pattern one at a time: the values go from Y_max > x + 1 to −Y_max < x − 1 by decrements 2b_i ≤ 2. At the first value ≤ x + 1 the value is > x − 1. So some pattern has |Y − x| ≤ 1 and P_x ≥ 2^(−k).
 - (b) *Sharpened certificate.* Take the row (l, u, J, B, G) with l ≤ 8w < u (exists: TF-B(iii)). Write k(t) = t·g(t) + H_l(t) and K = E k(Y − x). Section 5 gives D ≥ E H_l(Y − x); inequality (S2) for all 0 < z − y ≤ 2; and k ≥ 0 everywhere (cell bounds A_i ≥ 0). The sign-removal identity (line 382) and (S2) give
  E[Y g(Y − x)] = Σ b_i²·E[(g(z_i) − g(y_i))/(z_i − y_i)] ≤ (8/u)·Σ b_i²·K = (8v/u)·K.
  Section 5 now bounds 8v/u by 1; keep the factor instead. Since E[Y g(Y − x)] = E[(Y − x) g(Y − x)] + x·E g(Y − x) and E H_l(Y − x) = K − E[(Y − x) g(Y − x)],
  **E H_l(Y − x) ≥ (1 − 8v/u)·K + x·E g(Y − x) ≥ (1 − 8v/u)·K**, and 1 − 8v/u > 0 because v ≤ w < u/8.
 - (c) *K ≥ (1 − g(0))·P_x.* For t ∈ [−1, 1]: min 𝒮(l/8) ≥ 3/2 > t, so H_l(t) = 1 and k(t) = 1 + t·g(t) ≥ 1 − g(0) (g ≥ 0 nondecreasing, |t| ≤ 1). Elsewhere k ≥ 0. By TF-B(i), g(0) ≤ 7/25.
 - Hence D ≥ (1 − 8v/u)·(1 − g(0))·P_x > 0. ∎

The term x·E g(Y − x) is not used: it vanishes when c₁ = c₂ (ties a₃ = a₄, e.g. [91,55,55,55,41,9]).

## 4. The director's suggested line: what held, what did not

- Correct: E 1_window = c₀ (n = 1); c₀ = (P_x + P_L)/2 (n = 2); λ > 0 in both n = 1 cases; "G_i ≥ 0 forces F_i > 0 wherever D_i ≤ −1" (true on all 84 rows, with D nonincreasing from index R on).
- Not needed: the feared sub-case (r > 0 rows where F vanishes on a stretch with D_i = 0 beyond the first threshold q − R) **does not occur in the table**. In all 69 rows with r > 0, F_i > 0 already for every i ≥ 0 (i₀ ≤ −1); in the 15 rows with r = 0, i₀ ≤ 1. So no row-by-row case analysis is needed. (A table-independent treatment of that sub-case exists: flip the largest small step and use the chain argument of 3(a); it is tested as "Lemma P" in the code but is not part of the proof.)
- Not needed: the equality theory of the shorter vector in "small shifted variance"; O1; the N ≤ 3 criterion.
- Fails as stated: for n = 2, "λ·E g > 0" gives no strictness when x = 0. Replaced by the slack (1 − 8v/u)·K of step 3(b).
- Other possible hiding places in Section 4: the dominations A, B, C lose in the safe direction only (τ ≥ A, B, C; they can be attained, audit G2.2) and the proof does not need them strict; v ≤ 10 is covered by the table; the case of no small entries is treated above. Sharp examples: (1,1,1) and (15,15,5,2) have v = 0, hence ΣT = 0 = c₀.

## 5. Table facts used and how each was verified

- **TF-A (one.py, all 84 rows).** With i₀ = max{i : F_i = 0}, L = R·1{r > 0}, A₀ = max(2N, a₀): i₀ + L < A₀, the zero set of F is an initial segment, and F_M > 0. Observed minimum of A₀ − L − i₀: 13.
- **TF-B (two.py, all 16 rows).** (i) g(0) = G₀/B < 1 (maximum 7/25) and g(−1) = 0; (ii) every cell bound A_i ≥ 0 for −J − 1 ≤ i ≤ 10J; (iii) the rows tile [8, 80]: l₁ = 8, u_k = l_{k+1}, l_k < u_k, u₁₆ = 80; (iv) the script's `cuts` equal 8·𝒮(l/8).
- Verification: `python3 -m src.r6X_e3 tables` (logs/r6X_tables.out), which loads the tables from the two scripts, re-runs check_n1 → (84, 1034734) and check_n2 → 28800, and asserts TF-A, TF-B plus the auxiliary facts quoted in section 4.

## 6. Tests (exact: int, Fraction, ℚ(√(2Σaᵢ²)) with sign by squaring)

Code src/r6X_e3.py (sha256 dacb2928…). Runs in logs/runs.jsonl, lines 894–918 (the records whose command contains `r6X_e3`; the last run of each command is the final code). All assertions passed; **no counterexample**.

| run | content | result |
|---|---|---|
| tables | TF-A, TF-B on 84 + 16 rows | OK |
| scan 5 24 / 6 14 / 7 10 (requested: 5 24, 6 14) | all sorted integer vectors, n ∈ {1,2}: 78,787 / 19,415 / 6,381 vectors; c₀ > 0: 67,198 / 18,938 / 6,364 | no c₀ > 0 with c₀ = ΣT; min gap 2^(3−N); c₀ = 0 ⇒ ΣT = 0 |
| scan 5 40 / 6 20 / 8 8 (extra) | 891,749 / 132,133 / 2,461 vectors; c₀ > 0: 745,292 / 128,217 / 2,461; with ΣT > 0 as well: 0 / 9,062 / 1,524 | same; no counterexample |
| rand 64, rand 65 | integer vectors N = 4..10, entries ≤ 1000, v < 10: 2,000 with n = 1 and 2,000 with n = 2 per seed; every step of sections 2–3 asserted (identities for c₀ and ΣT against direct counts, dominations, row inequalities, E J ≥ λE f, "ΣT > 0 ⇒ E f > 0", strict count, P_x ≥ 1/2, absorption, 𝒮(w) domination, P_x > 0, sharpened certificate, K ≥ (1 − g(0))P_x) | OK; minimal centre c₀ = 2^(3−N): 281 + 308 (n = 1), 354 + 361 (n = 2); c₀ > 0 and ΣT > 0: 443 + 459 (n = 1), 196 + 184 (n = 2); case 3 with ΣT > 0: 76 + 84, of which x = 0: 19 + 24; rows hit by these integer vectors: 55 and 59 of 84, 10 and 9 of 16 |
| fixed 62 | the three named vectors, eight more (one of them outside n ∈ {1,2}), and 600 perturbed equality-family vectors (×1000 ± {1,2,5,20}, plus appended small entries) | OK |
| rows 63 | rational instances built in units of h, six per row, hitting all 84 rows of one.py and all 16 rows of two.py; 46 instances with ΣT > 0 in case 3, 17 of them with x = 0 | OK |
| lemmaP 61 | 4,000 synthetic instances of the unused Lemma P | OK |

Named vectors: [11,11,11,10,8,4] n = 1, c₀ = 6/16, ΣT = 4/16; [91,55,55,55,41,9] and [11988,11016,10996,10984,6987,4011] n = 2, c₀ = 4/16, ΣT = 2/16.

## 7. Worst example, falsification test, next step

- Worst example: none for the statement. The margin is not uniform: for n = 1 it is κλE f with λ ≥ ℓ = (a₃ − h)/h → 0 as a₃ ↓ h; for n = 2 it is (1 − 8v/u)(1 − g(0))P_x, and 1 − 8v/u → 0 as 8w ↑ u. The largest small step w enters only through the row (r ≤ Nw ≤ R) and through λ = ℓ + R/N − w. By A5 the true gap is at least 2^(3−N) anyway.
- Falsification test: `python3 -m src.r6X_e3 scan N M` prints "COUNTEREXAMPLE" for any vector with c₀ > 0 and c₀ = ΣT; `rand SEED COUNT` fails on the first violated intermediate inequality.
- Next step: independent rederivation of sections 2–3 (two new steps each) and of TF-A, TF-B. With A10, Conjecture E then rests only on E2′ (n = 0, 1/4 < v < 10).

## 8. Not checked; deviations

- Not checked: Sections 4–5 themselves were not re-audited; I relied on the audits for (S), (S2), the dominations, coverage and the cell bounds, and re-tested them only numerically on the instances above. No exhaustive scan beyond N = 7. No independent rederivation. `python3 -m pytest tests -q` after the final code: 40 passed, 2 skipped (run once, not through runlog).
- n = 2 at v = 10 exactly is not covered by step 3(b) (needs 8w < u ≤ 80); it is outside E3′.
- Deviations: (1) the memo exceeds one page (full proofs requested). (2) src/r6X_e3.py was edited after the first runs (sharpened-certificate assertions and TF-B added); every run was repeated with the final code and the earlier outputs overwritten; the earlier records remain in runs.jsonl. (3) The first version of the proof used a perturbation argument with O1 for x = 0; it was replaced by step 3(b) and is not in this memo. (4) Nothing was added to claims/claims.jsonl. (5) Sources: no external source was fetched; all references are to repository files.
