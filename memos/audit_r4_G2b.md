# Audit R4-G2b: external_round4 Section 4 (n = 1) and Section 5 (n = 2)

Auditor R4-G2b (model: Fable 5.2). Independent of the other G2 reviewer; no other memos/audit_r4_* or src/r4G* read. HINTS.md not opened.
Started 2026-12-21 20:33Z; Stage 1 closed 20:45Z; memo completed 21:28Z (deadline 23:45Z). Section 3 (blind) was written first and is unchanged except for one garbled parenthesis in its run summary (marked).
Audited files: memos/external_round4.md sha256 d9c7b6da...bcf6b9 (lines 1-90, 205-413); src/ext_round4/one.py sha256 ec02d1e0...f8f6ab; src/ext_round4/two.py sha256 d77f7b46...1a8c.

## 1. Verdict for group G2

**No disputed step.** `first_disputed_step: null`.

- Every statement G2.1-G2.10 was rederived; nine of ten completely before opening the document. The one item I could not rederive blind was the *alternative* route to P_x >= 1/2 in G2.7 ("TARGET for a shorter sum"): my blind attempts gave it only on 2v + x^2 <= 1. After reading (document lines 321-331) the argument is correct: add one sign of size s = sqrt(v + x^2); then Pr(W + s e' > 2s) = (1/2)Pr(W > s) + (1/2)Pr(W > 3s) >= (1/2)Pr(W > s), and TARGET for W + s e' (norm sqrt2 s, at least two fewer nonzero coefficients than the original vector) gives Pr(W > s) <= 1/4, so Pr(|W| <= s) >= 1/2. The Keller-Klein route (proved blind) needs no induction.
- The code checks exactly the inequalities of the text. UNSAFE mismatches: **none**. Every item the text assumes silently (V > 0, even N / integer cutoffs, B > 0, g(-1) = 0, 10 g(10) >= 12, monotonicity, start at zero) is enforced by the scripts.
- Both counts reproduced by my own verifier written from the text on tables parsed (not executed) from the scripts: 84 rows / 1,034,734 comparisons; 16 rows / 28,800 comparisons.
- What the G2 conclusion rests on (outside G2): H1 (C-0013), H2 (C-0062), and for n = 2, 0 < v + x^2 <= 1 EITHER Keller-Klein Theorem 1.2 OR the strong induction on the number of nonzero coefficients. The induction is well-founded inside G2 (Section 4 never uses it; Section 5 uses it once, for a vector with >= 2 fewer nonzero coefficients); that no other part of the proof (H2, Sections 3 and 6) uses TARGET for a vector that is not strictly shorter is G1/G3's remit and was not checked here.

Non-disputes worth recording (wording only, no effect on correctness):
1. Line 321 "two fewer coefficients": three fewer when x = 0. Harmless.
2. U is overloaded: Var of the whole rescaled residual in Sections 2/4 (line 56, 207), but v + Delta = that minus L in Section 5 (line 300). The formulas for t_i are restated with "+L" (line 306), so nothing breaks. The packet inherits this.
3. Line 220 "exceed these by at least 2c >= 2": exactly 2c > 2.
4. Line 282 divides by V; V > 0 is not stated in the text but is required by one.py line 29.
5. Sections 4 and 5 treat exterior cells differently (Section 4: endpoints restricted to [-L, M], line 290; Section 5: G extended constantly and corners -J-1, M+1 also tested, line 411). Both are sufficient; the scripts follow their own section.
Packet transcription slips: none found.

## 2. Per-statement table

| id | document lines | status | note |
|---|---|---|---|
| G2.1 | 207-214 | PROVED-BLIND | exact identity; e2e: slack of (9) == slack of G2.1 on 15,397 n=1 vectors |
| G2.2 | 214-227 | PROVED-BLIND | A, B attained with equality (b = c; b = c, d = 0); C and "+2" entries strict; v <= 10 by H2 with the same definition of "small" |
| G2.3 | 229-246 | PROVED-BLIND | needs f >= 0, g >= 0, lambda >= 0, Var X <= V/N^2, steps <= R/N; f need NOT be monotone; empty sum fine |
| G2.4 | 248-270 | PROVED-BLIND | J <= 2E[H|X] for all real y, all w in [r/N, R/N]; repeated largest step, empty Y, one-step Y covered |
| G2.5 | 272-290 | PROVED-BLIND | cell bounds exact (D_i = inf J on every cell); corner set of the text is sufficient incl. exterior rays |
| G2.6 | 296-317 | PROVED-BLIND | multiplicity at x = 0 fine; v = 0 fine |
| G2.7 | 319-335 | PROVED-BLIND (Keller-Klein route + cutoffs + Chebyshev count); induction route VERIFIED-AFTER-READING | see section 1 |
| G2.8 | 337-350 | PROVED-BLIND | closed interval / atoms fine |
| G2.9 | 352-368 | PROVED-BLIND | explicit bijective matching; all twelve bounds strict; none too large |
| G2.10 | 370-411 | PROVED-BLIND | needs g >= 0 nondecreasing, g(-1) = 0, 10 g(10) >= 12 - all checked by two.py line 32 |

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
- cheb (G2.7): 20,000 random Y: max sum_{j<=12} Pr(Y > sqrt(jv)) = 0.40625 <= 1/2; 27,431 (Y,x) instances with v+x^2 <= 1: min P_x = 1/2 (attained, e.g. Y a single step 5/12 with x = 15/24, where one of the two atoms leaves the window), never below. NUMERICAL only for P_x. [parenthesis reworded at 21:25Z; numbers unchanged]
Keller-Klein wording confirmed: arXiv:2006.16834v4 (3 Aug 2021), page 2, Theorem 1.2: "Let X = sum a_i x_i, where sum a_i^2 = 1 and {x_i} are independent and uniformly distributed in {-1,1}. Then Pr[|X| <= 1] >= 1/2." (closed event). Read 2026-12-21 20:41Z from https://arxiv.org/pdf/2006.16834v4 (pages 1-2).

**Stage 1 closed 2026-12-21 20:45Z. The document and the scripts were not opened before this line was written.**

## Stage 2 notes (document lines 1-90, 205-413)

Read 20:45Z-20:47Z, after the line above.
- Lines 47-90 (setting, principle (F)/(S), "why grid tests suffice"): consistent with my G2.3/G2.5 derivations. Section 2's version of the principle asks f nondecreasing and G >= 0; Section 4's translated version (lines 231-246) asks only f, g >= 0 bounded, which is what the proof uses.
- Lines 207-227: identical to my G2.1/G2.2 (the document uses U - c - l = v + l^2 and 2c^2 - c - l = 1 + 2c(c-1); same bounds).
- Lines 231-246: identical argument to my G2.3.
- Lines 250-270: identical to my G2.4 (windows, union/intersection, doubled list, V = b_0 N - r^2).
- Lines 274-290: D_i, G_i, exterior values as I derived. Exterior treatment "move the exterior point to the nearest grid endpoint, keeping its exterior G value": correct because f is unchanged, the distance only shrinks and G_i + G_j >= 0. This is leaner than my blind version (I extended F constantly by one more cell); the extra corners of my version are implied by the document's because G >= 0.
- Lines 296-317: identical to my G2.6.
- Lines 321-333: induction route - not found blind, verified (section 1). Keller-Klein route - as mine. Lines 335: cutoff bounds slightly sharper than mine (first cutoff >= 1 + x; "at least three are >= 5": t_2+L, t_3+L, t_4-x; I had five) - all correct; rank argument s_j >= sqrt(jv) and the count <= (Y_+)^2/v as mine.
- Lines 339-350: identical to my G2.8.
- Lines 352-368: same S(w); the document's bookkeeping "increments 0, 2c_2, 2c_1, 2L from t_i - L - x" reproduces my explicit matching entry by entry (base values max(3,w), w + 1/2, 2w + 2).
- Lines 372-411: identical to my G2.10; "projection can only increase a nonnegative secant slope" is the n=2 form of the exterior argument; same-ray pairs need A_M >= 0 and g(-1) = 0 (both checked by the script).

## 4. Code versus text

one.py (check_n1, lines 13-56) against document lines 248-290:

| item | text | code | verdict |
|---|---|---|---|
| N | "each N divides 64" | `N in (8,16,32,64)` (l.22) | code stronger (safe); guarantees N even, so `a+N//2` is exact and all cutoffs are integers - the proof NEEDS integer cutoffs for #{q <= i}; satisfied |
| rectangle | closed, a_0/N <= v <= b_0/N, r/N <= w <= R/N | `0 <= a < b <= 10N`, `0 <= r < R <= N` (l.22-23) | code stronger (safe) |
| coverage | union covers [0,10]x[0,1], elementary squares of side 1/64 | set of index pairs (i,j), a h <= i < b h, r h <= j < R h, `len == 640*64` (l.24-25, 55) | same. Each index pair is a CLOSED square inside the closed rectangle; all pairs lie in the 640x64 grid, so the count test is equivalent to full coverage. Confirmed independently by coordinate compression (22x13 boxes) |
| E | integer >= 4 | `E >= 4` (l.23) | same (not needed for validity, only M = EN) |
| V | b_0 N - r^2 | `V = b*N-r*r`, `V > 0` (l.26, 29) | same; V > 0 text silent, proof needs it (division), CHECKED by code |
| L | 0 if r = 0 else R | l.28 | same |
| F | integers, nonnegative, nondecreasing, F_{-L} = 0, indices -L..M | `len == M+L+1`, `data[0] == 0`, type int, `x <= y` (l.29-32) | same (nonnegativity follows) |
| T_0 | A_0 = max(2N,a_0), B_0 = max(2N,a_0+N/2), C_0 = max(B_0+2N, 2a_0+N), plus the three "+2N" | l.33-36 | same; uses the LOWER end a_0 (safe direction) |
| doubled list (r > 0) | q - R and q + 2r - R for every q, with multiplicity | l.37-38 | same (12 entries) |
| D_i | 1{i < 2N+2r-L} + 1{r>0, R <= i < 2N-R} - #{q <= i} | l.42-43: `i < 2*N+2*r-L`, `R<=i<2*N-R`, `x <= i` | same; all three conventions are the safe ones and are exactly inf J on [i,i+1) (own check: equal on all 9,630 cells) |
| G_i | min(iF_i, iF_{i+1}) + N S D_i | l.44 | same |
| exterior | G_{-L-1} = 0, G_M = M F_M - N S |T| | l.40, 45 | same; valid also when cutoffs exceed M (82 of 84 rows) |
| G >= 0 | "each G_i is checked nonnegative" | `min(G.values()) >= 0` incl. both exterior (l.46) | same |
| corner tests | cells i <= j <= i+2R, p in {i,i+1}, q in {j,j+1} within [-L,M], 0 < q-p <= 2R: 2V(F_q-F_p) <= (q-p)(G_i+G_j) | l.47-53; i from -L-1 to M, j from max(i,-L) | same; the skipped pair (-L-1,-L-1) is the trivial same-ray case |
| counts | 84 rows; 1,034,734 | returns `(len(n1_rows), comparisons)` | same; reproduced by own verifier |
| S | 10^9 | `scale = 10**9` | same |

two.py (check_n2, lines 24-58) against document lines 370-411:

| item | text | code | verdict |
|---|---|---|---|
| rows cover 1 <= w <= 10 | 16 rows covering [1,10] | chain `l == last < u`, start 8, `last == 80` at the end (l.25, 29, 31, 56) | same (closed boxes, contiguous, no gap) |
| J, B | - | `J > 0 and B > 0` | text silent; proof needs B > 0; CHECKED |
| G list | indexed -J..M = 10J, last numerator repeated | `1 <= len(G) <= M+J+1`, `g(i)` clamps the index (l.29, 37-38) | same |
| g(-1) = 0 | "In particular g = 0 on (-inf,-1]" | `G[0]` must be 0 (l.32) | CHECKED (not assumed); proof needs it (A_{-J-1} = 0) |
| 10 g(10) >= 12 | stated | `10*G[-1] < 12*B` rejected (l.32); also re-tested as corner (M,M),(a,b) = (M,M+1) | CHECKED; proof needs it for same-ray pairs |
| monotone, >= 0 | "nonnegative nondecreasing" | `G != sorted(G)` rejected | same |
| S(l/8) | (max(3,w), w+1/2, w+2, w+2, w+5/2, w+5/2, 2w+2, w+4, w+9/2, 2w+4, 2w+4, 2w+6) at w = l/8 | `cuts` = 8 S(l/8): max(l,24), l+4, l+16, l+16, l+20, l+20, 2l+16, l+32, l+36, 2l+32, 2l+32, 2l+48 (l.34-35) | same, entry by entry |
| A_i | i G_{i+1{i<0}} + JB(1{-J <= i < J} - #{s : Js < i+1}) | `lower(i)` (l.40-45): `-J <= i < J`, `t*J < 8*(i+1)` | same |
| exterior | A_{-J-1} = 0, A_M = M G_M - 12 JB | lower(-J-1) = (-J-1) G[0] + 0 = 0 because G[0] = 0; `h = -12` at i = M | same |
| extension of G | constant outside the index range | `g(i)` clamp | same |
| corner tests | a in {i,i+1}, b in {j,j+1}, 0 < b-a <= 2J: u J^2 (G_b-G_a) <= 4(b-a)(A_i+A_j) | l.47-55; i from -J-1, j from max(i,-J) to min(M, i+2J) | same (uses u for the variance side and l for the cutoffs: both safe directions) |
| integer types | "integer verifier" | not type-checked | text silent/code silent; the literals are ints (asserted when I parsed them) |
| count | 28,800 | returns `checks` | same; reproduced |

Decisions on "text silent / assumed" items: V > 0, B > 0, integer cutoffs, g(-1) = 0, 10 g(10) >= 12 are all needed by the proof and all enforced by the code. E >= 4, a < b, r < R, R <= N are not needed for validity. Nothing needed is left unchecked.

## 5. Runs (all in logs/runs.jsonl; exact integer / rational / Q(sqrt(2K)) arithmetic; outputs in logs/r4G2b_*.out)

| utc | command | seed | wall s | exit | output sha256 (16) | result |
|---|---|---|---|---|---|---|
| 20:42:26Z | `python3 -m src.r4G2b_blind dom1 2000000 20261221` | 20261221 | 26.6 | 0 | 99bfdc5babd3d9ca | G2.2: 12,000,000 comparisons, 0 violations |
| 20:43:12Z | `python3 -m src.r4G2b_blind dom2 2000000 20261222` | 20261222 | 45.7 | 0 | a6c0b1503d1363b2 | G2.7/8/9: 48,742,572 comparisons, 0 violations |
| 20:43:38Z | `python3 -m src.r4G2b_blind jwin 20000 20261223` | 20261223 | 25.8 | 0 | 22cdf2113c1abd78 | G2.4 on random rows: 10,631,028 pointwise, 0 violations |
| 20:43:42Z | `python3 -m src.r4G2b_blind absorb 200000 20261224` | 20261224 | 4.3 | 0 | 55801afbd779e9ce | G2.8: 0 violations |
| 20:43:43Z | `python3 -m src.r4G2b_blind cheb 20000 20261225` | 20261225 | 0.9 | 0 | 6e89dcfaea0fa6ae | G2.7: max sum 0.40625; min P_x = 1/2 |
| 20:49:15Z | `python3 -m src.r4G2b_verify n1` | - | 0.7 | 0 | 6e692918e89e12c5 | own verifier: 84 rows, 1,034,734 corner tests, coverage OK, D_i exact |
| 20:49:16Z | `python3 -m src.r4G2b_verify n2` | - | 0.4 | 0 | b9bb6162d4843ccd | own verifier: 16 rows, 28,800 corner tests, chain [1,10] OK |
| 20:49:34Z | `python3 -m src.r4G2b_verify real1 3000 4101` | 4101 | 10.6 | 0 | 3a0436ebd16d8868 | hypotheses 1 and 2 at 252,000 + 252,000 rational non-grid points: 0 violations |
| 20:50:11Z | `python3 -m src.r4G2b_verify real2 20000 4102` | 4102 | 36.6 | 0 | 6ad292c03522e759 | (S2) with the true t g + H_l at 320,000 rational pairs: 0 violations |
| 20:55:46Z | `python3 -m src.r4G2b_e2e 20000 5001` | 5001 | 148.8 | **1** | 433b7155d76be6af | ABORTED on MY generator bug: it emitted the unsorted vector [6,4,8,2] (a small weight larger than a_2); "G2.2 dominations" failed because b >= c was violated by construction. Not a document failure. Output kept: logs/r4G2b_e2e_mixed_run1_generator_bug.out |
| 20:57:08Z | `python3 -m src.r4G2b_e2e 5000 5002 square` | 5002 | 82.5 | 0 | b60d08a2abd48409 | (pre-fix code; this generator always sorts) same output as the rerun below |
| 21:05:20Z | `python3 -m src.r4G2b_e2e 20000 5001` | 5001 | 459.6 | 0 | 6f627715f52e7690 | rerun after the fix: 20,000 vectors (9,795 with n=1, 10,205 with n=2), 76/84 and 16/16 rows exercised, whole chain holds |
| 21:07:57Z | `python3 -m src.r4G2b_synth cert1 2000 6001` | 6001 | 156.9 | 0 | e509cf28f88ac55a | 1,035,145 exact evaluations E J >= lambda E f >= 0 over all 84 rows: 0 violations |
| 21:10:17Z | `python3 -m src.r4G2b_synth cert2 20000 6002` | 6002 | 139.6 | 0 | ba23ad858a776f1a | 1,887,918 exact evaluations E H_l(Y-x) >= x E g >= 0 over all 16 rows: 0 violations |
| 21:15:07Z | `python3 -m src.r4G2b_synth direct1 1000000 6003` | 6003 | 289.4 | 0 | b8d6441783712ae9 | 5,300,510 evaluations of E H(z) >= 0 (no certificate): 0 violations, 130,214 exact zeros |
| 21:18:13Z | `python3 -m src.r4G2b_synth direct2 1000000 6004` | 6004 | 186.3 | 0 | 3dcb52c0f37ef6e7 | 6,196,896 evaluations of E N_w(Y-x) <= P_x (no certificate): 0 violations |
| 21:18:55Z | `python3 -m src.r4G2b_verify jrows` | - | 28.1 | 0 | eb5d1770da30c0bb | G2.4 on the actual 84 rows: 1,003,428 pointwise comparisons, 0 violations |
| 21:18:56Z | `python3 -m src.r4G2b_verify infcells` | - | 0.8 | 0 | 1476755d319cb5cf | exact infimum of the cell functions on all 9,630 + 704 interior cells >= G_i resp. A_i (min slack 0: the bounds are attained) |
| 21:19:07Z | `python3 -m src.r4G2b_verify mutate 300 7001` | 7001 | 10.7 | 0 | 9295a850b294bc5d | teeth: e.g. b_0+1 rejected 277/300, r-1 rejected 250/250, u+1 rejected 283/300, single numerator -2% rejected 245/300 (n=1), 254/300 (n=2) |
| 21:20:17Z | `python3 -m src.r4G2b_e2e 5000 5002 square` | 5002 | 51.5 | 0 | b60d08a2abd48409 | final code: 5,000 vectors with integer h (2,130 n=1, 2,870 n=2); 4,234 with an atom of R exactly at the closed endpoint h, 591 with an atom exactly on a strict cutoff, 120 with v + x^2 = 1 exactly; whole chain holds |
| 21:24:24Z | `python3 -m src.r4G2b_e2e 5000 5002 square` | 5002 | 53.6 | 0 | a79418a696a4bb71 | same 5,000 vectors with edge-case counters added (supersedes the row above): n=1: 1,104 vectors whose largest small coefficient EQUALS h (step exactly 1), 1,143 with the largest small step repeated, 48 with empty small part, 85 with exactly one small step; n=2: 1,148 / 1,644 / 136 / 247 respectively; whole chain holds |
| 21:26:36Z | `python3 -m src.r4G2b_e2e 40 5003 rows` | 5003 | 54.2 | 0 | 5c378c0a4ca55fcb | 3,472 admissible n=1 integer vectors steered to the rectangles: every one of the 84 rows exercised by >= 40 vectors (up to 61 small steps); whole chain holds |

What the end-to-end chain checks per vector (src/r4G2b_e2e.py): TARGET count; 1/8 - Pr(S > sqrt2) == slack(9)/8; threshold identities; n=1: slack(9) == slack(G2.1) >= E H(z) >= 0, dominations, and for EVERY row containing (v,w): lambda >= 0, Var X <= V/N^2, steps <= R/N, J <= H resp. J <= H(z_+)+H(z_-) pointwise, E J <= E H resp. 2 E H, E[Ny S f + N S J] >= E G_cell, V E[X S f] <= Var X N E G_cell, E J >= lambda E f >= 0. n=2: 2 slack(9) == P_x + P_L - sum Q; v = 0; small regime: P_x >= 1/2, s_j^2 >= j v, sum Q(s_j) <= 1/2; large regime: G2.8 inequalities, absorption, matched S(w), E N_w <= P_x, and for EVERY row containing w: v <= u/8, N_w <= N_{l/8}, E[Y g] <= E[(Y-x) g + H_l], E H_l >= x E g >= 0.
Unlogged: a few small smoke runs of my own scripts while writing them (no evidence is drawn from them).

## 6. What I did NOT check
- H1 (C-0013), H2 (C-0062), Sections 2-3 and 6-7 of the document, zero.cpp, conditional*.py, global_bound.py, verify.py beyond reading it.
- Circularity outside G2: whether H2 or the n = 0 part uses TARGET (or Tomaszewski) for vectors that are not strictly shorter. Inside G2 the induction hypothesis is used only at lines 321-327.
- I did not execute src/ext_round4/one.py or two.py myself. Their logged output (logs/ext_round4_verify.out: "(84, 1034734)", "28800") agrees with my own verifier's counts on the parsed tables.
- The proof of Keller-Klein Theorem 1.2 (only its wording: arXiv:2006.16834v4, 3 Aug 2021, p. 2; journal version not consulted).
- Hypothesis 2 / (S2) between grid points rest on the affine-on-cell-products argument (proved) plus exact cell infima (verified) plus the corner tests (reproduced); additionally sampled at 572,000 rational pairs. I did not run a second exact algorithm for the pair inequalities.
- End-to-end vectors: random runs have at most 11 small steps and weights up to about 500 (the mixed run reached 76 of the 84 n=1 rows); the steered run reaches all 84 rows with >= 40 admissible vectors each (up to 61 small steps, equal sizes beyond 10). This is sampling, not exhaustive enumeration. Floats were used only to steer generators and to pre-sort twelve cutoffs (the order is then re-verified exactly); no decision uses a float.
- How the tables were found (LP) - irrelevant to validity.
- The other G2 reviewer's work, other audit memos, HINTS.md: not opened. (File NAMES of other reviewers' logs appeared in `ls`/`git status` output; no content was read.)

## 7. Draft claims.jsonl record (not written to claims/claims.jsonl; the director assigns the id and the status)

{"id": "DRAFT-R4-G2", "statement": "Let a_1 >= a_2 >= ... >= 0 be real, sum a_i^2 = 1, h = sqrt2 - a_1 - a_2 > 0, R = sum_{i>=3} a_i e_i, n = #{i>=3 : a_i > h}, v = h^-2 sum_{i>=3, a_i<=h} a_i^2, d_0 = a_1 - a_2. If n in {1,2} and v <= 10 then Pr(|R| <= h) >= Pr(|R| > sqrt2 - d_0) + Pr(|R| > sqrt2 + d_0) + Pr(|R| > 2 sqrt2 - h) (closed central interval, strict tails), i.e. inequality (9).", "assumptions": "iid uniform signs, finitely many coefficients. Only for n = 2 with 0 < v + x^2 <= 1, x = (a_3 - a_4)/h: Keller-Klein Theorem 1.2 (arXiv:2006.16834v4, p.2: Pr(|X| <= 1) >= 1/2 for unit-variance Rademacher sums); alternatively TARGET for vectors with at least two fewer nonzero coefficients (strong induction, then the claim is part of the inductive proof of TARGET and not a standalone statement). Exact integer certificates src/ext_round4/one.py (sha256 ec02d1e0..., 84 rows, 1,034,734 corner tests) and src/ext_round4/two.py (sha256 d77f7b46..., 16 rows, 28,800 corner tests).", "boundaries": "n = 1: every (v, w) in [0,10] x [0,1] (w = largest small coefficient / h), every a_3/h > 1, every d_0; includes v = 0, empty small part, repeated largest small coefficient, coefficients equal to h (small), atoms on the window endpoints and on the cutoffs. n = 2: v = 0; 0 < v + x^2 <= 1; v + x^2 >= 1 with max(1, v) in [1,10]. NOT covered: n = 0, n >= 3, v > 10 (C-0062), the equivalence of (9) with TARGET (C-0013).", "status": "CHECKED proposed by R4-G2b (independent rederivation, nine of ten statements blind; G2.7's induction route only after reading); final status to be set by the director after reconciling with the second G2 reviewer", "author": "external round 4 (memos/external_round4.md lines 205-413, sha256 d9c7b6da...bcf6b9)", "reviewer": "auditor R4-G2b (memos/audit_r4_G2b.md)", "dependencies": ["C-0013", "C-0062"], "first_disputed_step": null, "provenance": "memos/audit_r4_G2b.md; own verifier python3 -m src.r4G2b_verify n1 (output sha256 6e692918e89e12c5...) and n2 (b9bb6162d4843ccd...); end-to-end python3 -m src.r4G2b_e2e 20000 5001 (6f627715f52e7690...), 5000 5002 square (a79418a696a4bb71...), 40 5003 rows (5c378c0a4ca55fcb...); all in logs/runs.jsonl; Keller-Klein wording: https://arxiv.org/pdf/2006.16834v4 p.2 Theorem 1.2, read 2026-12-21", "next_test": "reconcile with the second G2 reviewer; G1/G3 to confirm that H2 and the n = 0 part never invoke TARGET for a vector that is not strictly shorter (needed only for the induction variant); optional: exhaustive (not sampled) enumeration of all integer vectors with n in {1,2} up to a weight bound through src/r4G2b_e2e", "created": "2026-12-21", "updated": "2026-12-21"}

## 8. Worst example, falsification test, next step
- Worst (zero-slack) examples: (9) is an equality whenever TARGET is exactly 1/8. For n = 1 this happens for every vector whose small part cannot reach l = a_3/h - 1 (e.g. (1,1,1)): then slack(9) = slack(G2.1) = E H = E J = 0 at every link, and the certificate survives only because f = 0 and g = 0 left of the window (F_{-L} = 0, G_{-L-1} = 0). For n = 2: v = 0 (e.g. (15,15,5,2)). 3,239 of the roughly 20,250 random vectors with n in {1,2} that were processed in the mixed run (about 16%) had slack exactly 0. In the reductions, A and B of G2.2 are attained (b = c; b = c and d = 0), so they cannot be raised; all twelve S(w) entries are strict with slack -> 0 as a_4/h -> 1+.
- Falsification tests run: sections 3 and 5 (about 72 million exact comparisons on the reductions (dom1 12.0M, dom2 48.7M, jwin 10.6M, jrows 1.0M, absorb 0.2M), 2.9 million exact evaluations of the certificate functionals on synthetic laws, 11.5 million certificate-free evaluations of the two target inequalities, 28,472 admissible vectors through the whole chain, every one of the 84 + 16 rows exercised). None failed. The one failure seen was my own generator emitting an unsorted vector.
- Next step: director reconciles this memo with the other G2 reviewer; if they agree, G2.1-G2.10 can be marked CHECKED with dependencies C-0013, C-0062 and Keller-Klein Thm 1.2 (or the induction once G1/G3 confirm non-circularity).
