# Audit of Theorem X (C-0084), reviewer XA

Files read in Stage 1: CLAUDE.md, TARGET.md, memos/packet_round6.md, memos/external_round4.md (lines 1–130, 205–414),
src/ext_round4/one.py (code + row headers), src/ext_round4/two.py. Not opened: HINTS.md, the equality_E3* memos, claims.jsonl,
decisions/escalations logs, any r6X_* / r6XB_* file, audit_r4_G2a/b (not needed). No network. No external source was read
(Keller–Klein is only cited by section 5; I use C-FINAL instead, input I2).

# Stage 1 (blind)

**Claim (Theorem X).** a₁ ≥ … ≥ a_N > 0 unit, h > 0, n ∈ {1,2}, v < 10, ΣT > 0 ⇒ c₀ > ΣT.
**Verdict: n = 1 PROVED-BLIND. n = 2 PROVED-BLIND.** (Both conditional on inputs I1, I2 and on table facts P1, P2 which I verified on all rows.)

Everything below is in the units of sections 4–5 (all weights divided by h); "atom" = a value taken by a finite sign sum
with positive probability; m = number of small entries, σ = their (scaled) sum, Y = their signed sum.

## 0. No small entries (both n)
n = 1: |R| = c, t₂ = 1+2b ≥ 1+2c > c. n = 2: |R| ≤ L = c₁+c₂ < 1+2c₁ ≤ 1+2b = t₂. So ΣT = 0 and Theorem X is vacuous.
More generally ΣT > 0 ⇔ the smallest cut-off is exceeded by the top atom Y = σ (used below), which forces m ≥ 1.
(So N ≥ 4 for n = 1 and N ≥ 5 for n = 2 automatically; "N ≥ 4" is not needed as a hypothesis.)

## 1. n = 1 (section 4)
Variables: a ≥ b ≥ c > 1, ℓ = c − 1 > 0, z = Y − ℓ, U = c² + v, t₂ = 1+2b, t₃ = 1+2a, t₄ = t₃+2b.
- c₀ = Pr(|cε+Y| ≤ 1) = Pr(0 ≤ z ≤ 2) (symmetry of Y).
- ΣT = Σ_{i=2,3,4} [Pr(z > t_i − c − ℓ) + Pr(z > t_i + c − ℓ)]; the smallest of the six cut-offs is θ₁ := t₂ − c − ℓ, and
  θ₁ ≥ A = max(2, v) (from b ≥ c and from t₂ ≥ U, U − c − ℓ = v + ℓ²).
  Hence **ΣT > 0 ⇔ σ − ℓ > θ₁, and then z_max := σ − ℓ > A ≥ max(2, a₀/N)** for any row a₀/N ≤ v.

Chain (H, T, J, f, g, V, N, λ as in section 4; κ = 1 for a row with r = 0, κ = ½ for a row with r > 0):

| # | inequality | reason | strict when |
|---|---|---|---|
| 1 | c₀ − ΣT ≥ E H(z) | six true cut-offs ≥ (A,B,C,A+2,B+2,C+2) | some atom of z lies between a model cut-off and the true one (not guaranteed) |
| 2 | E H(z) ≥ κ·E J(y) | r = 0: J ≤ H pointwise, y = z. r > 0: Y = X + wε, y = X − λ, J(y) ≤ H(y+R/N) + H(y+R/N−2w) = 2E[H(z)∣X] | not guaranteed |
| 3 | E J(y) ≥ (V/N²)E g(y) − E[y f(y)] | pointwise y f + J ≥ (V/N²) g | not guaranteed |
| 4 | (V/N²) E g(y) ≥ Var(X)·E g(y) ≥ E[X f(y)] | Var X ≤ V/N², g ≥ 0; secant inequality on each step of X | not guaranteed |
| 5 | E[X f(y)] − E[y f(y)] = **λ·E f(y)**, λ ≥ ℓ > 0 | y = X − λ; λ = ℓ (r = 0), λ = ℓ + R/N − w ≥ ℓ (r > 0, since w ≤ R/N) | identity |
| 6 | E f(y) ≥ 0 | f ≥ 0 | **strict iff f(y) > 0 at some atom of y** |

So c₀ − ΣT ≥ κ·λ·E f(y) ≥ κ·ℓ·E f(y). The original proof throws the term λ E f away; it is positive when ΣT > 0:

**Table fact P1 (all 84 rows; 15 with r = 0, 69 with r > 0).** With L = 0 (r = 0) or L = R (r > 0): F_i > 0 for every index
i > 2N − L, and F_M > 0. (Observed more: the last zero of F is at index ≤ 1 for r = 0 and ≤ −1 for r > 0.) Since f is the
linear interpolation of F_i/10⁹ with constant extension, **f(y) > 0 for every real y with N·y > 2N − L.**

**Top atom.** r = 0: X = Y, y = z, y_max = z_max. r > 0: X = Y − wε has top atom σ − w, so y_max = σ − w − (ℓ + R/N − w) = z_max − R/N.
In both cases N·y_max = N·z_max − L, and it is an atom of y (probability 2^(−m) or 2^(−(m−1))).
If ΣT > 0 then z_max > 2, so N·y_max > 2N − L, f(y_max) > 0 by P1, E f(y) > 0, and
c₀ − ΣT ≥ κ·ℓ·E f(y) > 0. ∎ (n = 1)

Remarks. (a) ℓ > 0 is exactly "a₃ > h strictly"; with ℓ = 0 this argument gives nothing (that is the n = 0 problem).
(b) Both row kinds are treated identically; a point (v,w) on a common boundary may use either row; a row with r > 0 needs w ≥ r/N > 0, so the peeled step exists.
(c) v < 10 is not used: the rows cover the closed range 0 ≤ v ≤ 10, so the argument also gives strictness at v = 10 for n = 1.
(d) Ties a₃ = a₄ cannot occur with n = 1 (a₄ = a₃ > h would give n ≥ 2). Ties a₂ = a₃ (b = c) are allowed and harmless.

## 2. n = 2 (section 5)
Variables: a ≥ b ≥ c₁ ≥ c₂ > 1, x = c₁ − c₂ ≥ 0, L = c₁ + c₂, P_z = Pr(|Y − z| ≤ 1), Q(t) = Pr(Y > t).
- c₀ = ½(P_x + P_L); ΣT = ½ Σ_{i=2,3,4} Σ_{z ∈ (L,x,−x,−L)} Q(t_i − z). Put D := 2(c₀ − ΣT) = P_x + P_L − Σ₁₂ Q(t_i − z).
- The smallest cut-off is t₂ − L ≥ 1 + x (b ≥ c₁). **ΣT > 0 ⇔ σ > t₂ − L; then σ − x > 1 and −σ − x < −1.**

**Branch v = 0.** No small entries: ΣT = 0 (section 0). Vacuous.

**Branch 0 < v + x² ≤ 1, v > 0 ("small shifted variance").** Chain: D = P_L + (P_x − ½) + (½ − E N(Y)), N(Y) = #{cut-offs < Y}.
- P_L ≥ 0 (strict iff an atom in [L−1, L+1]; not guaranteed).
- P_x = Pr(|Y + xε| ≤ 1) ≥ Pr(|Y + xε| ≤ s) ≥ ½ by C-FINAL applied to (small entries, x, s), s² = v + x² (not guaranteed strict).
- N(Y) ≤ Y₊²/v pointwise, and E Y₊²/v = ½ exactly (Y symmetric, E Y² = v). **This link is always strict:** if Y > 0 and N(Y) = j ≥ 1
  then Y > s_j ≥ √(jv) (section 5), so Y²/v > j; if Y > 0 and N(Y) = 0 then Y²/v > 0. As v > 0, Pr(Y > 0) > 0, so E N(Y) < ½.
Hence D > 0, i.e. c₀ > ΣT — in this branch even without the hypothesis ΣT > 0, and for x = 0 as well. ∎

**Branch v + x² ≥ 1 ("absorbing one tail"), v > 0.** w = max(1, v) ∈ [1, 10). Chain:

| # | inequality | reason | strict when |
|---|---|---|---|
| a | Q(t₂−L) − P_L ≤ Q(max(t₂−L, L+1)) | t₂ − L ≥ L − 1, closed window | an atom in [L−1, min(t₂−L, L+1)] (not guaranteed) |
| b | Σ (12 cut-offs after a) ≤ E N_w(Y − x) | cut-offs − x dominate S(w) after matching | not guaranteed |
| c | E N_w(Y−x) ≤ E N_{l/8}(Y−x) | l/8 ≤ w | not guaranteed |
| d | (S2) on each pair (y_i, z_i) = (Y_i − x ∓ b_i): (u/8)·slope_i ≤ ½[k(z_i) + k(y_i)], k(t) = t g(t) + H_l(t) | certificate | — |
| e | E[Y g(Y−x)] = Σ b_i² E slope_i ≤ **(8v/u)**·E k(Y−x) | sum of d with weights b_i²·(8/u); Σ b_i² = v | — |
| f | E k(Y−x) = E[Y g(Y−x)] − x E g(Y−x) + E H_l(Y−x) | definition | identity |

e and f give, with no loss, **E H_l(Y−x) ≥ x·E g(Y−x) + (u/(8v) − 1)·E[Y g(Y−x)]**, and D ≥ P_x − E N_w(Y−x) ≥ E H_l(Y−x) by a–c.
Section 5 replaces the factor 8v/u by 1 ("v ≤ u/8") and drops x E g; both discarded terms are positive when ΣT > 0:

**Table fact P2 (all 16 rows).** The boxes are consecutive, l/8 … u/8 from 1 to 10, so every w ∈ [1, 10) has a (unique) row with
l ≤ 8w < u; G₀ = 0 at t = −1 (g = 0 on t ≤ −1); the first positive numerator is at list position ≤ 2, so g(t) > 0 for every t > −1 + 1/J, in particular for every t > 1.

- Choose the row with l ≤ 8w < u. Then 8v ≤ 8w < u, so u/(8v) − 1 > 0. This is where **v < 10** is used (w = 10 lies only in the last row, where u = 80 = 8w).
  It also covers v < 1 (w = 1, first row, u = 11 > 8).
- E g(Y−x) ≥ 2^(−m)·g(σ − x) > 0, because σ − x > 1 (P2).
- E[Y g(Y−x)] = Σ_{atoms Y>0} Pr(Y)·Y·[g(Y−x) − g(−Y−x)] with all terms ≥ 0 (g nondecreasing); the term Y = σ is
  2^(−m)·σ·[g(σ−x) − g(−σ−x)] = 2^(−m)·σ·g(σ−x) > 0, since −σ − x < −1.
Hence D ≥ x·E g + (u/(8v) − 1)·E[Y g(Y−x)] > 0. ∎ (n = 2)

Remarks. (a) **c₁ = c₂ (x = 0), i.e. the tie a₃ = a₄** (and any other tie): covered, because the second term alone is positive; the term x E g is a bonus when x > 0.
(b) For x > 0 the argument does not need v < 10; for x = 0 and v = 10 exactly it gives only ≥ (not needed: v ≥ 10 is outside Theorem X).
(c) If v + x² = 1 either branch applies.
(d) The legitimacy of keeping 8v/u: (S2) as verified by `check_n2` has the factor u/8 on the left for the row's own u; the proof of section 5 only weakens it. No property of the box other than v ≤ w is used in e.

## 3. Exact tests (my code; all logged in logs/runs.jsonl; outputs logs/r6XA_*.out)
- Table facts: `python3 -m src.r6XA_tab` — original verifiers reproduce (84 rows / 1,034,734 comparisons; 28,800 checks); P1 on 84/84 rows, P2 on 16/16 rows.
- (i) `src.r6XA_test rand`: n = 1: 3,500 vectors (length 4..12; ΣT > 0 in 1,010; minimal centre c₀ = 2^(3−N) in 514; c₀ = 0 in 405);
  n = 2: 3,500 vectors (ΣT > 0 in 956; ties a₃ = a₄ in 1,450; minimal centre in 366; c₀ = 0 in 48). No c₀ < ΣT, no equality with c₀ > 0.
  Named vectors: [11,11,11,10,8,4]: n = 1, c₀ = 6/16, ΣT = 4/16; [91,55,55,55,41,9]: n = 2, tie, c₀ = 4/16, ΣT = 2/16;
  [11988,11016,10996,10984,6987,4011]: n = 2, c₀ = 4/16, ΣT = 2/16. All strict.
- (ii) `src.r6XA_chain` (exact arithmetic in Q(√D)): every identity and link above, pointwise and in expectation.
  n = 1: 2,000 + 150 vectors, ΣT > 0 in 957 + 112, 407 + 150 in r = 0 rows and 1,593 in r > 0 rows, **84 of 84 rows hit** (82 in the main run; rows 0, 1 in a targeted run with up to 19 small entries).
  n = 2: 2,000 vectors, ΣT > 0 in 568; v = 0: 80; small-shift branch 913 (175 with ΣT > 0); absorbing branch 1,007 (393 with ΣT > 0, 205 of them with x = 0); **16 of 16 rows hit**.
  Negative control (F doubled): fails as expected.
- (iii) `src.r6XA_test scan`: N = 5, entries ≤ 20: 42,504 sorted vectors, 33,666 with n ∈ {1,2} (ΣT > 0 in none — as predicted by section 0-type counting); N = 6, entries ≤ 12: 12,376 vectors, 8,641 with n ∈ {1,2}, ΣT > 0 in 704. No vector with c₀ > 0 and c₀ = ΣT; no violation.

**Worst example seen.** [11,11,11,10,8,4] (n = 1): c₀ − ΣT = 2/16 = 2^(3−N), one granule (A5) — the margin cannot be uniform in N.
**Falsification test.** Any integer vector with n ∈ {1,2}, v < 10, ΣT > 0, c₀ = ΣT refutes Theorem X; `src.r6XA_test` prints "EQUALITY". None found.
**Not checked in Stage 1.** I did not re-audit the proofs of sections 4–5 themselves (input I1): the cut-off matching "b", the bound s_j ≥ √(jv), J ≤ 2E[H∣X] and the grid-to-continuum arguments are taken as given and were only tested on instances (test ii), except for the short derivations quoted above, which I redid by hand.

---

# Stage 2 (after the freeze)

**Stage 1 frozen 2026-12-21T23:47:05Z (`date -u`); sha256 of this memo at the freeze: 66a00fa94ed4e1efa52296624fe035c226a90cb8b77a38c04705280ef7efc697**
(also in logs/r6XA_freeze.txt with the code hashes; re-hashed unchanged at 23:50:33Z before this section was appended; the text above is untouched).
Read after the freeze: memos/equality_E3_escalation.md (all 86 lines); memos/audit_r4_G2a.md lines 8–30 and 176–184 plus a keyword grep of G2a and G2b
(verdict: "No disputed step"; the erratum there concerns the auditor's own blind text); the 20 records of logs/runs.jsonl whose command contains `r6X_e3`
(utc, exit code, command only). Not opened at any time: src/r6X_e3.py, logs/r6X_*.out, equality_E3.md, equality_E3_pass2.md, claims.jsonl, decisions.md, escalations.md, HINTS.md, any XB file.

**Verdict on the memo's proof: n = 1 VERIFIED. n = 2 VERIFIED.** No disputed step, no repair needed.

| memo step | verdict | check |
|---|---|---|
| n=1 step 1 (c₀, ΣT in z; τ₁ ≥ A; E H* ≥ E H) | correct as written | = my link 1; identities tested against direct counts on 2,150 vectors |
| n=1 step 2 (row, κ, λ ≥ ℓ > 0) | correct as written | = my links 2–5; λ = ℓ + R/N − w ≥ ℓ since w ≤ R/N |
| n=1 step 3 (top atom, index comparison) | correct as written | z_max > τ₁ ≥ A ≥ A₀/N; y_max = z_max − L/N in both row kinds (r > 0: (σ − w) − (ℓ + R/N − w)); N·y_max > A₀ − L > i₀ by TF-A; F nondecreasing with F_M > 0 ⇒ f(y_max) > 0. (i₀ ≤ A₀ − L would already suffice.) |
| n=1, no small entries | correct | z ≡ −ℓ < 0 |
| n=2 step 1 (D = 2(c₀ − ΣT); ΣT > 0 ⇔ Y_max > t₂ − L; v > 0) | correct | t₂ − L ≥ 1 + x > 0 |
| n=2 step 2 (strict counting) | correct | Y > s_m ≥ √(mv) ⇒ m < Y²/v; E Y₊²/v = ½ is exact (Y symmetric, E Y² = v > 0); P_x ≥ ½ is available: lines 321–331 with C-FINAL applied to (small entries, x, s), norm √2·s, threshold 2s (valid for x = 0 and any length), then s ≤ 1. Strictness in fact holds at every atom Y > 0, not only where m ≥ 1. |
| n=2 step 3(a) (P_x > 0) | correct | Δ = x + x² + 2r(1+x+r) rechecked; t₂ − L ≥ U > x + 1; walk from Y_max > x+1 down to −Y_max < x−1 in steps ≤ 2 |
| n=2 step 3(b) (factor 8v/u) | correct | (S2) in section 5 is (u/8)·(g(z)−g(y))/(z−y) ≤ ½[k(z)+k(y)] for the row's own u (the integer test u J²(G_b−G_a) ≤ 4(b−a)(A_i+A_j) is exactly this × (z−y) in mesh units); summing over steps uses only Σ b_i² = v, so E[Y g(Y−x)] ≤ (8v/u)K holds without "v ≤ u/8"; identity E H_l = K − E[Y g] + x E g. For v < 1: w = 1, row (8,11), 8v/u < 8/11, and N_w ≤ N_{l/8} needs only l/8 ≤ w. Legitimate. |
| n=2 step 3(c) (K ≥ (1 − g(0))P_x) | correct | min 𝒮(l/8) ≥ 3/2 so H_l = 1 on [−1,1]; t g(t) ≥ −g(0) there; k ≥ 0 elsewhere because k ≥ A_i/(JB) on cell i (rederived: left ray k = 0, right ray via 10g(10) ≥ 12) and A_i ≥ 0 (TF-B(ii); for interior cells also implied by the verifier's corner test (i,i;i,i+1)) |
| conclusion D ≥ (1 − 8v/u)(1 − g(0))P_x > 0 | correct | needs 8w < u, i.e. v < 10 |

Relation to my Stage 1. n = 1: the same argument (my P1 "F_i > 0 for i > 2N − L" is slightly stronger than TF-A and also true). n = 2, case 3: the memo and I use the same slack
(1 − 8v/u)·K but show K > 0 by different routes — the memo by K ≥ (1 − g(0))P_x with 3(a) and TF-B(i),(ii); I by K ≥ (u/8v)·E[Y g(Y−x)] > 0 with only "g(t) > 0 for t > 1". The two derivations agree.

**Table facts (my code, `python3 -m src.r6XA_s2 tables`, logs/r6XA_s2_tables.out).** TF-A: holds on 84/84 rows; zero set of F an initial segment; F_M > 0; min(A₀ − L − i₀) = 13 reproduced;
15 rows with r = 0 (i₀ ≤ 1), 69 with r > 0 (i₀ ≤ −1) reproduced. TF-B: (i) g(0) < 1 on 16/16 rows, maximum 7/25, g(−1) = 0; (ii) A_i ≥ 0 on all 704 interior cells and both rays;
(iii) rows tile [8, 80]; (iv) the script's `cuts` = 8·𝒮(l/8). All confirmed.
**Memo-specific inequalities** (`src.r6XA_s2 step3`, exact): 1,000 integer vectors with n = 2, v + x² ≥ 1, ΣT > 0 (x = 0 in 493; v < 1 in 27; 16/16 rows): 3(a), 3(b), 3(c) pointwise and in expectation, and D ≥ (1 − 8v/u)(1 − g(0))P_x > 0 — all held.

**Side statements.** "N ≥ 4 is not needed": right (ΣT > 0 forces a small entry; sections 4–5 allow the empty sum). "For n = 1 the proof also covers v = 10": right (rows cover the closed range, nothing else uses v < 10).
"n = 2 at v = 10 is not covered by 3(b)": right; for x > 0 the dropped term x·E g(Y−x) > 0 (my Stage 1) would cover it, for x = 0 not.

**Stronger than proved / imprecise (none load-bearing).**
1. §7: "for n = 2 [the margin] is (1 − 8v/u)(1 − g(0))P_x" is true only in case 3; in case 2 the margin is P_L + (P_x − ½) + (½ − E m).
2. §4: "a table-independent treatment … exists (Lemma P)" is asserted without proof; not part of the proof; I did not check it.
3. The verdict line "E3′ is proved" must keep its conditions wherever it is copied: I1 (sections 4–5 as audited), I2 (C-FINAL), TF-A, TF-B.
4. §6: "runs.jsonl lines 894–918" — the `r6X_e3` records are 20 of those 25 lines (894–901, 904–910, 912–913, 916–918); all have exit code 0. I did not read or rerun the author's code or outputs, so the counts in the §6 table are unverified by me.
5. §4: "'G_i ≥ 0 forces F_i > 0 wherever D_i ≤ −1' true on all 84 rows" — not verified by me (unused).

**Not checked.** The proofs of sections 4–5 beyond what is quoted above (input I1; relied on the audits' "no disputed step"); C-FINAL (input I2); the author's code and logged outputs; Lemma P; exhaustive scans beyond N = 5 (≤ 20) and N = 6 (≤ 12); real (non-integer-proportional) vectors in tests (the proof covers them, the tests do not).
**Deviations.** (1) Memo longer than one page (full chain tables requested). (2) Test (ii) used vectors with up to 19 small entries to reach all 84 rows; test (i) kept lengths 4..12. (3) Two 30-vector smoke runs of src.r6XA_chain and one inline table-inspection snippet at 23:40–23:44Z were not logged through runlog; the smoke commands were re-run and logged with the final code at 23:50Z (n = 2 output differs because the generator was retargeted in between). (4) HINTS_STATUS.md says `released: true`, but my instructions forbid HINTS.md; not opened. (5) Nothing written to claims/claims.jsonl; nothing committed.
**Next step.** Director: reconcile with reviewer XB; if both agree, C-0084 can move from PROPOSED to CHECKED with dependencies I1, I2, TF-A/TF-B (or P1/P2). With A10, Conjecture E then rests on E2′ (n = 0, 1/4 < v < 10) only.
