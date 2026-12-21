# Audit R4-G2a: external_round4.md Sections 4 (n = 1) and 5 (n = 2)

Auditor: R4-G2a (reviewer; did not write the document). Model: claude-fable-5-2. 2026-12-21, 20:33Z-21:10Z (memo complete 21:09Z; deadline 23:45Z).
Audited: memos/external_round4.md (sha256 d9c7b6da...bcf6b9) lines 205-413; src/ext_round4/one.py (sha256 ec02d1e0...f8f6ab), two.py (sha256 d77f7b46...dc1a8c).
HINTS.md NOT opened (task rule). No other audit_r4_* memo and no other auditor's src/r4G* file opened. Nothing came from stored memory (none exists).
Section 3 (blind proofs) was written and closed (20:45Z) BEFORE the document or the scripts were opened; it is kept verbatim, with one erratum marked as such.

## 1. Verdict for group G2

**No disputed step.** `first_disputed_step`: null.
Every statement G2.1-G2.10 was rederived; the code of one.py and two.py checks exactly the inequalities the text states (no UNSAFE mismatch);
my own verifiers, written from the text, reproduce both counts (84 rows / 1,034,734 and 16 rows / 28,800) and agree with the external
verifiers on 59 + 70 + 1,270 single-number mutations apart from one benign structural case (Section 4).

Precise claim supported (status proposal in Section 7), for real unit vectors with h > 0, in the notation of packet section 0:
 (N1) n = 1 and 0 <= v <= 10  =>  (9).   Self-contained: uses neither H2 nor any induction nor Keller-Klein.
 (N2) n = 2 and 0 <= v <= 10  =>  (9).   The branch 0 < v + x^2 <= 1 uses EITHER Keller-Klein Thm 1.2 OR TARGET for a vector with two fewer coefficients.
 With H2 (v >= 10) this gives (9) for n = 1, 2 and all v >= 0. (H1 in scaled form, "(9) <=> four two-sided tails sum <= 1 <=> TARGET", is a two-line
 conditioning on e_1, e_2 which I rederived; the repo's C-0013 was not re-audited.)

Provisos, not disputes:
 * Induction route of G2.7 is well-founded only if H2/Theorem 3, Section 3 and Section 6 never invoke TARGET for vectors with >= k coefficients.
   That is outside G2 (G1/G3 and the T3 audits). The Keller-Klein route needs no induction, so (N2) does not depend on this.
 * Presentational gaps in the text, all harmless and all enforced or irrelevant in the code: (i) the count #{q <= i} in D_i needs integer
   thresholds - true because N in {8,16,32,64} is even, not said in the text; (ii) V > 0 is needed (g has 1/V), not said in Section 4;
   (iii) E >= 4 is required but never used; (iv) l. 335 "at least three are >= 5" (five are); (v) U denotes Var(R)/h^2 in Sections 2/4 but
   Var(R)/h^2 - L in Section 5.

Worst examples. (9) is attained with equality inside both cases (three equal weights: n = 1, v = 0; (15,15,5,2): n = 2, v = 0; and every vector
whose winning patterns are exactly (+,+,+,*), found at random in run B7), always with zero tail mass and zero central mass. With positive tail
mass the reduced claims have margin on everything scanned: min central/tails = 3/2 (n = 1: Y = three steps 3/4, l -> 0+, v = 27/16) and
min P_x / E N_w = 3 (n = 2: steps 1, 3/4, 3/4, 3/4, x = 0). The certificates themselves are tight: one.py's tightest corner test has relative
slack 2.4e-6 (row 43), two.py has two exact ties (rows 0, 1) and 617 of 1,270 single-entry +-1 perturbations are rejected.
Falsification tests run: Section 5. Next step: Section 6, last line.

## 2. Per-statement table

| id | statement (short) | status | note |
|---|---|---|---|
| G2.1 | (9) <=> Pr(l<=Y<=l+2) >= sum of six one-sided tails | PROVED-BLIND | |
| G2.2 | dominations A, B, C; "+c" thresholds exceed by 2c >= 2; safe direction; all admissible (a,b,c,v) | PROVED-BLIND | exact identities; 121,703 random admissible parameter sets incl. c -> 1+, d = 0, v = 0, b = c: no violation, A and B attained |
| G2.3 | translated certificate principle | PROVED-BLIND | needs g >= 0, V >= 0, hypothesis 2 for all real s; empty sum OK |
| G2.4 | rectangles, extra sign, J <= H(z) resp. J <= 2E[H(z)|X] pointwise, closed/open endpoints as written | PROVED-BLIND | 3,909 random rectangles x all break points +-1e-9: no violation |
| G2.5 | integer conditions => both hypotheses at all real points | PROVED-BLIND | side conditions: integer thresholds, V > 0, exterior cells in the corner tests, G_M >= 0 - all enforced by one.py |
| G2.6 | conditioning identity for n = 2; v = 0 | PROVED-BLIND | |
| G2.7 | P_x >= 1/2; induction; twelve cutoffs s_j >= sqrt(jv); E#{cutoffs < Y} <= 1/2 | PROVED-BLIND (KK route, cutoffs, own TARGET route); document's TARGET route W + s e' VERIFIED-AFTER-READING | induction well-founded, auxiliary vector has k - 2 coefficients in every sub-case; proviso above; KK Thm 1.2 wording confirmed at the source |
| G2.8 | identities, t_2 - L >= L - 1, U >= x + w, absorption with atoms at L-1, L+1 | PROVED-BLIND | 99,948 random symmetric laws with atoms at L-1, L+1, tau: no violation |
| G2.9 | tuple S(w): twelve cutoffs, matching, each lower bound | PROVED-BLIND | bijection listed in Section 3; no hypothesis beyond d >= 0, x >= 0, c_2 >= 1, v + x^2 >= 1; 200,000 random parameter sets: every entry holds, every entry is approached (slack ~1e-12) |
| G2.10 | (S2) => E H_l(Y-x) >= x E g(Y-x) >= 0; cell bound A_i; rays; constant 12; corner constant | VERIFIED-AFTER-READING | my blind proof missed that pairs in the same right ray need A_M >= 0 (10 g(10) >= 12); the document has it (l. 394, 403) and two.py checks it. Everything else PROVED-BLIND |

Packet transcription slips (sections 0, G2): none. (Packet G2.5 abbreviates the corner sets; packet G2.7 does not name the auxiliary sum.)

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
[ERRATUM marker inserted 21:05Z; the error was found and recorded at 20:49Z in Section 3b (bullet "G2.10"): the last sentence is wrong. Blind text above left unchanged.]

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

## 3b. Stage 2 notes (document lines 1-90 and 205-413 read 20:45Z-20:49Z, after Stage 1 was closed)

Source confirmed: Keller, Klein, "Proof of Tomaszewski's Conjecture on Randomly Signed Sums", arXiv:2006.16834v4 (3 Aug 2021),
https://arxiv.org/pdf/2006.16834v4 , page 2, Theorem 1.2, eq. (1): "Let X = sum_{i=1}^n a_i x_i, where sum a_i^2 = 1 and {x_i} are independent
and uniformly distributed in {-1,1}. Then Pr[|X| <= 1] >= 1/2." Read 2026-12-21T20:47Z (PDF pages 1-2 only). Wording matches the use at line 333.

Differences between my blind derivation and the document:
 * G2.7, TARGET route. Document (l. 321-331) uses the auxiliary sum W + s e' with s = sqrt(v + x^2) (norm sqrt2 s, threshold 2s), giving
   Pr(W > s) <= 1/4. My blind route used W + 1*e' (threshold sqrt(2(1+s^2)) <= 2). Both are correct; the document's is cleaner. Coefficient count:
   original = 4 + m, auxiliary = 2 + m ("two fewer", l. 321) -- agrees. s > 0 is why "0 < v + x^2" is assumed.
 * G2.7, induction, set up precisely for the document's auxiliary vector. T(k): "Pr(sum_{i<=k} a_i e_i > sqrt2 |a|) <= 1/8 for every real vector
   of length k" (zero vector: strict tail 0). Strong induction on k. A length-k vector with n = 2 has k = 4 + m (m >= 0 small coefficients, zeros
   allowed); the auxiliary vector (x, s, small coefficients) has length 2 + m = k - 2 and norm sqrt2 s > 0, so T(k-2) gives Pr(W + s e' > 2s) <= 1/8.
   Sub-cases: x = 0 (a zero entry, or drop it: k - 3); Y with one step (m = 1: length 3 < 5); m = 0, v = 0, 0 < x <= 1 (auxiliary (x,x), length 2 < 4;
   also trivial directly). In counting NONZERO coefficients the auxiliary count is 1 + [x>0] + m' <= k' - 2 as well. The branch is entered only from
   n = 2; H1 is a per-vector equivalence; n = 1 and the certificate branch of n = 2 use no induction. Circularity with Theorem 3: the registry line
   of C-0062 lists only C-0013 as dependency and states Theorem 3 for all real vectors unconditionally; I did not read its proof (proviso, Section 1).
 * G2.7, cutoffs. Document claims "at least three are >= 5"; I get five (> 5). Either suffices.
 * G2.10. **My blind derivation was incomplete at one point**: I wrote that "10 g(10) >= 12" (A_M >= 0) is not needed. It IS needed:
   (S2) must also hold for two points in the same exterior ray t >= 10, where the secant slope is 0 and the right side is bounded below only by
   A_M/(JB). The document covers this at l. 403 ("both lower bounds are nonnegative") using l. 394 ("10 g(10) >= 12"). For interior cells the
   same-cell requirement A_i >= 0 follows from the corner test (a,b) = (i,i+1) because G is nondecreasing. So the correct list of side conditions
   for (S2) is: G_{-J} = 0, G nondecreasing, A_M >= 0, plus the corner tests. Stage 3 checks that two.py enforces A_M >= 0 (it does, twice).
   Analogue for n = 1: same-cell pairs need g >= 0 on both exterior cells, i.e. G_M >= 0 and G_{-L-1} = 0 (both enforced).
 * Everything else (G2.1-G2.6, G2.8, G2.9 incl. the matching "increments 0, 2c_2, 2c_1, 2L") coincides with the blind derivation.
Packet transcription slips in sections 0 / G2: none found (packet G2.5 abbreviates the corner sets p in {i,i+1}, q in {j,j+1}, 0 < q-p <= 2R).

---------------------------------------------------------------------------------------------------------------

## 4. Code versus text (Stage 3; one.py and two.py read in full after Stage 2)

one.py (text l. 248-290). "same" = identical inequality/convention.

| item | text | code (line) | verdict |
|---|---|---|---|
| mesh N | "each N divides 64" | N in (8,16,32,64) (22) | code stronger (safe); also makes N/2 and hence every threshold an integer, which D_i needs |
| rectangles | closed, a_0/N <= v <= b_0/N, r/N <= w <= R/N | 0 <= a < b <= 10N, 0 <= r < R <= N (22-23) | code stronger (safe) |
| coverage of [0,10]x[0,1] | every elementary 1/64 square | set of (i,j), i in [ah,bh), j in [rh,Rh), h = 64/N; |set| = 640*64 required (25, 55) | same. Really every square: the range checks confine indices to [0,640)x[0,64), so the count forces all 40,960; each closed square lies in a closed rectangle, so boundaries are covered. Own check by coordinate compression of the exact edges (22 x 13 cells): covered |
| T_0 | A_0, B_0, C_0 and +2N | 33-36 (N//2 exact) | same |
| doubled list, r > 0 | q - R and q + 2r - R, with multiplicity | 38 (12 entries) | same |
| L, M | L = 0 or R; M = EN | 27-28 | same |
| V | b_0 N - r^2 | 26; V > 0 required (29) | same; V > 0: text silent, code stronger (needed) |
| F table | integers, nonnegative nondecreasing, F_{-L} = 0, indices -L..M | 29-31 | same (nonnegativity follows from F_{-L} = 0 and monotonicity) |
| E >= 4 | required | 23 | same (not used by the proof) |
| D_i | two indicators minus #{q <= i} | 42-43 | same; equals the exact infimum of the text's J on the cell in all 9,630 cells |
| G_i, G_{-L-1} = 0, G_M = M F_M - NS|T| | l. 279-282 | 40, 44, 45 (|T| = len(thresholds) = 6 or 12) | same |
| all G_i >= 0 | "each G_i is checked nonnegative" | 46, includes both exterior indices | same |
| corner tests | cells i <= j <= i+2R; p in {i,i+1}, q in {j,j+1} within [-L,M]; 0 < q-p <= 2R | 47-53: i in [-L-1,M], j in [max(i,-L), min(i+2R,M)] | same (the skipped cell pair (-L-1,-L-1) has no corner pair with q > p) |
| count | 1,034,734 | returned | same; reproduced by my enumeration (by corner pair, then by cells) |

two.py (text l. 370-411).

| item | text | code (line) | verdict |
|---|---|---|---|
| coverage 1 <= w <= 10 | "16 rows covering" | exact chain l == last < u from 8 to 80 (25, 29-31, 56) | code stronger (safe): it also rejects a harmless over-reach (mutation "row 15 u -> 81": ext REJECT, own ACCEPT) |
| S(l/8) | tuple l. 355-359 | cuts = 8 S(l/8) (34-35) | same, entry by entry |
| extension of G | repeat last numerator; constant on both rays | clamp (37-38) | same |
| g = 0 at -1 | l. 394 | G[0] == 0 required (32) | same - checked |
| 10 g(10) >= 12 | l. 394, used l. 403 | 10*G[-1] >= 12*B required (32); also forced by the test (i,j,a,b) = (M,M,M,M+1) | same - CHECKED, not assumed. Tightest rows: 12.02 (row 11), 12.14 (row 15) |
| monotone | nonnegative nondecreasing | G == sorted(G) (32) | same |
| A_i | l. 399-400, count "J s < i+1" | lower(i): t*J < 8*(i+1) (40-45) | same (exact; no integrality needed) |
| A_{-J-1} = 0 | set to 0 | generic formula, = 0 because G[0] = 0 and all cuts > 0 | same value |
| A_M | M G_M - 12JB | h = -12 at i == M | same |
| corner tests | a in {i,i+1}, b in {j,j+1}, 0 < b-a <= 2J, G extended constantly | 47-55, corners NOT clipped | same as the text; contains redundant corners a = -J-1, b = M+1; skips the cell pair (-J-1,-J-1) (one trivial 0 <= 0 per row) |
| count | 28,800 | returned | same; my count 28,800 (28,816 if the trivial pair is included) |
| J, B positive; integer table | silent | J > 0, B > 0 (29); no type check | code stronger / text silent (literals are ints; my verifier checks types) |

UNSAFE mismatches: **none**.

## 5. Runs (all in logs/runs.jsonl with command, seed, wall time, output sha256; exact int/Fraction arithmetic throughout)

| # | UTC | command | result | log (sha256 prefix) |
|---|---|---|---|---|
| B1 | 20:41 | `python3 -m src.r4G2a_blind dom 41 200000` | 121,703 admissible, 0 violations | logs/r4G2a_blind_dom.out (61a5e5658c73) |
| B2 | 20:42 | `... tuple 42 200000` | 200,000, 0 violations | r4G2a_blind_tuple.out (95234136b157) |
| B3 | 20:43 | `... small 43 200000` | 158,914, 0 violations | r4G2a_blind_small.out (68fa1d212d02) |
| B4 | 20:43 | `... window 44 4000` | 3,909, 0 violations | r4G2a_blind_window.out (0ead1fb8dc9d) |
| B5 | 20:43 | `... absorb 45 100000` | 99,948, 0 violations | r4G2a_blind_absorb.out (3d3514279ed2) |
| B6 | 20:43 | `... cells 46 2000` | 2,000 random rows, 0 violations | r4G2a_blind_cells.out (b667fae1b32c) |
| B7 | 20:44 | `... e2e1 47 20000` | (9) exact on 12,275 n = 1 vectors, max four-tail sum = 1 | r4G2a_blind_e2e1.out (421d6627f6d1) |
| B8 | 20:44 | `... e2e2 48 20000` | (9) exact on 18,653 n = 2 vectors, max = 1 | r4G2a_blind_e2e2.out (78d91a17050a) |
| V1 | 20:50 | `python3 -m src.r4G2a_ver1 verify` | ACCEPT, 84 rows, 1,034,734 | r4G2a_ver1_verify.out (e2f3cddf90bc) |
| V2 | 20:50 | `... ver1 cont 51 400` | 33,600 + 33,600 real points/pairs, both hypotheses hold | r4G2a_ver1_cont.out (da97264ea35f) |
| V3 | 20:50, 21:01 | `... ver1 e2e 52 12`, `e2e 55 60` | 1,008 + 5,040 sign sums: E J >= lambda E f, E J <= (1 or 2) E H | r4G2a_ver1_e2e.out (e2b8641e0921), _s55 (e955db25964e) |
| V4 | 20:51 | `python3 -m src.r4G2a_ver2 verify` | ACCEPT, 16 rows, 28,800 | r4G2a_ver2_verify.out (26a65e7e863a) |
| V5 | 20:51 | `... ver2 cont 53 3000` | 48,000 cell-bound points, 48,000 (S2) pairs with the true Phi | r4G2a_ver2_cont.out (0809c4bb0622) |
| V6 | 20:51, 21:01 | `... ver2 e2e 54 150`, `e2e 56 600` | 2,400 + 9,600 sums: E H_l(Y-x) >= x E g(Y-x) >= 0 | r4G2a_ver2_e2e.out (f4a9977d9dd5), _s56 (cc6cb54a1dca) |
| V8 | 21:06 | `python3 -m src.r4G2a_ver1 half` | EXHAUSTIVE on the half-integer grid, real f, g, J (non-corner points, both rays): 27,376 hypothesis-1 points, 1,603,648 hypothesis-2 pairs, 0 violations | r4G2a_ver1_half.out (9dea3d3f355e) |
| V9 | 21:06 | `python3 -m src.r4G2a_ver2 half` | EXHAUSTIVE on mesh 1/(4J), true Phi, y in [-3,13]: 4,624 cell-bound points, 183,808 (S2) pairs, 0 violations | r4G2a_ver2_half.out (6636db909125) |
| V7 | 20:57 | `python3 -c ...` (slack listing, in runs.jsonl) | ties in rows 0, 1; A_M margins | r4G2a_ver2_slack.out (be81cb36ad47) |
| M1 | 20:55 | `python3 -m src.r4G2a_mut n2 61 60` | 70 mutations: 69 agree (53 rejected by both), 1 benign disagreement; exhaustive +-1 on all 635 G entries: 1,270 mutations, 0 disagreements, 617 rejected by both | r4G2a_mut_n2.out (9b0a65e7400e) |
| M2 | 20:58 | `python3 -m src.r4G2a_mut n1 62 30` | 59 mutations: 59 agree, 41 rejected by both; acceptance thresholds identical (row 0 F[10]: 1,861,011; row 43 F[14]: 6,567) | r4G2a_mut_n1.out (c620fd47a964) |
| S1 | 20:59, 21:02 | `python3 -m src.r4G2a_scan n1 72 400`, `n1 73 4000` | reduced claim E H(Y-l) >= 0 for all l > 0 on 2,266 + 5,866 lattice sums: 0 violations, min central/tails 3/2 | r4G2a_scan_n1.out (9d4b64dcfb93), _s73 (4ea6b953b38b) |
| S2 | 20:59, 21:02 | `... scan n2 72 400`, `n2 73 4000` | reduced claim E N_w(Y-x) <= P_x for all admissible x: 0 violations, min ratio 3 | r4G2a_scan_n2.out (c85457bef8dd), _s73 (0830f8056e7b) |
| F | 21:02 | `python3 -m pytest tests -q` | 40 passed, 2 skipped | (stdout only) |

Mutation test, required form: perturbing ONE number is rejected by BOTH verifiers e.g. for one.py row 43 F[15] += 6565 and row 67 F[8] += 9,217,975,
and for two.py row 10 G[40] += 1; both verifiers accept row 67 F[8] += 9,217,974, i.e. they switch at the same integer.
The external verifiers were called in-process on copies; baseline returns (84, 1034734) and 28800.

## 6. What I did NOT check

* H1 as registered (C-0013), H2 / Theorem 3 (C-0062), document Sections 2-3 (n = 0, zero.cpp), Sections 6-7 and the circularity of Section 6. Document
  lines 91-204 and 414-755 were not read. The well-foundedness of the induction route in G2.7 depends on those parts (proviso in Section 1).
* The proof of Keller-Klein; only the wording of Theorem 1.2 was read (arXiv v4, pp. 1-2). Journal publication status not verified.
* verify.py was not run as a subprocess; conditional.py, conditional_extension.py, global_bound.py, zero.cpp not opened.
* How the tables were found (LP search) - irrelevant to correctness.
* No proof assistant. The rederivation is by one reviewer; random exact tests and scans are evidence, not proof. CPython integer arithmetic is trusted.
* Whether the 84 / 16 rows are economical, or whether the bounds A, B, C, S(w) are optimal.
Uncovered regions for G2: none inside n in {1,2}, 0 <= v <= 10 (nothing to add to logs/uncovered.md).
Next step: have the second G2 auditor's counts compared with V1/V4, and let the G1/G3 and T3 audits settle the proviso on the induction route; if the
director prefers not to carry that proviso, cite Keller-Klein for the branch 0 < v + x^2 <= 1 and record the dependency in the claim.

Protocol notes / deviations.
1. Importing src.ext_round4.one / two wrote the git-ignored bytecode files one.cpython-313.pyc (20:50:25Z) and two.cpython-313.pyc (20:51:32Z) into the
   pre-existing src/ext_round4/__pycache__/. No source file was touched (sha256 above, unchanged at 20:56Z). Later runs set PYTHONDONTWRITEBYTECODE=1.
2. Read beyond the listed scope: src/ext_round4/verify.py and verification.txt (driver and its log; nothing mathematical).
3. Two diagnostics were not passed through runlog: a `python3 -c` listing the size of the random family in r4G2a_scan (20:59Z, feeds no claim) and
   read-only listings of runs.jsonl / claims.jsonl. The first scan run (seed 71) is in runs.jsonl but its output file was overwritten by the seed-72
   rerun after I added the ratio statistic.
4. The arXiv PDF was saved by the fetch tool outside the repo (tool-results directory); pages 1-2 read.
5. Stage order: Stage 1 was closed at 20:45Z before anything else was opened. The document (l. 1-90, 205-413) was read at 20:45Z; one.py and
   two.py were opened at 20:46Z in the same step as the arXiv fetch, i.e. BEFORE the Stage 2 comparison notes were written (20:49Z). So Stage 2
   and Stage 3 reading overlapped; the blind stage is unaffected.
6. At 21:07Z a `ps` listing (to confirm that none of my processes was left running) displayed the command lines of other auditors' running jobs,
   including run descriptions of R4-G2b. No memo, log or source file of another auditor was opened; my verdict and this memo were complete before that.
7. Budget: no subagent calls made by this auditor. No git add/commit/push. claims/claims.jsonl, src/ext_round4/*.py, memos/external_* not edited.

## 7. Draft claims.jsonl records (NOT written to claims/claims.jsonl)

{"id": "C-00xx (director to assign)", "statement": "Section 4 of memos/external_round4.md: for every real unit vector with h = sqrt2 - a_1 - a_2 > 0, exactly one residual coefficient a_i > h (i >= 3) and v = h^-2 sum_{i>=3, a_i<=h} a_i^2 in [0,10], inequality (9) holds (closed central interval, strict tails); equivalently Pr(sum a_i e_i > sqrt2) <= 1/8 for these vectors.", "assumptions": "none (H2 is not used for v <= 10; the equivalence with TARGET is the scaled form of C-0013)", "boundaries": "n = 1, 0 <= v <= 10, all real coefficients incl. c -> 1+, d = 0, v = 0, atoms at every endpoint; v > 10 is NOT covered here (needs C-0062)", "status": "CHECKED (proposed by reviewer; glue rederived blind, certificate re-verified by independent code)", "author": "external round 4 (memos/external_round4.md lines 205-290; src/ext_round4/one.py)", "reviewer": "auditor R4-G2a (memos/audit_r4_G2a.md)", "dependencies": ["C-0013"], "first_disputed_step": null, "provenance": "python3 -m src.r4G2a_ver1 verify -> 84 rows, 1,034,734 comparisons, output sha256 e2f3cddf90bc...; mutation agreement logs/r4G2a_mut_n1.out sha256 c620fd47a964...", "next_test": "second independent verifier count; scan of the reduced claim E H(Y-l) >= 0 on non-lattice sums", "created": "2026-12-21", "updated": "2026-12-21"}

{"id": "C-00xx (director to assign)", "statement": "Section 5 of memos/external_round4.md: for every real unit vector with h > 0, exactly two residual coefficients > h and v in [0,10], inequality (9) holds; equivalently Pr(sum a_i e_i > sqrt2) <= 1/8 for these vectors.", "assumptions": "For the branch 0 < v + x^2 <= 1 (x = (a_3 - a_4)/h): Keller-Klein Theorem 1.2 (arXiv:2006.16834v4 p.2: Pr(|X| <= 1) >= 1/2 for unit-variance sign sums), OR TARGET for all vectors with two fewer coefficients (strong induction; then the claim is part of the full theorem and inherits C-0062 and the n = 0 case). No assumption for v = 0 and for v + x^2 >= 1.", "boundaries": "n = 2, 0 <= v <= 10; v > 10 NOT covered here (needs C-0062); endpoint atoms at L-1, L+1, x-1, x+1 covered", "status": "CHECKED relative to the stated external theorem (proposed by reviewer); CONDITIONAL if the induction route is the one recorded", "author": "external round 4 (memos/external_round4.md lines 292-413; src/ext_round4/two.py)", "reviewer": "auditor R4-G2a (memos/audit_r4_G2a.md)", "dependencies": ["C-0013"], "first_disputed_step": null, "provenance": "python3 -m src.r4G2a_ver2 verify -> 16 rows, 28,800 comparisons, output sha256 26a65e7e863a...; https://arxiv.org/pdf/2006.16834v4 page 2 Theorem 1.2 read 2026-12-21T20:47Z; mutation agreement logs/r4G2a_mut_n2.out sha256 9b0a65e7400e...", "next_test": "second independent verifier count; confirm with G1/G3 that no other section invokes TARGET for vectors with >= k coefficients (induction route)", "created": "2026-12-21", "updated": "2026-12-21"}
