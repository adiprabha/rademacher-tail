# Audit R4-G2a: external_round4.md Sections 4 (n = 1) and 5 (n = 2)

Auditor: R4-G2a (reviewer; did not write the document). Model: claude-fable-5-2.
Started 2026-12-21T20:33:35Z. HINTS.md NOT opened (task rule), no other audit_r4_* memo opened, no src/r4G* file of another auditor opened.

STATUS OF THIS FILE: written incrementally. Sections 1, 2, 4-7 are filled in at the end; Section 3 (blind proofs) was
written BEFORE opening memos/external_round4.md or src/ext_round4/*.py.

---------------------------------------------------------------------------------------------------------------

## 3. Blind proofs (Stage 1; only packet_round4.md sections 0 and G2 had been read)

Notation of packet section 0. Scaled units (divide by h > 0; n >= 1 forces h > 0 because h = 0 forces a_1 = a_2 = 1/sqrt2
and all other a_i = 0, i.e. n = 0). Normalisation: 2U_0 = 1 + 2a + 2b - d^2 with U_0 = Var(R)/h^2, hence
t_2 = 1 + 2b = U_0 + (d-1)^2/2, t_3 = 1 + 2a = U_0 + (d+1)^2/2, t_4 = 1 + 2a + 2b = 2U_0 + d^2 (rederived).

### G2.1  PROVED-BLIND
R/h = c e + Y, Y symmetric. Pr(|R/h| <= 1) = (1/2)Pr(|Y + c| <= 1) + (1/2)Pr(|Y - c| <= 1) = Pr(c-1 <= Y <= c+1) = Pr(l <= Y <= l+2).
Pr(|R/h| > t) = 2 Pr(cE + Y > t) = Pr(Y > t - c) + Pr(Y > t + c). Insert in "(9) <=> central >= sum_{i=2..4} two-sided tails". QED.

### G2.2  PROVED-BLIND (all admissible parameters, incl. c -> 1+, d = 0, v = 0)
Exact identities (U_0 = c^2 + v, l = c - 1):
    t_2 - c - l = 2 + 2(b - c)            = v + (c-1)^2 + (d-1)^2/2,
    t_3 - c - l = 2 + 2(a - c)            = v + (c-1)^2 + (d+1)^2/2,
    t_4 - c - l = (t_3 - c - l) + 2b      = 2v + 1 + 2c(c-1) + d^2.
First forms use only a >= b >= c: both >= 2. Second forms use only squares >= 0 and d >= 0: >= v, >= v + 1/2.
Third: >= B + 2b >= B + 2 (b >= c > 1; B is a lower bound of t_3 - c - l), and >= 2v + 1 (c > 1). So A, B, C are valid; nothing
beyond a >= b >= c > 1 (c >= 1 suffices), d >= 0, v >= 0 real, and the normalisation identity is used.
t_i + c - l = (t_i - c - l) + 2c, 2c > 2: the "+c" thresholds are >= A+2, B+2, C+2.
Direction: the true function is H*(z) = 1_[0,2](z) - sum over the six true thresholds tau of 1{z > tau}; the window is exact and every
threshold term enters with a minus sign and is nonincreasing in the threshold, so H <= H* pointwise and E H(z) >= 0 => G2.1. Safe for every term.
v range: H2 covers v >= 10, so 0 <= v <= 10 suffices.
(Remark: admissibility b >= c is equivalent to v + (c-1)^2 + (d-1)^2/2 >= 2.)

### G2.3  PROVED-BLIND
X = sum u_i e_i (finite, 0 < u_i <= R/N), y = X - lambda. For each i put X_i = X - u_i e_i. Then
E[e_i f(y)] = (1/2) E[f(X_i + u_i - lambda) - f(X_i - u_i - lambda)] <= (u_i/2) E[g(X_i - u_i - lambda) + g(X_i + u_i - lambda)] = u_i E g(y)
by hypothesis 2 with t - s = 2u_i in (0, 2R/N]. Sum: E[X f(y)] <= Var(X) E g(y) <= (V/N^2) E g(y) (uses g >= 0).
Hypothesis 1 in expectation: E[y f(y)] + E J(y) >= (V/N^2) E g(y) >= E[X f(y)] = E[y f(y)] + lambda E f(y). Hence E J(y) >= lambda E f(y) >= 0
(f >= 0, lambda >= 0). Empty sum: X = 0, E[X f] = 0, same conclusion (needs V >= 0). Hypothesis 2 is needed for ALL real s.

### G2.4  PROVED-BLIND
T_0/N <= T entrywise because N v >= a_0 (needs the entries to be compared as rationals; integrality of a_0 + N/2 is a G2.5 matter).
r = 0: y = z, steps of X = Y are <= w <= R/N, Var X = v <= b_0/N = V/N^2, lambda = l = c - 1 > 0, and
J(y) = 1_[0,2](y) - sum_q 1{y > q/N} <= H(z) since q/N <= t.
r > 0: w >= r/N > 0 so Y has a largest step; X = Y minus that one term (other steps are <= w <= R/N; if Y has exactly one step X is the
empty sum, allowed in G2.3). Var X = v - w^2 <= b_0/N - r^2/N^2 = V/N^2 (in particular V >= 0 whenever the rectangle meets w^2 <= v).
lambda = l + R/N - w >= l > 0. With y = X - lambda: z = Y - l = y + R/N - w + w e, so z_+ = y + R/N, z_- = y + R/N - 2w.
Windows: z_+ in [0,2] <=> y in W_+ = [-R/N, 2 - R/N]; z_- in [0,2] <=> y in W_- = [2w - R/N, 2 + 2w - R/N]. They overlap (w <= 1).
1_{W_+} + 1_{W_-} = 1_{union} + 1_{intersection}; union = [-R/N, 2 + 2w - R/N] contains [-R/N, 2 + (2r - R)/N] (w >= r/N);
intersection = [2w - R/N, 2 - R/N] contains [R/N, 2 - R/N] (w <= R/N). All four endpoints closed, as in J.
Thresholds: z_+ > t <=> y > t - R/N, and t - R/N >= (q - R)/N; z_- > t <=> y > t - R/N + 2w >= (q - R + 2r)/N. Strict, as in J.
Hence J(y) <= H(z_+) + H(z_-) = 2 E[H(z) | X] for every real y, and E J(y) >= 0 => E H(z) >= 0.
Needs: w is the LARGEST step (for the step bound on X), r/N <= w <= R/N, a_0/N <= v <= b_0/N. Nothing else.

### G2.5  PROVED-BLIND, with three side conditions that the code must enforce (recorded for Stage 3)
 (a) all thresholds q are INTEGERS (the count "#{q <= i}" bounds #{q : Ny > q} for Ny < i+1 only when q is an integer; a half-integer
     q = i + 1/2 would be missed). So N/2 must be an integer or the code must count q < i+1.
 (b) V > 0 (g is defined with 1/V), R, r, L integers.
 (c) the corner tests must include the two exterior cells (i = -L-1 with corner p = -L only, G = 0; j = M with corner q = M only, G_M).
Hypothesis 1. Cell -L <= i < M, Ny in [i, i+1): f nondecreasing >= 0 gives y f(y) >= i F_i/(NS) for i >= 0 (y >= i/N >= 0, f(y) >= F_i/S)
and y f(y) >= (i/N) f(y) >= i F_{i+1}/(NS) for i < 0 (y < (i+1)/N <= 0, f(y) <= F_{i+1}/S) -- this is min(iF_i, iF_{i+1})/(NS).
J(y) >= D_i: Ny >= i >= -L and Ny < i+1 <= 2N+2r-L when i < 2N+2r-L; second window likewise for R <= i < 2N-R; #{q: Ny > q} <= #{q: q <= i}
by (a). Endpoint y = i/N belongs to cell i (half-open), covered. So y f + J >= G_i/(NS) = (V/N^2) g(y).
Left exterior Ny < -L: f = 0 (F_{-L} = 0, constant outside), J = 0 (both windows need Ny >= -L; every threshold is >= -L because q >= 0), g = 0. OK.
Right exterior Ny >= M: y f(y) >= M F_M/(NS), J >= -|T| (|T| = 6 or 12, length of the list with multiplicity), so >= G_M/(NS). OK.
(E >= 4 is not needed for this argument; harmless.)
Hypothesis 2. s in cell i, t in cell j, 0 < t - s <= 2R/N forces i <= j <= i + 2R. On [i,i+1] x [j,j+1] (units 1/N) the function
Psi(sigma,tau) = (tau - sigma)(G_i + G_j) - 2V(phi(tau) - phi(sigma)), phi = S f piecewise linear, is affine. The admissible set
{0 <= tau - sigma <= 2R} cut out of the square is a convex polygon whose vertices are lattice points (2R integer): corners (p,q) with
p in {i,i+1}, q in {j,j+1}, 0 <= q - p <= 2R; Psi = 0 where q = p. So Psi >= 0 at all corners with 0 < q - p <= 2R gives hypothesis 2.
Exterior left: phi = 0 and G = 0 there; for sigma < -L, (tau - sigma) G_j >= (tau + L) G_j (G_j >= 0), so the corner p = -L suffices.
Exterior right symmetric with q = M. Both-exterior pair needs (p,q) = (-L, M) if M + L <= 2R.

### G2.6  PROVED-BLIND
c_1 e_1 + c_2 e_2 is uniform on {L, x, -x, -L}. Pr(|R/h| <= 1) = (1/4) sum_z Pr(|Y + z| <= 1) = (P_x + P_L)/2; Pr(|R/h| > t) = (1/2) sum_z Q(t - z).
(Packet's U for n = 2 is U_0 - L; t-formulas agree with section 0.) v = 0: Y = 0, every cutoff t_i - z >= t_2 - L = 1 + (b - c_1) + (b - c_2) >= 1 > 0,
so all Q vanish; LHS >= 0. Holds.

### G2.7  PROVED-BLIND (both routes), induction well-founded subject to a stated proviso
P_x >= 1/2. W = x e_0 + Y (e_0 a fresh sign), Var W = sigma^2 = v + x^2 in (0,1]; Pr(|W| <= 1) = (1/2)(P_x + P_{-x}) = P_x.
 Route KK: Pr(|W| <= 1) >= Pr(|W/sigma| <= 1) >= 1/2 by Keller-Klein Thm 1.2 (Tomaszewski). No induction at all.
 Route TARGET: apply TARGET to the unit vector (1, x, steps of Y)/sqrt(1 + sigma^2): with T = sqrt(2(1 + sigma^2)) <= 2,
   1/8 >= Pr(e' + W > T) >= (1/2) Pr(W > T - 1) >= (1/2) Pr(W > 1), so Pr(|W| > 1) <= 1/2. (Applying TARGET to W/sigma alone gives only
   Pr(|W| <= sqrt2 sigma) >= 3/4, which is NOT enough when sigma^2 > 1/2; the extra unit coefficient is necessary. To compare in Stage 2.)
 Induction: T(k) := TARGET for all unit vectors with exactly k nonzero coefficients; strong induction on k. The n = 2 vector has
   k = 4 + m nonzero coefficients (a, b, c_1, c_2 > h > 0 and m >= 1 nonzero small steps since v > 0); the auxiliary vector has
   1 + [x > 0] + m <= k - 2. Sub-cases: x = 0 -> 1 + m; Y one step -> 2 or 3 < 5; v = 0 never reaches this branch needing induction
   (v = 0, 0 < x <= 1: P_x = 1 trivially; and G2.6 covers v = 0 anyway). Well-founded PROVIDED the proofs of H1 (per-vector equivalence),
   H2/Theorem 3, the n = 0 and n = 1 cases and the n = 2 certificate branch do not themselves invoke TARGET for vectors with >= k nonzero
   coefficients. For my part (Sections 4, 5): n = 1 and the n = 2 certificate branch use no induction. H2 / Section 3 / Section 6: not mine.
Cutoffs. The twelve cutoffs are t_i - L, t_i - x, t_i + x, t_i + L (i = 2,3,4). Using a >= b >= c_1 >= c_2 > 1, x >= 0:
   t_2 - L = 1 + (b - c_1) + (b - c_2) >= 1;   t_3 - L = U + (d+1)^2/2 >= v + 1/2 (U = v + Delta, Delta > 0), also >= 1;
   t_2 -+ x, t_3 -+ x > 3 (t_2 - x = 1 + 2b - c_1 + c_2 >= 1 + b + c_2 > 3);  t_4 - L >= 1 + 2b > 3;
   t_2 + L, t_3 + L, t_4 - x, t_4 + x, t_4 + L > 5.
 So at most 0 cutoffs are < 1, at most 1 is < min(t_3 - L, 3), at most 2 are < 3, at most 7 are < 5. With v <= 1:
   s_1 >= 1 >= sqrt v;  s_2 >= min(v + 1/2, 3) >= sqrt(2v) (AM-GM);  s_3..s_7 >= 3 > sqrt7 >= sqrt(jv);  s_8..s_12 >= 5 > sqrt12 >= sqrt(jv).
 Then sum_j Q(s_j) <= sum_j Pr(Y > sqrt(jv)) = E[#{j <= 12 : j < Y^2/v} 1{Y > 0}] <= E[Y^2 1{Y>0}]/v = 1/2 <= P_x <= P_x + P_L. (v = 0: all Q = 0.)

### G2.8  PROVED-BLIND
c_2 = 1 + r, c_1 = 1 + r + x: Delta = c_1(c_1 - 1) + c_2(c_2 - 1) = (r+x) + (r+x)^2 + r + r^2 = x + x^2 + 2r(1 + x + r).
U - (L - 1) = v - 1 + (c_1 - 1)^2 + (c_2 - 1)^2 >= v - 1 + x^2 >= 0 (as (r+x)^2 + r^2 >= x^2). t_2 - L = U + (d-1)^2/2 >= U >= L - 1.
U = v + Delta >= v + x + x^2 >= x + max(v, 1).
Absorption, tau = t_2 - L >= L - 1. If tau >= L + 1 trivial (P_L >= 0). Else {Y > tau} is contained in {Y >= L - 1} = {L-1 <= Y <= L+1} u {Y > L+1},
so Q(tau) <= P_L + Q(L+1). Atom at L-1: in P_L (closed), harmless. Atom at L+1: in {Y > tau} when tau < L+1 and in P_L (closed), not in Q(L+1). OK.

### G2.9  PROVED-BLIND; no extra hypothesis needed (uses d >= 0, x >= 0, r >= 0, v + x^2 >= 1 only)
Facts: t_2 >= L + U, t_3 >= L + U + 1/2, t_4 = 2L + 2U + d^2 >= 2L + 2U, U >= x + w, L = 2 + 2r + x, L - x = 2c_2 = 2 + 2r.
True cutoffs for Y - x (subtract x) and matching to S(w):
   #1  max(t_2 - L, L+1) - x >= max(U - x, 3 + 2r)                >= max(3, w)     entry 1
   #2  t_3 - L - x           >= U + 1/2 - x                       >= w + 1/2       entry 2
   #3  t_2 - 2x              >= L + U - 2x = 2 + 2r + (U - x)     >= w + 2         entry 3
   #4  t_2                   >= L + U                             >= w + 2         entry 4   (slack 2x + 2r)
   #5  t_3 - 2x              >= 2 + 2r + (U - x) + 1/2            >= w + 5/2       entry 5
   #6  t_3                   >= L + U + 1/2                       >= w + 5/2       entry 6
   #7  t_4 - L - x           >= L + 2U - x = 2 + 2r + 2U          >= 2w + 2        entry 7   (slack 2x)
   #8  t_2 + L - x           >= 2L + U - x = 4 + 4r + x + U       >= w + 4         entry 8
   #9  t_3 + L - x           >= 2L + U + 1/2 - x                  >= w + 9/2       entry 9
   #10 t_4 - 2x              >= 2L + 2U - 2x                      >= 2w + 4        entry 10
   #11 t_4                   >= 2L + 2U                           >= 2w + 4        entry 11
   #12 t_4 + L - x           >= 3L + 2U - x                       >= 2w + 6        entry 12
Bijection, each true cutoff >= its entry, so #{true cutoffs < Y - x} <= N_w(Y - x) pointwise; with G2.8, (9) follows from E N_w(Y-x) <= P_x.
S(w) is entrywise nondecreasing in w, so on l/8 <= w <= u/8: N_w <= N_{l/8}. w = max(1, v) in [1, 10] by H2.

### G2.10  PROVED-BLIND
(S2) => claim. Phi(t) := t g(t) + H_l(t). g nondecreasing makes the left side of (S2) >= 0, so Phi(y) + Phi(z) >= 0 for all pairs 0 < z - y <= 2.
Y = sum u_i e_i with at least one step (v > 0; v = 0 is G2.6), 0 < u_i <= 1. With Y_i = Y - u_i e_i, z = Y_i + u_i - x, y = Y_i - u_i - x (z - y = 2u_i):
E[e_i g(Y - x)] = (1/2) E[g(z) - g(y)] <= (1/2)(2u_i)(8/u) E[(Phi(z) + Phi(y))/2] = u_i (8/u) E Phi(Y - x), and E Phi(Y - x) >= 0.
Sum: E[Y g(Y-x)] <= v (8/u) E Phi <= E Phi (v <= w <= u/8). So E H_l(Y - x) >= E[Y g] - E[(Y - x) g] = x E g(Y - x) >= 0.
Cell bound, t in [i/J, (i+1)/J), -J <= i < M: t g(t) >= i G_i/(JB) (i >= 0), >= i G_{i+1}/(JB) (i < 0); 1_[-1,1](t) >= 1{-J <= i < J}
(t = -1 is in cell -J: counted; t = 1 is in cell J: bound 0 <= true 1, safe); N_{l/8}(t) <= #{s : J s < i + 1} since t < (i+1)/J (exact, no
integrality needed). Left ray t < -1: g = 0 REQUIRES G_{-J} = 0; Phi = 0 = A_{-J-1} (all entries of S are > 0). Right ray t >= 10: Phi >= (M G_M - 12JB)/(JB).
Corner constant: (u/8)(g(z) - g(y)) <= (z - y)(A_i + A_j)/(2JB) in mesh units (sigma = Jy, tau = Jz, gamma = B g) reads
u J^2 (gamma(tau) - gamma(sigma)) <= 4 (tau - sigma)(A_i + A_j): matches. Affine in (sigma, tau) on each pair of cells; polygon vertices are lattice
points because the separation 2J is an integer; pairs i <= j <= i + 2J, corners a in {i,i+1}, b in {j,j+1}, 0 < b - a <= 2J; exterior cells
contribute the single corner -J resp. M (monotonicity in sigma resp. tau follows from G nondecreasing and the test itself).
"10 g(10) >= 12" (A_M >= 0) is NOT needed by this derivation; only the corner tests are.

(Blind numerical attacks: Section 5, runs B1-B6. Stage 1 closed at the time recorded there.)

**Stage 1 closed 2026-12-21T20:45Z.** Blind attack runs B1-B8 (logs/r4G2a_blind_*.out, all in logs/runs.jsonl, exact Fraction arithmetic) were
completed at 20:44:48Z, before memos/external_round4.md or any src/ext_round4 file was opened:
dom (121,703 admissible (a,b,c,v), incl. c = 1 + 10^-k, d = 0, v = 0, b = c: 0 violations, slack 0 attained on A and B),
tuple (200,000 samples with v + x^2 >= 1: all 12 matched entries hold, min slack ~1e-12, i.e. every entry is essentially attained as c_2 -> 1+),
small (158,914 samples with 0 < v + x^2 <= 1: s_j^2 >= j v, equality attained for j = 1, 2), window (3,909 random rectangles x all breakpoints +- 1e-9),
absorb (99,948 random symmetric laws with atoms at L-1, L+1, tau), cells (2,000 random rows), e2e1/e2e2 (exact enumeration of (9) on 12,275 / 18,653
random rational n = 1 / n = 2 vectors with <= 9 small steps: 0 violations, four-tail sum = 1 attained, so (9) is tight and the certificates must
tolerate equality).

---------------------------------------------------------------------------------------------------------------
