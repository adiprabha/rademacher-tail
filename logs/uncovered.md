# Uncovered regions

Status as of Phase 0 (2026-12-21). Nothing below is evidence for or against the target beyond the stated range.

- **All-real check (src/allreal.py):** covers real vectors of length n ≤ 11 only (see logs/runs.jsonl for the run that closed). n ≥ 12 is uncovered. Tree growth was about 25x per unit of n at n = 9 → 10.
- **Disproof harness (src/search.py):** scanned only sorted positive integer lists with steps 1..6 and length 1..14 (38,759 lists). Uncovered: any step > 6, any length > 14, multiscale lists, and everything the prior baseline in HINTS.md claims (steps 1–8, length ≤ 24), which has NOT been reproduced here.
- **Pair/triple certificate grid:** mixtures limited to total weight ≤ 10 (pairs) and ≤ 8 (triples), plus a 30-step integer iteration. A node these cannot certify is branched further, never assumed closed; a branch that still cannot close is reported as open (INCONCLUSIVE).
- **Not reviewed:** src/allreal.py and its two facts (prefix order; majorant certificate) were written and tested by the director only. No auditor has rederived them, so the n ≤ 11 result is EXACT-FINITE, not CHECKED.
- **Literature:** nothing read in Phase 0. memos/literature_todo.md is untouched.
- **Blocked fetches:** see logs/blocked.md (github.com returned 403 on a reachability probe).
- **Aborted runs (no record in runs.jsonl):** two earlier n = 11 runs of src/allreal.py with weaker pruning (no clique-cover bound) were killed by the director on 2026-12-21 before finishing — a serial run after about 37 CPU-minutes and a 3-worker run after about 18 minutes. Neither reported an open node or a counterexample before being stopped; neither is evidence of anything.

## constructions worker (Phase 1), 2026-12-21
- Exhaustive sorted-list scans cover only: entries<=40 len<=6; <=24 len<=8; <=12 len<=14; <=10 len<=17; <=8 len<=20; <=5 len<=40; <=3 len<=60. Everything else (e.g. entries 13..24 with len 9..14, entries >40) is unscanned.
- Block scans: R=1 values<=60 mult<=12 m<=400; R=2 values<=20 mult<=5 m<=200; R=3 values<=12 mult<=3 m<=120. Four or more distinct big values, tails of 2s/3s other than ones: unscanned.
- 589,812 equality cases from the entries<=40,len<=6 scan were not reclassified (subcube vs fixed=2).
- Hill climbing/perturbations are random samples (seeds 20261221, 4242), not coverage.
- geometry memo (2026-12-21): src.geom_upsets n=9 (shifted up-sets of size 65) timed out at 200 s, not completed, not logged; exact-finite all-real coverage from that method is n<=8 only.
