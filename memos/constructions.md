# Constructions memo (Phase 1, blind, disproof-seeking): 2026-12-21

**Result: no counterexample found.** Every count is exact integer arithmetic. Each search is logged in logs/runs.jsonl (15 `cons_` records), and its output is in logs/cons_*.out.

## Definitions
Take integer weights w of length n, signs e in {+-1}^n, y = w.e, and Q = sum w_i^2. Define c(w) = #{e : y > 0 and y^2 > 2Q}.
- **Disproof:** 8c > 2^n.
- **Equality case:** 8c = 2^n.
- A list is **primitive** if gcd(w) = 1.
- Equality-case types, where H is the set of hit patterns:
  - **subcube:** 3 coordinates equal +1 on all of H, so H is a codimension-3 subcube.
  - **fixed=2:** exactly 2 coordinates are forced to +1 on H.

## Precise claims
1. **EXACT-FINITE, no disproof** in each of these exhaustive ranges of nonincreasing positive lists (zeros never change the fraction):
   - entries 1..40, length up to 6 (9,366,818 lists)
   - entries 1..24, length up to 8 (10,518,299 lists)
   - entries 1..12, length up to 14 (9,657,699 lists)
   - entries 1..10, length up to 17 (8,436,284 lists)
   - entries 1..8, length up to 20 (3,108,104 lists)
   - entries 1..5, length up to 40 (1,221,758 lists)
   - entries 1..3, length up to 60 (39,710 lists)
2. **EXACT-FINITE, no disproof** in these block lists (a_1^{i_1} ... a_R^{i_R}, 1^m), where the a_j are distinct values of at least 2:
   - R=1: a in 2..60, multiplicity i in 1..12, m in 0..400 (283,908 lists; n up to 412)
   - R=2: values in 2..20, multiplicities 1..5, m in 0..200 (859,275 lists)
   - R=3: values in 2..12, multiplicities 1..3, m in 0..120 (539,055 lists)
3. **NUMERICAL (random sampling, not coverage), no disproof:**
   - 849,028 perturbations (seed 4242) of the 3 known equality cases plus 3,000 random equality cases. Moves used:
     - scaling by k in {2,3,5,10,30}, followed by random integer jitter
     - appending one or two copies of a weight t in 1..max(w)
     - scaling by 2 or 4 and splitting one weight into 2 or 4 equal parts
     - rescaling a block by p/q in {9/10, 11/10, 5/4, 4/5, 3/2, 2/3}
   - Hill climbing (seed 20261221): 400 restarts x 1500 steps, n = 4..14, weights up to about 10^4. The objective was lexicographic: first 8c/2^n, then y_k^2/(2Q) with k = 2^n/8 + 1.
4. **Infinite equality family (EXACT, my proof; not CHECKED):** for every integer a >= 1 and every odd m with 1 <= m <= 2a, the list (a, a, 1^m) has c = 2^n/8 exactly. Proof sketch: let s be the sum of the m ones, which is odd.
   - If e1 = e2 = +, then y = 2a + s. When s >= 1, y^2 >= 4a^2 + 4a + 1 > 4a^2 + 2m = 2Q, because m <= 2a. When s <= -1, y < 2a < sqrt(2Q).
   - If e1 and e2 differ, then y = s <= m <= 2a < sqrt(2Q).
   - If e1 = e2 = -, then y < 0.
   - So H = {e1 = e2 = +, s > 0}, and |H| = 2^{n-2} * 1/2.
   - With m = 2a + 1 the strict inequality fails (checked: (60,60,1^121) has 8c - 2^n < 0).
   - The family contains (1,1,1) (a = m = 1) and (4,4,1^7). Its normalized limit is the two-weight endpoint case.

## Worst examples
- **Equality cases:** 609,906 distinct primitive lists from the exhaustive scans (full lists in logs/cons_eq_M*_L*.txt, sha256 printed in the .out files). The block scans add 7,687 more primitive cases, overlapping, with n up to 400+ (for example (60,60,1^m) for odd m <= 119, and (20,19,1^m) for odd m <= 37).
- **Classification:** 68,895 equality-list entries were recounted by full numpy sign enumeration, with 0 mismatches (logs/cons_classify_A.out and logs/cons_classify_B.out). Those entries split into 49,371 subcube type and 19,524 fixed=2 type. **No equality case had fewer than 2 forced coordinates.** All the fixed=2 cases look like "two dominant weights + tail with P(tail > 0) = 1/2". The 589,812 cases from the entries<=40 scan were not classified.
- **Near misses** (largest 8c/2^n below 1; they all miss by exactly one pattern):
  - (12,12,12,1^8): 255/256
  - (361,299,32,32,32,31,31,30,30,29,29,29,28): 1023/1024
  - (132,110,11^5,10^6): 1023/1024
  - (8,8,8,1^6): 63/64
- **Hill climbing** always drifted to (a, a+-small, tiny, ...): exact equality with y_k^2/(2Q) -> 1 from below (best 0.99997 at (35933,35930,17,16)). This is the two-equal-weights endpoint, which is not a strict hit.
- **Independent verification** (logs/cons_verify.out): 15 shortlisted lists with n <= 22 were checked by src.enum direct enumeration and agree with my numpy counter. 7 block lists with n up to 123 were checked by a dict DP on y and agree with the binomial block counter. search.margin gives disproof=False on all of them.

## Falsification test / next step
- **Heuristic:** to exceed 1/8 a list must add mass beyond both mechanisms: the 3-fixed subcube and the "2 fixed + half the tail" set. Every perturbation tried lost exactly one or more patterns.
- **Next tests:**
  1. Search the fixed=2 families with tails other than ones (tails of 2s and 3s, or two-level tails) and with unequal big pair a > b, where mixed-sign patterns a - b + s could add mass. Run cons_blocks with R=2 big + a 2-level tail.
  2. Exhaustively scan entries 13..24 at length 9..12 (unscanned).
  3. Prove or refute that every equality case has at least 2 forced coordinates.
- Unscanned regions are listed in logs/uncovered.md.

Files opened: TARGET.md, CLAUDE.md, HINTS_STATUS.md, claims/README.md, src/enum.py, src/poly.py, src/search.py, src/runlog.py; written: src/cons_lib.py, src/cons_exh.py, src/cons_blocks.py, src/cons_hill.py, src/cons_perturb.py, src/cons_classify.py, src/cons_verify.py, logs/cons_*.out, logs/cons_eq_*.txt, logs/uncovered.md (append only, not read), memos/constructions.md.
