# Worst instances of S, and E vs S (Phase 2, 2026-12-21)

**Run.** `python3 -m src.s_test --max-step 8 --max-len 16 --workers 3` (logs/s_test_M8_L16.out, digest 8076b528…, logged in logs/runs.jsonl). Range: every nonincreasing positive integer residual list with entries 1..8, length 1..16; every cell of h in (0, L). 735,470 lists, 23,718,816 cells, of which 7,383,287 trivial (all three tails zero).

**Result (EXACT-FINITE for this range).** S-FAIL: 0. UNRESOLVED: 0. No cell needed refinement. No nontrivial cell has zero slack; the smallest nontrivial slack is 1/32.

**Worst cells (slack as a fraction of 2^k).**
- 1/32: (c,c,c,c,c,x)-type lists with six weights, e.g. (3,3,3,3,3,2) cell [3,5); (4,4,4,4,4,3) [5,7); (5,5,5,5,5,3), (5,5,5,5,5,4), (6,6,6,6,6,4), (6,6,6,6,6,5), (7,7,7,7,6,5), (7,7,7,7,7,4..6), (8,8,8,8,7,5..6), (8,8,8,8,8,5..7).
- 153/4096: thirteen equal weights c^13, cell starting at 3c−2.
- 3/64: (5,5,5,5,5,4,1), (6,6,6,6,6,5,1).

**E vs S on these 25 cells** (`python3 -m src.e_worst logs/s_test_M8_L16.out`, logs/e_worst_M8_L16.out): for 8 values of h per cell and ~1,700–2,000 sampled feasible d per cell, E holds everywhere; the minimum E slack is ≥ the S slack (e.g. 1/16 vs 1/32 for the six-weight lists). 50 sample points were cross-checked against src/enum.py and src/poly.py on the full integer vector (a, b, w): all agree. No E failure, so no counterexample candidate. Coverage in d is by sampling (each evaluation exact); coverage in h within a cell is 8 points.

**(a, a, 1^m) family** (logs/e_check.out): for a ≤ 40 and odd m ≤ 2a, 0 < h < 1, so p = 0 and the S cell is the trivial case covered by the Q ≥ rL lemma (C-0014); E reads 0 ≥ 0 with equality, matching the exact fraction 1/8. Neighbourhood scan: residual 1^m (odd m ≤ 23), h ∈ {1/16,…,3}, sampled feasible d: 124,503 exact E evaluations, minimum E slack 0, never negative.

**17/128 law** (not a Rademacher sum) used formally as a residual: with step bound m = 0 both S and E fail (−1/16); with m = 3/5 both hold on the grid (minimum 3/16). So this law obstructs the one-step route only (C-0015).

**Outcome: PATH-C** — S holds everywhere tested; E holds everywhere tested.
