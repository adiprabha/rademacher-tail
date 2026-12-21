# Director decisions (unattended session started 2026-12-21T05:21Z; wall-time cap 8 h → stop by ~13:20Z)

## Subagent usage (budget 36 = 12 per phase)
| phase | call # | role | task | result file |
|---|---|---|---|---|
| 2 | 1 | auditor A | rederive Reduction E | memos/audit_reductionE.md |
| 2 | 2 | auditor B | rederive Q ≥ rL | memos/audit_QrL.md |
| 2 | 3 | auditor C | review 8/9 region, 17/128 law, one-step reduction | memos/audit_duality.md |
| 2 | 4 | auditor D | review small-coefficient proofs | memos/audit_analysis.md |

## Decisions
- 05:22Z prep: PROPOSED label added to CLAUDE.md and claims/README.md; C-0003, C-0004, C-0005, C-0006 relabelled PROPOSED (C-0005 and C-0006 remain conditional on the cited theorems — recorded in their `assumptions`). C-0008 statement tidied.
- 05:22Z prep: three blocked fetches retried once each, all still blocked (logs/blocked.md). memos/referee_external.md does not exist; nothing to reconcile.
- 05:25Z Phase 2: hints released. The brief's single 'Auditor C' is split into two calls (C: duality items; D: the analysis worker's small-coefficient proofs) because the 6th-order Lindeberg proof is a separate, heavy review. All four auditors must write their own derivation before opening HINTS.md or the memos.
- 05:38Z Phase 2 audits: A (Reduction E: E0–E7 all CHECKED), B (Q ≥ rL CHECKED, equality cases found, gap in the hint sketch repaired), C (C-0003, C-0004, C-0012 CHECKED; 17/128 law CHECKED as an obstruction at a = 3/5 only, its extension stays CONJECTURAL), D (C-0006 derivation checked given Tyurin's theorem → stays CONDITIONAL; unconditional a_max ≤ 283/50000 CHECKED as new C-0011; equal weights recounted). Director set statuses in claims/claims.jsonl from the auditors' verdict lines; C-0008 split (the (x,y,y) part is C-0012 CHECKED, the (a,a,1^m) part is PROPOSED). New claims C-0011..C-0016.
- 05:38Z **PATH-C.** S passed on 735,470 residual lists / 23.7M cells with no failure and no unresolved cell (logs/worst_S.md); E holds on every worst instance sampled; no counterexample candidate.
- Phase 2 subagent calls: 4 of 12.
