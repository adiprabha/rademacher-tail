# Audit of round-6 Group A (A1–A10), reviewer EA

Inputs read in Stage 1: CLAUDE.md, TARGET.md, memos/packet_round6.md, memos/packet_round5.md. Nothing else (HINTS.md not opened). Started 23:06:58Z (`date -u`).

## Stage 1 (blind)

Notation as in packet_round6 Part 2. x := √2·‖a‖ in integer tests; the unit-vector proofs below take ‖a‖ = 1. Identity C-0013 (8·tail = 1 − c₀ + ΣT) is used as given.

**A1 — PROVED-BLIND.** Sign the small entries one at a time (any order), each with sign opposite to the current partial sum S (either sign if S = 0). (i) If |S| ≤ h, the next step keeps |S| ≤ h: for 0 ≤ S ≤ h and 0 < w ≤ h, S − w ∈ [−w, h] ⊂ [−h, h] (symmetric for S < 0). (ii) If |S| > h ≥ w, the step lowers |S| by exactly w without crossing 0. Hence either some partial sum enters [−h, h] (and stays), or every step lowers |S| by w, so the final |R| = |Z| − σ ≤ h. h = 0: no small entries exist (aᵢ > 0), σ = 0, R = Z, |Z| ≤ 0. ∎

**A2 — PROVED-BLIND.** Write b_l = h + e_l, e_l > 0, ordered. Pair (b₁,b₂),(b₃,b₄),…; sign each pair oppositely, so each pair contributes ±(e_{2k−1} − e_{2k}), and |e − e′| ≤ e + e′ (both ≥ 0). Choose the pair orientations arbitrarily; |Z| ≤ Σ_pairs |e−e′| (+ b_last if n odd) ≤ Σ e_l + h·(n mod 2). n = 0: Z = 0. ∎

**A3 — PROVED-BLIND (no C-FINAL, no computer input).** c₀ = 0 forces N ≥ 3. By A2 some big signing has |Z| ≤ h(n mod 2) + Σ(b_l − h); if that were ≤ σ + h, A1 would give c₀ > 0. So Σ(b_l − h) > σ + h(1 − n mod 2) ≥ σ (and n ≥ 1, since n = 0 gives 0 > σ + h > 0, impossible). Then
Q − h s = Σ b_l(b_l − h) − Σ_small w(h − w) ≥ hΣ(b_l − h) + Σ(b_l−h)² − hσ > 0, using b(b−h) = h(b−h) + (b−h)² and w(h − w) ≤ hw. So s < Q/h (h > 0 used to divide).
Second inequality: h(√2 − d) = (√2 − a₁)² − a₂² and Q = 1 − a₁² − a₂², so h(√2 − d) − Q = (√2a₁ − 1)² ≥ 0 (equality iff a₁ = 1/√2). Hence |R| ≤ s < √2 − d ≤ √2 + d ≤ √2 + a₁ + a₂, so T₂ = T₃ = T₄ = 0 and 8·tail = 1. ∎

**A4 — PROVED-BLIND.** (a₁+a₂)² ≤ 2(a₁²+a₂²) ≤ 2, equality iff a₁ = a₂ and a₁²+a₂² = 1, i.e. N = 2, a₁ = a₂. N ≤ 2: R ≡ 0 so c₀ = 1, ΣT = 0, and |Σaᵢεᵢ| ≤ a₁ + a₂ ≤ √2 so tail = 0 (strict comparator). N = 3: the only sign pattern that can exceed √2 is (+,+,+): the others are ≤ a₁ + a₂ − a₃, a₁ − a₂ + a₃ ≤ a₁ ≤ 1, or ≤ a₃, all ≤ √2. So tail ∈ {0, 1/8}, tail = 1/8 ⇔ a₁+a₂+a₃ > √2 ⇔ a₃ > h ⇔ c₀ = Pr(a₃ ≤ h) = 0. (a₃ = h: c₀ = 1, tail = 0.) ∎

**A5 — PROVED-BLIND.** For N ≥ 3 the events {|R| ≤ h}, {|R| > t} depend on N − 2 ≥ 1 signs and are invariant under the fixed-point-free involution ε ↦ −ε, so their counts are even: multiples of 2·2^{2−N} = 2^{3−N}. By C-0013, 1 − 8·tail ∈ 2^{3−N}ℤ, so 1/8 − tail ∈ 2^{−N}ℤ; c₀ > 0 ⇒ c₀ ≥ 2^{3−N}. ∎

**A6 — PROVED-BLIND (from T4–T10 and Theorem 3 inputs as stated).**
*Passage to Setup T* (h > 0 needed both to divide and so that "small" means wᵢ := aᵢ/h ≤ 1 and big means b_l/h > 1 ≥ 1). Put Y = Σ_small (aᵢ/h)εᵢ, Z = Σ_big (b_l/h)ε′_l, R_T = R/h, d_T = d/h, v = W/h². Then V = v + Σ(b_l/h)² = Q/h². With a₁ = (√2 − h + d)/2, √2a₁ − 1 = (d − h)/√2, so
h(√2 − d) = Q + (d − h)²/2, h(√2 + d) = Q + (d + h)²/2, h(√2 + a₁ + a₂) = h(2√2 − h) = 2Q + d²,
i.e. (√2−d)/h = t₂, (√2+d)/h = t₃, (√2+a₁+a₂)/h = t₄ exactly. Hence c₀ = Pr(|R_T| ≤ 1) (closed), T_j = Pr(|R_T| > t_j) (strict), with the same comparators.
*Lower bound for c₀*: T5(c): 2ⁿc₀ ≥ B_n·p, p = min_balanced p_{|Z_s|}.
*n ≥ 3*: T9 gives 2ⁿΣT ≤ p·Br(n, v), Br the bracket, increasing in C; replacing C by the row constant of T10(a) gives Br ≤ Br*(n,row) < B_n by T10(b) (the **strict** inequality of the chain). So ΣT ≤ (Br*/B_n)·2^{−n}B_n p ≤ κ_n c₀, κ_n := max_rows Br*(n,row)/B_n < 1, depending on n only. (If p = 0 then ΣT = 0.)
*v ≥ 10, any n ≥ 0 (incl. n ≤ 2)*: for a sign vector s with j negatives, Pr(R_T > t_k | s) = Pr(Y > t_k − Z_s). Apply T4 with D = 1, η = n mod 2, Δ′ = Δ, x = |Z_{s*}| (s* the balanced minimiser, x ≤ Δ + η by T5(b)), T = t_k − Z_s, z = 2j, 2j + ½, 2j + n (T6 gives T ≥ v + Δ + z; T ≥ 10 + Δ ≥ x + 1). So Pr(Y > t_k − Z_s) ≤ C·e^{−z}·p with C = C_η(1, v) < 1/6 (T7). Summing over s (Σ_j C(n,j)e^{−2j} = (1+e^{−2})ⁿ) and doubling for |R_T|: 2ⁿΣT ≤ 2Cp(1+e^{−2})ⁿ(1 + e^{−1/2} + e^{−n}). With T7, (1+e^{−2})ⁿ ≤ B_n ≤ 2ⁿc₀/p: ΣT ≤ 2C(1 + e^{−1/2} + e^{−n})c₀ < (2 + e^{−1/2})/3 · c₀ < 0.86900 c₀ (e^{1/2} > 1.6475 since 1.6475² = 2.71426 < e). Strict step: C_η(1, v) < 1/6 (T7). T8 not needed.
*Consequence*: c₀ = 0 ⇒ ΣT = 0 ⇒ tail = 1/8; c₀ > 0 ⇒ ΣT < c₀ ⇒ tail < 1/8. ∎ (Caveat: κ_n is not shown uniform in n; only per-n.)

**A7 — PROVED-BLIND.** n = 0, N ≥ 3 ⇒ h > 0 (A4). A1 with Z = 0 (no big entries): 0 ≤ σ + h, so some signing has |R| ≤ h, c₀ ≥ 2^{2−N} > 0. In units h (n = 0, R_T = Y): T3 with x = 0 gives Pr(Y ≥ 1) ≤ v p₀, so 1 − c₀ = Pr(|Y| > 1) ≤ 2v c₀, i.e. c₀ ≥ 1/(1+2v). ∎

**A8 — PROVED-BLIND (elementary; Chebyshev, no T-lemmas).** Q ≤ h²/4. (a₁+a₂)² ≥ a₁²+a₂² = 1 − Q ≥ 1 − h²/4, i.e. 5h²/4 − 2√2h + 1 ≥ 0, whose roots are 0.4(2√2 ∓ √3) ≈ 0.438, 1.824; since h < √2 < 1.824, h ≤ 0.4385 < 0.44. Thresholds: √2 − d = h + 2a₂ > h, so T₂ ≤ Pr(|R| > h) = 1 − c₀; T₃ ≤ Q/(√2)² ... more precisely Chebyshev: T₃ ≤ Q/(√2+d)² ≤ (h²/4)/2 ≤ 0.0242, T₄ ≤ Q/(2√2 − h)² ≤ (0.44²/4)/(2.82−0.44)² < 0.0086. c₀ ≥ 1 − Q/h² ≥ 3/4 (Chebyshev). So c₀ − ΣT ≥ 2c₀ − 1 − 0.033 ≥ 0.467 > 0. ∎

**A9 — PROVED-BLIND.** r² = 2A² + 2A + 1. Small: 1 < h·r = √2r − 2A ⇔ 2r² > (2A+1)² ⇔ 2 > 1, so n = 0. d = 0; |S_{2A+1}| ≤ 2A+1 < √2r, so T₂ = T₃ = T₄ = 0. √2r − 2A < 3 ⇔ 2r² < (2A+3)² ⇔ 0 < 8A + 7; S odd ⇒ c₀ = Pr(|S| = 1) = 2C(2A+1, A)/2^{2A+1} → 0. So 8·tail = 1 − Pr(|S|=1) ↑ 1; with C-FINAL (tail ≤ 1/8) the sup over n = 0 is 1/8, not attained (A7/E2), no uniform margin. Exact values A = 1..12 computed (log below), e.g. A = 12: 8·tail = 2894229/4194304. ∎

**A10 — PROVED-BLIND (as a reduction).** First reduce any real unit vector to sorted positive form (sign flips, permutations, deleting zeros leave Σaᵢεᵢ in law). (⇐) c₀ = 0 ⇒ N ≥ 3 ⇒ h > 0 ⇒ A3: tail = 1/8. (⇒) suppose c₀ > 0:
- N ≤ 2 (includes h = 0, the only h = 0 case): A4, tail = 0.
- N = 3: A4 (tail = 1/8 iff c₀ = 0).
- N ≥ 4 (h > 0): n ≥ 3 or v ≥ 10 (v = 10 included) → A6; else n ≤ 2, v < 10: n = 0, v ≤ 1/4 (v = 1/4 included) → A8; n = 0, 1/4 < v < 10 → E2′; n ∈ {1,2}, v < 10 → E3′.
Exhaustive and each vector lands in a case whose hypothesis it meets (overlaps, e.g. N = 3 with n ≥ 3 impossible; N = 3 also possibly in A6's region, consistent). a₃ = h: counted small everywhere (Setup T allows w = 1), so it enters n, v consistently. c₀ = 0 with n = 0 cannot occur (A7 for N ≥ 3, A4 for N ≤ 2). Dependence: A1–A8 (A6 via T-lemmas; A8 needs nothing else; A9 not needed). ∎

**Tests** (src/r6EA_check.py, exact integers, √2 by squaring): see log section below.

Test log: `python3 -m src.runlog --range "random L=3..14, count=20000, ..." --seed 20261221 -- python3 -m src.r6EA_check 20261221 20000` (logs/runs.jsonl line 861; output logs/r6EA_check_s20261221.out, sha256 2c8a237fdd02c43bd7fa63517b3b108f3d052e3a074c1a40402376b237a292c8). 20,000 random vectors (4 generators, one targeting a₃ = h exactly: 5,000 hits with (a₃+a₁+a₂)² = 2q) + 2,103 special vectors ((K1,K2,1^k), k odd ≤ 11, K1 < 40, (K1−K2)²+2k ≤ 2(K1+K2); (x,y,y), x < 30; (15,15,5,2); (7,7,3,3,3,1); (160,158,18,1^15)) + A9 family A = 1..12. Checked: identity C-0013 exactly on every N ≥ 3 vector; A1 on 117,923 big signings; A2 21,568; A3 4,990 (c₀ = 0 cases; s < Q/h, Q/h ≤ √2−d, ΣT = 0, 8·tail = 1); A4 2,190; A5 22,115; A6 6,679 in region (ΣT < c₀ when c₀ > 0; only 61 with v ≥ 10, where 1000ΣT ≤ 869c₀ checked); A7 10,333 (c₀ > 0, c₀(1+2v) ≥ 1); A8 2,112; A9 12 exact values match 1 − 2C(2A+1,A)/2^{2A+1}. The three listed equality vectors give c₀ = 0, ΣT = 0, 8·tail = 1. Zero failures. Limits: A6 test checks ΣT < c₀, not the value of κ_n; v ≥ 10 sampled thinly.

**Stage 1 frozen**: 2026-12-21 23:11:08Z (`date -u`); sha256 of this file up to the line above = ac52c81b4a79208007a5fe213bdcd382e143c4dd796131798575165f56c4a65f. memos/equality_analysis.md opened only after this.

## Stage 2 (after reading memos/equality_analysis.md)

| | worker vs EA | note |
|---|---|---|
| A1 (Lemma P) | differs-but-correct | worker walks Z+σ → Z−σ in steps ≤ 2h; EA uses greedy toward 0. Both valid. |
| A2 (Lemma Q) | differs-but-correct | worker: |Σs_l| = n mod 2 gives |Z| ≤ h|Σs| + Σe directly (shorter than EA's pairing). |
| A3 (Thm E1) | agree | same inequality chain; worker's (F2)/(F3) equal EA's h(√2−d) − Q = (d−h)²/2, rechecked. |
| A4 | agree | worker's N = 3 line states only a₁+a₂−a₃ ≤ √2; the other non-(+,+,+) patterns are ≤ that value by ordering (implicit, harmless). |
| A5 | agree | |
| A6 (§3) | agree (n ≥ 3 and v ≥ 10 chains identical to EA's) | worker cites blind_L1 for the scaling passage; EA rederived it independently (Stage 1). The quoted max_n κ_n ≤ 0.98860 is L1's table, not rederived by worker or EA: evidence only. |
| A7 (§4a) | agree | |
| A8 (§4b) | differs-but-correct | worker: four-tail sum (1−c₀)+ΣT < 4v ≤ 1 by strict Chebyshev with every threshold ≥ h (shorter than EA's). Rechecked: strictness holds because Pr(|R|>h) > 0 in the nontrivial case. |
| A9 | agree on the statement | quoted values reproduced by EA's code (logs/r6EA_cmp.out): A=1 tail 1/32, A=8 20613/2¹⁸, A=40 1/8 − tail = 0.021961; v ≥ 10 first at A = 5 (A = 4 false). |
| A10 (§5) | agree | same table; v = 1/4 → A8, v = 10 → A6, a₃ = h → n = 0 side. |

Worker's numerical claims reproduced with EA code: (2,1⁷) tail 15/128; (1¹¹) ΣT/c₀ = 204/252; (7,4,3,3,3,2) ΣT/c₀ = 1/3; (160,158,18,1¹⁵) n = 1, v ≥ 10, tail 1/8; (7,7,3,3,3,1) and (2,2,1,1,1) n = 3, c₀ = 0; (4,1,1,δ) "≈1/16": exactly 1/16 for (400,100,100,1) and (4000,1000,1000,1). Rerun of the worker's script: `python3 -m src.r6A_eq 31 2000` (logged), 0 violations, output sha256 95be6b35…3321; its fixed-vector lines agree with EA's values for all 11 vectors printed.

Stronger than proved in the worker memo:
1. §4(c) "Over all of n = 0, the supremum of the tail is exactly 1/8, and it is **not attained**." "Not attained" on all of n = 0 needs tail < 1/8 for every n = 0 vector, i.e. E2′ for 1/4 < v < 10, which is open. Proved: sup = 1/8 (with C-FINAL) and not attained on n = 0 with v ≤ 1/4 or v ≥ 10.
2. §5 "Nothing here uses C-FINAL, except as a remark in §2": the sup = 1/8 statement of §4(c)/A9 uses C-FINAL (upper bound tail ≤ 1/8 on n = 0); allowed by the packet, but not stated.
3. §3 "κ = κ_n < 1 per n, at most 0.9886 by L1's table": the uniform bound is not proved in this memo; only κ_n < 1 per n is.
