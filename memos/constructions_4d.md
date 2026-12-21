# Constructions, Phase 5 Task 4d (cons6): exact-1/8 cases with residual weights above h

Status: EXACT-FINITE (integer boxes listed below). The classification is CONJECTURAL outside those boxes.

## Findings
1. **No counterexample.** There is no vector with Pr > 1/8 in any box (about 66.5M exact evaluations in total).
2. **(7,7,3,3,3,1) = 1/8 exactly, confirmed.** N^2 = 126, 2N^2 = 252, ymin = isqrt(252)+1 = 16, and h = sqrt(252) - 14 is about 1.87. The residual R = (3,3,3,1) takes the values ±2, ±4, ±8, ±10. Leader sums 14, 0, 0, -14 give hit counts (8, 0, 0, 0) out of 16 each, so Pr = 8/64 = 1/8. src.enum (full enumeration) agrees.
3. **Every equality case found has the same mechanism: an empty central interval.** Write C = Pr(|R| <= h) and t2, t3, t4 for the three far tails. Then Pr = 1/8 - C/8 + (t2+t3+t4)/4. Every equality has h > 0, C = 0, t2 = t3 = t4 = 0 and Pr(R > h) = 1/2, so 1/8 = (1/4)(1/2). No other combination of thresholds produced 1/8.
   **Equalities with positive central mass: none, in every shape and every box (0 of 5.8M equalities).**
4. **Conjectured exact criterion (the same in every shape):** equality holds iff h < d0(R) := dist(0, supp R), i.e. (a+b+d0)^2 > 2N^2. This has 0 failures on every equality line (src.cons6_check). The converse direction is free: C = 0 forces Pr >= 1/8, and any C = 0 vector with a far tail would be a counterexample. None exists in the boxes. This is exactly the (K1,K2,K3,1^k) criterion "s < dist(K3, {-k..k})" with R = (K3,1^k).
   For R = (c, d, 1^k) it reads h < dist({c-d, c+d}, J_k), where J_k = {-k, -k+2, ..., k}.
5. **Two subclasses.**
   - d0 = 1 (parity: sum R is odd, and the ones bridge every gap). Here h < 1 is needed, which large a,b achieve. These occur for every k up to the box edge 40, so "equality needs few ones" is FALSE for this class.
   - d0 >= 2 (a genuine gap; this class contains (7,7,3,3,3,1)). Here k is bounded by roughly c - 2. Largest k at equality: S1 k <= c-2 for c <= 14, then k = 18 at c = 25. S2 k = c-4 up to k = 20 at c = 24, 25. S3j5 k = 14 at c = 25. c,c,c,d: k = 0 by construction (no ones).
   - For j = 2 and j = 4 (an even block c^j) only d0 = 1 occurs, because 0 lies in the sumset of c^j.
6. **Near misses.** sup Pr < 1/8 approaches 1/8 only through C -> 0 with t2 = t3 = t4 = 0, so the gap is C/8, a few atoms in 2^m. Example: (147,147;24^3,1^20) has 1/8 - 3/2^25.
   Cases with C > 0 AND a far tail ("compensated") stay well below 1/8. The best is 17062867551/2^37 = 0.124149 at (34,25;25,2,1^34) (S2), with t2 = 1 (only the all-plus pattern) and C·2^36 = 468006534.

## Tables

Each row is one logged run; its output hash is in logs/runs.jsonl. The validation run that precedes them, src.cons6_search verify, checked 600 random vectors (n <= 14, seed 20261221) against src.enum: all agree.

| row | shape | box | evals | eq | d0=1 / d0>=2 | eq with all bigs > h | max Pr < 1/8 | best compensated |
|---|---|---|---|---|---|---|---|---|
| 2 | S1 (a,b;c^3,1^k) | 2<=c<=25, c<=b<=a<=60, b>=a-12; b=a<=150; k<=40 | 619,428 | 111,372 | 28,138 / 83,234 | 111,372 | 1/8 - 3/2^25 (147,147;24^3,1^20) | 0.117788 (59,47;23^3,1^40) |
| 3 | S2 (a,b;c,d,1^k), d<=c | same | 7,129,900 | 867,138 | 188,286 / 678,852 | 604,982 | 1/8 - 1/2^26 (126,126;25,2,1^22) | 0.124149 (34,25;25,2,1^34) |
| 4 | S2 wide | b<=a<=100, b>=a-40; b=a<=150 | 32,722,100 | 3,407,734 | 492,369 / 2,915,365 | 2,196,990 | same | same |
| 5 | S3 c^2 | as S1 | 619,428 | 39,606 | all d0=1 | 39,606 | 0.117164 | 0.114878 (23,22;5,5,1^40) |
| 6 | S3 c^4 | as S1 | 619,428 | 23,572 | all d0=1 | 23,572 | 0.119108 | 0.115471 (26,26;4^4,1^40) |
| 7 | S3 c^5 | as S1 | 619,428 | 61,134 | 18,986 / 42,148 | 61,134 | 1/8 - 5/2^22 (147,147;23^5,1^15) | 0.114296 |
| 8 | S3 c,c,d,1^k | 2<=c,d<=25, d != c, rest as S1 | 13,020,944 | 1,013,947 | 188,785 / 825,162 | 847,766 | 1/8 - 1/2^25 | 0.123990 (34,25;25,2,2,1^32) |
| 9 | S3 c,c,c,d | 1<=d<=25 | 332,692 | 125,015 | 4,215 / 120,800 | 63,604 | 7/64 | 7/64 |
| 10 | GEN: <=5 weights in 2..10, 1^k (k<=10) | b<=a<=40 (all b) | 12,008,700 | 205,265 | 51,184 / 154,081 | 180,727 | n/a | 0.113708 (13,8;8,2,1^10) |

**Independent re-check** (src/cons6_check.py, logs/cons6_check_{A,B,C,D}.out):
- Every equality line passes h > 0 and (a+b+d0)^2 > 2N^2 (exact).
- 300 sampled equalities per list were recomputed on the full vector with src.poly, without the residual/tail-table split: all equal 1/8.
- Up to 100 sampled equalities per list with n <= 16 (86 for S3 c^4) were checked by src.enum full sign enumeration: all equal 1/8.
- Every printed near-miss was re-verified by src.poly.

## Runs
All runs went through `python3 -m src.runlog`: 17 cons6 records in logs/runs.jsonl, every one exit 0, wall time 1.5 to 60 s each. In order they are: verify, S1, S2, S1, S2, S3 c^2, c^4, c^5, c,c,c,d, c,c,d, check A, check B, GEN, S2 wide, S2, check C, check D. Total CPU use was about 5 min.

Two runs were repeated because their lists were overwritten:
- The S1 list was clobbered by a small test run, so S1 was rerun.
- The S2 list was overwritten by S2 wide, so S2 was rerun (third S2 record).
- The first S2 record is superseded.

The src_sha256 in some records includes cons6_check.py edits made while the run was in progress. The search code was unchanged during each search, except that the GEN mode was added after the S1, S2 and S3 runs had finished.

Lists:
- logs/cons6_eq_{S1,S2,S3j2,S3j4,S3j5,S3ccd,S3cccd,GEN}.txt.gz hold one line per equality: vector, N^2, ymin, the four integer thresholds, tails, 2^m, central count, type.
- The S2-wide list (65 MB) was deleted after its check. Regenerate it with `python3 -m src.cons6_search S2 100 40 150 25 40`.

## Uncovered
See logs/uncovered.md (cons6 entry): b < a-12, a > 60 or 100 off the diagonal, c > 25, k > 40, mixed residual blocks, real weights.

## Falsification test / next step
A counterexample to the criterion in item 4 would be an equality with C > 0. The closest approach is the compensated S2 family (b, 25; 25, 2, 1^k), which reaches 0.12415. Scan (a, b; b, d, 1^k) with c = b (third weight equal to the second leader), for b and k up to 200, using tail tables; it is about O(1) per point.
