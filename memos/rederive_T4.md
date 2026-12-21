# rederive_T4 — auditor A4b (second, fresh reviewer of claim T4), 2026-12-21

## Verdicts
- **T4 (C-0053, author EXTERNAL): recommend CHECKED.** Every analytic step proved by me; every
  constant in the document reproduced by my own exact rational code. first_disputed_step: **null**.
- **T4-inclusive (C-0054, author auditor A4): recommend CHECKED.** Rederived from its statement
  (my Stage-1 certificate proves the open-slab bound directly, with a different polynomial), and it
  also follows from the document's certificate because P(0) = -6/10^4 < 0. first_disputed_step: **null**.
- Caveat on "statement alone": the task text itself listed the proof's ingredients, so my route has
  the same architecture as the document's. Polynomial, enclosures, code and certificate are my own
  and were finished (20:12 UTC) thirty minutes before the document was opened (20:42 UTC).

## One page
**Definitions.** Y = sum a_i e_i, e_i independent uniform signs, a real, n finite, sum a_i^2 = 1,
max|a_i| <= 1/4 (forces n >= 16). phi(t) = E cos(tY) = prod cos(a_i t). lambda = pi/(2 sqrt2).
**Claims.** T4: Pr(|Y| <= sqrt2) >= 75263587/10^8, hence Pr(Y > sqrt2) <= 24736413/(2*10^8) < 1/8.
T4-inclusive: Pr(|Y| < sqrt2) >= 75263587/10^8, hence Pr(Y >= sqrt2) < 1/8.
**Proof (all steps verified; details in Stage 1 Lemmas A-D and the Stage 2 table).**
(1) P = 10^-4 sum c_j T_j with the document's c satisfies P <= -6/10^4 on [-1,0] and P <= 9995/10^4
on [0,1] (exact: Sturm, critical points, grid+Lipschitz; the document's eight Bernstein numbers
are the ceilings of the exact maxima). (2) E P(cos lambda Y) = 10^-4 sum c_j phi(j lambda).
(3) For t < 2pi: cos(t/4)^16 <= phi(t) <= e^{-t^2/2}; for 2pi <= t <= 4pi: |phi(t)| <= e^{-(4pi-t)^2/2};
both use |a_i| <= 1/4. (4) Each b_j/10^4 is a valid bound in the direction dictated by sign(c_j);
sum c_j b_j = 75288587. (5) {cos(lambda Y) > 0} is inside {|Y| < sqrt2} u {|Y| > 3 sqrt2} and
Pr(|Y| >= 3 sqrt2) <= 2e^-9 < 1/4000. (6) 75288587/10^8 - 1/4000 = 75263587/10^8 > 3/4; symmetry.
**Sources read.** No network source. Local: memos/external_round3.md lines 2439-2683 (Theorem 4 and
script; sha256 ab80bb83...), read 2026-12-21 20:42 UTC; src/ext_poly_cert.py (identical to the
embedded script); memos/audit_T4.md and src/audA4_cert.py read 20:45 UTC. HINTS.md not opened.
**Worst examples (EXACT-FINITE).** Closed slab: (1/4)^16, Pr(|Y| <= sqrt2) = 25883/32768 = 0.78988647.
Open slab: (1^18)/sqrt18, Pr(|Y| < sqrt2) = 24973/32768 = 0.76211548 (atoms exactly at +-sqrt2), only
0.0095 above the T4-inclusive constant; so that constant cannot be raised above 0.76211548.
**Falsification test.** Exhaustive exact enumeration of integer vectors with 16 max^2 <= sum of
squares (about 5.9 million evaluations over overlapping families, largest single family 4,306,585
vectors; weights up to 12, lengths up to 120) plus 470,059 exactly evaluated random integer vectors
(entries up to 1000): nothing below 75263587/10^8 in either sense.
NUMERICAL adversarial optimisation of every phi(j lambda) and of sum c_j phi(j lambda): no box left,
functional minimum 0.75523877 (document's P) at ~(1^17)/sqrt17.
**Own results from Stage 1 (PROPOSED, not reviewed).** S1: Pr(|Y| < sqrt2) >= 0.75621087 (own degree-9
polynomial), >= 0.75706863 (own degree-22 polynomial, period 8 sqrt2). S1-ext: the conclusion holds
for max|a_i| <= 1/sqrt15 = 0.2582 (exact certificate).
**Next step.** File S1-ext as a claim and audit it (one script: `python3 -m src.audA4b_ext cert 15 ...`);
it moves the boundary of the uncovered slice from a1 > 0.25 to a1 > 0.2582. Do not expect more from
this method: it stops near 0.263 (NUMERICAL LP) and cannot pass 1/sqrt8, because any continuous
minorant proves the open-slab statement, which is false at (1^8).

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
 * Correction to the "where the method stops" remark above: phi(9 lambda) for m equal weights is
   +0.0285 (m=16), -0.0828 (m=15), +0.2006 (m=14), -0.404 (m=13), against B2-type bounds 0.0368,
   0.0948, 0.2131, 0.4126 (NUMERICAL, logs/audA4b_phi9_equal.out): the wrap-around bound is nearly
   attained, so the loss of the degree-9 term beyond alpha ~ 0.26 is real, not an artefact.

Stage 1 timeline (honest): wall 20:07:47 - 20:42 UTC.  The complete own proof (S1) was certified at
20:12; the rest of the stage went into falsification, two further certificates, by-products and
code review.  Two idle waits (sleep 240 s and sleep 150 s) are inside the interval, so active
effort was about 27-28 minutes, slightly under the 30-minute floor.
STAGE 1 CLOSED: Mon Dec 21 20:41:56 UTC 2026
STAGE 2 COMPUTATIONS DONE (document lines 2439-2683 read once, at 20:42-20:43 UTC): Mon Dec 21 20:44:27 UTC 2026

## Stage 2 — the document's proof (memos/external_round3.md lines 2439-2683; sha256 ab80bb83...; embedded script identical to src/ext_poly_cert.py sha256 65670541...)

Document data: c = (3805, 6855, 1113, -1649, -1352, 1067, 669, -288, -677, 452) (line 2484-85),
b = (10000, 5350, 730, 40, 1, 0, -1, 1, 12, -380) (line 2559), Bernstein bounds
(-5, -6, -82, -6, 6863, 9946, 9994, 9995) (line 2512).  My code: src/audA4b_doc.py,
src/audA4b_poly.py, src/audA4b_grid.py (the document's script is not imported; it was replayed
once separately: exit 0).

| # | step (doc lines) | document | mine (method) | match |
|---|---|---|---|---|
| 1a | P <= 0 on [-1,0), P <= 1 on [0,1] (2488-2515) | Bernstein on 8 quarter intervals | Sturm: 0 roots of P in (-1,0), 0 roots of P-1 in (0,1); P(-1) = -2879/10^4, P(0) = -6/10^4, P(1) = 9995/10^4. Critical points (8 real roots of P'): max_[-1,0] P = -6/10^4 at z=0, max_[0,1] P = 9995/10^4 at z=1; interior local maxima 0.997646 (z=0.53832), 0.996902 (z=0.86803), -0.003988 (z=-0.53104), -0.032312 (z=-0.91257). Third proof: integer grid N=200000 + Lipschitz L=19.2591: P <= -0.00055185 on [-1,0], <= 0.99954815 on [0,1]. Adaptive Bernstein: 3+3 pieces | yes |
| 1b | eight Bernstein maxima (2512) | -5, -6, -82, -6, 6863, 9946, 9994, 9995 | exact maxima -793/144, -1873/288, -82, -6, 3513697/512, 9946, 59963/6, 9995; each document number is the ceiling of the exact value | yes |
| 2 | E P(cos lambda Y) = 10^-4 sum c_j phi(j lambda) (2472, 2517-20, 2598) | used implicitly | T_j(cos x) = cos jx; E cos(sY) = Re prod E e^{i s a_i e_i} = prod cos(s a_i); needs independence, finite n, real a_i; no convergence issue | yes (identity not written out in the document) |
| 3 | \|phi(t)\| <= exp(-min(t,4pi-t)^2/2) on [0,4pi] (2523-37) | dist(a_i t, pi Z) >= \|a_i\| min(t,4pi-t); cos x <= e^{-x^2/2} on [0,pi/2] | Lemma B (Stage 1): for t <= 2pi, \|a_i\|t <= pi/2 so dist = \|a_i\|t; for t in [2pi,4pi], \|a_i\|t in [0,pi], dist = min(x, pi-x) >= \|a_i\|(4pi-t), the second inequality being exactly \|a_i\| <= 1/4; \|cos x\| = cos(dist) <= e^{-dist^2/2}. 9 lambda < 4pi since 81 < 128 (document: implicit in r_9 = 2.565 > 0) | yes (hypothesis max\|a_i\| <= 1/4 is used here, not stated at this line) |
| 4 | phi(j lambda) >= cos(j lambda/4)^16, j=1,2; phi(5 lambda) >= 0 (2539-54) | log cos x / x^2 decreasing via -int_0^1 u tan(ux)/(ux) du and convexity of tan | identity checked (log cos x = -int_0^x tan); tan convex with tan 0 = 0 gives tan(y)/y increasing; my own proof uses g' = (2x - sin 2x)/(2cos^2 x) >= 0. Summation with weights a_i^2 (sum 1) gives the bound for any n >= 16 and any mixture of sizes (fewer than 16 nonzero coordinates is impossible); zeros contribute factor 1. phi(5 lambda) > 0: every \|a_i\| 5 lambda <= 5 lambda/4 < pi/2 (25 < 32) | yes |
| 5 | c_j phi(j lambda) >= c_j b_j/10^4 (2556-91) | b as above; brackets 3.141 < pi < 3.142, 1.11 < lambda < 1.111; deg-6 cos poly at 1111j/4000; r = min(111j/100, (12564-1111j)/1000); 24-term exp sums | table below; brackets confirmed against 45-digit Machin/isqrt enclosures and by 8*1.11^2 < 3.141^2, 3.142^2 < 8*1.111^2; every literal inequality re-implemented | yes |
| 6 | {cos >= 0} in {\|Y\| <= sqrt2} u {\|Y\| >= 3sqrt2}; Pr(\|Y\| >= 3sqrt2) <= 2e^-9 < 1/4000 (2604-24) | MGF bound; 24-term series | (pi/2)/lambda = sqrt2, period 4sqrt2; cosh x <= e^{x^2/2}; e^9 >= 8103.083927; the 24-term sum alone is 8103.013810 > 8000 | yes |
| 7 | sum c_j b_j = 75288587; 75288587/10^8 - 1/4000 = 75263587/10^8; one-sided (2593-2601, 2462-68) | as stated | integer sum 75288587; exact rational equality; Pr(Y > sqrt2) = (1 - Pr(\|Y\| <= sqrt2))/2 <= 24736413/(2*10^8) < 1/8 by symmetry | yes |
| 8 | T4-inclusive (not in the document) | - | P(0) = -6/10^4 < 0 and the document's own bound -6 holds on the CLOSED interval [-1/4,0], so P <= 1[z > 0]; {cos(lambda Y) > 0} in {\|Y\| < sqrt2} u {\|Y\| > 3sqrt2}; same tail; hence Pr(\|Y\| < sqrt2) > 75263587/10^8 and Pr(Y >= sqrt2) < 1/8. Independently: my Stage-1 certificate proves the open-slab bound 0.75621087 with a different polynomial | follows |

Step 5 per index (lo/hi are my 45-digit rigorous bounds; "recipe" is the document's rational bound recomputed):

| j | c_j | needed | my bound | recipe value | b_j/10^4 | valid |
|---|---|---|---|---|---|---|
| 0 | 3805 | phi(0) = 1 | 1 | - | 1.0000 | yes |
| 1 | 6855 | lower | >= 0.5352912132 | 0.5351207667 (floor 5351) | 0.5350 | yes |
| 2 | 1113 | lower | >= 0.0738474822 | 0.0737448523 (floor 737) | 0.0730 | yes |
| 3 | -1649 | upper | <= 0.0038810387 | 0.0039090927 (ceil 40) | 0.0040 | yes |
| 4 | -1352 | upper | <= 0.0000517232 | 0.0000523917 (ceil 1) | 0.0001 | yes |
| 5 | 1067 | lower | >= 0 (indeed >= 1.37e-12) | not used | 0.0000 | yes |
| 6 | 669 | lower | >= -0.0000000273 | 0.0000000295 (ceil 1) | -0.0001 | yes |
| 7 | -288 | upper | <= 0.0000103513 | 0.0000105718 (ceil 1) | 0.0001 | yes |
| 8 | -677 | upper | <= 0.0011437699 | 0.0011633077 (ceil 12) | 0.0012 | yes |
| 9 | 452 | lower | >= -0.0368038841 | 0.0372682881 (ceil 373) | -0.0380 | yes |

Rounding directions: lower bounds use the UPPER bracket of lambda (x = 1111j/4000 >= j lambda/4, cos
decreasing on [0, pi/2], x <= 0.5555 < pi/2) and a Taylor sum ending in a negative term (valid
since x^2 <= 56); upper bounds use r <= min(t, 4pi - t) (lower bracket of lambda in 111j/100, lower
bracket of pi and upper bracket of lambda in (12564-1111j)/1000, r > 0) and exp(u) >= its 24-term
sum.  All four directions are correct.  The document's b_1, b_2, b_9 are looser than its own recipe
requires (5350 vs 5351, 730 vs 737, -380 vs -373); harmless.
Document polynomial with my tight boxes: sum >= 0.7532731065 (document 0.75288587).

Omissions in the document's text (none is an error; each was filled in above):
 (o1) line 2533: dist inequality stated without proof and without saying it needs |a_i| <= 1/4;
 (o2) lines 2545-52: passage from monotonicity to the product bound (weights a_i^2) not written;
 (o3) lines 2573-74: brackets for pi and lambda asserted, not checked by the script;
 (o4) line 2598-99: the Fourier identity and the sign-by-sign use of b_j are left to the reader;
 (o5) the script never asserts sum c_j b_j = 75288587 (it only tests L - 1/4000 > 3/4); true anyway;
 (o6) 9 lambda <= 4pi not stated (implicit in r_9 > 0).

first_disputed_step (T4): null.
first_disputed_step (T4-inclusive): null.

Comparison with my Stage-1 route.  Same architecture (degree-9 Chebyshev minorant of 1[cos >= 0] at
frequency lambda, the same two-sided boxes, Hoeffding wrap-around), found independently except that
the task statement named the ingredients.  Differences: (i) my polynomial is the LP optimum for these
boxes (value 0.75646 against 0.75327 for the document's polynomial with the same tight boxes and
0.75289 with the document's rounded b_j); (ii) I certify the polynomial by Sturm + critical points +
grid/Lipschitz instead of quarter-interval Bernstein (my near-optimal P fails the quarter-interval
Bernstein test, the document's P passes it with margins 5-6 units of 10^-4); (iii) 45-digit
enclosures instead of 3-4 digit ones; (iv) my version states the open slab.  Consistency tests that
could have exposed an error and did not: document value <= my LP optimum; every b_j weaker than my
box in the needed direction; both polynomials satisfy box bound <= E P(cos lambda Y) <= exact
Pr(cos lambda Y > 0) on 3000 integer vectors (document: smallest slack 0.006215 at (1^18)); direct
minimisation of the document's functional gives 0.75523877 at ~(1^17)/sqrt17 >= 0.75288587.
No error found in either.

## Stage 3 — differences from the first audit (memos/audit_T4.md, src/audA4_cert.py; read 20:45 UTC)

Replay of `python3 -m src.audA4_cert`: exit 0, output sha256 663ed1a2...51aa7, identical to the
hash in runs.jsonl line 359 and in audit_T4.md.  Proof steps 1-8 of audit_T4.md agree with my
Lemmas A-D step for step (same sign bookkeeping: lower bounds for j = 1, 2, 5, 6, 9; upper for
j = 3, 4, 7, 8).  Steps asserted there that I could not confirm: **none**.

| item | first audit (A4) | mine (A4b) | consequence |
|---|---|---|---|
| pi | Machin, 14 / 6 terms, checked to 14 digits | Machin, 45 / 15 terms, 50 digits | mine inside theirs |
| sqrt2 | [1.4142135623730, 1.4142135623731] | 50 digits by isqrt | mine inside theirs |
| lambda | [1.11072073453958, 1.11072073453967] | 1.1107207345395915617539702475151734246536... (width < 10^-44) | mine inside theirs |
| cos lower bound | degree-10 Taylor sum at j*LAM_HI/4 | degree-30 Taylor sum, rounded down at 10^-45 | values agree: 0.535291..., 0.073847... |
| exp | 60-term sums (40 for e^9), unrounded | >= 60+4u terms, rounded outward at 10^-45 | values agree to all digits A4 prints (0.003881, 5.17e-5, 2.7e-8 printed as 3e-8, 1.04e-5, 0.0011438, 0.036804, e^9 >= 8103.08) |
| polynomial | adaptive Bernstein, 6 boxes ([-1,-3/4], [-3/4,-1/2], [-1/2,0], [0,1/2], [1/2,3/4], [3/4,1]) + Sturm | Sturm + critical points + integer grid/Lipschitz + adaptive Bernstein + all eight quarter intervals | same conclusion |
| document's eight Bernstein numbers | table says "match", but A4's own code covers only four of the eight quarter intervals; -82, -6, 6863, 9946 were exercised only through the replay of the document's script | all eight recomputed: -793/144, -1873/288, -82, -6, 3513697/512, 9946, 59963/6, 9995; document numbers are their ceilings | gap in A4's "every constant reproduced" closed |
| document's literal recipe (degree-6 cosine at 1111j/4000, 24-term sums at the crude r, 24-term e^9) | not recomputed by own code (b_j validated against tighter enclosures, which is logically sufficient; script replayed) | recomputed: 0.5351207667, 0.0737448523, 1/sum = 0.0039090927, 0.0000523917, 0.0000000295, 0.0000105718, 0.0011633077, 0.0372682881; 24-term e^9 sum 8103.013810 | confirmed |
| sum c_j b_j, final, P(0), P(+-1) | 75288587; 75263587/10^8; -6/10^4, 1999/2000, -2879/10^4 | identical | - |
| float in the pass/fail aggregate | one NUMERICAL check (T_j(cos 0.7) = cos(0.7 j)) is appended to the OK list that decides "ALL PASS" | identity checked exactly (cos x = 3/5, recurrence) | cosmetic; no certifying step of A4 depends on it |
| "best chain 0.75303" | NUMERICAL | exact: 0.7532731065 - 0.0002468196 = 0.7530262869 | agree |
| reach of the method | same polynomial stays above 3/4 to a_max ~ 0.255, fails by 0.26 (NUMERICAL) | new polynomial: exact certificate at 1/sqrt15 = 0.2582; LP says nothing beyond ~0.263 (NUMERICAL) | compatible, sharper |
| falsification | 1929 integer vectors, closed event only; min 25883/32768 at 1^16 | millions of vectors, closed and open events; same closed minimum; open minimum 24973/32768 at 1^18 | A4 proposed T4-inclusive without an open-slab search; the search now exists and finds no violation |
| T4-inclusive argument | P(0) < 0 plus closed-interval Bernstein | same, plus an independent open-slab certificate (S1) | agree |

Not verifiable by me: A4's blind-vs-read timeline (only the run timestamp 19:54:29Z, line 359).

## Run table (logs/runs.jsonl; all mine between 20:10 and 20:47 UTC; wall seconds; output sha256 prefix)

| line | utc | command | wall s | exit | output sha256 |
|---|---|---|---|---|---|
| 407 | 20:10:48 | `src.audA4b_design 4` | 3.6 | 0 | 307624c0253e |
| 408 | 20:11:26 | `src.audA4b_design2` | 13.5 | 0 | 785e9866fda0 |
| 409 | 20:12:11 | `src.audA4b_own` | 1.3 | 0 | 64c6003bfd68 |
| 411 | 20:13:37 | `src.audA4b_fals exact 5 40` | 5.9 | 0 | 049fbd241da2 |
| 412 | 20:13:43 | `src.audA4b_fals exact 7 26` | 6.5 | 0 | 71bf6b2ce058 |
| 413 | 20:14:35 | `src.audA4b_fals real 20261221 3000` | 51.2 | 0 | dccc6bc8b029 |
| 414 | 20:16:10 | `src.audA4b_sanity own` | 0.2 | 0 | 42d1b1c224c3 |
| 415 | 20:16:33 | `src.audA4b_fals exact 5 56` | 48.0 | 0 | 83a7b9edf7fc |
| 416 | 20:16:38 | `src.audA4b_own2` | 0.1 | 0 | e51abbf95ffc |
| 417 | 20:16:39 | `src.audA4b_fals range 6 12 24` | 5.8 | 0 | c6d3e2396801 |
| 418 | 20:16:40 | `src.audA4b_fals exact 9 22` | 1.4 | 0 | d89c451e6a47 |
| 419 | 20:17:11 | `src.audA4b_fals rand 7 300000 60` | 30.3 | 0 | 66b4cba66c7b |
| 423 | 20:17:53 | `src.audA4b_fals rand 8 150000 200` | 42.7 | 0 | 6540680c10c2 |
| 425 | 20:18:42 | `src.audA4b_selftest` | 0.2 | 1 | 7cd03d112bb0 |
| 426 | 20:18:52 | `src.audA4b_selftest` | 0.8 | 0 | 761611361f21 |
| 427 | 20:19:34 | `bash -c: NUMERICAL LP design at alpha=1/sqrt(15) and ` | 2.5 | 0 | 67c24f7ab80a |
| 428 | 20:19:38 | `src.audA4b_ext cert 15 396077 658020 139906 -190218 -119919 996...` | 0.9 | 0 | a2dcdb43fefc |
| 429 | 20:20:06 | `A4B_KSQ=15 src.audA4b_fals exact 5 44` | 11.6 | 0 | ae4d068c6ab4 |
| 431 | 20:21:26 | `src.audA4b_fals real 31337 4000` | 34.8 | 0 | 97dfe876d6d2 |
| 432 | 20:21:56 | `bash -c: EXACT-FINITE targeted (2Q square): two-value` | 3.1 | 0 | bc050afb4e6c |
| 434 | 20:22:34 | `src.audA4b_fals exact 3 30` | 0.0 | 0 | 54de93497f4a |
| 435 | 20:22:34 | `src.audA4b_fals rand 1 3000 40` | 0.2 | 0 | cd1d2efd46ed |
| 436 | 20:22:34 | `src.audA4b_fals2 two 12 40` | 0.0 | 0 | 119878ea104d |
| 437 | 20:22:35 | `src.audA4b_poly` | 0.7 | 0 | 0c476520e7b8 |
| 438 | 20:23:01 | `A4B_KSQ=9 src.audA4b_fals exact 5 30` | 2.1 | 0 | 8f0fd83c934b |
| 439 | 20:23:02 | `A4B_KSQ=12 src.audA4b_fals exact 5 30` | 1.5 | 0 | 5f0066e02bdf |
| 440 | 20:24:50 | `src.audA4b_fals rand 9 20000 1000` | 26.9 | 0 | 8dcdbfe7032b |
| 442 | 20:26:14 | `src.audA4b_own3` | 0.1 | 0 | 4aa75c15f3ca |
| 444 | 20:26:54 | `src.audA4b_freq2 design` | 1.5 | 0 | 4c49f10a9b4c |
| 445 | 20:27:03 | `src.audA4b_freq2 cert -1393757 9523881 0 3481738 0 0 -849015 -1...` | 1.2 | 0 | c54164c58b5b |
| 446 | 20:27:22 | `src.audA4b_freq2 sanity -1393757 9523881 0 3481738 0 0 -849015 ...` | 0.0 | 0 | df26b8577754 |
| 447 | 20:28:33 | `src.audA4b_probe` | 9.7 | 0 | 5540b5a26292 |
| 448 | 20:28:48 | `A4B_B=128 src.audA4b_fals exact 3 120` | 5.2 | 0 | 0937ff47936c |
| 449 | 20:29:50 | `python3 -c <inline> (pre-Stage-2: recipe values from the task)` | 0.0 | 0 | 7d47faeaf720 |
| 450 | 20:30:30 | `src.audA4b_sanity own` | 4.6 | 0 | c72e0151d271 |
| 451 | 20:31:05 | `src.audA4b_grid own 2000000` | 7.7 | 0 | 9ec6529a8c55 |
| 452 | 20:32:06 | `pytest tests -q` | 4.4 | 0 | 2b0f0a51b3aa |
| 454 | 20:32:23 | `A4B_NOSQ=1 src.audA4b_fals2 three 10 28` | 1.9 | 0 | 093d7a477ba1 |
| 462 | 20:37:24 | `src.audA4b_adv 5` | 11.8 | 0 | b8e177f1603a |
| 466 | 20:37:45 | `src.audA4b_adv2 own 6` | 5.1 | 0 | 5f69f3ebb505 |
| 467 | 20:38:17 | `src.audA4b_adv 17` | 12.0 | 0 | 46be63c15b17 |
| 468 | 20:38:20 | `src.audA4b_adv2 own 7` | 3.3 | 0 | 810010f17220 |
| 470 | 20:38:33 | `src.audA4b_own` | 0.9 | 0 | 64c6003bfd68 |
| 471 | 20:38:49 | `python3 -c <inline> (EXACT: open-slab probability of 1^n for )` | 0.0 | 0 | eb7f0c096ff5 |
| 481 | 20:41:56 | `python3 -c <inline> (NUMERICAL: phi(9 lambda) for m equal wei)` | 0.1 | 0 | ec7f785d000e |
| 495 | 20:43:17 | `src.audA4b_doc` | 1.9 | 0 | 9e3ecb0932e7 |
| 501 | 20:43:42 | `src.audA4b_doc` | 2.0 | 0 | f3b22f3ee9ec |
| 503 | 20:43:44 | `src.audA4b_grid doc 200000` | 1.1 | 0 | 79bf450dbed2 |
| 504 | 20:43:44 | `src.ext_poly_cert` | 0.0 | 0 | e3b0c44298fc |
| 507 | 20:44:09 | `src.audA4b_sanity doc` | 8.5 | 0 | e9882036f412 |
| 508 | 20:44:16 | `src.audA4b_adv2 doc 6` | 6.8 | 0 | 93506b0d5ac8 |
| 514 | 20:45:51 | `src.audA4_cert` | 0.2 | 0 | 663ed1a230f5 |
| 515 | 20:46:30 | `src.audA4b_doc` | 1.2 | 0 | 557cc2d05569 |

53 runs, total wall 387 s (about 6.5 CPU-minutes, one core).  Key output files: logs/audA4b_own.out
(sha256 64c6003b...), logs/audA4b_doc.out (557cc2d0...), logs/audA4b_grid_doc.out, logs/audA4b_fals_*.out,
logs/audA4b_ext_cert15.out, logs/audA4b_freq2_cert.out.  Line 425 is the failed self-test (bug in the
test, see below); lines 495 and 501 are earlier versions of the Stage-2 driver, superseded by 515.

## Rule slips and limits (disclosed)
1. Stage 1 lasted 34 minutes of wall time but contains two idle waits (sleep 240 s, sleep 150 s);
   active effort was about 27-28 minutes, under the 30-minute floor.  The own proof was complete at 20:12.
2. Unlogged invocations: four smoke tests (re-run logged, lines 434-437); two inline float
   displays (one re-run logged, line 481); a few post-edit repeats of `audA4b_fals exact 3 30`
   (identical command logged at line 434); four exploratory runs `A4B_KSQ=5..8 ... exact 4 24`
   whose logger was killed by `| head` before it wrote its record (not relied on; the one fact
   taken from them, open probability 91/128 for (1^8), is in logged line 471).
3. Line 425: first self-test run failed because my reference comparison for pi was wrong
   (49-digit truncation equal to my lower bound); test fixed, toolkit unchanged, re-run passes (426).
4. src/audA4b_fals.py was edited between runs (constraint and field width became parameters); each
   log record carries the source digest of its run.  One assertion in src/audA4b_own.py was
   tightened after the first run (line 409 -> 470, identical output).
5. Reading order: `grep` of claims/claims.jsonl lines 53-54 (first 400 characters, which include
   A4's one-line argument for T4-inclusive) happened at 20:44, after all Stage-2 computations but
   about a minute before I typed the Stage-2 table.  My open-slab derivation predates it (Stage 1).
   One stray `sed ... src/ext_two_blocks.py > /dev/null` in Stage 1 (not a forbidden file, output discarded).
6. Floats: none in any certifying step.  Floats appear only in files labelled NUMERICAL
   (design, design2, probe, adv, adv2, sanity, the `real` mode of fals, box stress in selftest) and
   in display strings of own3/grid whose comparisons are exact.
7. No commits, no edits under claims/, no network access.
