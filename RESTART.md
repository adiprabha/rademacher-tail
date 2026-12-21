# RESTART — end of Phase 3 (2026-12-21)

**Strongest precise claims.** General n, CHECKED: target holds if a_max ≥ 2√2/3 (C-0004); if a_max ≤ 283/50000 (C-0011); in the LP-0 region (C-0019); in the Theorem R region |a₃| ≤ c·h, √(1−a₁²−a₂²) ≥ z₀·h, h = √2−|a₁|−|a₂| (C-0018). Finite: all real vectors n ≤ 11 (C-0001, EXACT-FINITE; n ≤ 10 independently replayed).

**Status.** Target open. CONDITIONAL: a_max ≤ 0.0826 (Tyurin), short sums (Keller–Klein), 103 LP cells (Keller–Klein). PROPOSED: 200 LP cells (C-0020).

**Open hypotheses.** S for all residuals (EXACT-FINITE on entries ≤ 8, length ≤ 16). Uncovered in the two-step plane (x = Q/h², μ = m/h): fine steps with ½ ≲ x ≲ 5.8; coarse middle band; μ > 3/2.

**Counterevidence.** None: no counterexample in ~1.08e10 integer lists (C-0017). Obstructions: one-step LP (C-0015), two-step moment LP (C-0022).

**Next falsification test.** Residuals with Pr(R ≥ τ) slightly above ½ and an atom at τ, on a finer (h, d) mesh.

**Resume.** "Read RESTART.md, PHASES.md and CLAUDE.md, then run Phase 4." See logs/decisions.md for the Phase 4 plan. First command: `python3 -m pytest tests -q`.
