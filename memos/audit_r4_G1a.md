# Audit R4-G1a — external_round4.md Sections 2-3 (n = 0) and src/ext_round4/zero.cpp

Auditor: R4-G1a (reviewer role; did not write the document). 2026-12-21, 20:33Z-21:35Z. Status labels as in CLAUDE.md.
Section 3 (blind) was written first and is kept verbatim; Sections 1, 2, 3b, 4-7 were written after Stages 2-3.

Summary card.
 Definitions: packet section 0 (h, R, n, v, scaled a, b, d, U; t_1..t_4); H(y) = N(y)+N(-y)-C with N(y) = #{eta: eta.p - T + y > 0}.
 Precise claim audited: for n = 0 and 1/4 <= v <= 10, (9) holds, by the recursion of zero.cpp; v <= 1/4 by Chebyshev.
 Proof status: every step of Sections 2-3 rederived (G1.1-G1.9, G1.12 blind; G1.10, code facts after reading). No missing implication
   found inside G1. The result is CONDITIONAL on two things outside G1: Section 6 (3,087 boxes) and H2 (v >= 10).
 Sources read (all local, 2026-12-21; no network): TARGET.md; CLAUDE.md; memos/packet_round4.md sections 0, G1 (sha256 bdbca7fa...) and
   its lines 154-165 (statements G3.1/G3.2, interface only); memos/external_round4.md lines 1-203 and 415-432 (sha256 d9c7b6da...);
   src/ext_round4/zero.cpp, all 226 lines (sha256 fd4f3f05...); src/ext_round4/verification.txt, verify.py. HINTS.md NOT opened.
 Worst examples (tightness): cap 42 attained at a=139/144, b=91/144, r=(7/12)^6, Var X=0, y=0; cap 112 attained at
   a=251/32, b=219/32, r=1^8, Var X=107/16, y=0; a=b=r_1=r_2=1, r_3=r_4=1/2 has all five group scores = 0 exactly and
   exceeds cap 9 as soon as T is lowered by 1/1000; H = 3C attained; E hbar(X) = 0 attained for a one-step X at the largest allowed step.
 Falsification tests run: Sections 5 (caps, weak-T, semantic cell bounds on 80,790 boxes, end-to-end E hbar(X) <= 0 on 6,648
   certificates, mutations). None produced a counterexample to a statement of the document.
 Next step: reviewer of G3 must close Section 6 for c_* <= 17/50, s >= sqrt(2/7); then the n = 0 record can move from CONDITIONAL.

Sections 1-2 (verdict, table) are at the END of this file, after the blind section, so that the order of writing is visible.

---------------------------------------------------------------------------------------------------

## 3. Stage 1 — blind derivations (written 20:34Z-20:45Z, BEFORE opening memos/external_round4.md or zero.cpp)
[Timestamp corrected at 21:25Z: this section was saved at about 20:44Z; `date -u` immediately before the first read of the
document printed 20:45:15Z. The closing line below said 20:50Z by mistake (an estimate written in advance).]

Read so far: TARGET.md, CLAUDE.md, memos/packet_round4.md sections 0 and G1 only. HINTS.md not opened.
Own code: src/r4G1a_blind.py (exact Fractions). Runs in Section 5.

Setting check (packet section 0). Pr(sum a_i e_i > sqrt2) = (1/4) sum over the signs of a_1,a_2 of Pr(R > sqrt2 -+ a_1 -+ a_2)
= (1/8)[Pr(|R|>h) + Pr(|R|>sqrt2-d_0) + Pr(|R|>sqrt2+d_0) + Pr(|R|>2sqrt2-h)] (R symmetric), so TARGET <=> four strict
two-sided tails sum to <= 1 <=> (9). Scaled by h: T := sqrt2/h = 1+a+b; 1/h^2 = a^2+b^2+U gives (1+a+b)^2 = 2(a^2+b^2+U),
i.e. 1+2a+2b = d^2+2U; hence t_4 = 1+2a+2b = 2U+d^2, t_2 = 1+2b = U+(d-1)^2/2, t_3 = t_2+2d = U+(d+1)^2/2. Rederived. OK.

### G1.1 (F) — PROVED
E[X f(X-l)] = sum_i w_i E[e_i f(X_i + w_i e_i - l)] = sum_i (w_i/2) E[f(X_i-l+w_i) - f(X_i-l-w_i)], (e_i independent of X_i).
Needs only: finitely many steps, f finite on the (finite) support. Steps w_i = 0 contribute 0 and may be dropped.

### G1.2 (S) — PROVED; exact hypotheses
E J*(X-l) = E G(X-l) - E[X f(X-l)] + l E f(X-l). By (F) and (S) at x = X_i-l-w_i, y = x+2w_i (0 < 2w_i <= 2c):
E[X f(X-l)] <= sum_i (w_i^2/(2V*)) E[G(X_i-l-w_i)+G(X_i-l+w_i)] = (Var X / V*) E G(X-l) <= E G(X-l).
The last step needs E G(X-l) >= 0 (implied by G >= 0) and Var X <= V*, V* > 0. Hence E J*(X-l) >= l E f(X-l).
Hypotheses actually used:
 (h1) every nonzero step w_i <= c (so that (S) applies at separation 2w_i);  (h2) Var X <= V*, V* > 0;
 (h3) G >= 0 (only E G(X-l) >= 0 is used; with Var X = V* not even that);  (h4) (S) for 0 < y-x <= 2c.
 NOT needed for the displayed conclusion: f nondecreasing, f bounded (finite sums), any sign of l.
 Needed only to turn the conclusion into "E J* >= 0": l = 0, or (l >= 0 and E f(X-l) >= 0, e.g. f >= 0).
 Monotonicity of f is needed elsewhere: (i) the cell bound x f(x) >= (i/J) f(i/J) on a cell (G1.12), (ii) exterior rays.
 Empty sum / zero variance: X = 0, conclusion reads G(-l) >= 0, true by (h3). V* > 0 is needed only so the division makes
 sense; the floor U* >= W^-2 supplies it (and is harmless: V* is only an upper bound).
 Counter-check (run prinS): with V* = 1/2 < Var X = 1, f(x) = x, G = V*: E J* = -1/2 < 0, so (h2) cannot be dropped.

### G1.3 grid sufficiency — PROVED (with the closed-cell reading)
Work in mesh units. For cells i (holding x) and j (holding y), Phi(x,y) = (y-x)(g_i+g_j) - 2V*J^{-1}... (constants) [f(y)-f(x)]
is jointly AFFINE on the square [i,i+1]x[j,j+1] because g_i+g_j is constant there and f is affine on each cell.
The set to cover is the convex polygon square ∩ {0 <= y-x <= M}. Because M is an integer, both cutting lines y-x = 0 and
y-x = M meet the square only along lattice diagonals, so the polygon's vertices are lattice corners with 0 <= y-x <= M:
 j = i: triangle (i,i),(i+1,i+1),(i,i+1); i < j < i+M: whole square (j = i+1 has the corner (i+1,i+1), y-x=0);
 j = i+M: triangle (i,j),(i+1,j+1),(i+1,j). j > i+M: at most the single point (i+1,j) (j=i+M+1), which also belongs to cell i+1.
At vertices with y = x, Phi = 0. So corner tests over cells i <= j <= i+M with 0 < y-x <= M give Phi >= 0 on all polygons.
Interior points x in open cell i, y in open cell j with 0 < y-x <= M satisfy j-i-1 < M, so i <= j <= i+M: covered.
Boundary points lie in two closed cells; the argument proves (S) with one valid pair of cell constants, which suffices
PROVIDED the cell lower bound for G holds on the CLOSED cell (then G(x) >= each adjacent constant). (My first harness
demanded every adjacent combination and reported a spurious failure at x=-N, y=N with both exterior constants; that is a
bug in my test, not in the statement — logged run, exit 1, then corrected.)
If 2c is not a multiple of the mesh, take M = ceil(2Jc): the tested set {y-x <= M/J} contains {y-x <= 2c}; stronger, safe.
Without integrality of M the polygon would have non-lattice vertices and corner tests would NOT suffice.
Exterior rays: f is constant on x <= -N and on y >= N. If x < -N: Phi(x,y) >= Phi(-N,y) when g_ext + g_j >= 0 (true if all
cell constants are >= 0), and y-(-N) <= y-x <= M; y then lies in cells j with -N <= j <= -N+M-1, i.e. j <= i+M with the
exterior cell indexed i = -N-1. So the same index rule covers the rays if the exterior cell is given index -N-1 (resp. N),
its far corner is clipped to the window end, and its own constant is used. Both points exterior on opposite sides needs
2N <= M (not the case if N* >= 6J and M <= 2J). Both exterior on the same side: f(y)-f(x) = 0 <= RHS.
Needs: g_i + g_j >= 0 for the pairs used (all g >= 0 suffices); closed-cell validity of g_i; M integer; f affine per cell.
Run grid: 3000 random instances passing all corner tests, 60 rational points each (interior/boundary/exterior): 0 failures.

### G1.4 — PROVED
n = 0 => R/h has variance v. t_1 = 1 and t_2,t_3,t_4 >= 1 (a >= b >= 0). Pr(|R/h| > t_i) <= Pr(|R/h| >= 1) <= v <= 1/4 each.

### G1.5 — PROVED
(i) eta uniform on the 4C rows, independent of X: Pr(eta.p + X > T) = E N(X)/(4C); the (a,b)-signs (+,+),(+,-),(-,+),(-,-)
give thresholds t_1 = 1, t_2 = 1+2b, t_3 = 1+2a, t_4 = 1+2a+2b for (peeled signs).r + X.
(ii) X symmetric: E H(X) = 2 E N(X) - C; prob <= 1/8 <=> E N(X) <= C/2 <=> E H(X) <= 0.
(iii) Pair (eta at +y) with (-eta at -y): both winning would give 0 = (eta.p+y) + (-eta.p-y) > 2T >= 0. So of the 8C
(row, shift) slots at most 4C win: N(y)+N(-y) <= 4C, H <= 3C. Needs only T >= 0.
Run h3c: H<=3C on 400 random (p,T), max H/C = 3 (attained); Pr = E N/(4C) and TARGET <=> E H <= 0 on 400 integer vectors n <= 9.

### G1.6 — PROVED
T^2 = 2/h^2 = 2(a^2+b^2+U) = 2(|p|^2 + Var X). Mean vector mu of a convex combination has mean score mu.p - T
<= |mu||p| - sqrt2|p| <= 0 if |mu| <= sqrt2 (Cauchy-Schwarz).

### G1.7 caps — all four PROVED; exact constraint sets
Notation: for y >= 0 let A = {eta in group: u+y > 0}, B = {eta: u-y > 0}; B ⊂ A; count = |A|+|B|.
Key lemma (L): if rows eta_1..eta_k have a convex combination with mean vector of norm <= sqrt2 and weights lambda, then
NOT all of (u_j + s_j y > 0) can hold for signs s_j with sum_j lambda_j s_j <= 0 (weighted sum would give
sum lambda_j u_j > -y sum lambda_j s_j >= 0, contradicting G1.6). Uses only T >= sqrt2|p| and y >= 0.

(b) m=4, cap 9. Weights 1/6 on each of the four single-minus rows and 1/3 on the (r_3,r_4) row give mean vector
(2/3,2/3,2/3,2/3,1/3,1/3), norm^2 = 16/9+2/9 = 2. Count 10 needs all five rows in B, i.e. all u > y >= 0: weighted mean > 0,
contradiction. NEEDS ONLY T >= sqrt2|p| (no ordering, no r_1 <= 1, any real p). (Equal weights would NOT work: norm^2 = 54/25.)
(c) m=6, cap 42. For a perfect matching of the 8 positions the 4 rows have mean (1/2)^8, norm^2 = 2. By (L) a matching
cannot have (|A|,|B|) = (4,3) or (4,4) (take the 3 B-rows at -y and the 4th at +y: sum of s = -2 <= 0). So each matching
contributes <= 6. Averaging over all 105 perfect matchings (each of the 28 rows lies in 15): 15(|A|+|B|) <= 6*105, count <= 42.
NEEDS ONLY T >= sqrt2|p|, y >= 0.
(d) m=8, cap 112. Partition the nine positions b,r_1..r_8 into 3 triples: the 3 rows have mean (1,(1/3)^9), norm^2 = 2.
(|A|,|B|) = (3,2),(3,3) impossible by (L) (s = -1,-1,+1). So each partition contributes <= 4; each of the 84 rows lies in
the same number of the 280 partitions (10 each): 10(|A|+|B|) <= 4*280, count <= 112. NEEDS ONLY T >= sqrt2|p|, y >= 0.
(a) m=3, cap 5. Rows: minus at x in {b,r_1,r_2,r_3}; with T = 1+a+b EXACTLY, u_x = r_1+r_2+r_3-1-2x.
 Mean of the four rows = (1,1/2,1/2,1/2,1/2), norm^2 = 2, so by (L) |A| = 4 forces |B| <= 1 (two B-rows at -y, two at +y).
 Remaining way to reach 6: (|A|,|B|) = (3,3), i.e. three rows with u > y >= 0. With b >= r_1 >= r_2 >= r_3 the second
 smallest score is u_{r_1} = r_2+r_3-r_1-1 <= r_3-1 <= 0. Contradiction.
 NEEDS: T >= sqrt2|p| AND T = 1+a+b (the normalisation identity for the actual vector), b >= r_1 >= r_2 >= r_3, r_3 <= 1.
 It does NOT follow from G1.6 alone: run capsT finds count 6 for unordered p with only T >= sqrt2|p|.
 (In fact the true maximum under the standing constraints is 4: (4,1) needs r_2 > 1, (3,2) needs u_{r_2} > 0 while
 u_{r_2} = r_1-1+(r_3-r_2) <= 0. Cap 5 is valid, not tight.)
Ties, zeros, y = 0: all arguments use only strict wins and y >= 0; padded zeros r_i = 0 are allowed in every case.
Survival under relaxation (pre-registered answers to the packet question):
 * The caps are statements about the TRUE scores u_eta = eta.p - T. If T is replaced by a smaller number they FAIL:
   run weakT: (b) a=b=r_1=r_2=1,r_3=r_4=1/2 (T=3=sqrt2|p|, identity holds with Var X = 0) gives count 10 at T-1/1000;
   (c),(d) similar at the extremal directions; (a) fails for 391/1500 identity configurations at T-1/100.
 * Therefore a cap may be combined with relaxed thresholds ONLY as min(relaxed count, cap), where "relaxed count" is an upper
   bound for the true count of the same true vector; it must never be used as a statement about the relaxed scores.
   This is legitimate on a box and on the ray, because for every true configuration in the box the true count is <= cap and
   <= relaxed count. It requires (1) the true (or G1.8-transformed) vector to satisfy T = 1+a+b = sqrt2 sqrt(|p|^2+Var X);
   (2) for (a): the peeled r_1,r_2,r_3 are in nonincreasing order, b >= r_1, r_3 <= 1; (3) each mask in at most one group;
   (4) group membership in the code = the sets above, in particular for (a) "a positive" and the roles of b vs r_i, for (b)
   which four positions are "first" and which two are "last"; (5) the + and - counts of one cell refer to the same y.
 * After G1.8 (d -> 2-d): the transformed vector satisfies the identity and a' >= b >= r_1, so caps apply to it. OK.
 * On the ray d >= 2 nothing is transformed; the true vector satisfies all constraints. OK in principle.
Runs caps/capsgrid: 4000 random identity configurations per cap + exhaustive grids (65312 for (a), 21627 for (b)):
max counts 4, 8, 42, 112; no violation. (c) and (d) are attained (tight), (b) max seen 8, (a) max 4.

### G1.8 — PROVED
Given (b, U), the identity reads (d-1)^2 = 2(1+2b-U): d and 2-d are both solutions. a' = b+2-d >= b for d <= 2, and
a' <= a iff d >= 1. t_1, t_2 = 1+2b unchanged; t_3' = 1+2a' <= t_3, t_4' <= t_4. The residual (scaled) is the same random
variable, tails decrease in the threshold, so sum of the four tails (original) <= sum (transformed).
The transformed data come from a genuine unit vector (h' = sqrt2/(1+a'+b); same scaled residual, so n = 0 and v unchanged,
steps <= 1, b >= r_1 kept). For d >= 2: t_2 = U+(d-1)^2/2 >= U+1/2, t_3 >= U+9/2, t_3 = t_2+2d >= t_2+4, t_2 = 1+2b >= 1+2r_1:
all lower bounds at d = 2 remain valid; b has no upper bound on the ray. Run tau: 5023 reflections exact.

### G1.9 — PROVED
t_2 = 1+2b >= 1+2r_1 >= 1+2 lo(r_i) for every i (b >= r_1 >= r_i); t_2 = v+(d-1)^2/2 >= v_lo + min/2; t_3 = t_2+2d >= tau_2+2d_lo;
t_3 = v+(d+1)^2/2 >= v_lo+(1+d_lo)^2/2 (d >= 0); t_4 = t_2+t_3-1. Var X = v - sum r_i^2 <= v_hi - sum lo_i^2 (if this is
negative the box is empty). b = (v+(d-1)^2/2-1)/2 <= (v_hi + max(d-1)^2/2 - 1)/2. Each unpeeled step s has s^2 <= Var X <= U*.
Run tau: 20000 configurations in random W-grid boxes, all inequalities hold (7716 ray cases).
(First run failed: my box generator used int() truncation instead of ceil; harness bug, logged, fixed.)

### G1.10 — cannot be decided from the packet alone; conditions pre-registered
A node = (I_v, I_d or ray, intervals [lo_i,hi_i] for the m largest steps s_1 >= ... >= s_m, cap c for s_{m+1}).
The recursion is exhaustive iff: (E1) start boxes cover [1/4,10] x [0,1] and [1/4,10] x ray as CLOSED sets;
(E2) a peel covers [0, c'] by closed intervals where c' >= every possible s_{m+1} in the node (c' >= min(c, hi_m, sqrt U*, and b_max
for m=0) — any smaller start or a gap is UNSAFE); 0 must be included (padding when fewer than m+1 steps);
(E3) a child cap >= upper end of the child's interval for s_{m+1} (then s_{m+2} <= s_{m+1} <= cap);
(E4) "certify at cap t/W then condition" covers s_{m+1} in [0,t/W] by the certificate and [t/W, c] by children, shared point t/W;
(E5) bisection halves are closed and share the midpoint; (E6) a box may be discarded as empty only with a proof of emptiness.
(E7) leaf certificate valid for every configuration in the closed box (uses lower/upper ends in the safe direction).

### G1.11 — arithmetic PROVED; interface condition pre-registered
1156 = 34^2: 10000 c^2 <= 1156 v_lo => c/sqrt(v) <= 34/100 = 17/50 < 347/1000. v <= 7/2 => s = 1/sqrt(v) >= sqrt(2/7) = 0.5345 > 7/20.
Valid only if c bounds the largest step s_1 of the WHOLE residual and sigma^2 = v h^2 is the whole residual variance (n = 0).
If invoked on a node with peeled steps, it is valid only if c >= hi_1; to be checked in the code.

### G1.12 — PROVED (statement level)
Cell bound: mask with threshold t_k >= tau_k and (signs).r <= S_+ wins at Y only if Y > tau_k - S_+ = q. On the closed cell
i <= J|y| <= i+1: possible at +|y| only if (i+1)/J > q, at -|y| only if -i/J > q. So (possible wins) - C >= H(y).
Quadratic: D H(y) <= H_i <= t(2i^2-B) <= 2tJ^2(i^2/J^2 - U*) <= 2tJ^2(y^2-U*) for t >= 0, B >= 2J^2U*, |y| >= i/J; beyond the
window D H <= 3CD = H_{N*} <= t(2N*^2-B) <= 2tJ^2(y^2-U*). E H(X) <= (2tJ^2/D)(Var X - U*) <= 0. (Empty sum: H(0) <= -tB/D <= 0.)
Piecewise linear: with F nondecreasing, F_0 = 0: for x in cell i >= 0, x f(x) >= (i/J)(J F_i/D), so G = x f - H >= (iF_i-H_i)/D
= G_i/D; even in x (f odd, H even), cell j < 0 <-> index -j-1; exterior: x f(x) >= N* F_{N*}/D, H <= 3C, G >= G_{N*}/D.
(S) at grid points with V* = B/(2J^2): 2V*(J/D)(F_Y-F_X) <= ((Y-X)/J)(g_i+g_j)/D <=> B(F_Y-F_X) <= (Y-X)(g_i+g_j). Matches.
V* = B/(2J^2) >= U* >= Var X; J* = -H, l = 0, conclusion E[-H(X)] >= 0. Step cap: M/J >= 2c'.
Integer sizes: depends on the size of t and F_i chosen by the program — to be checked in the code.

Stage 1 closed 20:50Z.
