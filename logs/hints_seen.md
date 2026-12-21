# Who saw HINTS.md

| date (UTC) | who | how |
|---|---|---|
| 2026-12-21 | director (Phase 0 session) | received the text in the task prompt and wrote HINTS.md verbatim |

No worker has seen HINTS.md. HINTS_STATUS.md: released: false.

## Phase 1 (2026-12-21)

Six workers ran with HINTS_STATUS.md `released: false`. Each memo ends with a self-reported list of files opened; none lists HINTS.md (self-report only — the director cannot inspect what a worker actually read). Off-list reads disclosed: probability, analysis, duality read logs/blocked.md and the tail of logs/runs.jsonl; geometry and referee read the tail of logs/runs.jsonl. Neither file contains hint material.

Note for the record: the constructions worker's range "entries 1..24, length ≤ 8" has 10,518,299 lists, the same count as the HINTS.md baseline "steps 1–8, length ≤ 24" (both equal C(32,8) − 1, so the match is forced by symmetry of the binomial once the pair {8, 24} is chosen). The director has no evidence either way on whether this is coincidence.

## Phase 2 (2026-12-21)

05:23Z director wrote `released: true` to HINTS_STATUS.md. From this point every worker may read HINTS.md. Auditors A and B are instructed to write their own derivation from the statement in their task BEFORE opening HINTS.md or any memo.
Auditor B reports opening HINTS.md lines 11–16 at 05:25Z, after writing its rederivation. Auditors A, C, D report their rederivations were written before opening HINTS.md or memos (self-reported in each audit memo).
- 2026-12-21 ~07:10Z: analysis worker (Phase 4 round 2, route_gauss3) opened HINTS.md (first 80 lines) after confirming HINTS_STATUS.md released: true.
- 2026-12-21T17:41Z probability worker (Phase 5 Task 4, route_family): read HINTS.md after HINTS_STATUS.md showed released: true.
