# Route coupled: coupled-tail inequalities (i) and (ii) in the duality LPs (Phase 5 T2, duality, 2026-12-21)

## Core (one page)

**Definitions.**
- Same setting as route_lp2: h = 1, x = Q/h², μ = m/h. The peel is R = mε + R′, s = |R′|, ν = law of s, and q = E s² ∈ [vlo, vhi].
- (i) is Bentkus–Dzindzalieta, arXiv:1307.3451v2, p. 3, Lemma 2.1 (2.3)–(2.5). For s > 0, 0 ≤ a ≤ b and any Y: a^s P(|Y| ≥ a) + (b^s − a^s) P(|Y| ≥ b) ≤ E|Y|^s. For symmetric Y the same holds with right tails and E|Y|^s/2 (2.4). The p. 3 sum form is P(S ≥ 1) + P(S ≥ √2) + P(S ≥ √3) + ⋯ ≤ 1/2.
- (ii) is Keller–Klein, arXiv:2006.16834v4, p. 8, Lemma 3.2 (17)–(18), with the segment notation (6) on p. 4: Pr[X ∈ ⟨a,b⟩] = Pr[a ≤ X ≤ b] − Pr[X=a]/2 − Pr[X=b]/2 for a < b, and 0 otherwise. The statements were read in the PDFs (sha256 a31a2896… and bf7b852f…, fetched 2026-12-21). They match the external review.

**Findings.**
1. **(i) at s = 2, (i)Σ and (ii) carry no information beyond symmetry + E Y² ≤ 1 (Lemma A, proved below).** Hence every fake law that matches the variance satisfies them, so C-0015, C-0022, C-0028, C-0033 all do (exact witnesses in memos/obstruction_table.md). In the mesh LPs of route_lp2 they are implied row by row by V−, ST2 and Σν = 1. The same holds for (i) at s = 4 via F+ and ST4 (Lemma B). Run: on all 57 FAIL cells, adding the KK17/KK18/BD2/BD4/BDsum rows changes the LP2 value by **exactly 0** in every cell (max decrease 0; logs/lp3_coupled_fail.out).
2. **(i) at s = 2k ≥ 6** needs an upper bound on E|Y|^{2k}. The bound E S^{2k} ≤ (2k−1)!! q^k holds for every Rademacher sum (Lemma M, elementary). Rows M6 and M8 lower the LP2 value on 15 of the 57 FAIL cells, by at most 0.0083, and certify **no cell** (one-peel or the recorded failing two-peel piece).
3. **The one new lever is ENT:** E[s² log(s²/q)] ≤ (2 − γ − log 2) q. This is the p → 2⁺ derivative of E|Y|^p ≤ E|G|^p (Haagerup 1981 for 2 < p < 3; **source not read**, doi.org → impan.pl blocked, logged).
   - With ENT, M6/M8 and the lp2 rows, **3 FAIL cells certify with exact rational duals**: [13/8,7/4]×[25/32,27/32], [7/4,15/8]×[27/32,29/32] and [2,17/8]×[29/32,31/32].
   - The exact bounds are ≈ −0.0095, −0.0442 and −0.0118. Each certificate uses only the rows ENT, HO (Hoeffding) and V−.
   - The real integer residuals that hit these cells (186, 148 and 141 hits) pass every row and the chain.
   - **Status: CONDITIONAL (Haagerup) and PROPOSED (row builder written by me, unreviewed).** The certificates are in logs/lp3_entropy_certs.json (sha f4b127e5…).
   - Falsification test of ENT on 2001 integer lists (entries ≤ 5, length ≤ 9), using exact log brackets: max 0.70461 at 1^8, below c = 0.72964, with 0 violations.
4. **Surviving fake law at a failing cell (EXACT-FINITE).** PT-ENT is at (x, μ) = (2, 13/16) ∈ FAIL cell [2,9/4]×[25/32,27/32]. The law of |R′| is {377/2000, 627/2000, 47/125, 3627/2000} (masses in the obstruction table), and E g(|R|) = 1519852483981067/18888849289310000 ≈ 0.0805 > 0.
   - It satisfies V exactly, F±, M6/M8/M10, ENT (margin 0.002), Hoeffding at every atom (for R′ and R), T1, T2, Lemma R′ with step bound μ (max far − near = 0) for R′ and R, (i) in every form, and (ii).
   - NUM: E|Y|^p ≤ E|G|^p on p ∈ [2, 40].
   - So **no combination of the families in this memo certifies that cell**. The missing information is still route_lp2's "steps ≤ m" lattice rigidity near {1 ± μ}.
5. **Verdict:** (i) and (ii) cannot help any moment/window LP that already contains the exact variance identity. Neither inequality lifts any of the four obstructions. Only C-0028 is lifted, and the 4th-moment bound F already lifts it.

**Endpoint conversions used (task item 4).** For d > 0, P(R′ ≥ d) = ½ν[d,∞), which is inclusive: the mesh point d is inside. For 0 < c < d, 2P(R′ ∈ ⟨c,d⟩) = ½ν{c} + ν(c,d) + ½ν{d}. For c = 0, 2P(R′ ∈ ⟨0,d⟩) = **ν{0}** + ν(0,d) + ½ν{d}: the atom at 0 is one point of R′, so its half counts once and is not split. S uses the inclusive p = Pr(|R| ≤ 1) and the strict H. Those enter only through the unchanged lp2 objective envelope. The new rows only constrain ν, and inclusive tails dominate strict ones (ν(x,∞) ≤ ν[x,∞)).

**First missing implication.** As in route_lp2: an inequality valid for sums with steps ≤ m that forbids mass ≈ 0.4 just above 1+μ together with mass ≈ 0.6 near 1−μ … 0.38 (PT-ENT). Every coupled-tail inequality of moment type is blind to it.

**Next step.** For the fail band, use Keller–Klein Thm 3.1 (segment comparison by injection, which uses steps ≤ M) rather than Lemma 3.2. Encode it as window rows ⟨A,B⟩ vs ⟨C,D⟩ with half-atoms and re-test PT-ENT first. Separately, read Haagerup and have ENT and the 3 certificates replayed.

**Falsification test.** Replay logs/lp3_entropy_certs.json with an independent row builder. Run src.lp3_entcheck on larger lists (entries ≤ 8, length ≤ 12). Any ENT violation refutes the 3 cells.

## Proofs

**Lemma A.** Let Y be symmetric with E Y² ≤ 1.
- (a) Σ_k (b_k² − b_{k−1}²) P(|Y| ≥ b_k) ≤ E Y² for 0 = b_0 ≤ b_1 ≤ ⋯.
- (b) Σ_{k≥1} P(Y ≥ √k) ≤ ½.
- (c) (17) and (18) hold.

*Proof.*
- (a) Pointwise, Σ_k (b_k² − b_{k−1}²) 1{|y| ≥ b_k} = b_{j(y)}² ≤ y², where j(y) = max{k : b_k ≤ |y|}; the sum telescopes and the tails are inclusive. Take expectations. This is (2.5) at s = 2, and the same argument gives every s.
- (b) Take b_k = √k. The pointwise sum is ⌊y²⌋ ≤ y². By symmetry P(Y ≥ √k) = ½P(|Y| ≥ √k) for k ≥ 1, so the total is ≤ ½E Y² ≤ ½.
- (c) Let J = E[(Y² − 1)1{Y > 1}].
  - *LHS ≥ J.* Count a point y ∈ [0, 1] in the LHS with its half-atom weights.
    - An interior point of (c_i, c_{i+1}) gets 1 − c_i² ≥ 1 − y².
    - A knot y = c_i with 0 < i < n gets ½(1 − c_{i−1}²) + ½(1 − c_i²) ≥ 1 − y². With repeated knots the zero segments ⟨c, c⟩ drop out and the bound still holds.
    - y = 0 gets ½·1, which is the coefficient of P(Y = 0).
    - y = 1 gets ½(1 − c_{n−1}²) ≥ 0 = 1 − y².
    - Hence LHS ≥ E[(1 − Y²)1{0 < Y < 1}] + ½P(Y = 0) = ½E[(1 − Y²)1{|Y| < 1}].
    - By E Y² ≤ 1 this is ≥ ½E[(Y² − 1)1{|Y| > 1}] = J, by symmetry.
  - *RHS(17) ≤ J.* Pointwise for y ≥ 0, Σ (d_i² − d_{i−1}²) 1{y ≥ d_i} = d_{j(y)}² − 1 ≤ (y² − 1)₊.
  - *RHS(18) ≤ J.* An interior point of ⟨d_i, d_{i+1}⟩ gets d_i² − 1 ≤ y² − 1. A knot d_i gets ≤ ½(d_{i−1}² − 1) + ½(d_i² − 1) ≤ y² − 1 (for i = 1 only the second half). ⟨d_m, ∞⟩ = P(Y ≥ d_m) − ½P(Y = d_m).
  - Equality: RHS(17) = J exactly when the d's are the atoms above 1, and inf LHS = J along knots placed just below the atoms in (0, 1). So (17) is tight for **every** law, and the fakes match it with infimum slack 0 (exact values in the table). ∎
- *Remark.* Var = 1 is not needed; E Y² ≤ 1 suffices. Apply this to Y = R′/r with any r: then 2·LHS − 2·RHS ≥ r² − E s².

**Lemma B (LP redundancy).** Put the knots at mesh points and take any r = t_k. The ν-form row (KK17 or KK18, src/lp3_coupled.py) is Σ_j ν_j g_j ≤ vhi − r².
- Its coefficient satisfies g_j ≤ lo_j² − r² on every atom, by the pointwise bounds of Lemma A, which are constant on open gaps. On the tail atom it satisfies g ≤ t_N² − r².
- So Σ ν_j g_j ≤ Σ_bdd lo_j² ν_j + t_N² ν_tail − r² ≤ Σ_bdd lo_j² ν_j + σ₂ − r², using ST2, and this is ≤ vhi − r² by V−.
- The BD rows have coefficients lo_j² (resp. lo_j⁴, ⌊lo_j²/v⌋) with no σ term, so V− (resp. F+) dominates them.
- The same argument covers (ii) applied to R, since ½[(s+m)² + (s−m)²] = s² + m² and the relaxed coefficient is taken at m = μ₀ while vhi = x₁ − μ₀². ∎ (The value is unchanged in all 57 runs, as this predicts.)

**Lemma M.** For S = Σa_iε_i with q = Σa_i², E S^{2k} ≤ (2k−1)!! q^k.
- *Proof.* Expand both E S^{2k} and E(Σa_iG_i)^{2k} by the multinomial theorem. Only even multi-indices (2j_i) survive, with the same coefficient (2k)!/∏(2j_i)! ∏a_i^{2j_i} ≥ 0.
- The Rademacher factor is ∏E ε^{2j_i} = 1 and the Gaussian factor is ∏(2j_i − 1)!! ≥ 1. Finally Σa_iG_i ~ N(0, q). ∎
- In the LP, M6 is Σ lo_j⁶ ν_j + t_N² σ₄ ≤ 15 vhi³, because s⁶ ≥ t_N² s⁴ on the tail. M8 is analogous with t_N⁴.

**ENT (CONDITIONAL).** Let f(p) = E|G|^p − E|Y|^p, with Y = R′/√q. If f ≥ 0 on (2, 3) (Haagerup) and f(2) = 0, then f′(2⁺) ≥ 0.
- d/dp E|Y|^p at p = 2 is ½E[Y² log Y²]. For G it is ½(log 2 + ψ(3/2)) = ½(2 − γ − log 2), using ψ(3/2) = 2 − γ − 2 log 2.
- So E[s² log s²] ≤ q log q + c q.
- Row ENT: Σ_j ν_j · (rational lower bound of min over atom j of s² log s²) + (lower bound of log t_N²)·σ₂ ≤ max over q ∈ {vlo, vhi} of the upper bound of q log q + c q. The max over the q-range is attained at an endpoint because the function is convex.
- Log brackets come from the atanh series with range reduction. The remainder bound is z^{2T+1}/((2T+1)(1 − z²)). γ ≥ 0.5772156649015328, and −1/e ≥ −0.36788 is used when the atom contains e^{−1/2}.

## Run table (logs/runs.jsonl)
| UTC | command | ranges | wall | out sha |
|---|---|---|---|---|
| 17:34:43 | python3 -m src.lp3_fakes | 4 fakes + sanity: 329 int lists, entries ≤ 4, n ≤ 7, 0 violations | 0.6 s | 04bb1b09… |
| 17:41:09 | python3 -m src.lp3_coupled --cells fail --two --budget 1000 | 57 FAIL cells, LP2 base/KB/KBM + LP3 fail piece base/KBM; 0 certified; KB Δ = 0; KBM Δ ≤ 0.0083 | 263 s | a042a6f8… |
| 17:43:46 | python3 -m src.lp3_entropy 57 | EXPLORATORY float ENT rows, 57 cells (NOT evidence; logs/lp3_entropy.out) | ~3 min | see runs.jsonl |
| 17:45:36 | python3 -m src.lp3_entropy cert | 57 FAIL cells, exact ENT + M + lp2 VFHW; **3 certified** | 62 s | 97ed527b… |
| 17:46:02 | python3 -m src.lp3_entcheck 5 9 | 2001 lists, ENT exact brackets, 0 violations | 14 s | 3ed56c25… |
| 17:46:10 | python3 -m src.lp3_fakes point | PT at (2, 13/16) | 0.6 s | eaa83ed1… |
| 17:47:01 | python3 -m src.lp3_fakes pointent | PT-ENT | 0.6 s | e045a80a… |
| 17:47:01 | python3 -m src.lp3_fakes (rerun after edit) | as first | 0.5 s | 04bb1b09… |
| 17:48:16 | python3 -I -c (scratchpad ent_tab.py, not in src/) | ENT values of all fakes | <1 s | e26a2768… |

Not run: the 217 not-run cells of logs/lp2_cells.json (budget). There the KK/BD rows are provably useless (Lemma B), and M/ENT are untested. Recorded in logs/uncovered.md.
