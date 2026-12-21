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
