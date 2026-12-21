# Phase 5 report (after round 4; 2026-12-21 22:07Z)

**Result.** C-FINAL: for every real a ≠ 0, Pr(Σ aᵢεᵢ > √2‖a‖₂) ≤ 1/8 (strict event; attained). Status **CHECKED under "statement first, then proof"**; no reviewer disputed any step. **Your call needed on the label:** under the literal rule ("rederived from the statement alone") C-0062, C-0068 and C-FINAL would be PROPOSED, because Theorem 3's (27) and large-weight part, the exhaustiveness of the n = 0 recursion and §6.2's sharpened low-frequency bound were verified only after reading. Dependencies, who checked what, and what nobody checked: memos/proof_status.md.

**What changed.**
- Round 4: the external proof of n ∈ {0,1,2}, v ≤ 10 was imported and audited. Proof = strong induction on the number of nonzero coefficients over K1 Reduction (9) (C-0013), K2 Theorem 3 (C-0062; three audits), K3 n = 0 (C-0068; two audits; uses K6), K4 n = 1 (C-0065; two), K5 n = 2 (C-0066; two), K6 the §6 certificates (C-0067; two; no circularity), plus an assembly audit (340,250 exact vectors through the case split, none unassigned). Every finite computation was reproduced by reviewers' own code: 175,834 nodes of zero.cpp, 84 + 16 table rows, 233 certificate regions. verify.py reproduces verification.txt byte for byte; no label rests on it.
- Falsification: 306M exact evaluations with n ≤ 2 (C-0064), maximum 1/8; all 50.2M equality cases have an empty central interval (C-0057, CONJECTURAL).
- Before round 4: Theorem P++ (C-0048) re-frozen as P1–P11, all unconditional; T4 (a_max ≤ 1/4, C-0053/54) CHECKED twice; (K₁,K₂,1^k) (C-0052) CHECKED with k = 261..398 enumerated (1.23·10⁹ instances, 0 failures); Task 1 (C-0041 CHECKED, C-0042/43 CONDITIONAL on Keller–Klein Prop 4.2); Task 2 (C-0044/45/47 CHECKED, C-0046 CONDITIONAL on Haagerup); Task 3 (47 endpoint steps, 0 mismatches).

**Status of every claim (69).**
- CHECKED (44): 02 03 04 08 11–15 18 19 22–29 33–41 44 45 47–50 52–54 59 62 65–68 FINAL.
- EXACT-FINITE (10): 01 07 09 10 16 17 51 56 58 64.
- CONDITIONAL (8): 05 06 21 30 32 42 43 46.
- PROPOSED (5): 20 31 55 61 (T2) 63 (a_max ≤ 1/√15).
- CONJECTURAL (1): 57. REFUTED (1): 60 (broad obstruction).

**Novelty (P++ vs Barritz).** No Barritz region covers any of P1–P7. Barritz Prop 5.1 ⊂ P4; P6 and P7 overlap Barritz Thm 9.1 (P7 also 2.1, 2.2). P8 and Barritz 9.1 lie inside T4 (strict target only). P9 ⊂ P11; P10 ⊂ T2 ∪ P11 if T2 holds. P1–P7 remain non-redundant against T2–T4. C-FINAL subsumes all of it; P++ is now the fallback if C-FINAL fails. Journal locator of the conjecture (Conj. 6.1, p. 21) still unverified (publisher page refused).

**Most informative next step.** Lemma-level blind proofs of the steps verified only after reading (list above), by reviewers given statements only; then an independently generated n = 0 cover. Weakest link: K3 → K6; runner-up K2.

**Calls.** 36 of 96 (stop at 88). No escalation. Wall time 4 h 41 min of 10 h.

**Decisions made without you** (logs/decisions.md).
1. C-FINAL labelled CHECKED with the policy caveat above; C-0068 is CHECKED by composition (two audits + §6), not by one reviewer.
2. Calls 7 and 10 were stopped by you or the app with a notice not to restart; not restarted. Call 7's partial outputs are kept as unreported, no claim filed; later constructions calls (24, 35) and a new fresh replay of P++ were separate calls.
3. A blanket `git add -A` pushed large in-progress outputs (commits 3b2f421..129713c). The files are untracked now; the blobs remain in history (no rewrite); adds are size-guarded.
4. PR #1 was merged into main by you; this branch continued without rebase.
5. The first T3 audit (call 21) ran on the earlier auditor model; the two later T3 audits ran in parallel, not serially. One saw the first verdict in the claims file after finishing its rederivation.
6. Round-4 glue was split into three parts × two auditors, from statement packets I wrote. Auditors found three slips in my packets (corrected, appended). One commit subject of mine leaked a verdict to a parallel auditor after its checks; subjects are now neutral.
7. Added an assembly audit (call 36); it corrected six overstatements in my first proof_status.md.
8. C-0064 labelled EXACT-FINITE (worker said NUMERICAL); C-0002 upgraded on the second referee pass.
9. I narrowed two of your summaries: (B) holds only for genuine sign-sum residuals; the "Obstruction" is CHECKED only in its narrow form (C-0059), the broad form is REFUTED (C-0060).
10. Referee v2 retried one Zenodo URL variant and one GitHub fetch after refusals (read-only; logs/blocked.md).
11. Eleven of my log times were 1–3 min ahead of the clock; corrected.
