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

## constructions worker (Phase 3), 2026-12-21
- Exhaustive (C counter src/c/cons3_enum.c, cross-checked by src.cons3_ctest) now covers sorted lists: entries<=60 len<=7; <=40 len<=9; <=24 len<=13; <=16 len<=16; <=12 len<=20; <=8 len<=28; <=4 len<=50. Unscanned: entries 25..40 at len>=10, 17..24 at len>=14, 13..16 at len>=17, entries>60, any n>60 (counter limit).
- Head/tail scans: heads of 2..3 arbitrary values only up to 160 (100 for {1..5}-tails, 120 for {1,2}^21..32), tails only from {1,2,3}^<=20, {1..5}^<=11, {2,3}^<=24, {1,2}^21..32; heads of 4..5 values only up to 48/40 with tails {1,2,3}^<=10 / {1..6}^<=5. Heads of >=6 free values: unscanned.
- Multiscale boxes only K in {30,60,120}, dominant deltas <=4 (subcube), <=6 (pair), <=3 (arc, 4 ratios x/y only), tails {1,2,3}^<=8, <=2 medium weights (<=1 for arc). Other K, larger deltas, medium weights > K/2 (subcube/arc): unscanned.
- Threshold-atom neighbourhoods: only K in {8,10,12,20}, radius 1..3 (see logs/cons3_atoms*.out), tails <= 8 small weights from 1..8.
- E-plane: only 22 residual lists, integer scale s<=16 (mesh 1/s in residual units), head pairs <= 2400. Rational (h,d) points needing larger denominators or other residuals: unscanned (sampling, not coverage of the (h,d) plane).
- First runs of heads23/multiscale/epairs used a build with a V[64] array overflow (jobs with >64 values). All three were rerun after the fix (same digests for heads23/multiscale; epairs first run had 145 crashed jobs). Only the reruns count.

## route_lp (Phase 3, interval LP, 2026-12-21) — src/lp_cert.py, logs/lp_cert_VFT.out
- Grid x = Q/h^2 in [0,6] (step 1/4, refined to 1/16), mu = m/h in [0,2] (step 1/8, refined to 1/32). 303 cells certified, 4079 failed (uncovered), 127 empty (mu^2 > x).
- Uncovered: every failed cell listed as FAIL in logs/lp_cert_VFT.out. In particular: mu < 5/8 with x > X(mu) (X from 1/4 at mu~0 to 5/4 at mu=5/8); 5/8 <= mu <= 1 with x in (X1(mu), X2(mu)) (e.g. mu~3/4: x in (3/2, 3)) and x > X3(mu) (~4.8 at mu=1); mu in [1, 3/2] outside a band of width ~3/4 (e.g. mu in [1,33/32]: only x in [9/8, 29/16]); all of mu > 3/2; all of x > 6. Also all cells touching x in [mu^2, mu^2 + 1/8] for mu >= 1 (boundary cells failed).
- Not attempted: E with exact d (3-D cells), second peel, reflection constraints inside the exact certifier.
