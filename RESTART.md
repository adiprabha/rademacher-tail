# RESTART — Phase 5 closed after round 6 (2026-12-22 00:07Z)

**Strongest precise claims.**
1. **C-FINAL.** For every real a ≠ 0 with iid uniform signs, Pr(Σ aᵢεᵢ > √2·‖a‖₂) ≤ 1/8 (strict event; attained). This is TARGET in full.
2. **C-0057 (equality theorem).** The tail equals 1/8 iff, for the sorted normalised absolute values, no signed sum R of the coordinates from the third on lies in [−h, h], h = √2 − a₁ − a₂.

**Status: both CHECKED under the repo's labels** ("statement first, then proof"; no reviewer has disputed a step). Sources of truth: claims/claims.jsonl, memos/proof_status.md (with its round-5 and round-6 updates), memos/equality_status.md. Computer-assisted; no human reading; no formalisation; every reviewer is a model run in one session. On a literal reading of "rederived from the statement alone" both would be PROPOSED (covers cannot be rederived; lemma statements were written by the director after reading the proofs).

**Structure.** h = √2−a₁−a₂, n = #{i ≥ 3: aᵢ > h}, v = h⁻²Σ_{i≥3, aᵢ≤h} aᵢ².
- Route A (C-FINAL): K1 Reduction (C-0013); K2 Theorem 3, n ≥ 3 or v ≥ 10 (C-0062); K3 n = 0, v ≤ 10 (C-0068; independent cover C-0069); K4 n = 1 (C-0065); K5 n = 2 (C-0066); K6 §6 certificates (C-0067).
- Route B (C-0072): stopping lemma (C-0071, from Nichols's preprint, verified here) + n = 0 only.
- Equality: "if" direct, no computer (C-0073); "only if": C-0075 (n ≥ 3 or v ≥ 10), C-0076 (n = 0, v ≤ 1/4), C-0083 (n = 0, 1/4 ≤ v ≤ 10, margin 3·10⁻⁶), C-0084 (n = 1, 2, v < 10); reduction C-0077; assembly audit memos/audit_eq_assembly.md.
- Fallback if C-FINAL falls: Theorem P++ (C-0048).

**Open hypotheses.**
- Inclusive event: bound holds outside an explicit exceptional set (C-0081); the exceptional set is not characterised. C-0063 (a₁ ≤ 1/√15) is PROPOSED.
- The competing preprint's three "Region" hypotheses and its thresholds √3, 2 (not audited here; memos/referee_competing.md).
- PROPOSED and unreviewed: C-0020, C-0031, C-0055, C-0061, C-0063.

**Counterevidence.** None. About 313M exact evaluations with n ≤ 2, maximum 1/8; over 2M exact vectors for the equality criterion, 0 violations.

**Weakest points.** K3/C-0083 → K6 (every n = 0 cover, and the equality margin, rest on the §6 certificates). Known checker hole (C-0068: missing F row skipped; real data unaffected; not patched). Nine n = 1, 2 table mutants of undecided validity. C-0071's label note (hint in the packet). C-0084 rests on sections 4–5 and on C-FINAL.

**Next falsification test.** (1) Human reading, in this order: C-0073 (one page, no computer), C-0071 + C-0072 (short), memos/external_round3.md 2112–2433 (Theorem 3), memos/external_round4.md. (2) Patch the two round-4 leaf checkers to fail on a missing F row and re-run. (3) A third verifier for the n = 1, 2 tables to decide the nine mutants. (4) Formalise C-0071, C-0072, C-0073 and the dual form C-0082(C7). (5) Exhaustive exact check of the equality criterion for N = 9, 10 with small entries.

**Resume.** "Read RESTART.md, memos/proof_status.md, memos/equality_status.md, PHASES.md, CLAUDE.md and the Phase 5 section of logs/decisions.md; then start from the 'Next falsification test' list." First commands: `python3 -m pytest tests -q` and `python3 -m src.runlog --range "external round4 verify" -- python3 -m src.ext_round4.verify` (needs `c++`, about 25 s).
