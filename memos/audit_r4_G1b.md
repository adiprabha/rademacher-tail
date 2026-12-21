# Audit R4-G1b — external_round4, group G1 (Section 2, Section 3, zero.cpp)

Auditor: R4-G1b (independent second reviewer of G1; did not read any other memos/audit_r4_* file, any src/r4G* file not mine, or HINTS.md).
Status labels as in CLAUDE.md. Sections 1-2 (verdict, table) are filled in LAST; Stage 1 below was written first.

Timeline (date -u): start 20:33Z; packet sections 0+G1 read 20:34Z; Stage 1 written 20:45Z (before opening
memos/external_round4.md or src/ext_round4/zero.cpp).

---------------------------------------------------------------------------------------------------

## 3. Stage 1 — blind rederivation (from memos/packet_round4.md sections 0 and G1 only)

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

Stage 1 end: 20:45Z.

---------------------------------------------------------------------------------------------------
