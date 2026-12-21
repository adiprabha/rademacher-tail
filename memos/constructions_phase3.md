# Constructions, Phase 3: cheap disproof search (hints visible), 2026-12-21

**Result: no witness found.** Nothing in any range below has 8c > 2^n. Every count is an exact integer. All runs are in logs/runs.jsonl (`cons3_` records) and their outputs are in logs/cons3_*.out.

## Definitions
- w is a list of positive integers, y = w·e, and c(w) = #{e ∈ {±1}^n : y > 0, y² > 2Σw²}.
- **Disproof:** c > 2^(n−3).
- **Equality:** c = 2^(n−3).
- **Deficit:** 2^(n−3) − c, counted in sign patterns.
- **Forced coordinate:** a coordinate that is +1 on every hit. With J = ⌊(Σw − ⌊√(2Σw²)⌋ − 1)/2⌋, coordinate i is forced ⇔ w_i > J. Proof: the hits are exactly the negated subsets S with w(S) ≤ J, and every S that contains i has w(S) ≥ w_i.

## Counter
`src/c/cons3_enum.c` (sha256 abb8f421…) is driven by `python3 -m src.cons3_run <campaign> OUT`. It evaluates prefix ++ (nonincreasing multiset from V), using prefix sums of subset coefficients, and adds the last ≤3 weights by inclusion–exclusion.
- `src.cons3_ctest` matched cons_lib.count_dist on 7 ranges (ALL_OK). These include V with 150 and 80 values.
- `src.cons3_verify` recounted 582 shortlisted lists (all near misses and equality samples, ≤40 per file and tag) with src.poly, cons_lib.count_dist and src.enum (n ≤ 20). There were 0 mismatches (logs/cons3_verify.out, sha 0fe58937…).
- **Bug found and fixed:** the first build had a `V[64]` overflow. heads23, multiscale and epairs were rerun. heads23 and multiscale gave the same digests on rerun. The first epairs run had 145 jobs crash. Only the reruns count.

## Ranges (all EXACT-FINITE for the listed integer lists, 0 disproofs)
| campaign | range | lists | equality |
|---|---|---|---|
| exh60 / exh40 / exh24 / exh16 | sorted lists, entries ≤60 len ≤7 / ≤40 len ≤9 / ≤24 len ≤13 / ≤16 len ≤16 | 0.87e9 / 2.05e9 / 3.56e9 / 0.60e9 | 10,052,867 / 1,426,960 / 80,175 / 10,221 |
| exhsmall | ≤12 len ≤20; ≤8 len ≤28; ≤4 len ≤50 | 256,369,428 | 3,320 |
| heads23 (task 1 ii/iii) | any 2–3 heads ≤160 × tails {1,2,3}^≤20; heads ≤100 × {1..5}^≤11; heads ≤160 × {2,3}^≤24; heads ≤120 × {1,2}^21..32 | 2.36e9 | 764,433,623 |
| heads45 | 4–5 heads ≤48 × {1,2,3}^≤10; heads ≤40 × {1..6}^≤5 | 1.37e9 | 22,891,743 |
| multiscale (task 1) | K ∈ {30,60,120}: (K,K,K)±4, (K,K)±6, (x,K,K)±3 with x/K ∈ {3/2,2,5/2,3}; × {1,2,3}^≤8 × ≤2 medium weights (≤K/2, or ≤K for pairs) | 210,126,510 | 73,663,967 |
| atoms, atoms2 (task 2) | K·(2,1,1,1,1), K·(1,1), K·(2,2,2,2,1,1), K·(3,2,1^6), K·1^8; K ∈ {8,10,12,20}, radius 1–6; + ≤8 small tail weights | 5,952,009 | 15,767 |
| blocks4 (task 3) | 4 distinct big values 2..30 × {1,2,3}^≤16; 2..16 with multiplicity 1–2 × {1,2,3}^≤12; 4..40 × {2,3}^≤20 | 48,208,314 | 307,751 |
| epairs (task 4) | 22 residuals r (all worst-S lists in logs/worst_S.md, c^13, 1^7, 1^11, 1^23, and 2-level lists) × scale s = 1..16 × all pairs a ≥ b ≤ min(3s·Σr, 2400) | 107,361,528 | 5,924,771 |

Task 3's band (entries 13..24, length 9..12) is fully contained in exh24 (≤24, length ≤13).

**Task 4 coverage is NUMERICAL.** Each list is exact, but in the E-plane each scale s samples (h, d) on a mesh of size 1/s; that is not coverage of the plane.

## Equality structure (new information)
- The counter checks the forced-coordinate count on **every** equality case in all campaigns except exh24, which used the pre-patch build. That is 878,730,990 cases. **f ≤ 1 never occurs.** Every equality case has ≥2 forced coordinates, i.e. it is subcube or fixed=2.
  - Example: heads23 f2 = 29,793,146 and f≥3 = 734,640,477.
  - Shortlisted samples recounted by explicit enumeration: 78 with forced = 2 and 143 with forced = 3.
- **No new exact-1/8 family.** Every f = 2 sample has the form "two forced weights plus a residual with Pr(residual ≥ T − a − b) = 1/2". One example is (21, b, 9, 9, 9, 1) for b = 12..14, where the residual is ≥ 8 with probability exactly 1/2. This is the Phase 1 fixed=2 mechanism with a threshold τ > 0 instead of τ = 1.

## Worst near misses (verified)
- **Generic ratio.** Every campaign's best non-equality list misses by **deficit 1** (the minimum possible).
  - Examples: (24,24,24,3,2,2,1^7), with c = 1023 and 2^(n−3) = 1024 (n = 13); and 32 twos plus (120,120,112) (n = 35).
  - These are subcube lists where one extreme pattern (the tail all negative) drops below the threshold. They are not progress toward a disproof.
- **Near the threshold atoms, the best strict fractions stay clearly below 1/8:**
  - 12·(2,1,1,1,1)±3 with tails: 61/512 (deficit 3/512, at (23,15,9,9,9,1,1,1,1))
  - K·1^8 ± ≤2: 15/128
  - K·(2,2,2,2,1,1): 7/64
  - K·(3,2,1^6): about 0.756/8
  - So most of the inclusive surplus is lost when the atom is split.
- **E-plane (task 4).** The best non-equality ratio is 15/16 (deficit 2 at n = 8) for every (c^5, x) residual, for example (3,3,3,3,3,2,6,3). Equality cases do occur on these residuals.

## Mechanism (heuristic, not CHECKED)
- **Subcube with equal dominants (K,K,K) + tail T, sum M, square sum q.**
  - Keeping all of +++ needs 3K − M > √(6K² + 2q) ≥ √6·K, so M < 0.551K.
  - Gaining ++− needs K + s > √6·K, so s > 1.449K > M. That is impossible.
- **Fixed=2 (a, b, integer tail) when all hits with positive tail sum are kept.**
  - Keeping them forces 2q ≤ 2σ − δ² (with σ = a + b, δ = a − b).
  - A mixed hit needs M² + 2δM > σ² + 2q.
  - With M ≤ q (integer weights), both cannot hold.
- **Conclusion.** A gain needs a trade: give up some "+ +, tail > 0" patterns in exchange for more mixed patterns. That trade is exactly inequality (E). The search found no trade that pays.

## Falsification test / next step
- Push the trade directly: run the E-plane scan on residuals whose law has a heavy upper tail but small variance (Pr(R ≥ τ) slightly above 1/2 with an atom at τ), with denominators beyond s = 16.
- Run exhaustive heads of 6 free values ≤ 30 over {1,2}-tails.
- Extend the counter past n = 60 (it uses __int128 for counts).
