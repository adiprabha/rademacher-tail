# Audit R4-G1a — external_round4.md Sections 2-3 (n = 0) and src/ext_round4/zero.cpp

Auditor: R4-G1a (reviewer role; did not write the document). 2026-12-21, 20:33Z-21:35Z. Status labels as in CLAUDE.md.
Section 3 (blind) was written first and is kept as written, apart from the marked timestamp correction in its heading;
Sections 1, 2, 3b, 4-7 and the summary card were written after Stages 2-3.

Summary card.
 Definitions: packet section 0 (h, R, n, v, scaled a, b, d, U; t_1..t_4); H(y) = N(y)+N(-y)-C with N(y) = #{eta: eta.p - T + y > 0}.
 Precise claim audited: for n = 0 and 1/4 <= v <= 10, (9) holds, by the recursion of zero.cpp; v <= 1/4 by Chebyshev.
 Proof status: every step of Sections 2-3 rederived (G1.1-G1.9, G1.12 blind; G1.10, code facts after reading). No missing implication
   found inside G1. The result is CONDITIONAL on two things outside G1: Section 6 (3,087 boxes) and H2 (v >= 10).
 Sources read (all local, 2026-12-21; no network): TARGET.md; CLAUDE.md; memos/packet_round4.md sections 0, G1 (sha256 bdbca7fa...) and
   its lines 154-165 (statements G3.1/G3.2, interface only); memos/external_round4.md lines 1-203, 415-432 and 478-490 (sha256 d9c7b6da...);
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

Stage 1 closed 20:50Z.   [see the timestamp correction at the head of this section: actual 20:45Z]

---------------------------------------------------------------------------------------------------

## 3b. Stage 2 — comparison with the document (lines 1-203 read 20:45Z-20:49Z)

* (F), (S) (l.67-88): same argument as mine. The document lists "f bounded and nondecreasing" among the hypotheses of (S);
  the conclusion does not need monotonicity (my proof, and run prinS with non-monotone f). No error: an unused hypothesis.
  Hypotheses at the only use inside G1 (l.183-197, lambda = 0, J* = -H, f odd):
   - steps of X <= c': X is the unpeeled remainder; under the node's condition every step is <= cap/W, and M = ceil(2J cap/W);
   - Var X <= V* = B/(2J^2): B = ceil(2J^2 U*), U* >= v_hi - sum lo_i^2 >= Var X; V* > 0 by the floor U* >= W^-2 (B >= 1);
   - G >= 0: `verify` checks G_i >= 0 for 0 <= i <= N*, exterior cell included; G(x) >= G_i/D needs F nondecreasing and
     F_0 = 0 (checked in `verify`) and H_i >= D H on the closed cell (proved, G1.12);
   - lambda = 0, so no sign condition; f odd, bounded (constant beyond N*);
   - empty sum / zero variance: conclusion reads -H(0) = G(0) >= 0, i.e. G_0 = -H_0 >= 0, checked. Quadratic test: H_0 <= -tB <= 0.
* Grid argument (l.90, l.189-197): same polygon as mine. The document argues with half-open signed cells for the index
  range (|j-i| > M impossible) and with closed cells for the bounds ("the cell bounds also hold on their closures"): both
  needed, both true. Exterior: "move to the closest endpoint, keep the exterior bound" needs g_ext + g_j >= 0; supplied by G_i >= 0.
  Coincident points: identity 0 <= 0. Integrality of M: M = ceil(2Jc') is an integer and M/J >= 2c', so the tested strip
  contains the needed one; the true cap being smaller than M/(2J) only makes the test stronger than needed.
* H <= 3C (l.106): same pairing argument.
* Caps (l.110-120): (b), (c), (d) identical to my proofs (the document averages over random partitions; so do I).
  (a): the document proves more directly that the three scores u_b, u_{r_1}, u_{r_2} are <= 0 (from r_1 + r_3 - r_2 - 1 <= 0),
  so at most one row wins at -y. Correct; uses T = 1+a+b, r_1 <= 1, r_3 <= r_2 <= r_1, b >= r_2 — not G1.6.
  l.124 "The joint counting bounds are always applied to the actual vector under consideration": this is exactly the
  condition I pre-registered; confirmed in the code (Section 4, row 18).
* d -> 2-d, tau_i, U*, b bound (l.124-148): as derived. l.148 "all peeled intervals have positive upper endpoints": true by the
  structure of rules 1-2 (new intervals [p,i] have i > t >= 0; a bisected weight interval has width >= 3 so its lower half
  [l, floor((l+u)/2)] has upper end >= l+1 >= 1); observed minimum 17 (run tree).
* Exhaustiveness (l.158-163): proof below (Section 4, (a)).
* Section 6 interface (l.150-156; l.419; packet G3.1/G3.2): Section 6.1 (document l.419, read) asserts (9) for c_* <= 3/10,
  s >= 3/10 "with no restriction on the two leaders beyond the ordering"; Section 6.2 (document l.478-486, statement only,
  read 21:32Z) "certifies (9) under 3/10 < c_* <= 347/1000, s >= 7/20" and says the two together cover all c_* <= 347/1000
  for s >= 7/20. zero.cpp guarantees c_* <= 17/50 and s >= sqrt(2/7) > 7/20 with sigma > 0 (v >= 1/4): inside the union.
  Interface consistent as stated; whether the proofs of Section 6 really need no further hypothesis is for the G3 reviewer.
* Cap (a) genuinely needs the identity T = 1+a+b, even for ordered vectors (hand arithmetic, no run): p = (10,10,1,1,1),
  Var X = 0, T = sqrt2|p| = sqrt(406); each row with one minus at r_i has eta.p = 21 and 21^2 = 441 > 406, so three rows
  win at both shifts for y = 0: count 6 > 5. (Here 1+a+b = 21 != T, so this is not a configuration of the problem.)
* Packet versus document: no transcription slip that changes a statement. Minor: (i) packet G1.7 says "rederive each from
  G1.6"; the document does not derive (a) from G1.6 and G1.6 alone is insufficient for (a) (run capsT: count 6); (ii) packet
  G1.9 omits "discard the box if v_hi - sum lo^2 < 0"; (iii) packet G1.11 merges the two Section-6 certificates into one pair
  of hypotheses (harmless); (iv) packet G1.3 does not say the cell bounds must hold on closed cells (the document does).

---------------------------------------------------------------------------------------------------

## 4. Stage 3 — code against text (zero.cpp read in full, lines 1-226, 20:49Z)

### 4.1 Mismatch table (T = document line, C = zero.cpp line)

| # | Item | Text | Code | Verdict |
|---|---|---|---|---|
| 1 | start boxes: v width 16/W over [1/4,10]; d width 16/W over [0,1]; ray | T126 | C217-219: v=[i,i+16], i=64..2544; d=[d,d+16], d=0..240; d=256 -> {512,512} | same (run tree: 2652 roots tile) |
| 2 | thresholds 2W^2 tau_i | T128-140 | C34, C46-48 | same; equal on all 175,441 non-pruned nodes |
| 3 | U* = max{W^-2, v_hi - sum lo^2}; discard if negative | T143-146 | C35, C41, C44-45 | same |
| 4 | b bound, truncation toward zero then +1 | T148 | C36 | same; rounding upward (cap > W b_max); safe |
| 5 | ray: no b bound, cap 1, d_- = 2, min(d-1)^2 = 1 | T124, T128, T148 | C34 (z = W, d = 2W), C36 | same |
| 6 | caps by preceding upper ends; lower end above cap rejected | T148 | C38-43 | same; rejected boxes are empty (393 checked) |
| 7 | sqrt(U*) rounded up by integer square root | T148 | C23-28, C48 | same (ceil; binary search invariant sq(lo) < n <= sq(hi)) |
| 8 | "nonpositive cap only from the b bound"; peeled upper ends positive | T148 | C44 `cap<=0`; nothing asserts upper ends >= 1 | text states an invariant the code does not assert; invariant proved (3b) and observed (min 17): safe |
| 9 | propagation of lower/upper bounds, inconsistent boxes removed | T126 | C182-186 | same |
| 10 | conditional test: v_hi <= 7/2, 10000c^2 <= 1156 v_lo, c = first peeled upper end or unpeeled cap | T150-156 | C189-190 (`a.v.u<=896`, `10000LL*sq(c)<=1156LL*a.v.l*W`) | same; exact integers |
| 11 | order: conditional, direct certificate, then rules 1-2 | T158 | C190-192 | same |
| 12 | rule 1: depth 8, or depth >= 5 and cap < 72/W; largest weighted width, weights doubled, ray ignored; error if width <= 4 | T160 | C192-203 | same; tie-breaking order (v, d, r_1..) text silent: efficiency only |
| 13 | rule 2: halve the cap; closed intervals of width <= 8/W from the original cap down to t (or 0) | T161 | C204-214 | same. The branch "no smaller cap succeeded" (t = 0) is never executed in the run (0 of 16,438 peel nodes): correct by reading, untested by execution |
| 14 | J in {8,16,32}; N* = 6J or 16J; M = ceil(2Jc'); B = ceil(2J^2U*); D = 1e8 | T167-171 | C13, C154-157 | same; relations re-checked on all 161,142 certificate lines (run params) |
| 15 | strict tests (i+1)/J > q and -i/J > q | T173 | C71-80: first = max(0, t/E), end = ceil(-t/E), difference arrays | same. t >= 0: E(i+1) > t <=> i >= floor(t/E); t < 0: all i (C++ truncation gives <= 0, clamped to 0); -Ei > t <=> i < ceil(-t/E). My naive per-cell scorer reproduces the H row of all 82,203 PL leaves |
| 16 | S_+ = upper ends for + signs minus lower ends for - signs; bit 1 = positive | T173 | C66-68 | same |
| 17 | leader index: low bit flips b, high bit flips a; thresholds tau_1..tau_4 | T173 | C52, C71 `P.T[b]` | same (b=1 -> 1+2b, b=2 -> 1+2a, b=3 -> tau_4) |
| 18 | groups and caps 5, 9, 42, 112; min(grouped count, cap) | T110-115, T173 | C53-60, C83-85 | same; `grouped` == table for all m <= 8, masks, leaders (run groups; sizes 4, 5, 28, 84); each mask in at most one group; min taken per cell on the sum of + and - possible wins |
| 19 | H_{N*} = 3CD beyond the window | T173 | C86 | same |
| 20 | quadratic test, nonnegative integer t, all 0 <= i <= N* | T175-181 | C160-170 | same; acceptance loop C168 covers i = 0..N* including H_{N*}; t >= 0 guaranteed (t = -1 skips) |
| 21 | F_0 = 0, F nondecreasing, G_i = iF_i - H_i >= 0 incl. exterior | T183-189 | C94-99 | same |
| 22 | g_j = G_{max(j,-j-1)}; cells clipped to [-N*-1, N*] | T189 | C101, C103 | same |
| 23 | corner tests, cells i <= j <= i+M, endpoints inside [-N*,N*], 0 < y-x <= M | T191-195 | C103-111 | same. Code starts j at max(i,-N*), i.e. omits the pair (-N*-1,-N*-1), which has no endpoint pair x < y: nothing lost. My corner enumeration gives the same total 816,860,953 |
| 24 | only `verify` accepts | T199 | C150, C172 | same |
| 25 | integer sizes | T201 | C11-14 and all products | bounds re-derived: |H_i| <= 7*256*D = 1.8e11; F <= 100D; |G| < 6e12; B(F_y-F_x) <= 4.1e14; (y-x)(g_i+g_j) <= 7.7e14; t(2i^2-B) <= 9.4e16; 32-bit: V <= 655,360, T entries <= 3,145,728, 2W*hi <= 1,048,576. "F <= 100D" is enforced in `candidate` (C121, only decreased, u < 0 rejected), not in `verify`: text silent, safe because `verify` is reachable only through `candidate`. Sanitizer build (-fsanitize=undefined,address) completes with identical output |
| 26 | result counts | T203 | program output | same: 175,834 / 393 / 3,087 / 78,939 / 82,203 / 816,860,953 reproduced |
| 27 | — | text silent | C159 `if(H[0]>=0) continue`; C163 den <= 0 skips the quadratic test; C171 search parameters; C153/C157/C179 `require` | only refuse or skip; safe |
| 28 | accepted without a check | T150, T146-148 | C190 (conditional, 3,087 boxes), C185/C188 (pruned, 393 boxes) | conditional: relies on Section 6 (outside G1). Pruned: each verified empty by my own criteria (run tree) |

UNSAFE mismatches: none. "Code weaker than text": none. "Code stronger": row 4 (cap strictly larger than the real bound), row 14 (M, B rounded up).

### 4.2 Settled questions

(a) Exhaustiveness, by induction on the recursion tree. For a box a (after propagation, which does not change the set: r_i >= r_{i+1}
>= lo_{i+1} and r_i <= r_{i-1} <= hi_{i-1}) let S(a) be the set of configurations (v, d, s_1 >= s_2 >= ... >= 0, finitely many
nonzero, sum s_i^2 = v, s_1 <= min(1, b), b = (v+(d-1)^2/2-1)/2 >= 0) with v in a.v/W, d in a.d/W (d >= 2 on the ray; for
original d in [1,2] the configuration is the transformed one, d' = 2-d), s_i in [lo_i,hi_i]/W for i <= m (zeros pad).
Claim: if cover(a) returns, every configuration of S(a) satisfies (9), given Section 6.
 - propagation finds lo_i > hi_i, or `bounds` returns {}: S(a) is empty (lo_i > running cap >= W min(1, b, earlier hi) is
   impossible; v_hi < sum lo^2 contradicts Var X >= 0; cap <= 0 forces W b_max <= -1, b < 0). No configuration lost.
 - otherwise P.cap/W >= s_{m+1} for every configuration of S(a) (s_{m+1} <= s_m <= hi_m, <= 1, <= b <= b_max < cap_b/W,
   s_{m+1}^2 <= Var X <= U*): run tree re-checks this on every node from the text formulas.
 - conditional branch: c/W >= s_1 (c = hi_1, or P.cap when m = 0), so c_* <= 17/50, s >= sqrt(2/7): (9) by Section 6.
 - prove(a,P,P.cap): X = sum_{i>m} s_i e_i has steps <= P.cap/W, Var X <= U*; certificate valid for all of S(a) (G1.12, (S)).
 - rule 1: S(a) = S(a') ∪ S(a''), halves [l,t], [t,u] closed with shared t (v, d or one weight interval).
 - rule 2: s_{m+1} ranges over [0, P.cap/W]. If a certificate at cap t/W exists it settles {s_{m+1} <= t/W} (then all steps
   of X are <= t/W); children settle s_{m+1} in [p,i]/W, closed intervals tiling [t, P.cap] (shared ends), and in a child
   the remaining steps are <= s_{m+1} <= i/W, which the child's own `bounds` uses. If t = 0 the tiling reaches 0 (padding).
 - depth: m <= 8 enforced; at m = 8 only rule 1 applies; the run terminates, so the tree is finite and the induction closes.
Start: the 2652 roots tile [1/4,10] x ([0,1] ∪ ray); d in [1,2] is carried to [0,1] by G1.8. Ties (s_i = s_{i+1}, b = s_1),
zeros and the values 1 and 1/4, 10 are inside closed boxes. Machine check: run tree (all 175,834 nodes).
(b) Caps: applied only to the four proved groups, always as min(relaxed count, cap) for the actual (or G1.8-transformed)
vector, whose T equals 1+a+b = sqrt2 sqrt(|p|^2+Var X); peeled ranges are in the order r_1 >= r_2 >= ..., b >= r_1, r_1 <= 1
hold for every configuration of a box; on the ray the thresholds are relaxed but the cap is a statement about true wins,
which are <= relaxed possible wins; padded zeros and interval boxes do not matter (the cap holds pointwise for each
configuration and each y). Semantic test (run sem2): 312,593 exact configurations in 80,790 boxes, D*H_true(y) <= H_i always;
with the checker's cap lowered to 3 / 7 / 41 / 111 the same test reports a violation each time (so it has teeth).
(c) Yes: c = a.r[0].u (upper end of the largest step after propagation) or, with nothing peeled, P.cap = min(1, b bound, sqrt(U*)).
(d) Rounding: b bound up; ceilroot up; M up; B up; thresholds, U*, S_+, q exact; first/end exact; midpoint floor with both
halves closed; conditional test exact. No rounding in the unsafe direction.
(e) No 64-bit or 32-bit overflow (row 25).
(f) Only the conditional branch (Section 6) and the pruned boxes (verified empty).

### 4.3 Independent re-verification of the run (own checker src/r4G1a_check.py, written from the text)

 - tree: start boxes tile; every pruned box empty; every cap valid; every bisection/peel covers its parent; every accepted
   leaf carries a certificate at the full cap; every peel node has a smaller-cap certificate (16,438) — all 175,834 nodes.
 - quadratic certificates: ALL 78,939 re-verified with my naive scorer (H_i <= t(2i^2-B), 0 <= i <= N*, t >= 0).
 - piecewise-linear certificates: ALL 82,203 re-verified (my H row == the program's H row; F_0 = 0, monotone, G >= 0, my corner
   tests; 816,860,953 comparisons, the same number the program reports). By m = 0..8: 2289, 3608, 14743, 10158, 13177, 12025,
   9010, 8504, 8689. Quadratic by m: 6, 1219, 2143, 4488, 10510, 11351, 19587, 8196, 21439.
 - (S) at 60,000 random rational points (interior, boundary, exterior) for 400 PL certificates: holds.
 - end-to-end: for 6,648 certificates, 215,779 exact Rademacher laws X (largest allowed steps, variance up to V*, atoms on
   cell boundaries, X = 0): E hbar(X) <= 0 always (maximum exactly 0).
 - mutations: (1) one value of every PL candidate corrupted before `verify`: run aborts ("certificate failure") at once;
   (2) joint caps removed: run aborts (the caps are load-bearing for this search, not for validity); (3) 246,609 corrupted
   variants offered to `verify` without changing the flow: single value F+D: 0 of 82,203 accepted; my verifier and the C++
   `verify` agree on all 7,059 accept/reject decisions of the dumped sample; (4) invalid caps 3/7/41/111 compiled into the
   copy: the copy "passes", my checker rejects its dump at once (node 4976).

---------------------------------------------------------------------------------------------------

## 5. Runs (all logged in logs/runs.jsonl with command, seed, wall time, output hash; $S = scratchpad r4G1a/)

Code: src/r4G1a_blind.py (sha256 1b9a27d9...), src/r4G1a_check.py (7dbbb862...), src/r4G1a_groups.py (6a6b5cfa...),
src/r4G1a_work/zero_inst.cpp (013d8460..., output-only instrumentation; diff against the original in logs/r4G1a_inst_diff.out),
src/r4G1a_work/zero_mut.cpp (79b26a5a..., mutation switches). Binaries built with `c++ -std=c++17 -O3`.
Dumps: $S/dump.txt (sha256 2735088c..., F/H rows of 2,353 PL leaves), $S/dump1.txt (e3df320a..., all PL leaves); tree lines of
both identical (sha256 0fdcec86...). The scratchpad can be cleared; regenerate with `zero_inst <file> 1` (11 s).

| UTC | command | result | output file |
|---|---|---|---|
| 20:39 | `python3 -m src.r4G1a_blind caps 20261221 4000` | max counts 4, 8, 42, 112 <= caps | logs/r4G1a_blind_caps.out |
| 20:40 | `... capsT 7 3000` | only T >= sqrt2|p|: (b),(c),(d) hold; (a) exceeded (6), as predicted | logs/r4G1a_blind_capsT.out |
| 20:40 | `... capsgrid` | exhaustive grids, 65,312 + 21,627 configurations: max 4, 8 | logs/r4G1a_blind_capsgrid.out |
| 20:42 | `... weakT 11 1500` | every cap fails when T is lowered | logs/r4G1a_blind_weakT.out |
| 20:42 | `... h3c 5 400` | H <= 3C (max = 3C); Pr = E N/(4C); TARGET <=> E H <= 0 | logs/r4G1a_blind_h3c.out |
| 20:42 | `... tau 3 20000` | exit 1: bug in MY box generator (truncation instead of ceil) | overwritten |
| 20:42 | `... prinS 9 1500` | (F) exact; (S) holds, also non-monotone f; fails if V* < Var X | logs/r4G1a_blind_prinS.out |
| 20:42 | `... grid 13 400` | exit 1: bug in MY harness (demanded every adjacent constant at boundary points) | overwritten |
| 20:43 | `... tau 3 20000`, `... grid 13 3000` (fixed harness) | all hold | logs/r4G1a_blind_tau.out, _grid.out |
| 20:49 | `$S/zero_inst $S/dump.txt 41` | same counts as the document | logs/r4G1a_inst_run.out |
| 20:53 | `python3 -m src.r4G1a_check tree $S/dump.txt` | TREE OK | logs/r4G1a_tree.out |
| 20:54 | `... quad $S/dump.txt 1` | 78,939 of 78,939 | logs/r4G1a_quad.out |
| 20:54 | `... lin $S/dump.txt`; `... pts $S/dump.txt 5 400` | 2,353 PL; 60,000 points | logs/r4G1a_lin.out, _pts.out |
| 20:55 | `... sem $S/dump.txt 77 12` | 13,817 boxes, 53,212 configurations | logs/r4G1a_sem.out |
| 20:57 | `$S/zero_orig` (unmodified zero.cpp) | counts as in document, 16 s | logs/r4G1a_orig.out |
| 20:57-20:59 | `$S/zero_mut ... 0|3|1|4|5`, `... mut`, `... quad dump_mut5 7` | see 4.3 mutations | logs/r4G1a_mut*.out |
| 20:59-21:00 | `R4G1A_CAPS=3:3|4:7|6:41|8:111|3:4|4:8 ... sem` | violations for 3, 7, 41, 111; none for 4, 8 (true maxima) | logs/r4G1a_semmut_*.out |
| 21:02 | `$S/zero_ubsan` (original, UBSan+ASan) | clean, identical output | logs/r4G1a_ubsan.out |
| 21:13-21:14 | `... e2e $S/dump.txt 3 400`, `... e2e $S/dump.txt 4 25` | 605 and 6,648 certificates | logs/r4G1a_e2e.out (second run) |
| 21:15 | `... sem $S/dump.txt 99 2` | 80,790 boxes, 312,593 configurations | logs/r4G1a_sem2.out |
| 21:18 | `... lin $S/dump4.txt` | 20,819 PL | logs/r4G1a_lin4.out |
| 21:19 | `$S/zero_inst $S/dump1.txt 1`; `... params $S/dump1.txt` | 161,142 certificate lines | logs/r4G1a_inst_run1.out, _params.out |
| 21:20 | `python3 -m src.r4G1a_groups` | grouped == table | logs/r4G1a_groups.out |
| 21:23, 21:27 | `... linall $S/dump1.txt 2 0`, `... 2 1` | 41,025 + 41,178 = 82,203 PL; 816,860,953 corners | logs/r4G1a_linall_0.out, _1.out |

Not in runs.jsonl: (i) a first version of `e2e` (Fractions) ran about 10 minutes and was killed by me; the kill pattern also
matched the logger, so no record exists; (ii) the generation of $S/dump4.txt was started without the logger (superseded by
the logged dump1 run; identical tree lines).

---------------------------------------------------------------------------------------------------

## 6. What I did NOT check

 - Section 6 (conditional certificates) beyond its statement: 3,087 boxes of the n = 0 proof rest on it.
 - H1 (reduction (9), C-0013) and H2 (Theorem 3, used for v >= 10); Sections 4, 5, 7; circularity (G3.3).
 - `candidate` (search heuristic) beyond overflow and array bounds: it is not evidence; `verify` is.
 - The code path "no smaller cap succeeded" (t = 0) and the failure path `require(w>4)`: never executed in the run.
 - Semantic and end-to-end tests are samples (80,790 of 161,142 certificates; 6,648 of 161,142), on rational grids.
 - Compiler, CPU and the Python/numpy runtime are trusted.
 - My checker treats the dump (tree + t / F values) as a certificate and verifies coverage and every leaf from the text
   formulas, so the n = 0 conclusion does not depend on the instrumented copy being faithful to zero.cpp. The separate
   statement "zero.cpp itself performs exactly these checks" rests on my line-by-line reading (Section 4.1), on the
   output-only diff (logs/r4G1a_inst_diff.out) and on identical counters; I did not write a second implementation of the
   search (`cover`/`candidate`), which is not needed for validity.
 - logs/uncovered.md, logs/hints_seen.md, claims/claims.jsonl: not touched (outside my file list). No parameter region of
   [1/4,10] x ([0,1] ∪ ray) is uncovered; the only open dependency is Section 6 on the 3,087 conditional boxes.
 - No formal (proof-assistant) verification.

---------------------------------------------------------------------------------------------------

## 1. Verdict for group G1

No disputed step. first_disputed_step: none (null).
Every statement G1.1-G1.12 was rederived; the code tests exactly the inequalities the text states; no UNSAFE mismatch.
The n = 0 conclusion is CONDITIONAL on Section 6 (interface verified, content not) and, for v >= 10, on H2.
Remarks that are not disputes: caps 5 and 9 are valid but not tight (true maxima 4 and 8); cap (a) rests on T = 1+a+b and
the ordering, not on G1.6; "f nondecreasing" is not needed for (S) itself; the t = 0 branch of rule 2 is dead in this run.

## 2. Per-statement table

| id | status | reason |
|---|---|---|
| G1.1 (F) | PROVED-BLIND | conditioning on one sign; exact on 1,500 random instances |
| G1.2 (S) | PROVED-BLIND | needs steps <= c, Var X <= V*, V* > 0, G >= 0; monotonicity and boundedness of f not needed for the conclusion; every hypothesis supplied at the use in 3.3 |
| G1.3 grid | PROVED-BLIND | affine on cell pairs; integer M gives lattice vertices; needs closed-cell bounds and g >= 0 for the rays |
| G1.4 | PROVED-BLIND | Chebyshev, thresholds >= 1 |
| G1.5 | PROVED-BLIND | (i), (ii) by symmetry; (iii) pairing eta at y with -eta at -y, needs T >= 0 |
| G1.6 | PROVED-BLIND | Cauchy-Schwarz |
| G1.7 caps | PROVED-BLIND | (b),(c),(d): only T >= sqrt2|p|, y >= 0; (a): T = 1+a+b, r_1 <= 1, r_3 <= r_2 <= r_1, b >= r_2. All fail if T is lowered; usable only as min(relaxed count, cap) for the true vector |
| G1.8 | PROVED-BLIND | d and 2-d solve the same identity; t_3, t_4 decrease; ray bounds monotone in d |
| G1.9 | PROVED-BLIND | each tau_i, U*, b bound, step bound derived; 20,000 exact box tests |
| G1.10 | VERIFIED-AFTER-READING | induction in 4.2(a); all 175,834 nodes machine-checked |
| G1.11 | PROVED-BLIND (arithmetic), VERIFIED-AFTER-READING (code's c, Section-6 statement) | c bounds the largest step of the whole residual; Section 6 content NOT-CHECKED |
| G1.12 | PROVED-BLIND (statements), VERIFIED-AFTER-READING (code, sizes) | cell bounds, both tests, scaling B(F_y-F_x) <= (y-x)(g_i+g_j); all 161,142 certificates re-verified |

---------------------------------------------------------------------------------------------------

## 7. Draft claims.jsonl records (NOT written to claims/claims.jsonl; ids to be assigned by the director)

{"id": "DRAFT-R4G1-caps", "statement": "For p = (a,b,r_1..r_m), real T, y >= 0 and a set G of sign rows let count(y) = #{eta in G: eta.p - T + y > 0} + #{eta in G: eta.p - T - y > 0}. (b) m=4, G = rows with a single minus among (a,b,r_1,r_2) or minuses exactly at (r_3,r_4): count <= 9. (c) m=6, G = rows with exactly two minuses among the 8 positions: count <= 42. (d) m=8, G = rows with a positive and exactly three minuses among the other nine: count <= 112. (a) m=3, G = rows with a positive and exactly one minus among (b,r_1,r_2,r_3): count <= 5.", "assumptions": "(b),(c),(d): T >= sqrt2*|p| only (p any real vector). (a): T = 1+a+b exactly, 1 >= r_1 >= r_2 >= r_3, b >= r_2.", "boundaries": "Strict wins; y = 0 counts both copies; ties and zeros allowed. False if T is replaced by a smaller number (explicit rational examples in logs/r4G1a_blind_weakT.out). (c),(d) are attained; true maxima for (a),(b) under the n=0 constraints are 4 and 8.", "status": "CHECKED", "author": "external (memos/external_round4.md l.108-120)", "reviewer": "R4-G1a", "dependencies": [], "first_disputed_step": null, "provenance": "memos/audit_r4_G1a.md section 3 (blind proofs); python3 -m src.r4G1a_blind caps 20261221 4000 (output sha256 d70a485c7a2a...), capsgrid (db371502dd88...), weakT 11 1500 (00bbee6ce215...)", "next_test": "hill-climb on real p for (b),(c),(d) with T = sqrt2|p| exactly (squared comparisons)", "created": "2026-12-21", "updated": "2026-12-21"}

{"id": "DRAFT-R4G1-S-grid", "statement": "(S): X = sum w_i e_i with 0 < w_i <= c, Var X <= V*, V* > 0; G(x) = x f(x) + J(x) >= 0 for all x; 2V*[f(y)-f(x)] <= (y-x)[G(x)+G(y)] for 0 < y-x <= 2c. Then E J(X-l) >= l E f(X-l) for every real l (also for the empty sum). Grid form: f piecewise linear on mesh 1/J, constant outside [-N/J, N/J], G >= g_i >= 0 on each closed cell and on the two exterior rays, M integer with M/J >= 2c: the corner tests at lattice endpoints of cell pairs i <= j <= i+M with 0 < y-x <= M mesh steps (exterior cells indexed -N-1 and N, corner clipped to the window) imply the displayed inequality for all real x < y <= x+2c.", "assumptions": "finitely many steps; f, J finite on the support. Monotonicity of f is not needed for (S) (only for the cell bound x f(x) >= (i/J) f(i/J)).", "boundaries": "Fails if V* < Var X (example f(x)=x, G=V*=1/2, X=+-1). Corner tests do not suffice if M is not an integer.", "status": "CHECKED", "author": "external (memos/external_round4.md l.67-90, l.183-197)", "reviewer": "R4-G1a", "dependencies": [], "first_disputed_step": null, "provenance": "memos/audit_r4_G1a.md section 3; python3 -m src.r4G1a_blind prinS 9 1500 (17adcc630b6a...), grid 13 3000 (7944e26eb693...); python3 -m src.r4G1a_check pts <dump> 5 400 (85f7c5a68b80...)", "next_test": "none planned", "created": "2026-12-21", "updated": "2026-12-21"}

{"id": "DRAFT-R4G1-n0", "statement": "Unit vectors a_1 >= a_2 >= ... >= 0 with h = sqrt2 - a_1 - a_2 > 0 and every a_i <= h for i >= 3 (n = 0), v = h^-2 sum_{i>=3} a_i^2 <= 10: inequality (9) holds, hence Pr(sum a_i e_i > sqrt2) <= 1/8 (strict event).", "assumptions": "H1 (C-0013). Section 6 of memos/external_round4.md for the 3,087 boxes where zero.cpp invokes it (c_* <= 17/50, s >= sqrt(2/7)); NOT reviewed here. For v > 10 the document uses H2 (C-0062).", "boundaries": "All real coefficients, ties, zeros, a_i = h, v in [0,10], every d = (a_1-a_2)/h >= 0 (d in [1,2] by reflection, d >= 2 by the ray box). Computer-assisted: 175,834 boxes; all 78,939 quadratic and 82,203 piecewise-linear certificates re-verified by an independent exact checker; tree coverage machine-checked. Not covered: n >= 1 (other sections).", "status": "CONDITIONAL", "author": "external (memos/external_round4.md sections 2-3, src/ext_round4/zero.cpp sha256 fd4f3f05...)", "reviewer": "R4-G1a", "dependencies": ["C-0013", "DRAFT-R4G1-caps", "DRAFT-R4G1-S-grid", "Section 6 record of the G3 reviewer"], "first_disputed_step": null, "provenance": "memos/audit_r4_G1a.md; python3 -m src.r4G1a_check tree (d7f371b84d45...), quad (17f82b123609...), linall 2 0 (0fb67371b35d...), linall 2 1 (6d277dbd41c3...), sem 99 2 (c3633921a01c...), e2e 4 25 (cdf35f96aae0...); original zero.cpp output sha256 3970fea82b8f...", "next_test": "G3 review of Section 6 on c_* <= 17/50, s >= sqrt(2/7); second independent implementation of the recursion itself", "created": "2026-12-21", "updated": "2026-12-21"}
