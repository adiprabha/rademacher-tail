# constructions r4 (cons7): random falsification of the n in {0,1,2} claim

**Counterexample found: NO.** Every vector evaluated had Pr <= 1/8. Status of this memo: NUMERICAL (random sample; each count is exact).

**Definitions** (as in the task). a_1 >= a_2 >= ... are the sorted |w_i| (integers), N2 = sum a_i^2, h = sqrt(2N2) - a_1 - a_2. A vector is used only if h > 0, i.e. (a1+a2)^2 < 2N2. n = #{i>=3 : (a_i+a_1+a_2)^2 > 2N2}; a_i = h counts as small. v = h^-2 * sum of small a_i^2 (long double, used only for binning). P = #{e : S > 0, S^2 > 2N2} / 2^L, computed as #{S >= isqrt(2N2)+1} with integer meet-in-the-middle (int64/__int128). "Central nonempty" means some residual sign choice gives (|R|+a1+a2)^2 <= 2N2, i.e. Pr(|R| <= h) > 0.

**Sampling design.** Binary src/cons7_eval.cpp (splitmix64, the seed is in the table). A vector is rejected if n >= 3 or h <= 0, and only accepted vectors are counted. The length L is uniform on 3..16 with prob 0.85 and on 17..22 otherwise. Generators:
- G0: uniform on [0 or 1, M] with M in {3, ..., 1e6}.
- G1: two heads with d/a1 in {0, U(0,.01), U(0,.3), U(0,1)}, plus a residual scaled log-uniformly.
- G2: residual takes 1 to 3 values (many equal weights).
- G3: k = 1..3 residual entries at the real root of (1-2k)b^2 + 2Ab + A^2 - 2Q = 0 (b ~ h), shifted by +-3 or 1% (steps just below and above h).
- G4: equality cases (1,1,1), (15,15,5,2), (5,5,3,1), (10,10,3,1), (7,7,3,3,3,1) and (K,K,1^{4K}) for K <= 5. Each is scaled by 1 to 1e5, gets integer noise, and has entries added, removed or duplicated.
- G5: (K, K-d, c^m) families.
- G6: multiscale c*B^j with B in {3,10,30,100}, and repeated blocks.
- G7: small integers 0..M, M <= 12 (ties).
- G9: v-targeted. In units h = 1 it picks n big entries > 1 and m small entries <= 1 with sum x^2 = v (v ~ U[0,12), 10% in [12,20)), solves for the heads exactly in reals (s = (d^2 + 2B - 1)/2), then scales by 50..1e6 and rounds.

Adversarial part:
- G8: annealed hill-climb on (P, then the smallest normalised gap below the threshold). It restarts from G0-7/G9 and uses 400 or 3000 steps per chain. Moves: +-delta on one entry, global rescale x2..x10 with +-1 jitter, insert, delete, duplicate, transfer.
- G10: the same climb, restricted to central-nonempty vectors (chains of 400, 3000 or 10000).

**Totals.**
- i.i.d.: N = 252,000,000 vectors with n <= 2 (18 runs).
  - n=0: 133.7M, n=1: 59.0M, n=2: 59.3M.
  - Per L, n=0 has 3.7M to 10.4M for each L in 3..22; n=1 has 0.66M to 17.6M; n=2 has 0.55M to 18.9M for L in 4..22 (L=3 forces n <= 1).
  - v-bins (0.5 wide on [0,10), then [10,inf)): every bin has >= 98k vectors for each n. v >= 10: n=0 1.16M, n=1 0.47M, n=2 0.31M.
  - d/a1 = 0: 85M vectors. d/a1 > 0.5: 18M.
- Adversarial: 54,000,000 evaluations (6 runs), about 18% of the total.
- Full tables: logs/cons7_agg.out (sha256 bae3aa560742f79e...).

**Maxima (exact, re-counted in pure Python).**
- n=0: max 15/128 (e.g. (2,1^7)). It never reached 1/8 in 1.59e8 n=0 evaluations.
- n=1 and n=2: max exactly 1/8, e.g. (28,24,22,9,1) and (3,3,2,1). No value above 1/8 occurred.
- Exact-1/8 hits: 42,857,104 i.i.d. plus 7,348,647 adversarial. **All 50.2M have an empty central interval** (Pr(|R| <= h) = 0); there was no exception.
- The 1/8 hits span v in [0, 13.09]. Examples: (160,158,18,1^15) with v = 13.09 and n = 1; (1800,1800,180,9^4,7^9,6^4,5) with v = 10.9; (64162,60341,1249,71^3,70^9) with v = 11.5. All three were re-checked in Python: P = 1/8, central interval empty.
- Worst example (adversarial, central nonempty): **P = 1/8 - 2^-L exactly**, one sign pattern short. It is found for every L tried: 2^-16 at lmax 16, and 2^-22 for both n=1 and n=2 at lmax 22, in all 4 G10 runs. Example with n=2, L=22: (3543344163, 3497076218, 2053034139, 693806063, 274387924, 185325441, 85717123, 29458244, 29029554, 23143158, 15892724, 12281685, 9815733, 7836397, 6945083, 5673019, 5094635, 4995489, 4779095, 4202484, 2862033, 2564698): P = 524287/4194304, n = 2, confirmed in Python.
- Reading of this (CONJECTURAL): with central mass present, the extremal family loses only the central pair. The supremum over central-nonempty vectors looks like 1/8, approached as L grows but not attained.

**Validation.** `python3 -m src.cons7_validate 7001 2020` checked 2020 vectors (L = 3..14, |w| up to 1e6, random signs and shuffles, the equality cases, and their x7 scalings with a 0 appended). For each vector it compared the C++ count with src/enum.py; with src/poly.py on the 1614 vectors with sum <= 2e4; the n-class and h > 0 with exact Python; and the central-interval flag with Python brute force. Result: **0 mismatches** (logs/cons7_validate.out).
- The listed equality cases give exactly 1/8, including when scaled: (1,1,1), (15,15,5,2), (5,5,3,1), (10,10,3,1) (n = 1, 2, 2, 2) and (7,7,3,3,3,1) (n = 3, outside the claim).
- (K,K,1^{4K}) for K = 1..5 is NOT an equality case: P = 7/64, 111/1024, 1744/16384, 27727/262144, 444302/4194304, all < 1/8, with n = 0 and central interval nonempty.
- Every shortlisted vector (max per n, TOP-20, EQHIT examples, CN maxima, OVER lines) was re-counted in pure Python by src/cons7_run.py: src/enum.py for L <= 16, an independent Python meet-in-the-middle for L > 16. That is 495 vectors: 374 at = 1/8, 121 below, 0 above.

**Runs** (all `nice -n 10 python3 -m src.runlog ... -- python3 -m src.cons7_run G SEED N 22 [CHAIN]`, logged in logs/runs.jsonl; outputs in logs/cons7_G{G}_s{SEED}.out):

| G | seed | N | wall s | out sha256 |
|---|---|---|---|---|
| validate | 7001 | 2020 | 59 | 8210dfab834d |
| 5 | 151 | 25M | 222 | 639654496e73 |
| 0 | 101 | 25M | 272 | e45d23a7d6ff |
| 6 | 161 | 25M | 134 | e7f9f804f933 |
| 1 | 111 | 25M | 147 | 3af26febaa87 |
| 7 | 171 | 25M | 99 | f7f297fd4872 |
| 2 | 121 | 25M | 106 | a631a5587dea |
| 9 | 191 | 25M | 136 | dc25d702eb05 |
| 3 | 131 | 25M | 208 | adac121e311c |
| 8 | 181 | 10M, chain 400 | 151 | 76f5ba0f2892 |
| 4 | 141 | 25M | 222 | 65c209321571 |
| 8 | 182 | 10M, chain 3000 | 402 | 10eff7c1b236 |
| 10 | 203 | 6M, lmax 16, chain 3000 | 215 | 22b5693e5e6c |
| 10 | 201 | 10M, chain 3000 | 762 | 6285b9ed0e6e |
| 10 | 202 | 10M, chain 400 | 233 | c845e3ebdba6 |
| 10 | 204 | 8M, chain 10000 | 426 | 71b244e6dc0c |

There are also 9 supplementary runs of 3M each, used for the v-histograms of the 1/8 hits: G0..7,9 with seeds 1001..1091 (step 10), recorded in logs/runs.jsonl.

Notes on the runs:
- One earlier validation attempt was killed by me (poly.py is O(L*sum w)) and is not in runs.jsonl.
- The binary gained output-only statistics during the session, with the same sampling and RNG: CN maxima from G4/s141 onward (except G3/s131 and G8/s181), and 1/8-hit v-bins in the s10x1 runs only. runlog's src_sha256 covers only .py files. The final cons7_eval.cpp sha256 starts 0303098f043d9d60.

**Not covered.** L > 22. Weights above about 4e9. v > 20, which cannot occur at L <= 22. The set of vectors with n in {1,2}, L >= 17 and v >= 10 is thin. There are no exhaustive boxes; the hill-climb is local over plateaus. Details are in logs/uncovered.md.

**Falsification test (next).** Extend G10 to L in 23..30: raise LM and use __int128 pscore. Check whether the central-nonempty maximum stays at 1/8 - 2^-L or ever reaches 1/8. Also do an exhaustive local search: all +-1 moves of each coordinate around the 1/8 - 2^-L vectors at x10 resolution.

**Draft claims.jsonl record** (not written to claims.jsonl):
`{"id":"C-cons7","statement":"For 2.52e8 random integer vectors (L=3..22, |w|<=~1e6) and 5.4e7 hill-climb vectors (|w|<=4e9) with h>0 and n in {0,1,2}, the exact strict tail Pr(S>sqrt2|w|) is <= 1/8; = 1/8 only with Pr(|R|<=h)=0; with Pr(|R|<=h)>0 the max found is 1/8-2^-L","assumptions":"integer weights; sampling design memos/constructions_r4.md","boundaries":"L<=22; random, not exhaustive; n=0 max 15/128","status":"NUMERICAL","author":"constructions","reviewer":null,"dependencies":[],"first_disputed_step":null,"provenance":"logs/runs.jsonl cons7_* records; logs/cons7_agg.out sha256 bae3aa56","next_test":"G10 at L=23..30","created":"2026-12-21","updated":"2026-12-21"}`
