# Audit R4-G2b: external_round4 Section 4 (n = 1) and Section 5 (n = 2)

Auditor R4-G2b (model: Fable 5.2). Independent of the other G2 reviewer; no other memos/audit_r4_* or src/r4G* read. HINTS.md not opened.
Started 2026-12-21 20:33Z. Sections 1-2 and 4-7 are filled in at the end; section 3 (blind) was written first.

(SECTIONS 1, 2 BELOW ARE PLACEHOLDERS UNTIL THE FINAL PASS - see the end of file for status while in progress.)

## 3. Blind proofs (Stage 1; written 20:34Z-..., before opening the document or the scripts)

Only memos/packet_round4.md sections 0 and G2 were read. Notation of the packet.

### Setting checks
- h = sqrt2 - a_1 - a_2 >= 0 by Cauchy-Schwarz, with h = 0 only for a_1 = a_2 = 1/sqrt2 and R = 0 (n = 0). So n in {1,2} forces h > 0 and scaling is legitimate.
- From (1+a+b)^2 = 2(a^2+b^2+U): 2U = 1 + 2a + 2b - d^2, hence 1+2b = U + (d-1)^2/2, 1+2a = U + (d+1)^2/2, 1+2a+2b = 2U + d^2. Rederived.

### G2.1 (PROVED-BLIND)
R/h = c e + Y, Y symmetric and independent of e. Pr(|ce+Y| <= 1) = (1/2)[Pr(|Y+c|<=1) + Pr(|Y-c|<=1)] = Pr(|Y-c| <= 1) = Pr(l <= Y <= l+2) (closed), using Y =d -Y.
Pr(|ce+Y| > t) = Pr(|Y+c| > t) = Pr(Y > t-c) + Pr(Y < -t-c) = Pr(Y > t-c) + Pr(Y > t+c) (disjoint events because t > 0; strict). Sum over i = 2,3,4. Exact equivalence, no weakening.

### G2.2 (PROVED-BLIND)
In z = Y - l the six cutoffs are t_i - 2c + 1 and t_i + 1 = (t_i - 2c + 1) + 2c.
- A: t_2 - 2c + 1 = 2 + 2(b - c) >= 2; and = (c-1)^2 + v + (d-1)^2/2 >= v.
- B: t_3 >= t_2 gives >= 2; and t_3 - 2c + 1 = (c-1)^2 + v + (d+1)^2/2 >= v + 1/2 (d >= 0).
- C: t_4 - 2c + 1 = (t_3 - 2c + 1) + 2b >= B + 2b >= B + 2; and = 2v + 1 + 2c(c-1) + d^2 >= 2v + 1.
- "+c" cutoffs exceed the "-c" ones by exactly 2c > 2.
Direction: every true cutoff is >= the corresponding entry of T, so 1{z > true} <= 1{z > entry}; the subtracted sum only grows. E H(z) >= 0 => G2.1. Safe for every admissible parameter, including b = c, d = 0, c -> 1+.
v <= 10: Y consists exactly of the coefficients a_i <= h (i >= 3), so Var Y is the v of H2 (weights equal to h, i.e. steps equal to 1, are "small" in both). v >= 10 is H2's case. OK.

### G2.3 (PROVED-BLIND; minimal hypotheses)
X = sum u_i e_i, 0 <= u_i <= R/N. For each i with u_i > 0 write X = X_i' + u_i e_i, s = X_i' - u_i - lambda, t = X_i' + u_i - lambda (t - s = 2u_i in (0, 2R/N]):
E[e_i f(y)] = (1/2) E[f(t) - f(s)] <= (u_i/2) E[g(s) + g(t)] = u_i E g(y).
So E[X f(y)] <= (sum u_i^2) E g(y) <= (V/N^2) E g(y)   (needs g >= 0 only because Var X <= V/N^2 is an inequality).
Hypothesis 1 integrated: E[y f(y)] + E J(y) >= (V/N^2) E g(y) >= E[X f(y)] = E[y f(y)] + lambda E f(y). Hence E J(y) >= lambda E f(y) >= 0 (needs lambda >= 0, f >= 0).
Needed: f >= 0, g >= 0, V >= 0 (if X is empty), finite support (so no integrability issue). NOT needed: monotonicity of f, continuity, boundedness of J beyond finiteness. Empty sum: y = -lambda, hypothesis 1 gives J(-lambda) >= lambda f(-lambda) + (V/N^2) g >= lambda f(-lambda). OK.
Only the pairs (s,t) with t - s = 2u_i for an actual step are used; zero steps contribute nothing.

### G2.4 (PROVED-BLIND)
T_0/N <= T(v) entrywise for v >= a_0/N (each of max(2,v), max(2,v+1/2), max(B+2, 2v+1) is nondecreasing in v). Lower cutoffs = larger subtracted indicators = safe.
r = 0: X = Y, y = z, lambda = l > 0, steps <= w <= R/N, Var X = v <= b_0/N = V/N^2. J has the same closed window [0,2] and lower cutoffs: J <= H pointwise.
r > 0: pick one step equal to w (any one if not unique), X = rest; steps of X <= w <= R/N; Var X = v - w^2 <= b_0/N - r^2/N^2 = V/N^2 (uses w >= r/N >= 0); lambda = l + (R/N - w) >= l > 0.
z = y + R/N - w + w e, so z_+ = y + R/N, z_- = y + R/N - 2w, and 2E[H(z)|X] = H(z_+) + H(z_-).
Windows in y: W_+ = [-R/N, 2 - R/N], W_- = [2w - R/N, 2 + 2w - R/N]. Since w <= 1 they overlap; 1_{W_+} + 1_{W_-} = 1_{union} + 1_{intersection},
 union = [-R/N, 2 + 2w - R/N] contains [-R/N, 2 + (2r-R)/N] (w >= r/N); intersection = [2w - R/N, 2 - R/N] contains [R/N, 2 - R/N] (w <= R/N). Closed on both sides, so every endpoint of J's windows is inside.
Cutoffs: 1{z_+ > t} = 1{Ny > Nt - R} <= 1{Ny > q - R}; 1{z_- > t} = 1{Ny > Nt - R + 2Nw} <= 1{Ny > q - R + 2r}  (t >= q/N, w >= r/N). Strict on both sides.
Hence J(y) <= 2E[H(z)|X] for EVERY real y and EVERY w in [r/N, R/N] (w enters only through monotone one-sided bounds), and E H(z) >= (1/2) E J(y).
Edge cases: Y empty => (v,w) = (0,0) lies only in r = 0 rows; then y = -l < 0, J = H = 0. Y with one step and r > 0: X empty, covered by G2.3 with the empty sum. V = 0: X = 0 a.s.; then hypothesis 1 with G >= 0 gives J(-lambda) >= lambda f(-lambda) >= 0 directly (g is not needed), so division by V must not be executed by the code but the conclusion is fine.
Integrality remark (to check in code): the cutoffs q must be integers for the cell count in G2.5; B_0 = max(2N, a_0 + N/2) needs N even.

### G2.5 (PROVED-BLIND, with an explicit list of what the code must check)
Cell i = {i <= Ny < i+1}, -L <= i < M.
(a) D_i <= J on cell i: first window: i >= -L and i + 1 <= 2N + 2r - L; second: R <= i, i + 1 <= 2N - R; cutoffs: sup over the cell of #{q < Ny} = #{q <= i} for INTEGER q.
(b) y f(y) >= min(iF_i, iF_{i+1})/(NS) on cell i: for i >= 0 use y >= i/N, f >= F_i/S; for i <= -1, y < 0 and f <= F_{i+1}/S. Needs F nondecreasing, F >= 0.
(c) left exterior Ny < -L: f = 0 (needs F_{-L} = 0), J = 0 (smallest cutoff >= 2N - R > -L), so g = 0 = G_{-L-1} is admissible. Right exterior Ny >= M: y f >= M F_M/(NS), J >= -|T|: G_M. Valid whether or not all cutoffs are below M.
(d) Hypothesis 2: on the product of two cells the defect (t-s)(g_i+g_j) - 2(f(t)-f(s)) is affine; the admissible set {0 < N(t-s) <= 2R} cut out of a unit lattice square is a polygon with lattice vertices (lines t-s = const through integers pass through corners). So it suffices to test all corners (p,q), p in {i,i+1}, q in {j,j+1}, 0 < q-p <= 2R, for all cell pairs i <= j <= i+2R, INCLUDING the two exterior cells with F extended constantly (F_{-L-1} := 0, F_{M+1} := F_M); unbounded exterior cells reduce to the adjacent unit cell because g >= 0.
Required of the code: all G_i >= 0 (g >= 0), F >= 0 nondecreasing, F_{-L} = 0, corner range covering exterior cells, integer cutoffs, V > 0 (or a separate remark for V = 0).

### G2.6 (PROVED-BLIND)
c_1 e_1 + c_2 e_2 takes the values L, x, -x, -L with probability 1/4 each (x = 0 counted twice). LHS of (9) = (1/4)(2P_L + 2P_x). For each t > 0: Pr(|Y+z| > t) = Q(t-z) + Q(t+z); summing over the multiset {L,x,-x,-L} (symmetric) gives 2 sum_z Q(t - z). So (9) <=> P_x + P_L >= sum_{i} sum_{z} Q(t_i - z). Exact.
v = 0: Y = 0, every cutoff t_i - z >= t_2 - L = 1 + 2b - c_1 - c_2 >= 1 > 0, RHS = 0.
Note: packet's "U = v + Delta" is Var(R)/h^2 - L (a redefinition relative to section 0, consistent with t_2 = L + U + (d-1)^2/2).

### G2.7 (PARTLY PROVED-BLIND: Keller-Klein route proved; TARGET-induction route NOT rederived on the full range)
May assume v > 0 (else G2.6).
P_x >= 1/2:
 - Keller-Klein route: P_x = Pr(|Y - x| <= 1) = Pr(|Y + x e'| <= 1) for an independent sign e' (symmetry of Y). Y + x e' is a Rademacher sum of variance s^2 = v + x^2 in (0,1], so Pr(|.| <= 1) >= Pr(|.| <= s) >= 1/2 by Tomaszewski's bound (Keller-Klein Thm 1.2). Complete, given that theorem.
 - TARGET route (my best attempt): TARGET for the unit vector (p, p, sY) reads (1/2)Pr(|sY - 2p| <= sqrt2) + (1/2)Pr(|sY| <= sqrt2) >= 3/4, hence Pr(|Y - 2p/s| <= sqrt2/s) >= 1/2. Choosing 2p/s = x needs s^2 (v + x^2/2) = 1, and sqrt2/s <= 1 iff 2v + x^2 <= 1. TARGET for (x, Y)/norm gives P_x >= 3/4 iff v + x^2 <= 1/2. I can NOT derive P_x >= 1/2 from TARGET for shorter sums on 2v + x^2 > 1 >= v + x^2 (at x = 0, v = 1 the claim IS Tomaszewski's theorem). First step I cannot rederive blind; to be compared with the document in Stage 2.
 - Well-foundedness of whatever induction is used: the auxiliary vector has (#steps of Y) + 1 or + 2 nonzero coefficients versus (#steps of Y) + 4 for the original, strictly fewer; so strong induction on the number of nonzero coefficients is well-founded PROVIDED every other ingredient (H1, H2, the n = 0 part, Section 6) uses TARGET only for strictly shorter vectors or not at all. That is outside G2.
Cutoffs (v <= 1 here): t_2 - L = 1 + 2b - L >= 1; t_3 - L = v + Delta + (d+1)^2/2 >= v + 1/2 >= sqrt(2v) (AM-GM) and >= 1; the other ten are > 3 (each contains 1 + b + c_2 or more); five (t_2+L, t_3+L, t_4+L, t_4+x, t_4-x) are > 5.
So s_1 >= 1 >= sqrt v; s_2 >= min(t_3 - L, 3) >= sqrt(2v); s_3..s_9 >= 3 >= sqrt(9v); s_8..s_12 >= 5 > sqrt 12 >= sqrt(12 v).
sum_j Q(s_j) <= sum_j Pr(Y > sqrt(jv)) = (1/2) E #{j >= 1 : j < Y^2/v} <= (1/2) E[Y^2/v] = 1/2 <= P_x. With P_L >= 0 this is G2.6.

### G2.8 (PROVED-BLIND)
c_2 = 1 + r, c_1 = 1 + r + x: Delta = c_1(c_1-1) + c_2(c_2-1) = (r+x) + (r+x)^2 + r + r^2 = x + x^2 + 2r(1+x+r).
U - (L-1) = v + c_1^2 + c_2^2 - 2c_1 - 2c_2 + 1 = v - 1 + (c_1-1)^2 + (c_2-1)^2 >= v - 1 + x^2 >= 0.
t_2 - L = U + (d-1)^2/2 >= U >= L - 1.
U >= v + x + x^2 >= x + max(v, 1) (using v + x^2 >= 1).
Absorption: if t_2 - L >= L + 1 trivial. Otherwise (t_2 - L, L+1] is inside the closed [L-1, L+1], so Q(t_2 - L) = Pr(t_2 - L < Y <= L+1) + Q(L+1) <= P_L + Q(L+1). Atoms at L-1, L+1, t_2 - L all handled (closed window, strict tails).

### G2.9 (PROVED-BLIND; explicit matching)
Cutoffs for Y - x (subtract x), with U >= x + w, L - x = 2c_2 > 2, L + x = 2c_1 > 2, d >= 0:
 1. max(t_2 - L, L+1) - x >= max(U - x, 2c_2 + 1) >= max(w, 3)          -> max(3,w)
 2. t_3 - L - x = U - x + (d+1)^2/2 >= w + 1/2                             -> w + 1/2
 3. t_2 - 2x >= (L - x) + (U - x) > w + 2                                   -> w + 2
 4. t_2 >= L + U >= 2c_1 + w > w + 2                                         -> w + 2
 5. t_3 - 2x > w + 5/2                                                       -> w + 5/2
 6. t_3 > w + 5/2                                                            -> w + 5/2
 7. t_4 - L - x = (L - x) + 2U + d^2 >= 2c_2 + 2x + 2w > 2w + 2             -> 2w + 2
 8. t_2 + L - x >= (L + U) + (L - x) >= 2c_1 + 2c_2 + w > w + 4             -> w + 4
 9. t_3 + L - x > w + 9/2                                                    -> w + 9/2
10. t_4 - 2x = 2L + 2U + d^2 - 2x >= 2L + 2w > 2w + 4                        -> 2w + 4
11. t_4 >= 2L + 2x + 2w > 2w + 4                                             -> 2w + 4
12. t_4 + L - x >= 3L + x + 2w > 2w + 6                                      -> 2w + 6
Bijective; every bound holds for all admissible (c_1, c_2, d, v) with v + x^2 >= 1 (the only place the regime is used is U - x >= w). No entry is too large; the tightest are entries 1 and 2 as c_2 -> 1+, d -> 0.
E #{cutoffs < Y - x} <= E N_w(Y - x), so E N_w(Y-x) <= P_x suffices. w = max(1,v) in [1,10) by H2.

### G2.10 (PROVED-BLIND, with an explicit list of what the code must check)
(S2) => for Y nonempty with steps u_i in (0,1], Var Y = v <= u/8, x >= 0, Phi(t) := t g(t) + H_l(t):
E[e_i g(Y-x)] = (1/2)E[g(z) - g(y)] with z - y = 2u_i <= 2, so by (S2) <= (u_i/(u/8)) E Phi(Y - x); summing, E[Y g(Y-x)] <= (v/(u/8)) E Phi(Y-x).
g nondecreasing makes the LHS of (S2) >= 0, so Phi(z) + Phi(y) >= 0 for all admissible pairs and E Phi(Y-x) >= 0; hence E[Y g] <= E Phi = E[(Y-x) g] + E H_l, i.e. E H_l(Y-x) >= x E g(Y-x) >= 0.
S(.) is entrywise nondecreasing, so for w >= l/8: N_w <= N_{l/8} and E N_w(Y-x) <= P_x. Variance side uses v <= w <= u/8; cutoff side uses w >= l/8. Both safe.
Cells: for t in [i/J,(i+1)/J): t g(t) >= i G_i/(JB) (i >= 0) or i G_{i+1}/(JB) (i < 0), needs g >= 0 nondecreasing; window: -J <= i < J; sup of N_{l/8} over the cell = #{s : Js < i+1} (correct for non-lattice s too).
Left exterior: Phi = t g(-1), so A_{-J-1} = 0 is valid IFF G_{-J} = 0 (if g(-1) > 0, (S2) itself fails far left). Right exterior: Phi >= 10 g(10) - 12 = A_M/(JB), valid when G_M >= 0; "10 g(10) >= 12" (A_M >= 0) is then implied by any corner test with b > a, G_b = G_a on (M, M) and is necessary only when all cutoffs are < 10.
Corner test: defect affine on cell products, admissible set has lattice vertices, test at corners a in {i,i+1}, b in {j,j+1}, 0 < b - a <= 2J: (u/8)(G_b - G_a)/B <= ((b-a)/J)(A_i + A_j)/(2JB) <=> u J^2 (G_b - G_a) <= 4(b-a)(A_i + A_j). Must include exterior cells with G extended constantly.
Required of the code: rows cover [1,10]; G >= 0 nondecreasing; G_{-J} = 0; B > 0; S(l/8) as above; A_i as above; corner range.

### Blind falsification runs (src/r4G2b_blind.py, exact integers; all logged in logs/runs.jsonl; finished 20:43:43Z)
- dom1 (G2.2): 2,000,000 admissible rational (c,d,v), 12,000,000 comparisons, 0 violations; equality attained for A (193,290 times) and B (81,785 times) (b = c resp. b = c, d = 0), so A and B are sharp and cannot be raised; C and the "+2" entries have slack -> 0+ as c -> 1+.
- dom2 (G2.7/8/9): 2,000,000 admissible rational (c_1,c_2,d,v); 1,760,095 in v+x^2 >= 1 (417,235 with v+x^2 = 1 exactly), 541,691 in 0 < v+x^2 <= 1; 0 violations of any matched S(w) entry, of sorted domination, of s_j^2 >= j v; min slack of every S(w) entry -> 0+ (never 0: all twelve bounds are strict because c_2 > 1), min s_1^2/v = 1.000002, min s_2^2/(2v) = 1.000004.
- jwin (G2.4): 20,000 random rows x (v,w) incl. endpoints, 10,631,028 pointwise comparisons on the 1/(4N) grid: J <= H (r=0), J <= H(z_+)+H(z_-) (r>0); 0 violations.
- absorb (G2.8): 200,000 random integer-weight Y with atoms on L-1, L+1, t_2-L; 0 violations.
- cheb (G2.7): 20,000 random Y: max sum_{j<=12} Pr(Y > sqrt(jv)) = 0.40625 <= 1/2; 27,431 (Y,x) instances with v+x^2 <= 1: min P_x = 1/2 (attained, e.g. one step 5/12 ... no: Y = single step, x chosen so that one atom leaves the window), never below. NUMERICAL only for P_x.
Keller-Klein wording confirmed: arXiv:2006.16834v4 (3 Aug 2021), page 2, Theorem 1.2: "Let X = sum a_i x_i, where sum a_i^2 = 1 and {x_i} are independent and uniformly distributed in {-1,1}. Then Pr[|X| <= 1] >= 1/2." (closed event). Read 2026-12-21 20:41Z from https://arxiv.org/pdf/2006.16834v4 (pages 1-2).

**Stage 1 closed 2026-12-21 20:45Z. The document and the scripts were not opened before this line was written.**

## Stage 2 notes (document lines 1-90, 205-413)

