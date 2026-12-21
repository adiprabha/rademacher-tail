# Audit CVB of (M) = C-0083: n = 0 cover with the tightened budget 1 − ε, ε = 3·10⁻⁶

Auditor CVB (did not write the cover, the round-5 audit or any r6CV file). Stage 1 written before opening the worker's
"Round 6" section of memos/cover_n0.md or any src/r6CV_* file. Read for Stage 1: memos/external_round4.md [E] lines 1–204
and 415–552 (sha256 d9c7b6da…bcf6b9), memos/audit_cover_n0.md, src/r5CVA_check.cpp, memos/audit_r4_G3a.md and
audit_r4_G3b.md (grep of verdict/maxima lines only), memos/packet_round6.md, src/ext_round4/conditional*.py (tree(),
verify() and the final print only). HINTS.md not opened. No network.

## Stage 1 (PROVED-BLIND-OF-CV-ROUND-6)

**Definitions.** Units of h. a ≥ b ≥ r_1 ≥ r_2 ≥ … ≥ 0, all r_i ≤ 1 (n = 0; r_i = 1 allowed), v = Σ r_i², d = a − b,
(1+a+b)² = 2(a²+b²+v), T = 1+a+b, R = Σ r_iε_i, t_1 = 1, t_2 = 1+2b = v+(d−1)²/2, t_3 = 1+2a = t_2+2d, t_4 = t_2+t_3−1.
S4 := Σ_k Pr(|R| > t_k) (strict). Splitting on the two leader signs and using the symmetry of R: Pr(win) = S4/8.
Peel m weights: p = (a,b,r_1..r_m), C = 2^m, X = rest, Var X = v − Σ_{i≤m} r_i², u_η = η·p − T (4C patterns),
N(y) = #{η : u_η + y > 0}, H(y) = N(y)+N(−y)−C. Then Pr(win) = E N(X)/(4C) and, X being symmetric,
E H(X) = 2E N(X) − C = C·(S4 − 1).  ε = EN/ED, EN ≥ 0, ED > 0 integers.

**(1) Budget lemma.** S4 ≤ 1 − ε ⇔ E H_ε(X) ≤ 0 with H_ε(y) := H(y) + εC = N(y)+N(−y) − (1−ε)C.
Pointwise bounds: on cell i (i ≤ J|y| ≤ i+1, 0 ≤ i < N_*) H(y) ≤ H_i := min(n_i − C, 3C), n_i the relaxed win count
(per-pattern strict tests against τ, grouped counts min'd with the caps of (2)); on the exterior J|y| ≥ N_*, H ≤ 3C =: H_{N_*}.
The cap is sharp (N(y) = 4C, N(−y) = 0 for large y), so the cap of the ε-score is (3+ε)C, NOT 3C. Integer form:
  K_i := ED·H_i + EN·C ≥ ED·H_ε(y) on cell i,   K_{N_*} = (3·ED + EN)·C.
* Quadratic ε-test: ∃ rational t ≥ 0 with K_i ≤ ED·t·(2i² − B) for 0 ≤ i ≤ N_* (B = ⌈2J²U_*⌉ ≥ 2J² Var X).
  Proof: on cell i, 2J²y² ≥ 2i² and t ≥ 0, so H_ε(y) ≤ t(2J²y² − B) for every real y; E H_ε(X) ≤ t(2J² Var X − B) ≤ 0.
  X ≡ 0 is the case y = 0, cell 0. Any positive rescaling of t is the same test; existence of t is decidable exactly
  (max over cells with 2i² > B of K_i/(2i²−B), and 0, must be ≤ min over cells with 2i² < B of (−K_i)/(B−2i²); K_i ≤ 0 where 2i² = B).
* Piecewise-linear ε-test: integers F_0 = 0 ≤ F_1 ≤ … ≤ F_{N_*} and a scale Δ > 0, f(i/J) = J·F_i/Δ interpolated, constant
  beyond N_*/J, odd. J_* := −H_ε, G(y) = y f(y) − H_ε(y). On cell i: ED·Δ·G(y) ≥ ED·i·F_i − Δ·K_i =: Ĝ_i (exterior included).
  Tests: Ĝ_i ≥ 0 for all i; and for all grid corners −N_* ≤ x < y ≤ N_*, y − x ≤ M = ⌈2Jc'⌉, and every admissible signed cell pair
  (i ∈ {x−1,x}, j ∈ {y−1,y}, clipped to [−N_*−1, N_*], j − i ≤ M):  ED·B·(F_y − F_x) ≤ (y − x)(ĝ_i + ĝ_j), ĝ_j = Ĝ_{max(j,−j−1)}.
  Proof: (F) with λ = 0: E[X f(X)] = Σ w_i² E[(f(X_i+w_i) − f(X_i−w_i))/(2w_i)]; (S) with V_* = B/(2J²) at the pair
  (X_i − w_i, X_i + w_i), separation 2w_i ≤ 2c' ≤ M/J, gives E[X f(X)] ≤ (Var X/V_*)·E G(X) ≤ E G(X) (G ≥ 0, Var X ≤ V_*),
  i.e. E[−H_ε(X)] ≥ 0. (S) at grid scale is B(F_y−F_x)/(JΔ) ≤ ((y−x)/J)(G+G); multiply by ED·Δ·J. Affine-in-corners, exterior
  projection and empty-sum (G(0) ≥ 0) arguments are those of [E] 3.3 and do not involve the budget. The scale Δ is a free
  positive number (any Δ gives a legitimate f); a certificate storing "D" may mean Δ = D or Δ = D·ED — both are instances.
* Leaf ⇒ (M): a configuration in a Q/L leaf box (after the reductions of (4)) has H(y) ≤ H_i pointwise, Var X ≤ U_* ,
  steps of X ≤ c'; the passed test gives E H_ε(X) ≤ 0, i.e. S4 ≤ 1 − ε. A K leaf gives S4 ≤ 1 − ε iff ε ≤ ε_K of (3).
  P/X/S nodes carry no inequality.
* Budget-independent: root grid, reachability, P (emptiness), X/S coverage, tightening, τ_1..τ_4, U, U_*, c', N_*, B, M,
  all win counts n_i and the caps 5/9/42/112, the K interface hypotheses. Budget-dependent: only K_i (the term EN·C and
  the factor ED), the Q and L inequalities through K_i, and the admissibility ε ≤ ε_K of K leaves.

**(2) Caps are count statements.** Each bounds #{(η,±): η in the group, u_η ± y > 0} for every y ≥ 0 and every vector, using only
T² = 2(|p|²+Var X) ≥ 2|p|² and Cauchy–Schwarz (a convex combination of sign rows with mean μ, |μ|² ≤ 2, has mean score ≤ 0):
m=3 {a+, one minus among b,r1,r2,r3}: flips of b,r1,r2 have u ≤ 0 (r1+r3−r2−1 ≤ 0) ⇒ ≤ 1 win at −y, ≤ 4 at +y: 5.
m=4 {one minus among a,b,r1,r2} ∪ {minus exactly r3,r4}: weights 1/6×4, 1/3; μ = (2/3×4, 1/3×2), |μ|² = 2 ⇒ not all five exceed y ≥ 0: 9.
m=6 two minuses among 8: per perfect matching μ = ½·1, |μ|² = 2, Σu ≤ 0 ⇒ ≤ 6 wins (k = #{u>y} ≤ 2: 6; k = 3: fourth < −3y: 6; k = 4 impossible); 105·6/15 = 42.
m=8 a+, three minuses among 9: per triple partition μ = (1, ⅓×9), |μ|² = 2 ⇒ ≤ 4; 280·4/10 = 112.
No budget appears; they bound N(y)+N(−y), from which (1−ε)C is subtracted afterwards. Valid for every ε.

**(3) Black-box leaves.** Certified statement ([E] 6.1/6.2; in σ-units Z = R/σ, s = h/σ, thresholds s, z, y, w = t_k·s): the verifier bounds
10⁻⁹Σ_j C_jφ(jω) + 2Σ_i exp(−(2π/ω − t_i)²/2) ≥ E P(cos ωZ) + Σ_i Pr(|Z| > 2π/ω − t_i) ≥ Σ_i Pr(|Z| > t_i) ≥ S4, t_i lower
bounds of the four thresholds on the region (capped at 4). So the certified quantity IS an upper bound for the same S4.
Domain 1 (c_* ≤ 3/10, 3/10 ≤ s ≤ 2, every r = d ≥ 0: rectangles r ∈ [0,1] + line r ≥ 1): start regions [3/10,2]×[0,1] and
[3/10,2]×{1}, closed bisection; `verify` appends one value per certified region; printed value = max(values).
Domain 2 (3/10 < c_* ≤ 347/1000, 7/20 ≤ s ≤ 2): same with [7/20,2]. Skipped regions are infeasible for the domain.
Re-run by me (logs/runs.jsonl 2026-12-21T23:34Z; logs/r6CVB_cond.out, r6CVB_condext.out):
  conditional: "Certified boxes 113, Largest upper bound 999996059169648829/10^18";
  conditional_extension: "Certified boxes 120, Largest upper bound 999995276479364489/10^18".
Independent reviewers: G3a (own Sturm code, 1e-40 enclosures, tiling by measure identity) all 113: max 1 − 3.952e-6; all 120:
max 1 − 4.749e-6; G3b (own interval code, own Bernstein, exact tiling): 0.999996059 resp. 0.999995251, each ≤ the script value.
Hence for EVERY configuration of domain 1 with s ≤ 2: S4 ≤ 1 − 3940830351171/10^18; domain 2: S4 ≤ 1 − 4723520635511/10^18.
For s > 2 section 6 only has Chebyshev (4/s² < 1, no uniform margin) — irrelevant here: v ≥ 1/4 ⇔ s = 1/√v ≤ 2, and s = 2
(v = 1/4) lies in the closed start regions. **ε_K := 3940830351171/10^18 (≈ 3.9408·10⁻⁶): a K leaf supports exactly ε ≤ ε_K**;
3·10⁻⁶ passes, 10⁻⁵ must fail. Interface (budget-free, unchanged): K needs v̄ ≤ 7/2 and 10000c² ≤ 1156·v̲ with c ≥ r_1 (largest
step of the whole residual: tightened hi_1 if m ≥ 1, else the cap). Then σ² = v ≥ 1/4 > 0, c_*² = r_1²/v ≤ 0.1156 ⇒ c_* ≤ 0.34 ≤ 0.347,
s ≥ √(2/7) > 7/20 > 3/10, s ≤ 2; so the configuration is in domain 1 or domain 2 (according as c_* ≤ 3/10 or not), ordering
a_2 ≥ a_3 holds, every d ≥ 0 is covered. Nothing in the interface depends on the budget.

**(4) Reductions with margin.** 1 < d < 2: a' = b+2−d. (d'−1)² = (d−1)² ⇒ normalisation identity holds; with h' = √2/(1+a'+b)
the vector h'(a',b,r) is a sorted (a' > b ≥ r_1) unit vector with √2 − h'(a'+b) = h', same residual in its h'-units ⇒ n = 0,
same v, d' = 2−d ∈ (0,1). R has the same law; t_1,t_2 unchanged, t_3' = t_2+2(2−d) < t_3, t_4' < t_4; tails are nonincreasing in
the threshold ⇒ S4(orig) ≤ S4(reflected) ≤ 1 − ε. The margin transfers unchanged. Ray d ≥ 2: no reduction; the leaf tests are
applied to the actual vector with the valid lower bounds τ_2 ≥ max(1+2r̲_1, v̲+½), τ_3 ≥ max(τ_2+4, v̲+9/2), τ_4 = τ_2+τ_3−1, no
upper bound on b, step cap 1; margin as for any leaf. v < 1/4: S4 ≤ Σ v/t_k² ≤ 4v < 1 — strict, but the margin 1 − 4v is not
uniform (→ 0 as v → 1/4); at v = 1/4 exactly Chebyshev gives only ≤ 1, so the endpoint v = 1/4 must come (and does) from the cover
(root v-interval [64,80]/256 closed).

Checker design fixed here (before reading r6CV code): Q accepted iff a t ≥ 0 exists (decided exactly from K_i, no witness
needed; the stored t is additionally tested and counted); L accepted iff the stored F passes with Δ = D or with Δ = D·ED;
K accepted iff interface holds and EN·10^18 ≤ 3940830351171·ED.

**Stage 1 frozen**: `date -u` = Mon Dec 21 23:38:05 UTC 2026; sha256 of this memo up to the line above =
ebb81b23d1beb96da5906ecac9f718a1ebd74e6b26db9aebe60cf2b99983e47a. (Before the freeze I had seen of the round-6 material only
the registry statement; the certificate line format was looked at immediately after.) Everything below was written later.

## Stage 2 (all runs in logs/runs.jsonl, 2026-12-21T23:34Z–23:53Z; g++ 13.3 -O2, Python 3.13.18, one core, nice)

Inputs: e3A.txt sha256 df943add…3edd91, e3B.txt 79f4a6ea…ebe1b (read-only); round-5 certA 686d0eac…, certB f24f7c37….
Own files: src/r6CVB_check.cpp (f44d09d8…; derived from src/r5CVA_check.cpp a438c56e…, every kept line re-derived: tightening,
τ, U, cap, cell indices i ≥ ⌊JQ/2W²⌋ / i ≤ −⌊JQ/2W²⌋−1, group predicates, corner/cell admissibility, sweep coverage, root grid,
reachability), src/r6CVB_trace.py (d8806e82…), src/r6CVB_mutate.py (c834329f…), src/r6CVB_scan.py (d294d449…).

**(a) Own checker, budget exactly as in Stage 1** (K_i = ED·H_i + EN·C; Q: stored t under scale t or t/ED, plus witness-free
existence of t; L: stored F with Δ = D or D·ED; K: interface and EN·10^18 ≤ 3940830351171·ED and v̲ ≥ 1/4).
* e3A+e3B, ε = 3/10^6 (logs/r6CVB_check_e3_eps3.out): **ACCEPT, 561,018 nodes: P 439, K 6,222, Q 373,566, L 109,043, X 49,333,
  S 22,415, U 0; 0 failures; roots 2,652 = 156×17 (v ∈ [1/4,10] in 156 closed intervals × d ∈ 16 closed intervals of [0,1] + ray
  d ≥ 2); unreached nodes 0**; 314,170,679 distinct corner pairs. Counts identical to the worker's report. All Q witnesses are in
  scale t/ED and all L witnesses in scale Δ = D·ED (D = 1); a t ≥ 0 exists for all 373,566 Q leaves (witness-free test).
* Sanity 1, ε = 0 on round-5 certA+certB: ACCEPT 560,392 nodes (as audited in round 5).
* Sanity 2, ε = 3/10^6 on the ROUND-5 certificates: REJECT, 448,695 leaf failures = all 373,181 Q (stored t is tight for budget 1;
  for 3,054 of them NO t ≥ 0 exists at 1 − ε: boxes with max H_i = 0 on a cell with 2i² ≤ B) + 75,514 of 108,887 L. K 0, structure 0.
* Sanity 3, ε = 1/10^5 on e3A+e3B: REJECT: all 6,222 K (margin) + 370,434 Q + 109,043 L.
* Sanity 4, ε = 0/10^6 on e3A+e3B (same witness scale): ACCEPT all (valid at 1 − ε ⇒ valid at 1).
* K-margin boundary on sub-certificate A15 (root row k = 15; 725 K leaves): ε = 394083/10^11 < ε_K: 0 K failures (worker's checker
  passes the K leaves, then stops at an L for scale); ε = 394084/10^11 > ε_K: 725/725 K rejected, worker's: "eps exceeds black-box margin".
* Negative control (caps disabled, ε = 3/10^6): 8,320 leaves rejected (7,902 Q, 418 L): caps are load-bearing, checker not vacuous.

**(b) Worker's round-6 section and src/r6CV_check.cpp (88672d97…), read after (a).** H^ε_i = min(ED·ĉ_i, 4C·ED) − (ED−EN)C
= ED·min(ĉ_i − C, 3C) + EN·C = my K_i; exterior (3ED+EN)C = my K_N; Q: H^ε_i·td ≤ tn(2i²−B) (t absorbs ED); L: G_i = iF_i − D·H^ε_i
(Δ = D·ED) and B(F_y−F_x) ≤ (y−x)(g_i+g_j); K: EN·10^18 ≤ ED·(10^18 − 999996059169648829). **All agree with Stage 1; first disputed
step: none.** Worker's checker compiled by me from source, full e3A+e3B, ε = 3/10^6: ACCEPT, identical counts (1,236,115,671
cell-pair corner tests). Node-level disagreements between the two checkers: none. Notes (not soundness): (i) the worker's v < 1/4
argument (b > 0 ⇒ (d−1)² > 3/2 ⇒ d > 2.22, t_3,t_4 > 5.18, S4 < 2.075·v < 0.519) is correct and stronger than my Stage-1 remark;
rederived. (ii) Its checker has no reachability/cycle test (mine: 0 unreached) and on a U leaf prints an "ACCEPT …" line before
"COVER INCOMPLETE" (exit code 3) — rely on the exit code. (iii) It forces M ≥ 1 (stronger).

**(c) Traces** (Fractions; logs/r6CVB_trace_s20261221.out, r6CVB_trace_s31337.out): **5,600 exact configurations, 0 failures**
(2,000 random; 3,600 near-extremal in 12 families: near (1^N) N = 5..14 incl. (1^11), near (2,1^k) k = 4..10 incl. (2,1^7), 12–60
equal small steps, r_1 = 1 exactly, v = 1/4 exactly (ray), v = 10 exactly, d ∈ {0,1,2} exactly, mesh ties, two-value K region,
weights ≈ 1/2, v = 7/2, 8–12 equal weights). Boundary hits: a₃ = h 1,173; d = 0 680; d = 1 309; d = 2 447; v = 1/4 301; v = 10 303;
reflected (1<d<2) 628; ray 2,329. Leaves: Q 3,010, L 1,946, K 644; peel depth 6/7/8: 140/114/114. Per configuration: S4 by
enumeration ≤ 1 − ε (original and reflected), reflection does not decrease S4, raw-box containment to a leaf (never P, never
"no child"), derived τ/U/cap/tightened bounds at the point; K: c_* ≤ 347/1000, 7/20 ≤ s ≤ 2, b ≥ r_1, ε ≤ ε_K; Q/L: H(y) ≤ H_i on
the support (both cells at boundaries), the identity C·(S4 − 1) = E H(X) exactly, E H(X) + εC ≤ 0, Q inequality pointwise,
L: G_ε ≥ 0 and (S) at every actual pair. Largest S4 seen: 15/16 (near (2,1^7)).
Exact integer scan (irrational h by squaring; logs/r6CVB_scan.out): N = 3..8 entries ≤ 10, N = 9..13 entries ≤ 5, N = 14..22
entries ≤ 3: 52,713 sorted vectors, 26,275 in the domain of (M), 249 with a₃ = h exactly: **0 violations**; max S4 = 15/16 at
(10,9^7) [also (2,1^7)], 29/32 at (1^11).

**(d) Mutants** (logs/r6CVB_mutate_s7151.out, seed 7151; sub-certificates A15 = row k = 15 of e3A, B60 = row k = 60 of e3B, both
accepted unmodified by both checkers; worker's checker = copy ee7fc5c9… whose only change disables the root-count die):
**135 invalid mutants in 23 classes — survivors: 0 (mine), 0 (worker's).** Classes: Q t=0, t·10^7, td=0, t<0; L F_N=0, adjacent
swap, F→10^15, truncated, L→K, L→U; Q→P; leaf v narrowed; last r lower end raised; cap lowered; leaf dropped; orphan; reparent;
split child narrowed; X first child dropped; duplicate id; **Q witness valid at budget 1 but not at 1 − ε (12; t = largest
multiplier admissible at ε = 0, invalidity at ε verified in exact Python)**; K with v̄ > 7/2; K with step bound raised.
**K leaf with ε above its margin**: the (certificate, ε) pairs of (a): ε = 394084/10^11, 4/10^6, 1/10^5 on A15 and 1/10^5 on the
full certificate — rejected by both checkers at the K leaves. Plus 3 full-grid root mutants (logs/r6CVB_rootmut.out: last root
block dropped; root k=60 j=0 v̲ 1024→1025; root k=61 j=3 d̲ 48→49): rejected by both (unmodified worker source).

**(e) Consequence.** (M) [this audit] + the worker's v < 1/4 bound give: every n = 0 vector with v ≤ 10 has S4 ≤ 1 − 3·10⁻⁶,
i.e. tail ≤ (1 − 3·10⁻⁶)/8. With A7 (C-0076: n = 0, N ≥ 3 ⇒ c₀ > 0) and A6 (C-0075: h > 0, v ≥ 10 ⇒ ΣT ≤ κc₀, κ < 1):
8·tail = 1 − c₀ + ΣT ≤ 1 − (1−κ)c₀ < 1 for v ≥ 10; A8 (C-0076) gives tail < 1/8 for v ≤ 1/4 independently. The three ranges
v ≤ 1/4, 1/4 ≤ v ≤ 10, v ≥ 10 overlap at closed endpoints, a₃ = h is n = 0 in all three (cover closed at r_1 = 1), h > 0 for N ≥ 3 (A4).
**Hence no vector with n = 0 and N ≥ 3 attains 1/8, including a₃ = h, v = 1/4, v = 10** — given A6/A7 (registry CHECKED, not
re-derived here) and the section-6 certificates. No uniform margin for v > 10 (A9), none claimed.

## One page

* **Precise claim.** (M): sorted unit vector, n = 0, 1/4 ≤ v ≤ 10 ⇒ Pr(|R|>h)+T₂+T₃+T₄ ≤ 1 − 3/10^6. Status: **CHECKED** by this
  reviewer (independent rederivation of the budget lemma + own checker accepting all 561,018 nodes), CONDITIONAL on the two
  section-6 statements (CHECKED by G3a/G3b; maxima re-run here, proofs not re-derived here). first_disputed_step: null.
* **Proof.** Stage 1 (1)–(4) + accepted certificate (root grid, coverage, leaves) + ε = 3/10^6 ≤ ε_K = 3940830351171/10^18.
* **Sources** (all local, read 2026-12-21; no network): memos/external_round4.md §§1–3 (lines 1–204), §6 (415–552);
  memos/audit_cover_n0.md; src/r5CVA_check.cpp; memos/audit_r4_G3a.md, audit_r4_G3b.md (verdict/maxima lines by grep);
  memos/packet_round6.md (A4, A6–A9); memos/audit_eq_A.md (A6–A8 lines); memos/cover_n0.md "Round 6" and src/r6CV_check.cpp (Stage 2b only).
* **Worst example.** Exact S4 = 15/16 at (2,1^7) and (10,9^7); 29/32 at (1^11): the true margin is ≈ 1/16; ε is limited only by
  the black box (ε_K ≈ 3.94·10⁻⁶), whose tightest region is s ∈ [4783/5120, 15/16], r ∈ [0,1/128] (G3a).
* **Falsification test.** An n = 0 vector, 1/4 ≤ v ≤ 10, with S4 > 1 − 3·10⁻⁶ (for N ≤ 21: tail = 1/8 exactly); or an exact
  configuration lying in no leaf / in a P leaf / violating H(y) ≤ H_i. 5,600 traces + 26,275 scanned vectors: none.
* **Not checked.** Section-6 proofs and enclosures (statement, script maxima and reviewers' verdicts only); A6/A7/A8 and Theorem 3;
  no sanitizer build (products in __int128, ED ≤ 10^12 enforced); my checker shares its structure with CVA's (common-mode risk
  mitigated by the worker's direct-count checker agreeing on every node and by exact point traces); mutants on two root rows
  + 3 full-grid; (S) verified at actual pairs only in traces; ε > 3·10⁻⁶ not examined (worker's exploration is NUMERICAL).
* **Deviations.** Q/L accept the stored witness under either of two scales (both instances of the lemma; fixed in Stage 1 before
  seeing the worker's convention). Mutation script patched once (reason strings) and re-run with the same seed. Worker's
  checker run as an unmodified compile for full-grid runs and as a root-count-patched copy for sub-certificates. HINTS.md not
  opened (HINTS_STATUS.md says released: true; the launching task said not to). No commit, no push, no existing file modified
  except appends to logs/runs.jsonl (runlog) and logs/uncovered.md.
* **Next step.** Director: set C-0083 to CHECKED (reviewer CVB, dependencies: section-6 claims, C-0013); if a larger ε is wanted,
  it needs a tighter black box or a cover without it (worker's rows k = 4..37 open at ε ≥ 1/1000).
