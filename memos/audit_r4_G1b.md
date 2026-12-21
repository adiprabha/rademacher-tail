# Audit R4-G1b — external_round4, group G1 (Section 2, Section 3, zero.cpp)

Auditor: R4-G1b (second independent reviewer of G1). Not read: any other memos/audit_r4_* file, any src/r4G* file not mine, HINTS.md.
Date 2026-12-21. Status labels as in CLAUDE.md.

Timeline (date -u): start 20:33Z; packet sections 0+G1 read 20:34Z; blind caps run finished 20:38:26Z; Stage 1 text (section 3 below) written to this
file before 20:39:37Z, when memos/external_round4.md was first opened (Stage 2); zero.cpp first opened 20:41Z (Stage 3); instrumented replay 20:44Z;
last run 21:16:41Z; memo completed 21:18Z. (The first draft of this file carried a guessed stamp "20:45Z" for Stage 1; the times here are the logged ones.)

Protocol deviations: (1) to check the interface G1.11 I read the hypothesis statements of Section 6 (document lines 415-440 and 478-486), nothing else of
Section 6; (2) a few smoke/timing runs were not logged through src.runlog (listed in section 5; none is used as evidence); (3) one 15 s smoke run overlapped
with the sanitizer run (two of my processes at once); (4) the tree dumps (33 MB, 89 MB) are in the session scratchpad, not in logs/ (hashes in section 5);
listing that shared directory showed other agents' file names, none was opened; (5) HINTS.md not opened (HINTS_STATUS.md says released: true, but my task
forbids it). I ran no git add/commit/push; my files nevertheless appear in commits made by another process (20:41Z, 20:48Z).

## 0. One page

**Definitions.** Signs uniform ±1; a_1 >= a_2 >= ... >= 0, sum a_i^2 = 1; h = sqrt2 - a_1 - a_2; scaled units a = a_1/h, b = a_2/h, d = a-b, T = 1+a+b,
Y = R/h (residual), v = Var Y; n = 0 means every step of Y is <= 1. t_1 = 1, t_2 = 1+2b = v+(d-1)^2/2, t_3 = 1+2a = v+(d+1)^2/2, t_4 = t_2+t_3-1.
Peel r_1 >= ... >= r_m (largest residual steps, zeros as padding), X = rest, p = (a,b,r), C = 2^m, u_eta = eta.p - T, N(y) = #{eta: u_eta + y > 0},
H(y) = N(y)+N(-y)-C.

**Precise claim audited.** For every real unit vector with n = 0 and 1/4 <= v <= 10: Pr(sum a_i e_i > sqrt2) <= 1/8 (strict event), GIVEN the Section-6
conditional certificate (c_* <= 347/1000, s >= 7/20 => (9)) on the 3,087 boxes where zero.cpp invokes it. With v <= 1/4 (Chebyshev, G1.4) and H2 (v >= 10)
this is (9) for n = 0.

**Proof or first missing implication.** No missing implication found in G1. Every statement G1.1-G1.9, G1.12 was proved blind; G1.10/G1.11 (code-dependent)
were settled by reading zero.cpp line by line plus an exact replay of every one of the 175,834 recursion nodes and all 161,142 certificates with my own
checker written from the text. first_disputed_step = null.

**Sources read (all local, 2026-12-21; no network).** memos/packet_round4.md sections 0 and G1 (lines 1-100, sha256 bdbca7fa...0bb6b6);
memos/external_round4.md lines 1-203 (sha256 d9c7b6da...bcf6b9), plus lines 415-440 and 478-486 (statement of the Section-6 hypotheses only, for the interface);
src/ext_round4/zero.cpp, all 226 lines (sha256 fd4f3f05...5f09e5); src/ext_round4/verification.txt (run record). No URL was fetched.

**Worst examples.** Cap (d) is attained: p = (4, 11/3, 1^8), Var X = 1/9, y = 0 gives joint count 112. Cap (a) is FALSE without the step cap
(p = (59/8, 55/8, 2, 2, 2), T = 61/4, y = 0: count 6 > 5) and cannot be derived from G1.6 alone (the document does not claim that; it uses r <= 1 and the ordering).
The conditional trigger is used with ratio 10000c^2/(1156 v_lo) up to 0.99997 (c_* <= 0.34, margin 0.007 to Section 6's 0.347). Largest exact tail
probability seen for n = 0: 15/128 (six equal steps 157/256, d = 1431/1000 transformed to 569/1000); among the ~1,200 leaf visits of the semantic test: 7/64.

**Falsification tests run (all passed, section 5).** exact random attack on the four caps; exact emptiness of all 393 pruned boxes; tiling of every
bisect/peel node; re-verification of all certificates with independent H / caps / corner enumeration; negative controls; 10,000 real configurations
traced to leaves; 800 configurations with exact E H(X), exact cell-bound and exact (S) checks at the actual pairs; 1,998,406 corner witnesses of all
nodes; exact check of d -> 2-d on 1,500 vectors; UBSan + bounds-assert build.

**Next step.** (i) G3 verdict on Section 6 decides the 3,087 conditional boxes (v in [7/16, 7/2], finite d only). (ii) Reconcile with the other G1 reviewer.
(iii) Strongest remaining falsification test for G1: an independent re-implementation of the recursion itself (not a replay) on a slab of roots.

---------------------------------------------------------------------------------------------------

## 1. Verdict for the group

**No disputed step in G1.**  `first_disputed_step: null`.

The analytic glue of Sections 2 and 3 is correct as written, and zero.cpp checks exactly the inequalities the text states (no UNSAFE mismatch; section 4).
The n = 0 conclusion is CONDITIONAL on (a) Section 6 for the 3,087 boxes accepted through the conditional trigger (audited by G3, not by me) and
(b) H2 for v >= 10. H1 is not needed as a separate input for n = 0: the equivalence TARGET <=> four-tail form is two lines (3.0).

Remarks that are not disputes (all harmless):
- R1 (doc l.75): "f nondecreasing" is not needed for (S); "G >= 0" is needed (only E G(X-lambda) >= 0, used because Var X may be < V*).
- R2 (doc l.117): cap (a) rests on the unit normalisation T = 1+a+b, the step cap r <= 1 and b >= r_i — not on the convex-combination observation. It is
  valid (the true maximum is even 4), and it holds for every actual admissible vector, including the ray and G1.8-transformed vectors.
- R3 (doc l.124, "For d >= 2 we use the lower threshold bounds at 2"): correct only in the reading "every true threshold is >= tau(d=2)"; one cannot
  transform the vector to d = 2 (b would change, possibly below r_1). The code uses the correct reading (no b upper bound on the ray).
- R4 (doc l.197, exterior rays): "only shortens the separation" is harmless because the cell constants are >= 0 (checked by `verify`), a reason the
  text does not state.
- R5 (doc l.161): the branch "if no smaller cap succeeded, start those intervals at zero" is never executed in the actual run (all 16,438 peel nodes
  have t > 0); the padded-zero case is always absorbed by a smaller-cap certificate. The branch is nevertheless correct.

## 2. Per-statement table

| id | statement | verdict | note |
|---|---|---|---|
| G1.1 | identity (F) | PROVED-BLIND | finite sums; no hypothesis on f |
| G1.2 | principle (S) | PROVED-BLIND | needs V* > 0, Var X <= V*, G >= 0, (S) on 0 < y-x <= 2c with c >= max step; monotone/odd f and the sign of lambda are NOT needed |
| G1.3 | grid sufficiency | PROVED-BLIND | needs integer M >= 2Jc, cell constants valid on (closed) cells, all constants >= 0 for the exterior rays; required corner set derived (3.3) |
| G1.4 | v <= 1/4 | PROVED-BLIND | 4 Pr(\|Y\| >= 1) <= 4v |
| G1.5 | counting, H <= 3C | PROVED-BLIND | |
| G1.6 | convex-combination observation | PROVED-BLIND | |
| G1.7a | cap 5 (m=3) | PROVED-BLIND | needs T = 1+a+b, b >= r_i, r_i <= 1; NOT from G1.6 alone; true max is 4 |
| G1.7b | cap 9 (m=4) | PROVED-BLIND | G1.6 alone, weights (1/6)x4 + 1/3; uniform weights fail (norm^2 54/25) |
| G1.7c | cap 42 (m=6) | PROVED-BLIND | G1.6 alone; 6 per perfect matching, each pair in 15 of 105 |
| G1.7d | cap 112 (m=8) | PROVED-BLIND | G1.6 alone; 4 per triple-partition, each triple in 10 of 280; tight |
| G1.8 | d -> 2-d; ray | PROVED-BLIND | transformed vector is admissible, thresholds move the right way; ray = lower bounds only (R3) |
| G1.9 | tau_i, U*, b-bound, step bounds | PROVED-BLIND | |
| G1.10 | exhaustiveness | VERIFIED-AFTER-READING | induction (4a) + exact replay of all 175,834 nodes; 10,000 traced configurations; corner witnesses |
| G1.11 | conditional-certificate interface | arithmetic PROVED-BLIND; "c bounds the largest step of the whole residual" VERIFIED-AFTER-READING; Section 6 itself NOT-CHECKED | |
| G1.12 | cell bounds, quadratic and piecewise-linear tests, integer sizes | reduction PROVED-BLIND; code identity and integer sizes VERIFIED-AFTER-READING | all 161,142 certificates re-verified |

Packet transcription: no slip found in sections 0 and G1 against document lines 1-203. One framing remark: the packet asks to rederive "each [cap] from
G1.6"; for (a) that is impossible (3.7) and the document does not do it.

---------------------------------------------------------------------------------------------------

## 3. Stage 1 — blind rederivation (from memos/packet_round4.md sections 0 and G1 only; written before Stage 2)

Notation: scaled units, T = 1+a+b = sqrt2/h, Y = R/h, U = Var Y; for n = 0 all steps of Y are <= 1 and U = v.

### 3.0 Section-0 identities (rederived)
s = a+b, d = a-b: (1+s)^2 = s^2 + d^2 + 2U  <=>  1+2s = d^2+2U. Hence t_2 = 1+s-d = U+(d-1)^2/2, t_3 = 1+s+d = U+(d+1)^2/2,
t_4 = 1+2s = 2U+d^2 = t_2+t_3-1. Row scores with leaders (+,+),(+,-),(-,+),(-,-): a e_1 + b e_2 - T = -t_1,-t_2,-t_3,-t_4. So
Pr(sum > sqrt2) = (1/4) sum_k Pr(Y > t_k) and, Y symmetric, TARGET <=> sum_k Pr(|Y| > t_k) <= 1. (This is direct; H1 is not even needed for n = 0.)
h = 0 forces a_1 = a_2 = 1/sqrt2, rest 0, probability 0. OK.

### 3.1 G1.1 (F) — PROVED-BLIND
E[X f(X-l)] = sum_i w_i E[e_i f(X_i + w_i e_i - l)]; average over e_i (independent of X_i): = sum_i w_i E[(f(X_i-l+w_i) - f(X_i-l-w_i))/2]. Finite sum,
any f. Zero steps drop out. No hypothesis beyond finiteness.

### 3.2 G1.2 (S) — PROVED-BLIND, with the exact hypothesis list
E J*(X-l) - l E f(X-l) = E G(X-l) - E[X f(X-l)].  By (F) and (S) at x = X_i-l-w_i, y = x+2w_i (0 < 2w_i <= 2c):
E[X f(X-l)] <= sum_i w_i^2 E[G(X_i-l-w_i)+G(X_i-l+w_i)]/(2V*) = (Var X / V*) E G(X-l) <= E G(X-l).
Needed: (i) V* > 0; (ii) Var X <= V*; (iii) E G(X-l) >= 0 (G >= 0 pointwise is sufficient; needed only when Var X < V*);
(iv) (S) for every pair (x, x+2w_i) with x in the support of X_i - l - w_i (all real x, 0 < y-x <= 2c suffices; c >= max step);
(v) finitely many steps (or integrability).  NOT needed: f nondecreasing, f odd, l >= 0. (Monotonicity is convenient in G1.3, see below.)
Empty sum / zero variance: X = 0, conclusion reads G(-l) >= 0 — true by G >= 0; V* > 0 is still required formally, any positive value works.

### 3.3 G1.3 grid sufficiency — PROVED-BLIND with two explicit side conditions
Mesh units. For a fixed ordered pair of cells (i, j) put Phi_ij(x,y) = (y-x)(g_i+g_j) - 2V*(f(y)-f(x)). On [i,i+1]x[j,j+1], f(x) and f(y) are affine and
g_i+g_j is constant, so Phi_ij is jointly AFFINE. The set {(x,y) in the square : 0 <= y-x <= M} is a convex polygon; because M is an INTEGER all its
vertices are grid corners: j=i: triangle (i,i),(i,i+1),(i+1,i+1); i<j<i+M: the full square; j=i+M: triangle (i,i+M),(i+1,i+M),(i+1,i+M+1).
Vertices with y = x give Phi = 0 trivially; the others are exactly the corner pairs with 0 < y-x <= M. Affine and >= 0 at vertices => >= 0 on the polygon.
For real x<y<=x+2c (2c <= M/J) with x in cell i, y in cell j: true (y-x)(G(x)+G(y)) - 2V*(f(y)-f(x)) >= Phi_ij(x,y) >= 0 (uses y-x > 0, G >= g on the cell).
Half-open/closed cells: irrelevant as long as each real point is assigned to SOME cell on which its constant is a valid lower bound; the closure is
taken for the affine Phi_ij, not for G.
Required tests per grid pair (X,Y), k = Y-X in [1,M]: cell pairs (X, Y-1), (X, Y), (X-1, Y-1) always; (X-1, Y) only if k <= M-1.
Side conditions: (A) larger M is safe (need M/J >= 2c only), larger V* is safe. (B) exterior rays: for x left of the window, f(x) = f(-N); replacing x by -N
shrinks y-x, so Phi_ext,j(x,y) >= Phi_ext,j(-N,y) REQUIRES g_ext + g_j >= 0. This holds if all cell constants are >= 0 (they must be anyway for G >= 0 in (S)),
or follows from the passed test when f is nondecreasing. Both exterior: needs g_ext >= 0. The corner tests must include the pairs in which the window end
is taken with the EXTERIOR constant. (C) By oddness of f / evenness of G, (x,y) -> (-y,-x) is a symmetry of the tests.

### 3.4 G1.4 — PROVED-BLIND
n = 0: t_k >= 1 for all k (a >= b >= 0), so sum_k Pr(|Y| > t_k) <= 4 Pr(|Y| >= 1) <= 4 E Y^2 = 4v <= 1.

### 3.5 G1.5 — PROVED-BLIND
(i) Pr = E #{eta: eta.p + X > T}/(4C). (ii) X symmetric => E N(X) = E N(-X), TARGET <=> E[N(X)+N(-X)] <= C. (iii) u_eta + y > 0 and u_{-eta} - y > 0
cannot both hold (sum = -2T < 0), so pairing (eta at +y, -eta at -y) gives N(y)+N(-y) <= 4C, H <= 3C.

### 3.6 G1.6 — PROVED-BLIND
T^2 = 2(a^2+b^2+U), U = sum r_i^2 + Var X. sum_eta lam_eta u_eta = etabar.p - T <= |etabar||p| - T <= (sqrt2 - sqrt2)|p| <= 0 if |etabar| <= sqrt2.

### 3.7 G1.7 caps — (b),(c),(d) PROVED-BLIND from G1.6 alone; (a) PROVED-BLIND but NOT from G1.6 alone
Write c_eta(y) = [u_eta > -y] + [u_eta > y] for y >= 0 (at y = 0 this is two copies of [u_eta > 0]); win at -y implies win at +y.

(c) m=6, 28 rows (two minuses among 8 positions). For a perfect matching of the 8 positions take the 4 rows whose minus-pair is a block, weights 1/4:
mean vector (1/2,...,1/2), norm^2 = 2, so u_1+u_2+u_3+u_4 <= 0. If the 4 rows had joint count >= 7 then all four > -y and three > y: sum > 3y - y = 2y >= 0,
contradiction (strict inequalities add to a strict one; at y = 0 it says all four u > 0). So each matching has count <= 6. Each pair lies in 15 of the 105
matchings: 15 * count(group) = sum over matchings <= 105*6, count <= 42. Needs ONLY G1.6 (no ordering, no step cap, zeros/ties allowed).
(d) m=8, 84 rows. For a partition of the 9 non-leading positions into 3 triples take the 3 rows (a positive, minuses on a block), weights 1/3: mean
(1,1/3,...,1/3), norm^2 = 2. Count >= 5 for the 3 rows means all > -y and two > y: sum > 2y - y = y >= 0, contradiction. So <= 4 per partition; each triple lies in
10 of the 280 partitions: count <= 280*4/10 = 112. Needs ONLY G1.6. (Tight: p = (4, 11/3, 1^8), Var X = 1/9, y = 0 gives 112.)
(b) m=4, 5 rows A_1..A_4 (single minus at one of a,b,r_1,r_2) and B (minuses at r_3,r_4). UNIFORM weights give norm^2 = 54/25 > 2 (no good). Weights 1/6 on each
A_k and 1/3 on B give mean (2/3,2/3,2/3,2/3,1/3,1/3), norm^2 = 2: u_A1+...+u_A4 + 2u_B <= 0. Count 10 means all five u > y >= 0, contradiction. So <= 9.
Needs ONLY G1.6.
(a) m=3, 4 rows eta_1..eta_4 (a positive; minus at b, r_1, r_2, r_3 respectively), weights 1/4: mean (1,1/2,1/2,1/2,1/2), norm^2 = 2: sum u <= 0.
Count >= 6 means (k_+,k_-) in {(4,>=2), (3,3)}. (4,>=2): sum > 2y - 2y = 0, contradiction — G1.6 suffices. (3,3): three exceed y, which only forces the
fourth below -3y <= -y — NO contradiction from G1.6. This case needs the unit normalisation T = 1+a+b and the step cap:
u_1 = -1-2b+r_1+r_2+r_3, u_2 = -1-r_1+r_2+r_3, u_3 = -1+r_1-r_2+r_3, u_4 = -1+r_1+r_2-r_3; with b >= r_1 >= r_2 >= r_3 and r_1 <= 1:
u_2 <= r_3 - 1 <= 0, u_3 <= r_1 - 1 <= 0, u_1 <= u_2 <= 0, so at most ONE row (eta_4) can win at -y, and (3,3) is impossible. In fact the same constraints give
count <= 4 (eta_4 wins at -y and eta_1 at +y would need r_2 > 1). So cap 5 is valid (not tight) under: T = 1+a+b, ordering b >= r_1 >= r_2 >= r_3, r_1 <= 1.
It is FALSE without the step cap: p = (59/8, 55/8, 2, 2, 2), T = 61/4, Var X = 21/8, y = 0 gives count 6 (found by the control run); and false from G1.6
alone: p = (2,2,1,1,1), T^2 = 2|p|^2 = 22, three rows have u > 0.
Validity domain: all four caps are statements about the TRUE scores of one admissible configuration at one real y. They may be combined with per-mask
over-counts by min(sum of flags, cap) on any box/cell, with relaxed thresholds (the ray) and with zero padding. They hold for the G1.8-transformed vector
because it is itself admissible (3.8). They must not be applied to two overlapping groups simultaneously unless the groups are disjoint (to check in code).
Exact test: src/r4G1b_caps.py (seed 1): 0 violations; max counts found 4 / 8 / 31 / 112.

### 3.8 G1.8 — PROVED-BLIND (first half); second half true only in the "lower-bound" reading
1 <= d <= 2, a' = b + (2-d), b and residual unchanged. The normalisation identity is equivalent to 1+2b = U + (d-1)^2/2, and (d-1)^2 is invariant under
d -> 2-d: identity holds for (a', b, U). Then h' = sqrt2/(1+a'+b) rescales to a genuine unit vector with h' = sqrt2 - a_1' - a_2'; scaled residual steps are
unchanged (<= 1, so still n = 0, same v), a' >= b >= r_1 (d' = 2-d >= 0), d' in [0,1]. t_1, t_2 unchanged; t_3' = t_2 + 2(2-d) <= t_2 + 2d = t_3 since d >= 1;
t_4' = t_2 + t_3' - 1 <= t_4. Same Y, smaller thresholds => larger tails: sum_k Pr(|Y| > t_k) <= sum_k Pr(|Y| > t_k') <= 1. Direction correct.
d >= 2: one CANNOT transform to d = 2 with the residual fixed (b' = U/2 - 1/4 may be < r_1 or < 0). What is true: for the TRUE configuration
t_2 = U+(d-1)^2/2 >= U + 1/2, t_2 = 1+2b >= 1+2r_1, t_3 = t_2+2d >= t_2 + 4, t_3 >= U + 9/2, t_4 = t_2+t_3-1; so every true threshold is >= the tau of G1.9
with d_lo = 2, min(d-1)^2 = 1. The ray case must therefore be run WITHOUT any upper bound on b, and the caps hold because the true configuration is admissible.

### 3.9 G1.9 — PROVED-BLIND
t_2 = 1+2b >= 1+2r_1 >= 1+2 max_i lo(r_i) (ordering r_1 >= r_i); t_2 = v + (d-1)^2/2 >= v_lo + min/2; t_3 = t_2+2d and = v+(1+d)^2/2 (d >= d_lo >= 0);
t_4 = t_2+t_3-1. Var X = v - sum r_i^2 <= v_hi - sum lo_i^2, and >= 0, so <= U* with any positive floor. b = (t_2-1)/2 <= (v_hi + max(d-1)^2/2 - 1)/2 on a finite
d-interval (no bound on the ray). Every unpeeled step w has w <= r_m <= cap and w^2 <= Var X <= U*. Remark: a box with b-upper-bound < 0 is empty.

### 3.10 G1.11 interface arithmetic — PROVED-BLIND (arithmetic only)
c_* = r_1/sqrt v <= c/sqrt(v_lo) <= 34/100 = 17/50 < 347/1000; s = 1/sqrt v >= sqrt(2/7) = 0.534.. > 7/20 (49/400 < 2/7). Whether c bounds r_1 of the whole
residual, and what else Section 6 assumes, is a code/document question (Stage 2/3).

### 3.11 G1.12 — PROVED-BLIND (the reduction; integer sizes are a code question)
Mask in leader class k with peeled signs s: u = -t_k + sum s_i r_i <= -tau_k + S_+ = -q. Win at +|y| needs |y| > q, and |y| <= (i+1)/J gives (i+1)/J > q.
Win at -|y| needs -|y| > q, and -|y| <= -i/J gives -i/J > q.  Quadratic: for i <= J|y| <= i+1, D H(y) <= H_i <= t(2i^2-B) <= t(2J^2y^2-B) (t >= 0);
beyond N*/J, D H <= 3CD = H_N* <= t(2N*^2-B) <= t(2J^2y^2-B). So D E H(X) <= t(2J^2 Var X - B) <= 0 because B >= 2J^2 U* >= 2J^2 Var X. (Empty X: H(0) <= -tB/D <= 0.)
Piecewise linear: f odd, nondecreasing, f >= 0 on [0,inf): for x in [i/J,(i+1)/J], x f(x) >= (i/J)(J F_i/D) = iF_i/D and H <= H_i/D, so G = x f - H >= G_i/D;
exterior: G >= (N* F_N* - 3CD)/D = G_N*/D. Cell j < 0 mirrors to -j-1. (S) at grid points X<Y: 2V* J (F_Y-F_X)/D <= ((Y-X)/J)(g+g)/D, i.e.
B(F_Y-F_X) <= (Y-X)(g_i+g_j) with V* = B/(2J^2) >= U*. M = ceil(2Jc') gives M/J >= 2c'. With G_i >= 0 for all i, 3.2 (lambda = 0, J* = -H) gives E H(X) <= 0.

---------------------------------------------------------------------------------------------------

## 4. Stage 2 and Stage 3

### 4.0 Stage 2 — document lines 1-203 against Stage 1
Every proof in the document agrees with the blind one: (F)/(S) l.67-88 = 3.1-3.2; grid l.90 = 3.3; v <= 1/4 l.94 = 3.4; counting l.98-106 = 3.5 (the document
proves H <= 3C by the same pairing eta <-> -eta); caps l.117-120 = 3.7 with the same rows, weights (1/6,1/6,1/6,1/6,1/3), matchings and triple-partitions
(probabilities 1/7 and 1/28 = 15/105 and 10/280); for m = 3 the document also uses r_1+r_3-r_2-1 <= 0 and "the other two flips subtract at least as much",
i.e. step cap + ordering, not G1.6. Strictness: "three exceed y" (strict) and sum <= 0 give fourth < -3y, hence fourth + y < -2y <= 0: it loses at +y
(strict win test) and at -y; rows with u = y exactly are not counted at -y; at y = 0 both copies are [u > 0], and all inequalities stay valid.
Uses of (S) inside G1: exactly one (the piecewise-linear test). Supplied hypotheses: f bounded, odd, nondecreasing (F_0 = 0, F_i nondecreasing, constant
beyond N*); J* = -H bounded; G >= G_i/D >= 0 on every cell including the exterior; V* = B/(2J^2) >= U* >= Var X and V* > 0 because the floor U* >= W^-2
makes B >= 1; lambda = 0; separation M/J >= 2c'. Zero variance / empty sum: conclusion is -H(0) >= 0, which is G_0 >= 0. Quadratic test: uses only
t >= 0 and B >= 2J^2 U* (no step cap at all). Both tests give E H(X) <= 0 exactly as claimed (3.11).

### 4a. Exhaustiveness (settled)
Claim: if cover(a) returns, every admissible n = 0 configuration IN box a satisfies TARGET, where "in a" means v in [v.l,v.u]/W, d in [d.l,d.u]/W (d >= 2 for the
ray entry), and the i-th largest residual step s_i (zero padding) has s_i W in [r_i.l, r_i.u] for i <= m.
Induction over the (finite, terminated) recursion:
1. Ordering closure (l.182-186): s_i >= s_j >= r_j.l for j > i and s_i <= s_j <= r_j.u for j < i, so the configuration also lies in the tightened box; a
   box with l > u afterwards is empty.
2. bounds(): b-bound: s_1 W <= bW <= x := (2 v.u W + p^2 - 2W^2)/(4W) < trunc(x)+1 (trunc toward zero; also for x < 0), so s_i W <= cap; `r.l > cap` => empty;
   `V < 0` => v < sum s_i^2, empty; `cap <= 0` can only come from trunc(x)+1 <= 0 (peeled upper ends are >= 1: pushes [p,i] have i > t >= 0, bisection
   needs width >= 3), i.e. x <= -1, b < 0, empty. Unpeeled steps: w <= s_m <= all r.u, w <= s_1 <= min(1, b), w^2 <= Var X <= V/W^2 <= (ceilroot(V)/W)^2.
   So P.cap bounds every unpeeled step, and with m = 0 the largest step of the whole residual.
3. Conditional leaf: c = r_1.u (m >= 1) or P.cap (m = 0) bounds s_1 = largest step of the WHOLE residual; a.v is the full variance v; so c_* <= 17/50,
   s >= sqrt(2/7) and Section 6 gives (9).
4. Direct leaf: 3.11 with cap = P.cap.
5. Bisection (l.192-203): children [l,t], [t,u] of the tightened box with l < t < u (w > 4), closed, sharing t: every configuration is in one of them.
6. Peeling (l.204-214): s_{m+1} W <= P.cap by 2. If s_{m+1} W <= t (t > 0) the certificate prove(a,P,t) applies (all steps of X <= t/W; same U*, tau).
   Otherwise s_{m+1} W lies in one of the closed intervals [max(t,i-8), i] which tile [t, P.cap]; the child box contains the configuration. If t = 0 the
   last interval contains 0, so padded zeros are covered. Fewer than m real steps: zeros are legitimate values everywhere (caps, tau, U* all allow them).
7. Roots (l.217-219): [64,2560]/W x ([0,256]/W u ray) in closed pieces. 1 < d < 2: by 3.8 the transformed vector is an admissible configuration with the same
   v and residual and d' in (0,1); TARGET for it implies TARGET for the original.
No escape at shared boundaries (all boxes closed), at the truncation (+1 is on the safe side), with fewer than m steps, or when a smaller-cap certificate is
combined with conditioning (the two cases s_{m+1} W <= t and >= t overlap at t).
Exact replay (src/r4G1b_check.py tree): every one of the 175,834 nodes checked — roots tile the product; all 393 pruned boxes are EMPTY by my own exact
criterion (non-empty iff L_i <= U_i for all i, sum L_i^2 <= v_hi, L_1 <= 1, and on finite d: (v_hi + max(d-1)^2/2 - 1)/2 >= L_1, where L/U are the
order-closed ends; 383 pruned by b < r_1, 10 by variance); all 11,212 bisections tile; all 16,438 peel nodes cover [t, P.cap]; P.cap is a valid step bound
at all 161,142 certified nodes; all 3,087 conditional triggers are justified with c >= bound on s_1. 2,479 boxes that are empty by my criterion are not
pruned by the code (harmless over-coverage).

### 4b. Caps applied only where valid (settled)
`grouped` selects for each m in {3,4,6,8} exactly the rows of the table (4, 5, 28, 84 rows; I rebuilt the groups from the text table by sign vectors and
the counts and all certificates agree). One group per m, disjoint from the remaining rows, capped once per cell: H_i = D (flags outside group +
min(flags in group, cap) - C). For each real y in the cell and each configuration in the box the true group count is <= both terms. The caps use only
properties of the true vector (3.7), so they are valid on interval boxes, on the ray (relaxed thresholds), for G1.8-transformed vectors and with padded
zeros. Controls: without the caps 855 of 16,117 sampled certificates fail (m = 3: 4, m = 4: 1, m = 6: 322, m = 8: 528), so the caps are load-bearing.

### 4c. Conditional trigger (settled)
`c = m ? a.r[0].u : P.cap` — bounds the largest step of the entire residual in both cases (4a.2-3). `a.v.l`, `a.v.u` are the full variance v (the box's
v-interval; Var X is the separate quantity P.V). Section 6 (doc l.419, l.480-486) states its certificate for all d with only the ordering assumed, for
c_* <= 3/10, s >= 3/10 and for 3/10 < c_* <= 347/1000, s >= 7/20; the trigger gives c_* <= 17/50 and s >= sqrt(2/7). Conditional leaves: 3,087, all on
finite d-boxes (none on the ray), depths 0: 223, 1: 1,876, 6: 1, 7: 6, 8: 981; v in [112,896]/256.

### 4d. Rounding directions (settled)
b-bound: trunc + 1 > exact (up, safe). sqrt(U*): ceilroot returns the least q with q^2 >= V (up). M = ceil(2J cap/W) (up: more separations tested).
B = ceil(2J^2 V/W^2) (up: V* >= U*). U* floor max(1, V) (up). tau_i: exact integers 2W^2 tau_i (no rounding). Win tests: first = floor(t/E) for t >= 0
(0 for t < 0, where C++ truncation is irrelevant because of max(0,.)) is exactly the least i with E(i+1) > t; end = ceil(-t/E) is exactly the least i with
-E i <= t. Conditional trigger and all accept tests: exact integer comparisons. No rounding goes the unsafe way.

### 4e. Overflow (settled)
int: V <= 2560*256, T entries < 2^22, 2W hi <= 2^20. long long: t = J(P.T - 2W hi) < 2^27; |H_i| <= 7*256*D = 1.8e11; quadratic t <= 7.7e10 and
|2i^2 - B| <= 524,288: product < 4.1e16; F in [0, 100D] (candidate starts at 100D and only decreases; u < 0 rejects): |G_i| < 6e12, B(F_y - F_x) <= 4.1e14,
(y-x)(g_i+g_j) <= 7.7e14; candidate formulas < 1e15. `require` enforces N <= 512, M <= 64, B <= 20480. Array indices: first, end < N guarded; H[N], F[N],
G[N] with N <= L. Own run of the unmodified source with -fsanitize=undefined,signed-integer-overflow -fno-sanitize-recover=all -D_GLIBCXX_ASSERTIONS: clean,
identical counts.

### 4f. Acceptance paths without a check (settled)
Returns of cover(): (1) order-inconsistent box — empty; (2) `!P.cap` — empty (three sources in bounds(), all shown empty in 4a.2 and verified for all 393
occurrences); (3) conditional — delegated to Section 6 with verified hypotheses; (4) prove() true — only via the full quadratic check (all i = 0..N) or via
`verify`; (5) after two bisection children; (6) after the peel loop. `candidate` cannot accept by itself. `if(H[0]>=0) continue` only skips a J. A failed
`require` throws and is not caught in main: no "OK" line, nonzero exit. No other path.

### 4g. Code-vs-text table
Verdicts: same / code stronger (safe) / code weaker (UNSAFE) / text silent. Text lines are those of memos/external_round4.md, code lines of zero.cpp.

| # | item (text line) | code | verdict |
|---|---|---|---|
| 1 | 2W^2 tau_1..tau_4, r_- = max lower end (l.128-140) | bounds l.42, 46-48 | same |
| 2 | min / max of (d-1)^2, ray: d_- = 2, min = 1 (l.128, 148) | l.34 (z, p; ray gives z = W) | same |
| 3 | U* = max{W^-2, v_hi - sum lo^2}; discard if negative (l.142-146) | l.35, 41, 44, 45 | same |
| 4 | b upper bound, truncation toward zero + 1, omitted on ray (l.148) | l.36 | same (value strictly above the exact bound) |
| 5 | cap each step by 1 and by preceding upper ends; reject inconsistent lower ends (l.148) | l.38-40 | same |
| 6 | sqrt(U*) rounded up by integer square root (l.148) | ceilroot l.23-28, l.48 | same |
| 7 | lower ends propagate to earlier weights, upper ends to later; inconsistent boxes removed (l.126) | cover l.182-186 | same |
| 8 | nonpositive cap = infeasible (l.148) | l.44, 188 | same; all occurrences verified empty |
| 9 | conditional trigger: v_hi <= 7/2, 10000 c^2 <= 1156 v_lo, c = first peeled upper end or unpeeled cap (l.150-156) | l.189-190 (896 = 3.5 W; mesh units) | same |
| 10 | rule 1: depth 8, or depth >= 5 with cap < 72/W; largest weighted width, weights doubled, ray ignored; halt if width <= 4 (l.160) | l.192-203 | same; text silent on tie-breaking and on bisecting the order-tightened box (safe) |
| 11 | rule 2: halve integer cap rounding down; first success t; closed intervals of width <= 8/W covering [t, cap]; from 0 if none (l.161) | l.204-214 | same; t = 0 branch never executed in the run (text silent) |
| 12 | starting boxes: v width 16/W on [1/4,10], d width 16/W on [0,1], ray entry (l.126) | main l.217-219 | same |
| 13 | J in {8,16,32}; N* = 6J (v_hi <= 7/2) else 16J; M = ceil(2Jc'); B = ceil(2J^2 U*); D = 1e8 (l.167-171) | prove l.154-157 | same |
| 14 | group membership; bit 1 = positive peeled sign; leader low bit flips b, high bit flips a (l.110-115, 173) | grouped l.53-60, scores l.66-70 | same |
| 15 | caps 5, 9, 42, 112 as min with grouped count; subtract C; scale by D (l.173) | l.64, 83-85 | same |
| 16 | strict tests (i+1)/J > q, -i/J > q with q = tau - S_+ (l.173) | l.71-80 | same (exact) |
| 17 | exterior value H_N* = 3CD (l.173) | l.86 | same |
| 18 | quadratic test, t >= 0, all 0 <= i <= N* (l.175-181) | l.160-170 | code stronger (safe): additionally skips the J when H_0 >= 0 |
| 19 | F_0 = 0, F nondecreasing, G_i = iF_i - H_i >= 0 incl. exterior, g_j = G_max(j,-j-1) (l.183-189) | verify l.93-101 | same |
| 20 | corner tests: cells i <= j <= i+M clipped to [-N*-1, N*], x in {i,i+1}, y in {j,j+1} within [-N*,N*], 0 < y-x <= M (l.189-197) | verify l.103-112 | same; equals the required set of 3.3 (the pair (ext-left, ext-left) is skipped by the j-loop and needs no test) |
| 21 | exterior points: move to window end, keep exterior constant (l.197) | covered by rows i = -N-1 and j = N | text silent on the reason (needs constants >= 0, supplied by l.98); safe |
| 22 | candidate search, <= 6 passes; only verify accepts (l.199) | l.118-151 | same (search only) |
| 23 | integer sizes (l.201) | require l.157, types | same (4e) |
| 24 | counts of the run (l.203) | stdout | reproduced exactly: 175,834 / 393 / 3,087 / 78,939 / 82,203 / 816,860,953 |

UNSAFE mismatches: none.

---------------------------------------------------------------------------------------------------

## 5. Runs (all logged in logs/runs.jsonl via src.runlog; exact arithmetic; nice 10)

| utc | command | what | result | output sha256 (first 12) |
|---|---|---|---|---|
| 20:38:26 | python3 -m src.r4G1b_caps 1 6000 | blind exact attack on caps (a)-(d): admissible rational vectors (ties, zeros, Var X = 0, b = r_1, d = 0, ray), all breakpoints in y; controls | 0 violations; max counts 4/8/31/112; control without step cap breaks (a) | 78d7cb2402e1 |
| 20:44:32 | src/r4G1b_work/zero_instr <tree.out> 16 | instrumented COPY of zero.cpp (logic unchanged; diff = fprintf only) | counts identical to the document | 3970fea82b8f |
| 20:47:21 | python3 -m src.r4G1b_check tree <tree.out> | exhaustiveness induction on all 175,834 nodes (4a) | TREE CHECK PASSED, 0 failures | 181c2b78e320 |
| 20:47:47 | src/r4G1b_work/zero_instr <tree_all.out> 1 | same, dumping all 82,203 F arrays | counts identical | 3970fea82b8f |
| 20:49:15 | python3 -m src.r4G1b_check leaves <tree_all.out> 1 0 | ALL certificates re-verified: own tau/U*/H/caps from the text, own quadratic check, own corner enumeration | 161,142 ok, 0 bad (78,939 quadratic, 65,765 + 16,438 piecewise linear) | cd95438a939c |
| 20:49:46 | python3 -m src.r4G1b_check trace <tree.out> 7 4000 | real rational configurations traced through every box containing them | 0 escapes | e88078bc5384 |
| 20:50:48 | python3 -m src.r4G1b_ctrl <tree_all.out> 10 3 | negative controls on 16,117 certificates | baseline 0 fail; no caps 855 fail; caps-1 0 fail; tau-1/W 6,709 fail; 2B all fail; perturbed F 7,984 fail | b5ff8236d104 |
| 20:53:46 | src/r4G1b_work/zero_ubsan | unmodified copy, UBSan + signed overflow + libstdc++ assertions | clean, counts identical | 3970fea82b8f |
| 20:54:50 | python3 -m src.r4G1b_sem <tree_all.out> 11 500 11 | semantic end-to-end on real vectors: cell bounds vs true H (149,977 points), caps, exact E H(X) <= 0, (S) at 255,663 actual pairs with the dumped F | 745 leaves, 0 failures | 29ea99a7442d |
| 20:56:53 | python3 -m src.r4G1b_check trace <tree.out> 8 6000 | second seed | 0 escapes | 1f98877427ff |
| 20:57:32 | python3 -m src.r4G1b_sem <tree_all.out> 12 300 12 | second seed, up to 12 residual steps | 464 leaves, 233,078 pairs, 0 failures | 2aa1ac791257 |
| 21:08:15, 21:12:16, 21:15:30 | python3 -m src.r4G1b_wit <tree.out> 3 {0,1,2} | corner witnesses: for every non-pruned node, real configurations at the corners of its box (steps at lower ends / upper ends / midpoints, v at both ends, d at both ends, next steps maximal or tiny), each checked admissible and traced through every descendant box containing it | 172,962 nodes, 1,998,406 configurations, 0 escapes, 0 truncated walks; 2,481 nodes have no constructible witness (empty or no admissible corner) | c5b332b7cc7e, 853e5d2bcd64, 0d5125043646 |
| 21:16:41 | python3 -m src.r4G1b_d12 5 1500 12 | G1.8 on real vectors with 1 <= d <= 2: identity for both vectors, ordering, threshold monotonicity, exact tail probabilities | 1,500 configurations, 0 failures; Pr_orig <= Pr_transformed <= 15/128 | f85dd37bb43f |

Not logged through src.runlog (smoke/timing only, not used as evidence): a 1/40 leaf-check timing run (20:47Z), a 40-configuration smoke run of
r4G1b_sem (20:53Z), a first version of r4G1b_wit that walked from the roots and was killed by its 300 s timeout (21:04Z), its 1/200 timing run, and two
inline read-only summaries of the tree dump (conditional-leaf statistics quoted in 4c).

Tree dumps (deterministic, reproducible by the commands above; kept outside the repo because of size):
/tmp/claude-0/s/575874993120/scratchpad/tree.out sha256 922310ae...95bd8c (33 MB), /tmp/claude-0/s/575874993120/scratchpad/r4G1b_tree_all.out sha256 0a9035e2...b5ea30 (89 MB).
Build: `c++ -std=c++17 -O3 src/r4G1b_work/zero_instr.cpp -o src/r4G1b_work/zero_instr`; src/r4G1b_work/zero_orig_copy.cpp is byte-identical to
src/ext_round4/zero.cpp (sha256 fd4f3f05...5f09e5). Outputs: logs/r4G1b_*.out.

## 6. What I did NOT check
- Section 6 (proofs, conditional.py, conditional_extension.py) and the circularity question: only the interface. The n = 0 result depends on it for 3,087 boxes.
- H2 (Theorem 3 of external_round3, v >= 10 or n >= 3) and H1 as a repo claim (for n = 0 I rederived the needed equivalence directly, 3.0).
- Sections 4, 5, 7, 8 and all other scripts of the archive.
- An independent re-implementation of the recursion: I replayed and checked the tree produced by (an instrumented copy of) zero.cpp node by node; I did
  not regenerate the tree with my own code. The corner count 816,860,953 itself was not recomputed (my enumeration is organised differently).
- The search routine `candidate` beyond overflow bounds (it cannot accept).
- Compiler, libstdc++, CPython and numpy correctness (numpy int64 is used only after magnitude asserts).
- The trace / semantic / witness runs are samples (NUMERICAL); exhaustiveness rests on the induction 4a and the per-node exact replay, not on them.
- The document's own statement that its run was repeated under UB sanitisation (I ran my own).

## 7. Draft claims.jsonl record (NOT written to claims/claims.jsonl; the director assigns ids)

```json
{"id": "C-R4-G1 (draft)", "statement": "For every n>=1 and every real unit vector a_1>=a_2>=...>=0 with h=sqrt2-a_1-a_2>0, n=#{i>=3: a_i>h}=0 and v=h^-2*sum_{i>=3}a_i^2 in [1/4,10]: Pr(sum a_i e_i > sqrt2) <= 1/8 (strict event), equivalently (9) with closed central interval and strict tails. Proof: external_round4 Sections 2-3 (identity (F), principle (S), grid sufficiency, counting with joint caps 5/9/42/112, reduction d->2-d on [1,2] and threshold lower bounds on the ray d>=2) plus the exact integer certificates of src/ext_round4/zero.cpp (175,834 boxes: 393 empty, 3,087 conditional, 78,939 quadratic, 82,203 piecewise-linear certificates).", "assumptions": "Section 6 of external_round4 (conditional certificate: c_*<=347/1000 and s>=7/20 imply (9), all d) on the 3,087 boxes accepted by the conditional trigger (v in [7/16,7/2], finite d-boxes); nothing else. For the full n=0 statement add: v<=1/4 by Chebyshev (proved), v>=10 by H2 (Theorem 3 of external_round3).", "boundaries": "n=0 only; v in [1/4,10] closed; all d>=0 ([0,1] directly, (1,2) via the admissible transform d->2-d, [2,inf) via one ray entry); real coefficients, ties, zeros, any finite number of residual steps, zero-variance remainders, steps equal to h. NOT covered: n>=1, v>10, the Section-6 certificate itself.", "status": "CONDITIONAL", "author": "external (memos/external_round4.md, sha256 d9c7b6da...bcf6b9)", "reviewer": "R4-G1b (blind rederivation of G1.1-G1.9, G1.12; code read in full; exact replay of every node and certificate); second G1 reviewer independent", "dependencies": ["Section 6 / G3 claim", "H2 claim (Theorem 3, external_round3)"], "first_disputed_step": null, "provenance": "memos/audit_r4_G1b.md; logs/runs.jsonl records with commands 'python3 -m src.r4G1b_check tree|leaves|trace ...', 'python3 -m src.r4G1b_caps 1 6000', 'python3 -m src.r4G1b_sem ...', 'python3 -m src.r4G1b_ctrl ...', 'src/r4G1b_work/zero_instr ...', 'src/r4G1b_work/zero_ubsan' (output hashes in section 5 of the memo); zero.cpp sha256 fd4f3f05...5f09e5", "next_test": "independent re-implementation of the recursion on a slab of roots (not a replay); G3 verdict on Section 6; reconcile with the other G1 reviewer", "created": "2026-12-21", "updated": "2026-12-21"}
```
