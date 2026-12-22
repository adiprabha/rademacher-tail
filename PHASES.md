# Phase plan

Phase 0 (this session): scaffolding, fixtures pass, commit, RESTART.md.
Phase 1: referee literature pass + blind memos from probability, geometry, analysis, duality, constructions (hints sealed). Each memo to memos/<role>.md. Director reads files only.
Phase 2: release hints. Auditor rederives Reduction E and the Q ≥ rL lemma from statements alone. Implement computation (3). Separate E from S; log worst instances.
Phase 3: pick two distinct proof routes + one cheap disproof search; implement (4); file claims with status.
Phase 4+: continue only for a structural gain, credible obstruction, or exact witness. Freeze claim; independent replay by a fresh auditor; statement-only packet for an outside referee.
Each later session starts with: "Read RESTART.md, PHASES.md and CLAUDE.md, then run Phase N."

## Status
- Phase 0: done (2026-12-21).
- Phase 1: done (2026-12-21).
- Phase 2: done (2026-12-21). Outcome PATH-C. See logs/decisions.md, logs/worst_S.md.
- Phase 3: done (2026-12-21). The n = 12 all-real run timed out at 2 h (about 680 of 4,138 subtrees, 0 open); n = 12 uncovered.
- Phase 4: done (2026-12-21), 12 of 12 subagent calls. Frozen: Theorem P+ (C-0037), packet memos/packet_C-0037.md. Next: Phase 5 (see RESTART.md).
- Phase 5: tasks 0-4d done (2026-12-21); round 4 (external claimed complete proof) audited: Theorem 3 three times, each glue group twice, no disputed step; C-FINAL frozen, then relabelled CHECKED (repo labels, with a policy caveat) after the assembly audit found no gap (memos/proof_status.md, memos/audit_assembly.md). Report: memos/report_phase5.md. Next: see RESTART.md.
- Phase 5, round 5 (2026-12-21, closed 23:07Z): lemma-level blind proofs of Theorem 3 and §6.2 (twice), cross-validation of the round-4 checkers (one hole found, real data unaffected), independent n = 0 cover with its own audit (C-0069), further falsification (C-0070), competing preprint refereed (memos/referee_competing.md), stopping lemma and second route (C-0071, C-0072). C-FINAL unchanged: CHECKED. Round 6 (equality criterion C-0057) in progress: memos/packet_round6.md.
- Phase 5, round 6 (closed 2026-12-22 00:07Z): equality theorem C-0057 proved and CHECKED (components C-0073, C-0075, C-0076, C-0083, C-0084; assembly audit); by-products C-0078, C-0081, C-0082. One step failed two worker passes and was closed by one escalation (logs/escalations.md); under the stop rule no further round. 56 of 96 calls. Phase 5 is closed. Next: RESTART.md.
