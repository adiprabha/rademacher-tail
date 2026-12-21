# RESTART — end of Phase 2 (2026-12-21)

**Strongest precise claim.** C-0001 (EXACT-FINITE): target holds for all real vectors with n ≤ 11. CHECKED partial regions: a_max² ≥ 8/9 (C-0004); a_max ≤ 283/50000 (C-0011). CONDITIONAL on Tyurin's constant: a_max ≤ 0.0826 (C-0006).

**Status.** Target open (CONJECTURAL). CHECKED this phase: one-step reduction (C-0003), Reduction E incl. "S ⇒ E" (C-0013), Q ≥ rL with equality cases (C-0014), the 17/128 obstruction at a = 3/5 (C-0015), (x,y,y) equality arc (C-0012).

**Open hypotheses.** Sufficient condition S for every residual (C-0016: EXACT-FINITE on entries ≤ 8, length ≤ 16, min nontrivial slack 1/32; general case CONJECTURAL). Gap in a_max: (0.0826, 2√2/3).

**Counterevidence.** None. PATH-C: S and E hold everywhere tested (logs/worst_S.md).

**Next falsification test.** S on larger entries / longer lists; E directly near the six-weight worst cells (c^5, x).

**Resume.** "Read RESTART.md, PHASES.md and CLAUDE.md, then run Phase 3." (PATH-C branch; see logs/decisions.md.) First command: `python3 -m pytest tests -q`.
