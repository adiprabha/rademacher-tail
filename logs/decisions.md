# Director decisions (unattended session started 2026-12-21T05:21Z; wall-time cap 8 h → stop by ~13:20Z)

## Subagent usage (budget 36 = 12 per phase)
| phase | call # | role | task | result file |
|---|---|---|---|---|
| 2 | 1 | auditor A | rederive Reduction E | memos/audit_reductionE.md |
| 2 | 2 | auditor B | rederive Q ≥ rL | memos/audit_QrL.md |
| 2 | 3 | auditor C | review 8/9 region, 17/128 law, one-step reduction | memos/audit_duality.md |
| 2 | 4 | auditor D | review small-coefficient proofs | memos/audit_analysis.md |
| 3 | 1 | probability | route (i): reflection/transport lemma, diffuse regime | memos/route_reflection.md |
| 3 | 2 | duality | route (ii): interval LP with exact dual certificates | memos/route_lp.md |
| 3 | 3 | constructions | extended disproof search around equality families | memos/constructions_phase3.md |
| 3 | 4 | auditor E | review C-0005 (short sums) and C-0008 ((a,a,1^m)) | memos/audit_shortsums.md |
| 3 | 5 | auditor F | rederive facts of src/allreal.py, independent replay | memos/audit_allreal.md |
| 3 | 6 | auditor G | review Theorem R (route i) | memos/audit_reflection.md |
| 3 | 7 | auditor H | review LP route (route ii) | memos/audit_lp.md |

## Decisions
- 05:22Z prep: PROPOSED label added to CLAUDE.md and claims/README.md; C-0003, C-0004, C-0005, C-0006 relabelled PROPOSED (C-0005 and C-0006 remain conditional on the cited theorems — recorded in their `assumptions`). C-0008 statement tidied.
- 05:22Z prep: three blocked fetches retried once each, all still blocked (logs/blocked.md). memos/referee_external.md does not exist; nothing to reconcile.
- 05:25Z Phase 2: hints released. The brief's single 'Auditor C' is split into two calls (C: duality items; D: the analysis worker's small-coefficient proofs) because the 6th-order Lindeberg proof is a separate, heavy review. All four auditors must write their own derivation before opening HINTS.md or the memos.
- 05:38Z Phase 2 audits: A (Reduction E: E0–E7 all CHECKED), B (Q ≥ rL CHECKED, equality cases found, gap in the hint sketch repaired), C (C-0003, C-0004, C-0012 CHECKED; 17/128 law CHECKED as an obstruction at a = 3/5 only, its extension stays CONJECTURAL), D (C-0006 derivation checked given Tyurin's theorem → stays CONDITIONAL; unconditional a_max ≤ 283/50000 CHECKED as new C-0011; equal weights recounted). Director set statuses in claims/claims.jsonl from the auditors' verdict lines; C-0008 split (the (x,y,y) part is C-0012 CHECKED, the (a,a,1^m) part is PROPOSED). New claims C-0011..C-0016.
- 05:38Z **PATH-C.** S passed on 735,470 residual lists / 23.7M cells with no failure and no unresolved cell (logs/worst_S.md); E holds on every worst instance sampled; no counterexample candidate.
- Phase 2 subagent calls: 4 of 12.
- 05:40Z Phase 3 (PATH-C): proof routes = the default pair. (i) reflection/transport for m ≤ h/2, √Q/h ≥ 3, because S has uniform slack ≥ 1/32 on all tested nontrivial cells and the hint gives a concrete injection to verify; (ii) two-step interval LP with exact certificates, because the CHECKED 17/128 obstruction kills only one-step LPs and the same law satisfies S/E once the step bound m is imposed (logs/e_check.out), so the step constraint is the information to add. Both stated the Phase 1 'coupled two-tail' gap as their target.
- 05:40Z Two extra audits launched in Phase 3: E (C-0005, C-0008) and F (facts behind C-0001 + independent replay), since both were PROPOSED/unreviewed.
- 05:40Z Computation (4) is already implemented (src/allreal.py, n ≤ 11). Tree growth n=10→11 was 65x, so n = 12 is estimated at ~5 h on 4 cores with current pruning; the 2 h allowance will be spent after trying cheap pruning improvements at n ≤ 10, and started once the constructions search has released its cores.
- 05:42Z src/allreal.py: greedy clique cover now takes the lowest mask first (n=10: 9,635 → 8,043 nodes; soundness unaffected — any clique cover is a valid bound). n = 12 run started with `timeout 7200`, 3 workers, frontier 3000. The n = 11 record predates this change (commit c7866b0).
- 06:20Z Phase 3 results: route (i) Theorem R → CHECKED by auditor G (C-0018). Route (ii): LP-0 CHECKED (C-0019); 200 V+F cells PROPOSED (C-0020; all 303 cells re-verified by auditor H's own verifier, but not rederived from the statement, so not promoted); 103 Tomaszewski cells CONDITIONAL (C-0021); two-step fake law CHECKED as obstruction (C-0022). Auditor E: C-0005 → CONDITIONAL on Keller–Klein (derivation checked), C-0008 CHECKED, C-0023 CHECKED. Auditor F: method of C-0001 CHECKED, replay to n = 10. Constructions: no counterexample in ~1.08e10 lists (C-0017).
- 06:20Z Phase 3 subagent calls: 7 of 12. Session total 11 of 36.
- 06:20Z **Phase 4 decision: CONTINUE.** Criteria met: (a) Theorem R is a CHECKED lemma covering part of the a_max gap not covered before (two large coefficients with a₁ + a₂ near √2 and a fine residual; e.g. (s, s, r^n), n ≥ 17); (b) two CHECKED obstructions (C-0015 one-step, C-0022 two-step). (c) not met: no new exact witness or equality family.
- 06:20Z Phase 4 plan: (1) freeze "Theorem P" = unconditional CHECKED general-n pieces (C-0004 ∪ C-0019 ∪ C-0018 with (1/2, 3)), write memos/packet_C-0024.md, fresh statement-only auditor replays it; (2) one more structural round aimed at the middle band of the two-step plane (roughly ¼ < Q/h² < 5.8): an analysis worker on a Gaussian-comparison theorem for small m/h, a duality worker adding the reflection lemma / second peel to the LP; each result goes to an auditor. Then stop.
