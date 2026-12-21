# Uncovered regions

Status as of Phase 0 (2026-12-21). Nothing below is evidence for or against the target beyond the stated range.

- **All-real check (src/allreal.py):** covers real vectors of length n ≤ 11 only (see logs/runs.jsonl for the run that closed). n ≥ 12 is uncovered. Tree growth was about 25x per unit of n at n = 9 → 10.
- **Disproof harness (src/search.py):** scanned only sorted positive integer lists with steps 1..6 and length 1..14 (38,759 lists). Uncovered: any step > 6, any length > 14, multiscale lists, and everything the prior baseline in HINTS.md claims (steps 1–8, length ≤ 24), which has NOT been reproduced here.
- **Pair/triple certificate grid:** mixtures limited to total weight ≤ 10 (pairs) and ≤ 8 (triples), plus a 30-step integer iteration. A node these cannot certify is branched further, never assumed closed; a branch that still cannot close is reported as open (INCONCLUSIVE).
- **Not reviewed:** src/allreal.py and its two facts (prefix order; majorant certificate) were written and tested by the director only. No auditor has rederived them, so the n ≤ 11 result is EXACT-FINITE, not CHECKED.
- **Literature:** nothing read in Phase 0. memos/literature_todo.md is untouched.
- **Blocked fetches:** see logs/blocked.md (github.com returned 403 on a reachability probe).
- **Aborted runs (no record in runs.jsonl):** two earlier n = 11 runs of src/allreal.py with weaker pruning (no clique-cover bound) were killed by the director on 2026-12-21 before finishing — a serial run after about 37 CPU-minutes and a 3-worker run after about 18 minutes. Neither reported an open node or a counterexample before being stopped; neither is evidence of anything.
