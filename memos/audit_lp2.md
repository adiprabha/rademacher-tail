# Audit K: route lp2 (memos/route_lp2.md), Phase 4

Auditor K, 2026-12-21, 06:58 to 07:16 UTC. I did not write the work under review, made no commits and did not edit claims/. I did not open HINTS.md.
Order of work: TARGET, CLAUDE, the C-0013/18/19/20 claims and audit_lp.md first. Then route_lp2.md lines 1-30. These lines interleave statements with short proof sketches, so I saw the sketches for E1 and Lemma R′ in the same read as the statements.
I then rederived (i)-(v) myself, below, before opening src/lp2_core.py, lp2_peel2.py and lp2_cert.py. I read that code only to learn the certificate format: row names, mesh parameters δ and t_N, and how pieces are tagged.

## Verdicts
1. (i) Lemma R′ (ℓ ≥ 2m): **CHECKED.** c = (α+u+ℓ−2m)/2 ≤ u ⇔ u ≥ α+ℓ−2m. The stopping overshoot gives S_τ ∈ [c, c+m): if τ = 0 this needs c > −m ⇔ α+u+ℓ > 0, and if τ ≥ 1 it uses strictness S_{τ−1} < c. Flipping the signs after τ is an injection from {R ∈ [u, u+ℓ−2m]} into {R ∈ [α, α+ℓ)}. ℓ = 2m is allowed (the source is a single point). The proof works with any upper bound on |steps|, so μ₁ (and ν₁ for R″) are valid. The fold to |·| is exact, including the atom at 0: 0 ∈ [a,b) puts it in both I⁺ and I⁻, giving weight 1/2+1/2.
2. (ii) Envelopes E1/E2: **CHECKED.** Answer to the key question: yes, it is sound.
   - Every cut c ∈ {A,B,C} is nondecreasing in x and m.
   - The c−m terms are bounded below by θ = min_{m∈[μ₀,μ₁]} c(x₀,m)−m, and the c+m terms by c(x₀,μ₀)+μ₀.
   - The branch s < m−c is empty because c ≥ 1+2m.
   - The negative indicators are shrunk to their inner sets: s ≤ 1−μ₁ and [μ₁−1, μ₀+1].
   - The step bound μ₁ only weakens the hypothesis.
   - The decoupling loses joint information. That is the worker's "first missing implication", and it is a looseness, not an error.
   - E2: |R| =d |t+σ| with σ ∈ {±m±m₂}. The thresholds θ−ν₁, θ+ν₀, φ−ν₁, φ+ν₀ are valid. The inner sets for e = m−m₂ ∈ [max(0,μ₀−ν₁), μ₁−ν₀] and f = m+m₂ are valid, and the second tail branch is empty because c > 2m ≥ |σ|.
3. (iii) F± (E R′⁴ = 3q²−2Σw⁴, with Σw⁴ ≤ m²q), minimised over q ∈ [v_lo, v_hi]: **CHECKED.**
4. (iv) Hoeffding HO, HT2 and HT4: **CHECKED.** Layer cake gives 2e^{−t²/2q}(t²+2q) and 2e^{−t²/2q}(t⁴+4qt²+8q²). Both bounds are increasing in q, so v_hi is valid. ST2 and ST4 are trivial.
5. (v) Second peel over pieces of μ₂: **CHECKED.**
   - The moments use q″ = x−m²−m₂² ∈ [x₀−μ₁²−ν₁², x₁−μ₀²−ν₀²].
   - R″ has steps ≤ m₂ ≤ ν₁.
   - A piece with x₁−μ₀²−ν₀² < 0 is genuinely empty.
   - The case R′ = 0 is covered: m₂ = 0 lies in the piece starting at 0.
   - My coverage check confirms that the verified pieces plus the empty gaps cover [0, μ₁] for all 40 LP3 cells.
6. Certificates (item 2): **CHECKED, 535/535 verify.** My verifier is src/audit_lp2.py, which imports nothing from lp2_*/lp_cert. It is mesh-free: each row is replaced by its pointwise function f_r with E f_r ≤ b_r, and the exact sup over s ≥ 0 of Ḡ − Σy f_r is computed piecewise in u = s².
   - It also checks y ≥ 0 and every Lemma R′ hypothesis in each WIN name.
   - Cells: 205/205 new-uncond verify (165 LP2, 40 LP3), with no positive T dual. The 1/1 new-T cell (x∈[6,13/2], μ∈[15/32,17/32]) verifies with T2 > 0.
   - Worst slack: bound −1.6·10⁻⁵ at x[25/8,13/4] μ[17/32,19/32], piece ν[247/512,133/256].
   - Run: 2026-12-21T07:02:18Z, 12 s, output logs/audit_lp2.out sha256 f2419029….
7. Real residuals (item 3): **0 violations.**
   - Envelope check (logs/audit_lp2_env.out, 07:08:29Z, sha 4bcf7b51…): 2,612,778 checks that the true ½g(s+m)+½g(|s−m|) (and the four-shift version) is ≤ Ḡ. The checks cover all 206 cells, x at the corners and midpoint, m at the corners, the midpoint and the θ-crossings, m₂ ≤ m in 8 pieces, and s at every breakpoint and at ±10⁻⁹ from it.
   - Lemma R′ exhaustive (07:09:11Z, sha 957bd32a…): lists with entries ≤ 3 and length ≤ 6, half-integer α, ℓ and u, 199,674 checks. The minimum slack is 0, so the lemma is attained with equality. Dropping α+u+ℓ > 0 gives 2,618 violations, so that hypothesis is needed.
   - Rows and chain (07:14:13Z, logs/audit_lp2_rows.out, sha 2c86b411…): residuals M^j 1^k with M ≤ 3, j ≤ 3, k ≤ 1700, with h at the cell edges and midpoint. This gave 13,885 hits and 226,308 positive-dual row checks; the Keller–Klein rows were not tested. E g ≤ E Ḡ held on every hit.
   - **All 206 certified cells were hit.** That includes the 3 run-2 cells, with 75, 72 and 78 hits. The minimum S slack is 59/512.
8. Fake at (2, 3/4) (item 4): **CHECKED.**
   - Exact checks: the masses sum to 1; E s² = 23/16 = q; F± hold (4.582 ≤ 4.5825 ≤ 6.199).
   - Hoeffding holds at every level, with a rational lower bound on e^{−y}.
   - T1 = 4835573279/6249243000 and T2 = 0.551, both ≥ 1/2.
   - Lemma R′ was checked exactly over all 1102 faces of the window arrangement: max(far−near) = 0, so it holds with equality.
   - The cuts are A = B = 5/2 and C = 4. E g = 172969121359/997795799000 ≈ 0.1734 > 0, matching the memo.
   - It is not a Rademacher residual: no mass is dyadic, and P(R′ = max) = 0.00176 < 2⁻⁵. The memo's 2⁻⁵ argument is right, because 6 signed atoms force at most 5 nonzero steps.
   - Scope: it blocks the **one-peel** LP at that point only. It says nothing against S or against LP3.
9. "No full a_max sub-interval closed" (item 5): **CONFIRMED.**
   - Every new cell has μ₀ ≥ 3/32. Below that, the covered cells have x₁ ≤ 7/16.
   - Take a ∈ (283/50000, 2√2/3), a₂ = b → 0, and a residual of tiny steps. Then μ → 0 and x → (1−a²)/(√2−a)² ∈ (1/2, ≈1), which is outside LP-0, LP-1, LP-2 and Theorem R (x ≥ 5.76).

## Discrepancy (bookkeeping, not soundness)
The memo implies that only the 3 run-2 cells lack real-residual validation. In fact the `hits` field is 0 for **167 of the 206** certified cells: the worker's pool (entries ≤ 4, length ≤ 8) cannot reach large x. My item-3 run closes this gap with ≥ 1 hit per cell.

## Not checked
- The Keller–Klein theorem (arXiv 2006.16834), so the new-T cell stays CONDITIONAL.
- The worker's src/lp2_validate run (32M checks) was not replayed.
- The mesh relaxation itself was not checked separately. My mesh-free check is implied by it and passes anyway.
- Table 1 and uncovered.md bookkeeping, and the claim "√X₂ ∈ [1.41, 2.0], Theorem R lies above each cert range".
- The scratch two-peel values at (2, 3/4).
- Whether HiGHS duals are optimal (irrelevant to soundness).

**Recommendation:** the 205 cells qualify for CHECKED (unconditional). The 1 new-T cell is CONDITIONAL on Keller–Klein. The falsification test is `python3 -m src.audit_lp2_real rows` with larger M and j, or residuals whose second step is about 3/4 of m.
