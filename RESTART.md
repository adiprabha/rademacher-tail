# RESTART — end of Phase 4 (2026-12-21)

**Strongest precise claim (C-0037, Theorem P+, unconditional).** Unit vector, magnitudes a₁ ≥ a₂ ≥ a₃ ≥ a₄ ≥ …, h = √2−a₁−a₂, Q = 1−a₁²−a₂², Q₃ = Q−a₃². Pr(Σaᵢεᵢ > √2) ≤ 1/8 if any of: (P1) a₁ ≥ 2√2/3; (P2) Q ≤ min(h², (h+2a₂)²/2, (h+2a₁)²/3, (h+2a₁+2a₂)²/4); (P3) a₃ ≤ h/2, √Q ≥ 3h; (P4) Σaᵢ ≤ √2+2a₂; (P5) packing condition of C-0027; (P6) a₃ ≤ (5/32)h; (P7) Q₃ ≥ ¼, a₄ ≤ (151/4096)√Q₃. Finite: all real vectors n ≤ 11 (C-0001).

**Status.** Target open. Every component CHECKED by an auditor who did not write it; fresh statement-only replay of P1–P3 done (memos/replay_C-0024.md), of P4–P7 see memos/replay_C-0037.md. CONDITIONAL: C-0005, C-0006, C-0021, C-0030, C-0032. PROPOSED: LP cells C-0020, C-0031.

**Open hypotheses.** Sufficient condition S for all residuals. Uncovered: μ = a₃/h > 5/32 outside the LP cells and Theorem R (roughly x = Q/h² below X₂(μ) ≈ 2–4, plus the 57-cell fail band and 217 cells not run); the lattice regime a₃ ≥ h with a₄ ≥ h; (K,K,K,1^k) with k between ≈1.9K and k₀(K); n = 12 all-real (2 h run finished ~680 of 4,138 subtrees). See logs/uncovered.md.

**Counterevidence.** None. No counterexample in ~1.08e10 integer lists (C-0017). Obstructions to proof routes: C-0015, C-0022, C-0028, C-0033.

**Next falsification test.** Exact S/E scan on residuals with 5/32 < μ < 1 and 1 < x < X₂(μ) (two-scale lists with many steps), the one band no theorem or cell touches; near-tight example (60³,1¹¹⁴), slack 0.00093.

**Resume.** "Read RESTART.md, PHASES.md and CLAUDE.md, then run Phase 5." Phase 5 = raise 5/32 (sharper atom term in Lemma ZB2, C-0034), statement-only replay of LP lemmas (C-0031), k-step region theorem. First command: `python3 -m pytest tests -q`.
