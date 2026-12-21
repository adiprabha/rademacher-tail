# Audit N2: stopping lemma at threshold sqrt2 (reviewer N2)

## STAGE 1 (blind). Files read: CLAUDE.md, TARGET.md, claims/README.md, memos/packet_N2.md, src/runlog.py. I opened nothing else.

**Definitions.** a_1 ≥ … ≥ a_N > 0, Σa_i² = 1, ε_i iid uniform ±1, T = √2, strict tails. σ = a_1+a_2+a_3, u = σ − √2, R = Σ_{i≥4} a_iε_i, r² = Σ_{i≥4} a_i², q = 1 − r². For I ⊆ {1,2,3} (the head coordinates with sign −1) let A_I = Σ_{i∈I} a_i. The head sum is then σ − 2A_I and the row threshold is t_I = √2 − σ + 2A_I = 2A_I − u.

**Verdict.** (i) PROVED-BLIND, (ii) PROVED-BLIND, (iii) PROVED-BLIND. Statement N2 holds as written. The proof of (iii) uses only (IH) at √2, on one vector with ≤ N−1 nonzero coordinates per stopping event. It uses no other threshold and no external theorem. first_disputed_step: null.

**(i)** N ≤ 2 gives Σa_iε_i ≤ Σa_i ≤ √N ≤ √2 (Cauchy–Schwarz), so the strict event is empty. The equality case a_1 = a_2 = 1/√2 is excluded by strictness.

**(ii)** N = 3. Any pattern with one minus sign has sum ≤ a_1+a_2−a_3 < a_1+a_2 ≤ √(2(1−a_3²)) < √2. Patterns with two or three minus signs have sum ≤ a_1 ≤ 1. So only the all-plus pattern can exceed √2, and the tail is ≤ 1/8. (IH not needed.)

**(iii)** N ≥ 4 and u ≥ 0.
1. *a_3 > u*, because a_1+a_2 ≤ √(2(a_1²+a_2²)) < √2 (since a_3 > 0). So for every I ≠ ∅, t_I ≥ 2a_3 − u > u ≥ 0.
2. *Reflection of the empty row.* R is symmetric, so Pr(R > √2−σ) = Pr(R > −u) = Pr(R < u) = 1 − Pr(R ≥ u) (exact, including atoms). Since the tail equals (1/8)Σ_I Pr(R > t_I), it suffices to show **Σ_{I≠∅} Pr(R > t_I) ≤ Pr(R ≥ u)**. (★)
3. *Stopping.* Let m ≥ 4 be the first index with y := Σ_{4≤i≤m} a_iε_i ≥ u. Each event {R > t_I} lies inside {R ≥ u}, which forces such an m to exist (the full prefix is nonempty because N ≥ 4).
   - *0 ≤ y − u ≤ a_m*: for m = 4 we have y = a_4 (y = −a_4 < 0 ≤ u is impossible), so y − u ≤ a_4. For m > 4 the previous prefix is < u.
   - *s := Σ_{4≤i≤m} a_i² ≥ a_m Σ_{4≤i≤m} a_i ≥ a_m y ≥ y(y−u)*. This uses the sorting, y ≤ Σ a_i, and y ≥ 0.
   - *√2 − 2y > 0*: y ≤ u + a_4 and σ + a_4 ≤ 2 (Cauchy–Schwarz on 4 terms) < 3/√2.
4. *Auxiliary vector.* c = (a_1−y, a_2−y, a_3−y, a_{m+1}, …, a_N) has ≤ 3 + N − m ≤ N−1 nonzero coordinates. Let R' = Σ_{i>m} a_iε_i. Then
   ‖c‖² = q − 2yσ + 3y² + r² − s ≤ 1 − 2yσ + 2y² + uy ≤ 1 − 2√2y + 2y² = (√2−2y)²/2.
   The last step is equivalent to u ≤ 2u, i.e. u ≥ 0. With step 3, √2‖c‖ ≤ √2 − 2y. By (IH) (the case c = 0 is included, with an empty event), Pr(c·ε > √2 − 2y) ≤ Pr(c·ε > √2‖c‖) ≤ 1/8.
   Expanding over the 8 head patterns gives Σ_I Pr(R' > τ_I) ≤ 1 with τ_I = 2A_I − u + (1−2|I|)y. This yields τ_∅ = y − u and τ_I = 2A_I − u − y for |I| = 1. For |I| ≥ 2, τ_I ≤ 2A_I − u − y (since y ≥ 0). Hence
   Σ_{I≠∅} Pr(R' > t_I − y) ≤ 1 − Pr(R' > y−u) = Pr(R' ≤ y−u) = Pr(y + R' ≥ u).
5. *Averaging.* R' is independent of the stopped prefix. Summing step 4 over the disjoint stopping events gives Σ_{I≠∅} Pr(R > t_I) ≤ Pr(R ≥ u, stopped) ≤ Pr(R ≥ u), which is (★). ∎
   Edge cases: σ = √2 (u = 0) is fine throughout. Ties only enter through the sorting a_4 ≥ … ≥ a_N. N = 4 gives R' = 0 and c of length 3. c may have zero or negative entries; (IH) is for real vectors, and zero entries lower the count. Every strict/weak comparator above was checked.

**Consequence.** A minimal counterexample can be reduced by |a_i|, sorting, dropping zeros and scaling to a sorted positive unit vector whose smaller vectors all satisfy (IH). So it has N ≥ 4 and σ < √2.

**(c) Assembly.** Yes, **provided (A) and (B) are proved for every N, either unconditionally or using only (IH) at √2 for fewer coordinates**. For a minimal counterexample, N ≤ 3 is ruled out by (i)/(ii), and σ ≥ √2 with N ≥ 4 by (iii). What remains has h = √2 − a_1 − a_2 > a_3 > 0 and a_i ≤ a_3 < h for i ≥ 3 (strict, so the hypothesis "a_i ≤ h" holds), and v ∈ (0, ∞). (A) covers v ≥ 10 and (B) covers v ≤ 10, with the overlap at v = 10. Boundaries:
- h = 0 and a_3 = h never reach (A)/(B).
- Zero coefficients are removed before the reduction.
- Real vectors reduce to nonnegative sorted ones by symmetry of the ε_i.

The argument fails if (A) or (B) silently uses bounds at other thresholds (√3, 2), i.e. "simultaneous induction", or needs N above some size.

**(b) Exact tests.** Code: src/r5N2_check.py (sha256 87983774…a96d). All comparisons are exact in Q(√(2Q)).
- `python3 -m src.runlog --range "N=4..16, ints<=60, 2000 samples; exhaustive N=4 E<=12,N=5 E<=8,N=6 E<=6" --seed 11 -- python3 -m src.r5N2_check tail 11 2000 4 16 60` (runs.jsonl line 729, output d2aa2022…ab26; logs/r5N2_tail.out). 2000 random in-region integer vectors (N = 4..16) and 2393 exhaustive ones. **Max tail = 1/8** (e.g. [46,27,26,5]); no value > 1/8.
- `… --seed 7 -- python3 -m src.r5N2_check steps 7 400 4 12 40` (line 728, output 2fb5a90b…d56a; logs/r5N2_steps.out). This covers 1090 stopping events on rational instances plus boundary cases: σ = √2 exactly ([2,2,2,1×6], [4,4,4,2×6]), ties ([2,2,2,2]) and N = 4. **Every step holds**: the step-1 bounds, the reflection identity, 0 ≤ y−u ≤ a_m, s ≥ a_mΣ ≥ a_my ≥ y(y−u), √2−2y > 0, ‖c‖² ≤ (√2−2y)²/2, nnz(c) ≤ N−1, the IH instance computed exactly (≤ 1/8), τ_I ≤ needed thresholds, the per-event 8-row inequality, and (★).
- Mutation check (unlogged one-liner): with the unshifted list c = (a_1,a_2,a_3, rest) and bound (√2−y)²/2, the inequality failed in 1149/1180 events. So the shift by y is necessary and the checker can tell the two apart.

**Worst example.** Three equal head weights with a tiny tail, and [46,27,26,5], both give exactly 1/8 (sharp). **Falsification test.** Any in-region vector with tail > 1/8, or any stopping event violating ‖c‖² ≤ (√2−2y)²/2. **Not checked.** A formal (Lean) proof; vectors with N > 16.

**FROZEN** at `date -u` = Mon Dec 21 22:27:36 UTC 2026. sha256 of the Stage 1 text (bytes 1–6235 of this file) = dda9f57b1bf0daff5fdf41be9e272410be7bb2551cf8e03c5e0b7cc2d4bc74e0. Everything below this line was written afterwards.

## STAGE 2 (after reading Strict-Tails-v2.2.tex lines 75–80 and 93–118 only)

**(d) Line-by-line check at k = 2** (T = √2, m = 3, C = 1/8, K = 2³C = 1; the author's d is my u):
- n ≤ k: no win (l.100) — correct as written.
- n = k+1: only the all-plus row wins, K ≥ 1 (l.100) — correct as written; the reason is my (ii).
- Each head entry ≥ d (l.100) — correct as written: the other k entries sum to ≤ √k·1 = T. For k = 2 the inequality is in fact strict.
- Win needs Y > 2a(I) − d — correct as written.
- Reflection of the empty row, Pr(Y > −d) = Pr(−Y > −d) (l.100) — correct as written.
- "If there is none, the nonempty rows all miss" (l.102) — correct with a stated repair. It needs t_I = 2a(I) − d ≥ d, which follows from the head entries being ≥ d, and n > m. On that event the reflected empty row equals 1{Y < d} = 1, so the sum of indicators is 1 ≤ K. The proof does not say this, and it uses K ≥ 1.
- 0 ≤ y − d ≤ b and s ≥ b·Σ_exposed ≥ by ≥ y(y−d) (l.102–104) — correct as written. This uses the decreasing exposure order, y ≤ Σ_exposed and y ≥ d ≥ 0.
- T − ky > 0 (l.106–110) — correct as written. y ≥ 1/T forces either d > 1/T, which gives S_m > T + 1/T > √m (a contradiction), or y(y−d) ≥ (1/T)(1/T−d) > 1 − (T+d)²/(k+1) ≥ V_m ≥ s. The displayed identity is right (checked by hand and exactly). My Stage 1 route, σ + a_4 ≤ 2, is shorter for k = 2.
- Squared norm of the auxiliary list = 1 − s − 2y(T+d) + (k+1)y² ≤ (T−ky)²/k (l.113) — correct, but the inequality is asserted without derivation. It is equivalent to s ≥ y² − 2yd, which follows from s ≥ y² − yd and yd ≥ 0.
- Auxiliary row threshold Z > y − d + 2a(I) − 2|I|y (l.116) — correct as written. For I ≠ ∅ it is implied by the original win Z > 2a(I) − d − y, since (2|I|−1)y ≥ y ≥ 0.
- Empty row Pr(Z > y−d) = Pr(−y−Z > −d) — correct as written (Z is symmetric).
- Minimality (l.117) — correct with a stated repair. The list is shorter (length ≤ n−1) and may have zero or negative entries; minimality is over real vectors by sign symmetry. T − ky > 0 is needed to turn ‖aux‖ ≤ (T−ky)/√k into Pr(aux > T−ky) ≤ Pr(aux > T‖aux‖) ≤ C. For zero norm the event 0 > T − ky is empty.
- Averaging over the disjoint stopped prefixes and the non-stopped event — correct as written.

Overall: **PROVED-AFTER-READING as well**. The argument is the same as my blind proof (same shift by y, same threshold √2 − 2y). The only difference is where the empty row is reflected: per stopped event (author) or globally (mine). The repairs are omissions, not errors. First wrong step: none.

**Exact tests** (src/r5N2_author.py, sha256 b4616dc1…ebb4; every step above is asserted exactly, including the T−ky identity in Q(√k) and the non-stopped case): `python3 -m src.runlog --range "k=K, N=k+2..11, ints<=40, 300 samples" --seed 5 -- python3 -m src.r5N2_author K 5 300 11 40`. Results by run:

| k | runs.jsonl line | output sha256 | stopping events | max tail (vector, aux) |
|---|---|---|---|---|
| 2 | 733 | 6d63aca3… | 427 | 1/8, 1/8 |
| 3 | 734 | fe2fffb5… | 372 | 1/16, 1/16 |
| 4 | 735 | 31385b3f… | 360 | 1/32, 1/32 (≤ 9/256) |

All steps held.

**(e) Fidelity.**
- Mismatch 1: the author's minimality is "over all three endpoints" (l.75), so its IH is stronger, covering √2, √3 and 2. N2 assumes IH only at √2. This is harmless, because the k = 2 proof uses only the bound at T = √2 on the auxiliary list.
- Mismatch 2: the author states a property of a shortest violation (contrapositive); N2 is a direct implication with an explicit IH. They are equivalent.
- Mismatch 3: N2 states (ii), N = 3, as a separate item, while the author folds it into "K ≥ 1".
- No mismatch in the strictness or the comparators.
- The proof cites Keller–Klein and Lowther (l.94) for attribution only. It uses no external theorem and none of the inputs on l.82–89 (Bentkus–Dzindzalieta, U(z)).

**(f) k = 3, 4.** The proof works as written. Every step is generic in k with m = k+1; the n = k+1 case holds because a one-minus row is < S_k < √k. The proof needs K = 2^{k+1}C ≥ 1: K = 1 for k = 3 and 9/8 for k = 4. It uses only the bound at the same T, so each branch is a conditional lemma with its own IH. The exact tests above passed for k = 3 and 4.
