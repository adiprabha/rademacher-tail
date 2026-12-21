# Worker CV: an independent cover for n = 0 (no residual coefficient exceeds h)

Status: **PROPOSED** (one worker, not yet rederived by a reviewer). Written 2026-12-21, 22:15–22:40Z.
Read: CLAUDE.md, TARGET.md, claims/README.md, src/runlog.py, memos/external_round4.md lines 1–204 only (cited below as [E:line]). I did not open src/ext_round4/, any later part of the memo, or any forbidden file. I saw the tail of logs/uncovered.md (needed to append to it) and the head of logs/large_outputs.md. HINTS.md not opened.

## 1. Statement proved (my extraction)
Units of h, with h = √2 − a₁ − a₂ > 0 [E:10,49]. Coefficients a ≥ b ≥ r₁ ≥ r₂ ≥ … ≥ 0, every rᵢ ≤ 1 (n = 0), v = Σrᵢ², d = a − b, and the normalization (1+a+b)² = 2(a²+b²+v), which is equivalent to 1+2b = v+(d−1)²/2 [E:56–62; I rederived it: LHS−RHS = 1+4b+2d−d²−2v]. Thresholds t₁=1, t₂=1+2b, t₃=1+2a, t₄=t₂+t₃−1. Claim, for every such configuration with 1/4 ≤ v ≤ 10:
  Pr(aε₁+bε₂+Σrᵢεᵢ > 1+a+b) ≤ 1/8, i.e. Pr(Σaᵢεᵢ > √2) ≤ 1/8 (strict),
or (9) holds by the black-box theorem. (9) is *equivalent* to the target for the same vector: Pr(win) = ¼Σₖ Pr(R>tₖ) = ⅛Σₖ Pr(|R|>tₖ), and (9) says Σₖ Pr(|R|>tₖ) ≤ 1 [E:53,65]. So black-box leaves also give the target.
* v < 1/4: Chebyshev, Pr(|R|>tₖ) ≤ v/tₖ² ≤ v, so Pr(win) ≤ 4v/8 ≤ 1/8 [E:94]. v > 10: Theorem 3 (not my task).
* d ∈ (1,2): replace a by b+2−d (b, residual kept). The normalization is symmetric in d ↔ 2−d, t₁,t₂ unchanged, t₃,t₄ smaller, so the win probability can only grow [E:124]; the new vector is admissible with d' ∈ [0,1]. d ≥ 2: one ray box with lower bounds d ≥ 2 [E:124,128].

## 2. Recursion and leaf tests (my implementation; gaps and choices in §3)
Mesh W = 256. Roots: v ∈ [64+16k, 80+16k]/W (k = 0..155), d ∈ [16j,16j+16]/W (j = 0..15) plus the ray, step cap 1 [E:126]. A node = closed box (v, d, peeled r₁..r_m intervals, cap c on r_{m+1}); it covers every admissible configuration whose *sorted* residual satisfies r_k ∈ [lo_k,hi_k] and r_{m+1} ≤ c (zeros as padding) [E:98].
**Tightening (derive), all sound:** b ≤ b̄ = (v̄+(1−d₋)²/2−1)/2 rounded up to the mesh; b̄ ≤ 0 ⇒ infeasible (v>0 forces b ≥ r₁ > 0) [E:148]; hi_k ≤ min(1, b̄, hi_{k−1}); lo_k ≥ lo_{k+1}; Var X ≤ U = v̄ − Σlo_k² (U<0 ⇒ infeasible), U_* = max(W⁻², U) [E:143]; remaining step ≤ ⌈√(W²U)⌉/W (one step² ≤ Var X); cap 0 and v₋ > Σhi_k² ⇒ infeasible. τ₂ = max(1+2lo₁, v₋+(1−d⁺)²/2), τ₃ = max(τ₂+2d₋, v₋+(1+d₋)²/2), τ₄ = τ₂+τ₃−1; ray: d₋=2, (d−1)² ≥ 1 [E:130–138].
**Cell bounds:** for each leader (+±,±) and peeled mask, q = τ − S₊; a win at +|y| in the closed cell [i,i+1]/J needs (i+1)/J > q, at −|y| needs −i/J > q [E:173]. H_i = min(count − C, 3C), H_N = 3C for |y| ≥ N/J (H ≤ 3C: the event for −η at −y is disjoint from that of η at y [E:106]). Group caps (§3.1, at exactly m = 3,4,6,8: caps 5, 9, 42, 112 [E:110–120]) cap the group's count per cell; I rederived all four (CS with T ≥ √2‖p‖; m=3 via r₁+r₃−r₂−1 ≤ 0 and the two dominated flips; matching averages 15/105 and 10/280).
**Black box (K):** v̄ ≤ 7/2 and 10000·c² ≤ 1156·v₋, c = hi₁ (or the cap if m = 0) [E:150–156] ⇒ c_* ≤ 17/50, s ≥ √(2/7) > 7/20.
**Quadratic (Q):** rational t ≥ 0 with H_i ≤ t(2i²−B) for 0 ≤ i ≤ N, B = ⌈2J²U_*⌉ [E:175–181]. I store t exactly (no D scaling).
**Piecewise linear (L):** integers F₀=0 ≤ F₁ ≤ … ≤ F_N, G_i = iF_i − D·H_i ≥ 0 (D = 10⁶), and for all signed cells i ≤ j ≤ i+M in [−N−1, N], corners x∈{i,i+1}, y∈{j,j+1} in [−N,N], 0<y−x≤M: B(F_y−F_x) ≤ (y−x)(g_i+g_j), g_j = G_{max(j,−j−1)}, M = ⌈2Jc⌉ [E:183–197]. I rederived (F), (S), the interpolation lower bound yf(y) ≥ iF_i/D, the affine-on-rectangle vertex argument (the lines y−x ∈ ℤ meet unit cells only at corners) and the exterior projection (needs G ≥ 0). N = 6J if v̄ ≤ 7/2 else 16J, J ∈ {8,16,32} [E:167].
**Order at a node:** prune; K; Q then L for J = 8,16,32; else, if m ≥ 8 or (m ≥ 5 and cap < 72/W) or cap = 0, bisect the widest of (v, d, 2×weight) [E:160]; else peel: largest t ∈ {c/2, c/4, …, 0} whose cap-t box is a leaf, then r_{m+1} ∈ [t,t+8], …, up to c (from 0 if none) [E:161].

## 3. Gaps in the text and my choices
1. Candidate construction for F ("six passes", [E:199]) is not specified enough to reproduce. Choice: my own greedy — for n = 1..N fix F_n from all corner tests whose largest |corner| is n (each is linear in F_n), take lo + (up−lo)·κ, κ ∈ {1, 1/2, 1/8}, F soft-capped at 10¹³. Soundness does not depend on it: every L leaf is re-verified exactly.
2. Whether the group caps of [E:110] apply only at node depth exactly m or also deeper. For m' > m the extra peeled signs act as an asymmetric shift, and the proofs do not carry over. Choice: exactly m ∈ {3,4,6,8}.
3. m = 4 group, "single minus among the first four positions": read as exactly one minus overall, in a, b, r₁ or r₂ (the mean-vector computation needs the other coordinates positive). The double row has minuses exactly at r₃, r₄.
4. The text leaves open whether H_i on finite cells is capped at 3C. Choice: min(count − C, 3C) (sound by [E:106]).
5. Halting rule: the text halts with an error at weighted width ≤ 4 [E:160]. Mine marks U (unresolved) at width ≤ 1 or depth > 200. Never reached.
6. The cap from √U: the text uses U_* ([E:148]). I use the un-floored U (cap 0 when U = 0, so X ≡ 0). Both are sound.
7. Reduction (9) is not needed for n = 0: (9) is identical to the target for the same R (§1).
8. Not in the text: weight bisection splits the *tightened* interval. The checker accepts this because the tightening is implied.

## 4. Program, runs, counts
Sources: src/r5CV_cover.cpp (sha256 4787994a…), src/r5CV_check.cpp (65ba9710…, an independent rewrite: H by sorted-threshold counting instead of difference arrays, cell-pair corner loop, explicit position vectors for groups, its own derive, and full tree/exhaustiveness checks: root grid 156×17, split children = parent halves, peel intervals contiguous from t (or 0) to the tightened cap, child cap ≥ its step, no orphans/duplicates). Binaries and certificates are in /tmp/claude-0/s/575874993120/scratchpad/r5CV/ (certA.txt 121 MB sha256 686d0eac…, certB.txt 18.7 MB f24f7c37…; not committed).
Runs (logs/runs.jsonl, 22:21–22:34Z): cover B (k=60..155) 31 s, cover A (k=0..59, caps on) 105 s, checker 16 s → `ACCEPT nodes=560392 pruned=438 blackbox=6215 quad=373181 pl=108887 peel=49275 split=22396 unresolved=0 corner_checks=1232660353` (output sha 0a8757c2…).

| kind | CV | author [E:203] |
|---|---|---|
| nodes | 560,392 (incl. 49,275 peel + 22,396 split internal) | 175,834 |
| pruned | 438 | 393 |
| black-box | 6,215 | 3,087 |
| quadratic | 373,181 | 78,939 |
| piecewise-linear | 108,887 | 82,203 |
| corner checks | 1,232,660,353 | 816,860,953 |
| unresolved | **0** | 0 |

The cover is complete for n = 0, 1/4 ≤ v ≤ 10, d ∈ [0,1] ∪ [2,∞), and therefore for d ∈ (1,2) by reduction. **The group caps are necessary.** A first run of part A without them left unresolved boxes near v ≈ 1.5, d ≈ 0, with six to seven weights near 1/2, starting at k = 19 (the equal-weight configuration a = b = r₁..₆ = 1/2). That run was killed and is not logged (see §6). With the caps, k = 19 closes with 8,876 nodes.

## 5. Falsification
* Trace (src/r5CV_trace.py, Fractions): 2,500 random exact configurations (seed 20261221) plus 600 near-extremal ones (seed 77, weights ≈ 1/2, d ≈ 0 or ≈ 2, reaching m = 8, 88 leaves with m ≥ 6). For each configuration the tracer computes the exact win probability by enumeration (≤ 1/8: always), checks reduction monotonicity, and traces to a leaf whose box contains the point. At the leaf it checks: the τ, U_*, cap and intervals hold on the point; the exact supremum of the actual H on each cell is ≤ H_i (H_i recomputed, third implementation); the Q inequality, or G ≥ 0 and (S) at every actual pair (Xᵢ−w, Xᵢ+w); E H(X) ≤ 0 exactly; K hypotheses on the point. Result: **0 failures** (leaf kinds 1,543 Q / 869 L / 88 K, and 364 Q / 49 L / 187 K).
* Mutations (src/r5CV_mutate.py): **27 broken certificates, each invalid by construction** (t = 0 or negative or too small; F non-monotone, zero, huge — the corner (0,1) test; wrong N or J; Q→P, Q→K, L→K with v > 7/2; L→U; dropped leaves or roots; widened box; peel gap; cap below step; changed split mid or variable; removed cap-child flag; orphan; duplicate; shifted root; root cap 255). **All 27 rejected**; the unmodified pair was accepted.

## 6. Not checked, and deviations
Not checked: the black-box theorem and Theorem 3 (assumed); a second reviewer's derivation of §2 (this is why the status is PROPOSED). The checker and cover share my reading of the text, including the group definitions, so a misreading common to both would not be caught. The tracer's exact enumeration checks the target directly, but only on sampled points. The C++ code was not compiled with sanitizers; 128-bit products are used throughout.
Deviations:
1. Unlogged runs: smoke tests of the cover binary on single roots k = 0, 40, 100, 155 (no caps) and k = 19 (caps), each under 2 s, and one aborted run of part A without caps (killed at k ≈ 19 by `pkill`, which also killed its runlog wrapper). None of them is used for any claim. The logged cover-B run without caps and the logged run with caps give identical output (sha 35bd389b…).
2. Wall clock of runs taken from runlog. No commits.

## Round 6: tightened budget (written 22:48–23:30Z, status PROPOSED)
Director's follow-up task. Work was done on copies only: src/r6CV_cover.cpp (sha f7547c53…), src/r6CV_check.cpp (88672d97…), src/r6CV_trace.py, src/r6CV_mutate.py. Outputs are in /tmp/claude-0/s/575874993120/scratchpad/r6CV/. The r5CV files and certificates were not touched. One core, `nice`.

**How the budget enters.** Write count(y) = N(y)+N(−y) ∈ [0,4C] (the bound 4C comes from the disjointness argument [E:106]). The win probability is E N(X)/(4C), so the four-tail sum is Σₖ Pr(|R|>tₖ) = 8·Pr(win) = 2·E N(X)/C = E count(X)/C (X symmetric, so E N(X) = E N(−X)). With ε = EN/ED rational, put H^ε(y) = ED·count(y) − (ED−EN)·C (integers). Then E H^ε(X) ≤ 0 ⇔ E count(X) ≤ (1−ε)C ⇔ four-tail sum ≤ 1−ε ⇔ Pr(win) ≤ (1−ε)/8. Cell bounds: H^ε_i = min(ED·ĉ_i, 4C·ED) − (ED−EN)C, where ĉ_i is the per-pattern count with the group caps applied. Exterior: H^ε_N = 4C·ED − (ED−EN)C. At ε = 0 this is the old min(c−C, 3C), H_N = 3C. The quadratic test (H^ε_i ≤ t(2i²−B)) and the PL test (G_i = iF_i − D·H^ε_i ≥ 0 plus the corner tests) are unchanged as statements about the bounded function H^ε. Principle (S) with J_* = −H^ε gives E H^ε(X) ≤ 0 exactly as before: nothing in (F), (S), the cell lower bound or the corner argument uses the value of C. D = max(1, 10⁶/ED). **The group caps 5, 9, 42, 112 bound counts of winning (pattern, shift) pairs for the actual vector. They do not involve C, so they hold unchanged.** Claim: every Q or L leaf certified at budget ε gives four-tail sum ≤ 1−ε for every configuration in its box. A black-box leaf has sum ≤ 999996059169648829/10¹⁸ (the worse of the two quoted bounds), which is ≤ 1−ε iff ε ≤ 3.9408…·10⁻⁶. The checker enforces this with exact 128-bit arithmetic and rejects K leaves above that ε. Sanity check: at ε = 0 the copy reproduces the round-5 part-B certificate byte for byte (sha f24f7c37…).

**Reductions, strictness.** d ∈ (1,2): the sum for the vector is ≤ the sum for the reflected vector, which is ≤ 1−ε. The ray d ≥ 2 is part of the cover. For v < 1/4, b > 0 forces (d−1)² > 2−2v > 3/2, hence d > 1+√(3/2) (d ∈ [0,2] gives (d−1)² ≤ 1). Then t₁ = 1, t₂ = 1+2b > 1, and t₄ ≥ t₃ = v+(d+1)²/2 > (2+√1.5)²/2 > 5.18. Chebyshev gives a sum ≤ v(1+1+2/5.18²) < 0.519, so the margin is > 0.48. For v = 0, R ≡ 0 and the sum is 0.

**Result at ε = 3/10⁶ (black-box leaves kept): closes.** Logged runs at 22:49–22:52Z: part A 0..59, part B 60..155. Checker `r6CV_check 3 1000000 e3A.txt e3B.txt` → `ACCEPT nodes=561018 pruned=439 blackbox=6222 quad=373566 pl=109043 peel=49333 split=22415 unresolved=0 corner_checks=1236115671`. Certificates: e3A.txt sha df943add…, e3B.txt 79f4a6ea…. **Consequence (PROPOSED, conditional on the quoted black-box bound):** every n = 0 configuration with v ≤ 10 has four-tail sum ≤ 1 − 3·10⁻⁶ (v < 1/4 and d ∈ (1,2) by the reductions above). So no n = 0 vector with v ≤ 10 attains 1/8. v > 10 (Theorem 3) is not addressed here.

**Falsification.** Tracer, ε = 3/10⁶:
* 1,200 random exact configurations (seed 6061): 0 failures. Leaves 724 Q / 438 L / 38 K. Largest exact four-tail sum seen: 15/16.
* 300 near-extremal configurations (seed 6062, m up to 8): 0 failures. Largest sum seen: 29/32.

Each trace checks the exact sum ≤ 1−ε, H^ε cell domination, the Q/(S) certificate on the point, E H^ε(X) ≤ 0, and the K hypotheses. Mutations: the 27 broken certificates of round 5 plus 2 budget-mismatch claims (the same certificate asserted at ε = 10⁻⁵, which exceeds the K margin, and at ε = 10⁻³): **all 29 rejected**.

**Larger margins (exploration; black box switched off, because its margin is only 3.94·10⁻⁶).** Each root row k (v ∈ [64+16k, 80+16k]/W, all 17 d-roots) was run with a 10 s limit. These are cover-program decisions (exact), but they were not re-checked by the checker and the certificates were discarded, so this part is NUMERICAL in strength.

| ε | rows not closed within 10 s (all others close, 0 unresolved) |
|---|---|
| 1/1000 | k = 8..22 (v ∈ [0.75, 1.5625]) |
| 1/100 | k = 7..22, 35 |
| 1/32 | k = 7..37 (v ∈ [0.73, 2.625]) |
| 1/8 | k = 4..155 (only k = 0..3, v < 0.5, close; all others time out) |

**Diagnosis of the unresolved boxes: looseness of the method, not near-extremal vectors.** Typical boxes: v = [192,193]/W, d = [0,1]/W, five peeled steps in [31,32]/W, cap 32/W (k = 8); v = [633,634]/W, d ≈ 0, eight steps ≈ 126/W (k = 35). Equal-weight configurations a = b = rᵢ = 1/k lie in these boxes, with n = 2k+k²/2 residual weights and d = 0. Their exact four-tail sums (logged run) are:

| k | v | four-tail sum |
|---|---|---|
| 2 | 3/2 | 9/32 = 0.281 |
| 4 | 1 | 0.385 |
| 6 | 5/6 | 0.441 |
| 8 | 3/4 | 0.476 |
| 10 | 7/10 | 0.500 |
| 12 | 2/3 | 0.517 |
| 16 | 5/8 | 0.541 |
| 20 | 3/5 | 0.556 |

At the k = 35 box (a = b = 1, ten weights 1/2) the sum is 99/256 = 0.387. All are far below 1. At ε = 1/8 the boxes left at high v (e.g. k = 150: v ≈ 9.6, d ≈ 0, five peeled steps ≤ 8/W, cap 8/W, i.e. many tiny steps) were not diagnosed further. A Gaussian heuristic puts the sum there near 0.75 < 7/8, but no exact value was computed. The failures are the many-small-equal-steps regime: the fixed peel depth (m ≤ 8) and the cell bounds cannot resolve it, and in round 5 the black box handled exactly this regime.

**Not checked (round 6).** The two quoted black-box bounds (used as given). The checker was not run on the exploration rows. There was no reviewer rederivation.
**Deviations.** eqw.py (the equal-weight table) was run from the scratchpad as `python3 <path>` through runlog, not as a src module. The k = 35 diagnosis used `python3 -c` through runlog.
