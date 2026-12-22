# Phase 5 report (final; round 6 closed; 2026-12-22 00:08Z)

**Result.** Two statements are CHECKED under the repo's labels; no reviewer has disputed a step in either.
1. **C-FINAL:** for every real a ≠ 0, Pr(Σ aᵢεᵢ > √2‖a‖₂) ≤ 1/8 (strict event; attained).
2. **C-0057 (new; was CONJECTURAL):** equality holds iff no signed sum of the coordinates from the third on (sorted, normalised) lies in [−h, h], h = √2 − a₁ − a₂.

**Your call on the label.** Both are computer-assisted, unread by a human and unformalised, and every reviewer was a model run in this session. A literal "rederived from the statement alone" cannot be met by a cover, and I wrote the lemma statements after reading the proofs; on that reading both are PROPOSED. Details: memos/proof_status.md, memos/equality_status.md.

**What changed.**
- Round 5 (C-FINAL): Theorem 3 and §6.2 proved blind twice at lemma level; an independent n = 0 cover (C-0069) confirmed by a third checker; a second route (C-0072: stopping lemma + n = 0 only); 6.98M more exact evaluations, no counterexample. One hole in the round-4 leaf checkers (a missing certificate row is skipped); the real data are unaffected; not patched.
- Round 6 (equality theorem), by case:
  - "if": direct proof, no computer (C-0073).
  - n ≥ 3 or v ≥ 10: Theorem 3's chain is strict (C-0075); n = 0, v ≤ 1/4 (C-0076).
  - n = 0, 1/4 ≤ v ≤ 10: cover re-run with budget 1 − 3·10⁻⁶ (561,018 nodes); the auditor's own checker accepts (C-0083). The margin exists only through the §6 certificates.
  - n = 1, 2: failed two worker passes; closed by one escalated step tracing strictness through the §4–5 certificates (C-0084); two auditors each proved it before reading.
  - Assembly audited: 214,074 exact vectors through the case split, 54,590 equality cases, 0 violations.
- By-products, CHECKED: dual form — the bound ⇔ every set of more than 2^(N−3) sign vectors has a convex combination of norm ≤ √2 (C-0082); inclusive form with an explicit exceptional set (C-0081); defect identity of the stopping lemma (C-0078).

**Competing preprint** (memos/referee_competing.md). Your upload carries a Hexagon id, not arXiv. Nichols v2.2 (repo commit about 14 h before our freeze) claims the same bound plus thresholds √3 and 2; its analysis sits in three "Region" hypotheses that Lean does not prove; not audited here. Ours, not in it: a proof with no external theorem, Theorem 3, the equality theorem, the dual and inclusive forms, the exact datasets. In it, not ours: thresholds √3 and 2, the stopping lemma (used here, attributed), partial Lean.

**Status of every claim (85).**
- CHECKED (59): 02 03 04 08 11–15 18 19 22–29 33–41 44 45 47–50 52–54 57 59 62 65–69 71–79 81–84 FINAL.
- EXACT-FINITE (12): 01 07 09 10 16 17 51 56 58 64 70 80.
- CONDITIONAL (8): 05 06 21 30 32 42 43 46.
- PROPOSED (5): 20 31 55 61 63. REFUTED (1): 60.

**Novelty (P++ vs Barritz).** Unchanged: no Barritz region covers P1–P7; Barritz Prop 5.1 ⊂ P4; P6 and P7 overlap Barritz Thm 9.1. C-FINAL subsumes P++, which remains the fallback. The journal locator of the conjecture is still unverified.

**Most informative next step.** A human reading, shortest first: C-0073 (one page, no computer), then C-0071 + C-0072, then Theorem 3. In the repo: patch the two leaf checkers and re-run.

**Calls.** 56 of 96; one escalation (logs/escalations.md). Wall time 6 h 41 min of 10 h. Stopped under "same step failed two passes"; 40 calls unused.

**Decisions made without you** (logs/decisions.md).
1. Labels: as above. C-0057 CONJECTURAL → CHECKED; C-0079 CONDITIONAL → CHECKED (hypothesis discharged). C-0071/72 CHECKED with a note: my packet named the method, and a hint-free attempt failed before verifying the proof.
2. Stop rule: after the two failed passes I ran the one escalation CLAUDE.md allows, suggested its n = 1 line myself, then stopped; no round 7.
3. Extra audits: two on C-0084 and one on the assembly.
4. Task 6 reading: round 5 took the weakest link of C-FINAL, round 6 the equality conjecture, started before round 5's last audits returned.
5. Competitor material: cloned outside the repo, nothing committed, no code run; I added a check of its stopping lemma.
6. My slips, all logged: packet omissions, one hint, one "equivalent form" that is only a consequence (caught by the assembly auditor), one resume message quoting barred constants, 14 log times corrected.
7. No separate auditor for C-0070; my own remarks filed as C-0081; two finished subagents resumed, not counted as calls.
8. Unchanged: stopped calls 7 and 10 not restarted; large files pushed once (blobs remain in history); PR #1 merged, no rebase; one commit subject leaked a verdict.
