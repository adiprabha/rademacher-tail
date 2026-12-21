# Overnight report — 2026-12-21 (session 05:22Z–08:50Z)

**Target is still open.** No counterexample, no full proof.

**Best partial result (C-0037, Theorem P+, unconditional).** Unit vector, magnitudes a₁ ≥ a₂ ≥ a₃ ≥ a₄ ≥ …, h = √2−a₁−a₂, Q = 1−a₁²−a₂², Q₃ = Q−a₃². Pr(Σaᵢεᵢ > √2) ≤ 1/8 holds if any of:
P1 a₁ ≥ 2√2/3 · P2 Q ≤ min(h², (h+2a₂)²/2, (h+2a₁)²/3, (h+2a₁+2a₂)²/4) · P3 a₃ ≤ h/2 and √Q ≥ 3h · P4 Σaᵢ ≤ √2+2a₂ · P5 packing condition (C-0027) · **P6 a₃ ≤ (5/32)·h** · P7 Q₃ ≥ ¼ and a₄ ≤ (151/4096)·√Q₃.
Plus: every real vector with n ≤ 11 (EXACT-FINITE). No interval of a_max beyond P1 is closed outright.

**Phases.**
- Phase 2: reduction E, Q ≥ rL, obstruction and analytic thresholds all audited; S holds on 735,470 integer residuals (entries ≤ 8, length ≤ 16), 0 failures. Outcome PATH-C.
- Phase 3: Theorem R and LP-0 CHECKED; 303 LP cells; 0 disproofs in ~1.08×10¹⁰ lists. n = 12 all-real run timed out at 2 h (~680 of 4,138 subtrees, 0 open): n = 12 not covered.
- Phase 4 (criteria (a) and (b) met): three-step identity with T1/T2; normal-comparison theorems G, G+ (P6) and G3 (P7); 205 more LP cells; fake law at (2, ¾). Froze Theorem P+.

**Claims.**
- CHECKED: C-0003, 0004, 0008, 0011–0015, 0018, 0019, 0022–0029, 0033–0037.
- PROPOSED: C-0020 (200 LP cells), C-0031 (205 LP cells; certificates independently verified, but the auditor saw two proof sketches with the statements).
- CONDITIONAL: C-0005, C-0021, C-0032 (Keller–Klein); C-0006, C-0030 (Tyurin).
- EXACT-FINITE: C-0001, 0007, 0009, 0010, 0016, 0017. CONJECTURAL: C-0002. REFUTED: none.
- Caveat on C-0037: the fresh statement-only replay proved P4 and P5 itself but could only test P6 and P7 (0 violations); those two rest on auditors L and M.

**Uncovered.** a₃/h > 5/32 below the LP cells; a₄ ≥ h; (K,K,K,1^k) for k between ≈1.9K and k₀(K); n = 12. Highest Pr found outside P1–P7 with n > 11: 0.11986 at (118,116,1³⁷⁶).

**Most informative next step.** Sharpen the atom term in Lemma ZB2 (C-0034): the method stops at ≈162/1024 while the Gaussian slack alone allows ≈0.25, and the open cases cluster at two near-equal large weights plus a fine tail, exactly where P6 runs out.

**Subagent calls.** 23 of 36 (Phase 2: 4, Phase 3: 7, Phase 4: 12). No Fable escalation.

**Decided without you.**
- PATH-C after Phase 2; continued into Phase 4 on (a) and (b).
- Ran a second Phase 4 round instead of stopping after the first; stopped when Phase 4's 12 calls were spent (global stop rules had not fired, ~3.5 h used).
- Kept C-0031 at PROPOSED for a blindness lapse.
- Retried the three blocked fetches once; all still blocked.
- Reran n = 11 on the current code (closed).
- My errors: the packet given to the G+ auditor was truncated; one brief wrongly queried a correct Φ. Workers' budget and logging slips are in logs/decisions.md.

Resume: "Read RESTART.md, PHASES.md and CLAUDE.md, then run Phase 5."
