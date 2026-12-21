# rederive_T4 — auditor A4b (second, fresh reviewer of claim T4)

(verdicts are filled in at the end; Stage 1 is written first, as it happens)

## Stage 1 record (statement only) — started 2026-12-21 20:07:47 UTC

Files not opened in this stage: memos/external_round3.md, src/ext_poly_cert.py, memos/audit_*,
src/audA4_*.py, HINTS.md.

### 1.1 Definitions
Y = sum a_i e_i, n finite, sum a_i^2 = 1, alpha := max|a_i| <= 1/4 (so n >= 16; zeros allowed).
phi(t) := E cos(tY) = prod_i cos(a_i t) (independence; E e^{i t a e} = cos(a t); the product is real).
lambda := pi/(2 sqrt2), so cos(lambda y) > 0 <=> |y| in [0,sqrt2) u (3sqrt2,5sqrt2) u ...,
and cos(lambda y) >= 0 <=> |y| in [0,sqrt2] u [3sqrt2,5sqrt2] u ...

### 1.2 Route chosen: (a) periodic polynomial minorant, with MY OWN polynomial
Claim S1 (proved here, status of my own proof: PROPOSED-by-me, all numbers EXACT):
  alpha <= 1/4  ==>  Pr(|Y| < sqrt2) >= 0.75621087 (> 75263587/10^8 > 3/4).
This contains both T4 and T4-inclusive (closed slab contains open slab; constant is larger).

Lemma A (cos bounds). (i) 0 <= cos x <= exp(-x^2/2) on [0, pi/2]: f = -log cos x - x^2/2 has
f(0)=0, f' = tan x - x >= 0. (ii) h(x) := -log(cos x)/x^2 (h(0)=1/2) is nondecreasing on
[0, pi/2): h'(x) = g(x)/x^3, g = x tan x + 2 log cos x, g(0)=0, g' = x sec^2 x - tan x
= (2x - sin 2x)/(2 cos^2 x) >= 0.
Lemma B (boxes for phi; this is the only place alpha <= 1/4 enters).
 (B1) 0 <= t < 2pi: every |a_i| t <= t/4 < pi/2, so every factor is in (0,1]; by A(i)
      phi(t) <= exp(-t^2 sum a_i^2 /2) = exp(-t^2/2); by A(ii) -log cos(a_i t) = h(|a_i|t) a_i^2 t^2
      <= h(t/4) a_i^2 t^2, summing: -log phi(t) <= h(t/4) t^2 = -16 log cos(t/4), i.e.
      phi(t) >= cos(t/4)^16 > 0.  (Any n, any mixture of sizes; a_i = 0 contributes factor 1.
      Equality in the lower bound: sixteen coordinates 1/4.  Upper bound: approached as alpha -> 0.)
 (B2) 2pi <= t <= 4pi: x_i := |a_i| t in [0, pi]; |cos x_i| = cos(d_i), d_i = min(x_i, pi - x_i)
      in [0, pi/2], so |cos x_i| <= exp(-d_i^2/2).  d_i >= |a_i|(4pi - t): x_i >= |a_i|(4pi - t)
      because t >= 2pi; pi - x_i >= |a_i|(4pi - t) <=> pi >= 4pi|a_i| <=> |a_i| <= 1/4.
      Hence |phi(t)| <= exp(-(4pi - t)^2/2).
 j*lambda < 2pi for j <= 5 (25 < 32) and 2pi < j*lambda < 4pi for j = 6..9 (36 > 32, 81 < 128).
Lemma C (tail). E e^{sY} = prod cosh(s a_i) <= e^{s^2/2} ((2k)! >= 2^k k!), so
 Pr(Y >= u) <= e^{-u^2/2}; Pr(|Y| >= 3sqrt2) <= 2e^{-9}.
Lemma D (minorant). If P is a real polynomial with P <= 0 on [-1,0] and P <= 1 on [0,1], then
 1[cos(lambda y) > 0] >= P(cos(lambda y)) for all real y, and with P = sum c_j T_j:
 Pr(|Y| < sqrt2) >= Pr(cos(lambda Y) > 0) - Pr(|Y| > 3sqrt2) >= sum_j c_j phi(j lambda) - 2e^{-9}.
 (T_j(cos x) = cos(jx); finite sums, so no convergence issue.)
My polynomial (designed by a float LP, src/audA4b_design.py, NUMERICAL; then certified exactly):
 10^6 c = [392908, 665891, 130561, -186026, -121755, 103354, 74726, -40893, -65878, 47100].
 EXACT (src/audA4b_own.py): P(-1) < 0, P(0) = -12/10^6 < 0, no real root of P in (-1,0);
 (P-1)(0) < 0, (P-1)(1) < 0, no real root of P-1 in (0,1)  (Sturm).  Cross-checks: maxima via
 isolated roots of P' (max_[-1,0] P = -0.000012 at z = 0; max_[0,1] P = 0.999988312746 at
 z ~ 0.87531634), and a Sturm-free adaptive Bernstein proof (src/audA4b_own2.py, 14 + 9 pieces).
 Rational boxes (pi by Machin, sqrt2 by isqrt, 50 digits; cos by alternating Taylor partial sums,
 exp(-u) <= 1/(Taylor partial sum of e^u); every rounding outward):
   j  c_j sign  bound used                value
   1  +   cos(lambda/4)^16         >= 0.53529121325062
   2  +   cos(2lambda/4)^16        >= 0.07384748226370
   3  -   exp(-(3lambda)^2/2)      <= 0.00388103861995
   4  -   exp(-(4lambda)^2/2)      <= 0.00005172318620
   5  +   cos(5lambda/4)^16        >= 0.00000000000137   (0 would do)
   6  +   -exp(-(4pi-6lambda)^2/2) >= -0.00000002728102
   7  -   exp(-(4pi-7lambda)^2/2)  <= 0.00001035128499
   8  -   exp(-(4pi-8lambda)^2/2)  <= 0.00114376981280
   9  +   -exp(-(4pi-9lambda)^2/2) >= -0.03680388400620
 sum c_j*bound_j >= 0.75645769322967;  2e^-9 <= 0.00024681960817;  final >= 0.75621087362150.
One-sided consequence: Y and -Y have the same law, {Y >= sqrt2} and {Y <= -sqrt2} are disjoint,
so Pr(Y >= sqrt2) = (1 - Pr(|Y| < sqrt2))/2 <= 0.12189457 < 1/8.

### 1.3 What was not obtained / weaker routes
 * Route (c) Berry-Esseen: Pr(|Y| <= sqrt2) >= 2Phi(sqrt2) - 1 - 2*C*sum|a_i|^3 >= 0.8427 - 1.12*alpha
   with the cited constant C = 0.56; > 3/4 only for alpha < 0.0827, and it uses a cited theorem.
   Not pursued further.  Route (b) (Prawitz smoothing) not attempted.
 * Limits of route (a) (NUMERICAL, logs/audA4b_design.out, logs/audA4b_design2.out): with the
   boxes of Lemma B and frequency lambda, degree <= 8 cannot work (LP optimum 0.74083 at degree 8);
   degree 9 optimum is 0.75647; degrees 10, 11 add nothing; other frequencies r*lambda,
   r in [0.4, 1.25], give at most 0.7571.  The same LP stays above 3/4 down to K = 1/alpha ~ 3.8
   (alpha ~ 0.263) and fails at alpha = 0.27.  So 1/4 is not the limit of the method, but the
   margin at 1/4 is only ~0.006-0.007.
 * I did not get stuck at any step of route (a).

### 1.4 Falsification attempt (statement only)
 EXACT-FINITE (src/audA4b_fals.py; integer comparison S^2 vs 2Q; all vectors with 16 max^2 <= Q):
   weights 1..5, n <= 40 (517,932 vectors); weights 1..5, n <= 56 (4,306,585); weights 1..7,
   n <= 26 (199,186); weights 6..12, n <= 24 (368,557); weights 1..9, n <= 22 (90,696):
   min closed Pr(|Y| <= sqrt2) = 25883/32768 = 0.78988647 at (1^16);
   min open   Pr(|Y| <  sqrt2) = 24973/32768 = 0.76211548 at (1^18)  (atoms at +-sqrt2: 6 = sqrt(36)).
   No vector below 75263587/10^8 in either sense.  The only vectors with open probability < 0.78
   are the multiples of (1^18).
 NUMERICAL (floats, seed 20261221, 3000 evaluations, n = 16..19, hill climb with coordinates pinned
   at 1/4): minimum closed fraction 0.78988647 at a = (1/4)^16; 666 box checks of Lemma B, 0 violations.
 NUMERICAL end-to-end (src/audA4b_sanity.py own): on 1^n (n=16..60) and two/three-valued vectors,
   worst-case bound <= E P(cos lambda Y) <= Pr(cos lambda Y > 0) always; smallest slack 0.0029 at
   (1^18): E P = 0.75921 vs exact 0.76212.
 Consequence for sharpness: the best constant in T4-inclusive is <= 24973/32768 = 0.76211548;
 the T4 constant 0.75263587 and my 0.75621087 are both below it, as they must be.

### 1.5 By-products of the statement-only work (all PROPOSED: written by me, not reviewed)
 * S1-ext: the same route proves the conclusion for max|a_i| <= 1/sqrt(15) = 0.2582 (Lemma B with
   alpha = 1/sqrt m: cos(t/sqrt m)^m <= phi(t) <= e^{-t^2/2} for t < pi sqrt(m)/2 and
   |phi(t)| <= e^{-(pi sqrt m - t)^2/2} for pi sqrt(m)/2 <= t <= pi sqrt m; proof identical, with
   "|a_i| <= 1/4" replaced by "|a_i| <= alpha").  EXACT certificate: src/audA4b_ext.py cert 15,
   10^6 c = [396077, 658020, 139906, -190218, -119919, 99684, 77995, -45010, -58271, 41721],
   Pr(|Y| < sqrt2) >= 0.753127080205.  m = 14 fails in the LP (0.74804, NUMERICAL).
   EXACT-FINITE falsification with 15 max^2 <= Q (weights 1..5, n <= 44; 1,105,678 vectors): none.
 * B2 in a cleaner form: for |a_i| <= 1/4 and s in [0, 2pi], |cos(a_i(4pi - s))| <= cos(a_i s),
   hence |phi(4pi - s)| <= phi(s) <= e^{-s^2/2}.
 * Open-slab sharpness: over 16 max^2 <= Q the only vectors found with Pr(|Y| < sqrt2) < 0.78 are
   multiples of (1^18); targeted search over two-/three-valued vectors with 2Q a perfect square
   (values <= 60 / <= 20) gives min 25883/32768 = 0.78988647 otherwise.  Under the weaker
   constraints 9 max^2 <= Q and 12 max^2 <= Q (weights 1..5, n <= 30) still no vector with open
   probability <= 3/4 (EXACT-FINITE, small box only); (1^8) has open probability 182/256 < 3/4, so
   T4-inclusive is false for max|a_i| = 1/sqrt8.
 * Second, structurally different certificate (period 8 sqrt2 instead of 4 sqrt2; src/audA4b_freq2.py):
   mu = lambda/2, degree-22 minorant Q of 1[z > 1/sqrt2], wrap-around event |Y| > 7 sqrt2
   (2e^-49).  EXACT: Pr(|Y| < sqrt2) >= 0.757068633994 for max|a_i| <= 1/4.  Same Lemma B, same
   toolkit, different polynomial, threshold point and tail; agrees with S1 to 0.001.
 * Third check of S1 that uses none of my toolkit (src/audA4b_own3.py: pi in (3.1415, 3.1416),
   sqrt2 in (1.41421, 1.41422), degree-10 cosine sum, 60-term exponential sum): final >= 0.7561.
 * Structural remark: any continuous minorant of 1[|y| <= sqrt2] vanishes at +-sqrt2, so this
   family of methods always proves the OPEN-slab statement; it therefore cannot reach any
   threshold alpha >= 1/sqrt8 (open-slab probability of (1^8) is 91/128 < 3/4).
 * Looseness of the box relaxation (NUMERICAL, src/audA4b_probe.py): over two-valued real vectors
   the true minimum of E P(cos lambda Y) for my P is 0.75852529 at (1^17)/sqrt17; box bound
   0.75645769; Gaussian limit 0.76259438.  Where the method stops (reasoning + NUMERICAL LP): for
   alpha > 1/4 the binding loss is the wrap-around bound B2 at 9*lambda (for equal weights
   |phi(9 lambda)| really is ~0.25 at alpha = 0.27), which removes the degree-9 term, and
   degree <= 8 minorants reach only 0.741.  So this route extends T4 to about alpha = 0.26, not further.
 * More EXACT-FINITE falsification: weights 1..3 with n <= 120 (289,082 vectors, 128-bit fields);
   exact evaluation of randomly chosen integer vectors with entries up to 60 / 200 / 1000
   (300,002 / 150,010 / 20,047 vectors; seeds 7, 8, 9): minima unchanged (closed 25883/32768 at
   sixteen equal entries, open 24973/32768 at eighteen equal entries); nothing below 75263587/10^8.
   NUMERICAL float search, second seed 31337 (4000 evaluations): minimum 0.78988647 at (1/4)^16.
 * Third proof of the polynomial inequalities for my P, integer-only, no Sturm/Bernstein
   (src/audA4b_grid.py: exact values on the grid k/2,000,000 plus the Lipschitz bound
   |P'| <= sum |c_j| j^2): max_[-1,0] P <= -0.0000069701, max_[0,1] P <= 0.9999933426.
 * End-to-end NUMERICAL test on 3000 integer vectors (1^n, two/three-valued, random with
   n = 16..26, entries <= 30; exact Pr(cos(lambda Y) > 0) by counting): box bound <= E P <= exact
   in every case; smallest slack 0.002904 at (1^18).
 * Near (1^18) the closed-slab probability cannot drop to the open value: to first order a
   perturbation pushes at most 2/3 of the +-sqrt2 atoms outside (hand computation), giving
   >= 0.809; consistent with all searches returning 25883/32768 at (1/4)^16 as closed minimum.
 * EXACT-FINITE, all three-valued coprime vectors with values <= 10, n <= 28 (84,668 feasible):
   closed minimum again 25883/32768.

### 1.6 Stage 1 outcome
 PROVED COMPLETELY from the statement, by my own polynomial and my own exact code:
   max|a_i| <= 1/4  ==>  Pr(|Y| < sqrt2) >= 0.75621087  (second certificate: >= 0.75706863).
   This implies T4 (constant 75263587/10^8) and T4-inclusive.  No cited theorem.
 PROVED WITH A LARGER THRESHOLD: max|a_i| <= 1/sqrt15 ==> Pr(|Y| < sqrt2) >= 0.75312708.
 NOT OBTAINED: anything for alpha >= 0.265 by this route; routes (b), (c) not competitive.
 STUCK: nowhere on route (a).
 Worst examples found: closed slab 25883/32768 = 0.78988647 at (1/4)^16 (one-sided tail
 6885/65536 = 0.10505676); open slab 24973/32768 = 0.76211548 at (1^18)/sqrt18 (one-sided
 inclusive tail 7795/65536 = 0.11894226).
 Slips in this stage: (1) first run of src/audA4b_selftest failed on a wrong reference comparison
 in the test itself (pi truncated to 49 digits vs my lower bound); fixed and re-run; the failed run
 is in runs.jsonl with exit code 1.  (2) four smoke tests were first run without the logger and
 then re-run logged (note field says so).  (3) one stray `sed -n 1,40p src/ext_two_blocks.py >
 /dev/null` (T2's verifier, not a forbidden file; output discarded, nothing read).
 * NUMERICAL adversarial tests (src/audA4b_adv.py seeds 5, 17; src/audA4b_adv2.py seeds 6, 7):
   direct optimisation of each phi(j lambda), j = 1..9, over real vectors (n in 16..48) never
   leaves the Lemma-B box; the lower bounds for j <= 5 are attained at (1/4)^16; for j = 9 the
   extremes found are -0.00817 and +0.02850 (box +-0.03680).  Direct minimisation of
   sum c_j phi(j lambda) for my P gives 0.75852531 at ~(1^17)/sqrt17 >= box bound 0.75645769.
 * Equal weights with atoms exactly at +-sqrt2 (n = 2k^2): open-slab probability 0.7109 (n=8),
   0.7621 (n=18), 0.7847 (n=32), increasing afterwards (logs/audA4b_equal_boundary.out).
 * Code-review fix during the stage: one assertion in src/audA4b_own.py compared t > 2pi against
   the lower instead of the upper bound of pi; tightened and re-run, output unchanged.
