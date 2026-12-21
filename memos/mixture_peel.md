# Peel-off induction (Phase 5 Task 4c, duality worker), 2026-12-21

## Core (one page)

**Bottom line: no counterexample.** The exact scans covered 12,343,870 vectors (K1,K2,c1,c2,1^k) and 1,032,486 vectors (K1,K2,c1,c2,c3,1^k). In both, max Pr = 1/8, never above (EXACT-FINITE; boxes in the run table).

**Definitions.** Work in integer units with residual half-spacing 1. The vector is (K1 >= K2 >= c_1 >= ... >= c_r >= weights of U). U is a Rademacher sum, symmetric on the grid p+2Z with p = (sum of U's weights) mod 2. Var U = K. Other notation:
- N = sum of all squares; H = sqrt(2N); h = H-K1-K2 > 0.
- t = (h, h+2K2, h+2K1, h+2K1+2K2).
- y_sigma = sigma.c for sigma in {+-1}^r.
- T(l) = Pr(U >= l).
- Level l(sigma,s) = isqrt(2N)+1-s-y_sigma, for s in {K1+K2, K1-K2, K2-K1, -K1-K2}. Then {X > H} = {U >= l} exactly.
- "Lattice LC" means the masses on p+2Z have no internal zeros and satisfy q_z^2 >= q_{z-2} q_{z+2}.

**(a) Peeled form** (PROPOSED, elementary). R is a mixture of the 2^r translates U+y_sigma. TARGET <=> 2^-r sum_sigma sum_i Pr(U > t_i - y_sigma) <= 1/2 <=> A := sum_{sigma,s} T(l) <= 2^(r-1).

**(b) Negative thresholds.** t_i - y < 0 iff y > t_i. For i=1 this means y_sigma > h. At most one of sigma and -sigma qualifies. If sum c_j <= 2K2 (always when r <= 2), only i = 1 can be negative. So r=1 has at most one negative threshold (c > h), and r=2 has at most two (c1+c2 > h, c1-c2 > h).

**(c) Reflection.** Pr(U > -x) = 1 - Pr(U >= x). Pairing sigma with -sigma gives Pr(U > h-y) + Pr(U > h+y) = 1 - Pr(y-h <= U <= y+h). This generalises the external identity (4). It also gives the general "central interval vs far tails" form: E_sigma Pr(|U+y_sigma| <= h) >= E_sigma sum_{i=2..4} Pr(|U+y_sigma| > t_i), which is (9) for R.

**Lemma D (domination; PROPOSED).** Let U be lattice LC on p+2Z, x >= 1 an integer, y0 the least grid point >= x, and l >= x. Then T(l) <= T(x) T(l-y0+p)/T(p). The external (7) is the special case l = x+v (it uses y0 < x+2). Symmetry is not needed, and neither is any other property of U.

**Why the second-moment majorant fails, and what the fake law is (EXACT).** Take the LP "sup of the peeled objective over symmetric unimodal V on p+2Z, |V| <= k, E V^2 = k". Its value is an exact concave envelope over the uniforms U_m. With a negative threshold it can exceed 1/2. In every failure found, the extremal law is lam*delta_0 + (1-lam)*U_k. Each law below was checked in exact rationals (mass 1, E V^2 = k, objective > 1/2); logs/peel_fakes.out.

| vector | fake law | LP value | true 4Pr |
|---|---|---|---|
| (5,5,3,1^16) | 5/6 d0 + 1/6 U16 | 55/102 | 0.3623 |
| (8,8,8,1^20) (the external document's example) | 19/22 d0 + 3/22 U20 | 157/308 | 0.3761 |
| (12,12,4,2,1^28) (r=2) | 9/10 d0 + 1/10 U28 | 149/290 | 0.4452 |
| (17,16,5,3,1^32) | 31/34 d0 + 3/34 U32 | 377/748 | 0.4539 |
| (14,14,6,3,1^42) | 41/44 d0 + 3/44 U42 | 491/946 | 0.4217 |

What these fakes exploit is a mass spike at 0. The spike is unimodal but not log-concave, so these laws are excluded once U is required to be LC. A random search over LC laws with the same variance found at most 0.4509 on these cases (NUMERICAL lower bound, not a certificate).

**Linearity.** Lemma D is bilinear in the masses, and LC is not closed under mixtures, so neither can be an LP row. The structure that works has two blocks:
1. Apply D once, to the true U, for each negative pattern j.
2. What remains is linear. For each j: (D_j) sum_{l in B_j} T(l-y0_j+p) - T(p) <= 0, with T(p) kept as a linear term rather than replaced by 1/2. Plus the free block (F): sum_{l in F} T(l) <= 2^(r-1) - #neg.
3. Both are LPs over unimodal laws plus variance.

Writing T(p) as a signed row reduced the failures for c=3 from 295 to 4 (logs/peel_lp_famA vs famA2).

**PEEL(r) (CONJECTURAL; EXACT-FINITE evidence).** For K1 >= K2 >= c_1 >= ... >= c_r and U lattice LC with max weight <= c_r, the levels can be assigned so that (D_j) and (F) hold with the true T. By Lemma D this implies the target.
- r=0 is external (B) restricted to LC residuals.
- r=1 with U = B_k is the proof structure of external (A).
- Tested with no failure on every vector of these boxes:
  - r=1, c=3, U=B_k: K2 <= 16, K1 <= K2+12, k <= 80, plus K2 <= 40, K1 <= K2+4, k <= 60.
  - r=1, c in {3,4,5}, U=(2,2,2,1^k) LC: K2 <= 12, K1 <= K2+6, k <= 40.
  - r=2, U=B_k, with (c1,c2) in {(2,2),(3,2),(3,3),(4,2),(4,3),(4,4),(5,3),(5,5),(6,3),(6,6)}: same boxes, about 160k vectors.
- With U = 0, PEEL is the target itself, so it is useful only when U is large.

**LP form (what a proof would need).** Accept a vector if either (i) the unimodal-variance LP on all 4*2^r levels is <= 1/2, or (ii) all two-block LPs pass. Over all the boxes above, only 7 vectors fail both, all with Var U <= 18 (logs/peel_bothfail.out): (3,3,3,1^10), (3,3,3,1^12), (4,3,3,1^14), (4,4,3,1^18), (10,10,6,3,1^18), (4,3,3,2,2,2,1^2) and (4,4,3,2,2,2,1^6). Worst case: (3,3,3,1^12), which is in the (K,K,K,1^k) family near the equality case. Its direct LP is 209/364, its D0 excess is 1/7, and its true 4Pr is 1705/4096. These 7 are settled only by the exact two-block or direct computation. The direct LP never fails for c1-c2 in {0,1} (pairs (2,2),(3,2),(3,3),(4,3),(4,4),(5,5),(6,6)). It fails for (3), (4,2), (5,3), (6,3), up to k = 80, 46, 32, 58 respectively.

**(3,1,1) test.** Every (K1,K2,3,1,1) has n = 5 and is covered by C-0026/P4: sum of the residual = 5 <= h+2K2, so only the first threshold survives. The peel works trivially at r=1 (c=3, U=e+e) and at r=3. With K2 >= 3, equality holds iff 2N < (K1+K2+1)^2, i.e. h < 1. This was checked for K1, K2 <= 200 with 0 mismatches. The genuinely non-unimodal two-bad-weight residuals are (c1,c2,1^k) below the thresholds in the classification.

**Classification (EXACT-FINITE, logs/peel_classify*.out).**
- (c,1^k) is lattice-unimodal iff it is LC iff k >= c^2-3, for 3 <= c <= 9 and k <= 300. For c=3 that means k >= 6, which also covers (3,1,1).
- (2^j,1^i) is LC except for (i=1, j>=2), (i=2, j>=4) and (i=3, j=7); those cases are unimodal only.
- (1,2,2) is unimodal but not LC.
- Over weights <= 6 and length <= 10: 397 LC, 1186 unimodal-only, 6424 neither.

**Single inequality for the step r -> r+1.** Lemma D reduces every negative pattern to a positive-threshold block, and each block is a ramp inequality. For each block B with ordered levels l_1 <= l_2 <= ... and W = m+1, the needed inequality is

    E_W [ max_j ( j - P_j(B)/W ) ] <= 1 + [p=0] E[1/W],   given E W^2 = 3K+1,

where P_j(B) is the sum of the first j rounded lengths. The open part is lower bounds on P_j(B) that are uniform in (K1,K2). These are the analogue of the external table (2) and identity (3), with c replaced by y = c1 +- c2, while N contains c1^2+c2^2 = (y_+^2 + y_-^2)/2. A proof of those bounds for r=2, plus a finite check for K <= K0 that is uniform in K1,K2, would prove PEEL(2) for U = B_k.

**Falsification test.** Run peel_scan with r=2 for k <= 400 and K2 <= 100, and peel_lp for LC U other than B_k with r=2. Look for a two-block-exact failure: that would show Lemma D loses too much.
**Next step.** Derive the r=2 version of table (2) for the blocks B_{c1+c2} and B_{c1-c2}.

## Proof of Lemma D

Let q_z = Pr(U=z). LC with no internal zeros means q_{z+2}/q_z is nonincreasing on the support, and then for every even d >= 0 the ratio q_{z+d}/q_z is nonincreasing in z (it is a product of such ratios). Take d = y0-p >= 0, f(i) = q_{y0+2i}/T(y0) and g(i) = q_{p+2i}/T(p) for i >= 0. Then f/g is nonincreasing (it is 0 beyond the support). A nonincreasing likelihood ratio implies f <=_st g: sum_{i >= n} f <= sum_{i >= n} g for every n, because the ratio averages to 1 under g. Since x <= l and U is on the grid, {U >= l} = {U-y0 >= l-y0}, and T(x) = T(y0). So T(l)/T(x) = Pr_f(i >= ...) <= Pr(U-p >= l-y0 | U >= p) = T(l-y0+p)/T(p). QED.

(a) and (c) are direct: condition on the peeled signs, then use the symmetry U ~ -U. For (b), t_2 - y >= h + 2K2 - sum c >= h > 0 when sum c <= 2K2.

## Run table (all `python3 -m src.runlog`; hashes from logs/runs.jsonl)

| run | range | result | wall s | out sha256 |
|---|---|---|---|---|
| peel_scan 8 14 10 60 | r=2, c<=8, K2<=14, K1<=K2+10, k<=60 | 225,456 vectors, 0 > 1/8, 4936 equalities | 1.8 | 6501e777a704 |
| peel_scan 10 40 40 160 | r=2, c<=10, K2<=40, K1<=K2+40, k<=160 | 12,343,870 vectors, 0 > 1/8, 123,578 equalities | 78.9 | 75227d325d62 |
| peel_scan3 7 20 12 60 | r=3, c<=7, K2<=20, K1<=K2+12, k<=60 | 1,032,486 vectors, 0 > 1/8 | 7.2 | 1aa9fc47d51c |
| peel_classify 6 10 | weights<=6, len<=10; families | see above | 0.4 | 18e06628cc80 |
| (c,1^k) thresholds | c<=9, k<=300 | k >= c^2-3 | 10.0 | 358a0308030f |
| peel_lp fam (v1, D-block cap 1/2) | 11 cs, K2<=16, DK 12, k<=80 | two-block exact 0 failures; superseded LP form | 417.8 | 5254dea08975 |
| peel_lp fam (v1) | (3,3),(3,2),(5,5), K2<=40, DK 4, k<=60 | two-block exact 0 failures | 57.6 | 9f15bc032723 |
| peel_lp fam (v2, signed D-block) | 11 cs, K2<=16, DK 12, k<=80 | exact 0 fail; both-LP fail 5 (k<=18) | 380.6 | b6da42f9505a |
| peel_lp fam (v2) | (3),(4,2),(6,3),(3,3), K2<=40, DK 4, k<=60 | exact 0 fail; both-LP fail 5 (same) | 72.6 | 5eeb2f5fde64 |
| peel_lp fam (v2) U=(2,2,2,1^k) LC | c in 3,4,5, K2<=12, DK 6, k<=40 | exact 0 fail; both-LP fail 2 | 8.4 | b7b6db13e3ef |
| peel_lp fake | 5 fake laws | all verified > 1/2 | 0.04 | 4e9871d67808 |
| (K1,K2,3,1,1) | K2<=K1<=200 | max 1/8; equality iff h<1 | 1.6 | 831a1f7a6d1c |
| both-fail listing | cs=(3) K2<=40 DK12 k<=24; (6,3) K2<=16 k<=24; (c,2,2,2,1^k) | 7 vectors | 2.9 | af5bd6156fda |
| peel_lcsearch seed 1, 3000 | 4 cases | LC best <= 0.4509 (NUMERICAL) | 9.3 | f5366cc6344a |

Slip: the first peel_lcsearch run (400 samples, out 67998b9b0da5) had a bug. It accepted laws whose variance fit had failed and reported spurious values above the LP. It is superseded by the 3000-sample run, which has the fix. The src_sha256 fields of these records are not stable identifiers, because other workers were editing src/ concurrently.
Code: src/peel_core.py, src/peel_scan.py, src/peel_scan3.py, src/peel_classify.py, src/peel_lp.py, src/peel_lcsearch.py.
