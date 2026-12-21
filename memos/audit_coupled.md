# Audit S: coupled-tail rows, Lemma M, ENT, ENT certificates, PT-ENT (Phase 5 T2 review)

Auditor S (Opus). Did not write the work under review. HINTS.md was not opened. Order: I read TARGET.md, CLAUDE.md, HINTS_STATUS.md, claims C-0013/15/22/28/33, memos/audit_reductionE.md, and the fake-law atoms in memos/duality.md, route_lp.md, route_lp2.md and route_threestep.md. I then derived A, B and C and ran src/audS_blind.py. Only after that did I open memos/route_coupled.md, memos/obstruction_table.md and src/lp3_*.py.

## Verdicts
- **A: CHECKED.** All three inequality families follow from symmetry plus E Y² ≤ 1. The exact slack of (ii) is (1 − E Y²)/2. All four fakes satisfy every family. "LP value unchanged" is CHECKED only in the form "every listed fake is feasible for the added rows". Lemma B (row-wise redundancy in the mesh LP) was read, not rederived.
- **B: CHECKED.** Proof below, plus an exact run.
- **C: CONDITIONAL** on Haagerup 1981 (Studia Math. 70, 231–283), namely E|S|^p ≤ E|G|^p q^{p/2} for p ∈ (2, 2+δ). I have no elementary proof. The derivative step is proved. The source is unread: doi.org redirects to impan.pl, which is blocked (logged). No exact test violates it.
- **D: CHECKED, given ENT,** so the 3 cells are CONDITIONAL on C only. My own verifier uses only the 3 dual multipliers and no mesh. It reproduces each bound to 10 digits and gets bounds ≤ the worker's.
- **E: CHECKED** for the families listed (Lemma R′ by a finite family; see below). PT-ENT blocks the **one-peel** LP only. It is **not** a feasible law for any exact two-peel structure (shown below). Whether LP3 fails at that cell is NOT AUDITED.

## Proved blind
**A.** Let Y be symmetric with E Y² ≤ 1.
- **(i-a)** Pointwise, a^p 1{|y|≥a} + (b^p − a^p) 1{|y|≥b} ≤ |y|^p. Check the three cases |y| < a, a ≤ |y| < b and |y| ≥ b. Symmetry is not used.
- **(i-b)** For y ≥ 0, Σ_{k≥1} 1{y ≥ √k} = ⌊y²⌋ ≤ y². So the sum is ≤ E[Y² 1{Y>0}] = E Y²/2 ≤ 1/2.
- **(ii)** Let f be the LHS weight function.
  - f(y) ≥ 1 − y² on (0, 1]. At knots, f is the average of the two adjacent weights. Degenerate segments ⟨c,c⟩ (either convention) only add weight.
  - f(0) = 1/2 exactly.
  - Both RHS weight functions are ≤ (y² − 1)₊ (telescoping for the first; knot averaging for the second).
  - So LHS − RHS ≥ ½P(Y=0) + E[(1−Y²)1{Y>0}] = ½P(0) + P(Y>0) − E Y²/2 = (1 − E Y²)/2 ≥ 0.
  - The half-weight at 0 exactly cancels the atom at 0. This is the endpoint subtlety, and it holds.
  - Sharpness: sup RHS = E[(Y²−1)1{Y>1}] (d at the atoms above 1). inf LHS = ½P(0) + E[(1−Y²)1{0<Y≤1}], approached by knots just below the atoms. So the infimum slack is exactly (1−E Y²)/2, which is 0 at unit variance.
- **Normalisation in Reduction E (C-0013).** Each family must be applied to the sum it constrains, divided by r with r² ≥ its variance:
  - Y = R/√Q (C-0015 with Q = 16/25; C-0022 R with Q = 3/2; C-0033 R with Q = 2);
  - Y = R′/√q with q = x − μ² (C-0022: 5/4; C-0033: 23/16; PT-ENT: 343/256);
  - Y = R₃/√Q₃ (C-0028: 23/25).
  - With r² smaller than the variance, the rows are not valid.
- **Finite reduction.**
  - (i-a): a²P(|Y|≥a) is nondecreasing on each (previous atom, atom], so the sup over (a, b) is attained with a, b in {0} ∪ atoms.
  - (ii): the closed forms above, plus an exhaustive search over knot menus (atoms ∪ midpoints, all subsets).
- **Result** (logs/audS_A.out): all 6 laws (C-0015 R, C-0022 R′/R, C-0028 R₃, C-0033 R′/R) pass. The exact margin of (ii) is 0 in every case.
  - (i-a) has slack exactly 0 for the two-atom laws C-0022 R′ and C-0028.
  - (i-b) values: 21/64, 379/1680, 23/50 and 685068959609/1496693698500.

**B.** Expand both sides multinomially. Odd exponents vanish. For the even multi-index 2β the coefficient (2k)!/∏(2β_i)! · ∏a_i^{2β_i} ≥ 0 is the same on both sides, and it is multiplied by 1 (Rademacher) or by ∏(2β_i−1)!! ≥ 1 (Gaussian). Σa_iG_i ~ N(0, q), so the Gaussian side is (2k−1)!! q^k. Exact run: 7716 checks (n ≤ 8, entries 1..5, k ≤ 6), 0 violations, ratio 1 only at k = 1 (logs/audS_M.out).

**C.** The constant: E|G|^p = 2^{p/2}Γ((p+1)/2)/√π, and d/dp at p = 2 equals ½(log 2 + ψ(3/2)) = ½(2 − γ − log 2) = ½E[G² log G²]. Put f(p) = E|S|^p q^{−p/2}. Then f(2) = 1 = E G², and f′(2) = E[S² log(S²/q)]/(2q). If f ≤ E|G|^p on (2, 2+δ), the one-sided difference quotients give ENT.
- Elementary attempts fail:
  - Gaussian replacement via Jensen in r = s² needs h″ convex. For h = y² log y², h″ = 4 log|y| + 6 is concave.
  - The kernel identity y² log y² = 4∫₀^∞(cos ty − 1 + t²y²1{t<1}/2)t^{−3}dt − 4I(1)y² reduces ENT to ∫₀^∞(∏cos(a_i t) − e^{−t²/2})t^{−3}dt ≤ 0. That is Haagerup's p → 2 case, and the integrand is not pointwise ≤ 0.
  - So C stays CONDITIONAL.
- Exact test (logs/audS_ENT.out): logs bracketed by the atanh series to < 1e-15; γ bracketed to 1e-20.
  - Equal weights n = 1..100 all lie strictly below c = 0.7296371545. The gap is ≈ 0.30/n, so the sup is approached from below as n → ∞.
  - The approach is not monotone: odd and even n interleave (n = 2: 0.6931; n = 3: 0.5493; n = 100: 0.72669).
  - 795 mixed lists: 0 violations.

## After reading
**Deviations from my derivation (none change a verdict).**
1. The table's "(i)2 sup over all level sets = E Y² = 1" holds for the multi-level form (2.5). For the two-level (2.3) form the sup is < 1 when there are ≥ 3 nonzero atoms (C-0015: slack 45/256).
2. Lemma A(c), "(17) tight for every law": the infimum slack is (1 − E Y²)/2, so it is tight only at unit variance.
3. Finding 5, "Only C-0028 is lifted": it is lifted by F/M, not by (i)/(ii). The wording is misleading.

**D.** My verifier is src/audS_entcert.py (logs/audS_entcert.out, runs.jsonl). It reads only the duals (V−, HO at v ∈ {8, 127/16}, ENT) and proves the following for **all** s ≥ 0, with no mesh:
c̄(s) − y_V s² − y_H 1{s≥v} − y_E s² log s² ≤ M.
- **Envelope.** c̄ is my own sup over the cell of ½[g(s+μ) + g(|s−μ|)], with A, B, C from C-0013.
  - Near cuts: min over μ of max(1+μ, x₀−μ), max(1+μ, x₀+½−μ), max(1+3μ, 2x₀−μ).
  - Far cuts: A₀+μ₀ etc. The branch μ − s > cut is empty.
  - Negative terms: −1{s ≤ 1−μ₁} and −1{μ₁−1 ≤ s ≤ μ₀+1}.
- **Smooth part.** u(s) = −y_V s² − y_E s² log s² is unimodal with max y_E e^{−1−y_V/y_E}. Exp and log are rationally bracketed.
- **Final bound.** bound = M + y_V vhi + y_H·2e^{−v²/2vhi} + y_E·max_{q∈{vlo,vhi}}(q log q + c q). The maximum over q sits at an endpoint because the function is convex.
  - Results: −0.0095085330, −0.0442445460 and −0.0117987119, each ≤ the worker's bound.
  - Since E g ≤ bound < 0, S holds on the closed cell.
- **Falsification of my verifier.** With y_E scaled by 9/10 the bound is +0.060; with y_V = 0 it is +0.303 (logs/audS_entcert_falsify.out).
- **Worker's ENT row (src/lp3_entropy.py `ent_row_exact`).** It is valid:
  - the per-atom minimum of s² log s² is taken at the endpoints, or bounded by −0.36788 ≤ −1/e when the atom meets (3/5, 61/100) ∋ e^{−1/2};
  - the tail uses s² log s² ≥ s² log t_N²;
  - C_HI uses lower brackets of γ and log 2, so C_HI ≥ c;
  - the q range [x₀−μ₁², x₁−μ₀²] contains q = x − μ².

**E.** src/audS_ptent.py (logs/audS_ptent.out):
- masses sum to 1, Var R′ = 343/256 = q, and E g is exactly 1519852483981067/18888849289310000;
- F− ≤ E s⁴ = 4.1931 ≤ F+;
- M6 through M12 hold for R′ and R;
- ENT for R′: 1.36757509 < 1.36957509 (lower bracket), so the margin is 0.002, as designed; R: 2.580 < 2.846;
- Hoeffding holds at every atom (min ratio 1.515 for R′, 1.844 for R);
- Tomaszewski: 0.6130 (R′) and 0.8065 (R);
- (i-a), (i-b) and (ii) hold for R′ and R;
- Lemma R′ (step bound μ): max LHS − RHS = 0.
  - For fixed (ℓ, u) the α-minimisation is exact (candidates: atoms, atoms − ℓ and α_max).
  - The (ℓ, u) family (u at atoms, ℓ − 2μ ∈ atom differences) is *not* proved exhaustive.
- **Two-peel.** The top atom T of R′ forces an atom at T − 2m₂ with mass ≥ P(R′ = T). The only candidates are m₂ ∈ {13/16, 3/4, 23/32}, and exact deconvolution gives negative mass for each (logs/audS_deconv.out). So PT-ENT is not |m₂ε′ + R″| for any m₂ ∈ (0, μ] and any law of R″. It blocks the one-peel LP only.

## Not checked
- Lemma B and the 57-cell "Δ = 0" run (worker's own run).
- Haagerup's theorem itself.
- The lp2 mesh and objective code, which my verifier bypasses.
- The (ℓ, u) exhaustiveness of Lemma R′.
- Whether LP3 certifies [2, 9/4] × [25/32, 27/32].
- The 217 not-run cells.

**Falsification test:** run ENT exactly on lists with 9 to 14 nearly equal weights plus one large weight, looking for a value > c. Any hit refutes the 3 cells. **Next step:** run LP3 at [2, 9/4] × [25/32, 27/32] with ENT and search for a two-peel fake.
