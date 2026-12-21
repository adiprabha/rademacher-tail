# constructions r5 (cons8): disproof search, three jobs

**Counterexample found: NO.** No vector had an exact tail above 1/8. No vector with a nonempty centre had a tail equal to 1/8. Every count is an exact integer. The random and hill-climb parts are NUMERICAL. The exhaustive boxes are EXACT-FINITE.

Code: src/cons8_eval.cpp (sha256 4504836f5e3ef8d5..., final version), built with `g++ -O2 -march=native -o src/cons8_build/cons8 src/cons8_eval.cpp`. Drivers: src/cons8_job2.py and src/cons8_validate.py. One core was used throughout.

The binary was extended during the session; earlier modes kept their semantics. logs/cons8_dom_s20261221.out and logs/cons8_job2_s20261300.out came from earlier builds of the same file. runlog's src_sha256 covers only *.py, so the hash of the .cpp is recorded here.

**Definitions.** The threshold is T = isqrt(2N). The event S > sqrt(2N) is the same as S >= T+1. Centre count: C0 = #{|R| <= T-A1-A2}. The other counts are C1 = #{|R| >= T+1-d}, C2 = #{|R| >= T+1+d} and C3 = #{|R| >= T+1+A1+A2}, all over the 2^m residual patterns.

Every evaluation asserts the identity C0-C1-C2-C3 = 2^m - 2*cnt; it never failed. So the four-tail slack is exactly 1 - 8*tail, and the deficit from 1/8 in units of 2^-L is (C0-C1-C2-C3)/2.

**Validation.** `python3 -m src.cons8_validate 4242 400` checked 400 random vectors (L = 3..14, weights up to 1e6) against src.enum brute force: 0 mismatches (logs/cons8_validate.out). The DP is checked only when the residual sum is <= 2e5, and MITM only when the centre is nonempty. Every Job-2 best vector was also recounted by an independent Python MITM in src/cons8_job2.py (PYCHECK lines).

## JOB 1: conditional-certificate domain
- Domain test, exact in __int128:
  - branch 1: 100*A3^2 <= 9Q and s >= 3/10;
  - branch 2: 9Q < 100*A3^2 <= 0.347^2*Q and s >= 7/20.
  - s >= p/q is decided by X = 2Nq^2 - q^2P^2 - p^2Q >= 0 and X^2 >= 4p^2q^2P^2Q.
- Residual: an exact subset-sum DP with uint64 counts, m = 9..58, so L = 11..60.
- Runs (NUMERICAL):

  | run | random | climbs | in-domain evaluations | log |
  |---|---|---|---|---|
  | `cons8 dom 20261221 1000000 5000 400` | 1e6 | 5000 x 400 | 2,785,249 | logs/cons8_dom_s20261221.out |
  | `cons8 domv 7 500000 4000 400` | 5e5 | 4000 x 400 | 1,927,255 | logs/cons8_domv_s7.out |
  | `cons8 domv 99 1000000 3000 400` | 1e6 | 3000 x 400 | 2,070,328 | logs/cons8_domv_s99.out (boundary bins) |

  Total: 6,782,832.
- Exhaustive in-domain integer boxes (EXACT-FINITE): `cons8 exhdom L M` for (L,M) = (11,16), (12,13), (13,12), (14,10), (15,9), (16,8), (18,6), (20,5). That is 195,136 in-domain vectors (logs/cons8_exhdom.out).
- **Results:**
  - Maximum tail 232/2^11 = 29/256 = 0.11328, from 11 equal weights (c_* = 1/3, s = 0.8968, v = 1.2434, d = 0). Checked by src.enum: (232, 2048).
  - Minimum four-tail slack 48/2^9 = 3/32.
  - No equality case and no empty centre were found anywhere in the domain.
- Ten worst distinct values (s99/s7 runs):

  | tail | v | d | c_* | s | vector |
  |---|---|---|---|---|---|
  | 232/2^11 | 1.243 | 0 | .333 | .897 | (1^11) |
  | 928/2^13 | 1.241 | 0 | .333 | .898 | (14^11, 2^2) |
  | 1856/2^14 | 1.242 | 0 | .333 | .897 | (11^11, 1^3) |
  | 3712/2^15 | 1.243 | 0 | .333 | .897 | (18^11, 1^4) |
  | 29531/2^18 = .11265 | 1.242 | 0 | .333 | .897 | (17^11, 1^7) |
  | 14683/2^17 = .11202 | | | | | (16^11, 1^6) |
  | 117134/2^20 = .11171 | | | | | (19^11, 1^9) |
  | 7259/2^16 = .11076 | | | | | (11^11, 1^5) |
  | 453/2^12 = .11060 | 3.148 | .561 | .316 | .564 | (3, 2, 1^10) |
  | 14789047/2^27 = .11019 | | | | | (20^11, 1^16) |

- Boundary bins, maximum tail per bin (s99 run):

  | bin | vectors | max tail |
  |---|---|---|
  | c_* ~ .30 | 122k | .10657 |
  | c_* ~ .34 | 87k | .11328 |
  | c_* ~ .347 | 22k | .11328 |
  | s ~ .30 | 75k | .10985 |
  | s ~ .35 | 137k | .10803 |
  | s ~ sqrt(2/7) | 89k | .10815 |
  | d ~ 0 | 372k | .11328 |
  | d ~ 1 | 49k | .10983 |
  | d ~ 2 | 45k | .10974 |
  | A2 = A3 | 508k | .11328 |
  | v in (3.4, 3.5] | 72k | .10815 |

## JOB 2: nonempty centre
- **L = 23..30**, meet-in-the-middle, weights up to ~4e9, climbs seeded by chaining from L-1 (NUMERICAL):
  - Lineage A started from the round-4 L=22 witness: `python3 -m src.cons8_job2 20261300 6 3000` (logs/cons8_job2_s20261300.out).
  - Lineage B started from (13,13,13,1^8) x 1e8 and covered L = 12..30: `python3 -m src.cons8_job2 777 6 3000 12 100000000 13 13 13 1 1 1 1 1 1 1 1` (logs/cons8_job2_linB_s777.out).
  - Each L got 6 chains, about 13.4k evaluations. Both lineages, at every L, give **best = 1/8 - 2^-L exactly**, with C0 = 2 and C1 = C2 = C3 = 0. No chain reached 1/8.
  - Witness at L=30 (lineage A): (3692709946, 3558653427, 2130940806, 693999149, 263552572, 186261319, 104785459, 85639980, 23488789, 22106862, 14688173, 8965249, 8784680, 7588459, 7515715, 6186345, 4626312, 3817463, 3524173, 3010092, 1625938, 917278, 676435, 146, 80, 59, 20, 18, 13, 11). Tail 134217727/2^30, n = 2, PYCHECK agrees.
- **Extra climbs** (logs/cons8_job2_extra.out, 24 runs): secondary objective "extreme gap" (sqrt2N - d - sum of residual) and seeds (60,60,60,51,51), (13,13,13,1^8), (2,1,1,1,1) and L22. The best is again 1/8 - 2^-L, never 1/8.
  - The climb finds the (2,1,1,1,1) family on its own: sqrt(2N) = 4 there, with 4/32 of the mass on the boundary.
  - First-order analysis: the four boundary margins sum to 0, so at most 3 of them can be strictly positive. Getting 3 positive forces A2 = 1+3e > residual = (1-e)^3, which makes the centre empty.
- **Exhaustive, nonempty centre only** (EXACT-FINITE, `cons8 exh L M`, logs/cons8_exh_wide.out and logs/cons8_exh_M8.out). Every box below has maximum exactly 1/8 - 2^-L:

  | L | weights | vectors | with nonempty centre | vectors at 1/8 - 2^-L |
  |---|---|---|---|---|
  | 4 | 1..120 | 9.08M | 4.27M | 4,083,834 |
  | 5 | 1..60 | | | |
  | 6 | 1..40 | | | |
  | 7 | 1..26 | | | |
  | 8 | 1..20 | | | |
  | 9 | 1..16 | | | |
  | 10 | 1..14 | | | 79 |
  | 11 | 1..13 | | | 9 |

  Smaller boxes stay below 1/8 - 2^-L because weights are too coarse: L=12 (1..12) has deficit 9, L=13 (1..11) 47, L=14 (1..10) 67, L=16 (1..10) 715, L=10..16 (1..8) 7..999. **In every box, no nonempty-centre vector reaches 1/8.**

## JOB 3: neighbourhoods of the sharp examples
- Command: `cons8 pert seed 1000 rad nsamp maxapp base`. Every coordinate x1000 gets an integer perturbation in [-rad, rad], and 0..3 (or 0..5) extra weights in [1, 1000] are appended (logs/cons8_job3.out, logs/cons8_job3_wide.out).
- rad = 1, 3, 10, 30: every sample of (15,15,5,2), (313,217,104,32,32), (28,24,22,9,1) and (160,158,18,1^15) is exactly 1/8 with an empty centre, so these are open plateaus. That is 200k samples per setting (40k for the 18-weight base).
- rad = 100, 300 (about 10-30%): none exceeds 1/8. The neighbours with a nonempty centre peak at 1/8 - 2^-L, for example (159906, 158131, 17887, ...) at 1048575/2^23.
- Controls (1,1,1) and (2,1,1,1,1) behave the same way.
- Nearest misses: every 1/8 sample has a relative gap of at least 7.3e-3 (the 18-weight base) between sqrt(2N) and the largest sum not above it. No near-ties exist inside these plateaus.

## Not covered
- JOB 1: random/heuristic sampling only, with no exhaustive coverage beyond the small boxes above. Not covered: L > 60; residual sums > 2e5; weights beyond about 100x; generic irrational ratios beyond integer resolution.
- JOB 2: only two seed lineages plus 4 extra seeds at L >= 23. Unseeded random starts at L >= 23 never reached the plateau in 1k-3k steps. Exhaustive boxes only for L <= 16 with small weights.
- JOB 3: random samples only, with no exhaustive local box.
