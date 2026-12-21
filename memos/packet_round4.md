# Statement packet for the round-4 audits (statements only, no proofs)

Written by the director from memos/external_round4.md (external document, sha256 d9c7b6da…bcf6b9, status PROPOSED).
Purpose: a reviewer reads ONLY this packet first, rederives (or refutes) each numbered statement, and writes that
down BEFORE opening the document or the scripts. The packet may itself contain transcription slips: if a statement
here differs from the document, record the difference; the document's wording is what is being audited.

## 0. Common setting

Signs e_i are independent, uniform on {+1,-1}. Coefficients a_1 >= a_2 >= a_3 >= ... >= 0, finitely many, sum a_i^2 = 1.

    h = sqrt2 - a_1 - a_2 (>= 0),   R = sum_{i>=3} a_i e_i,
    n = #{i >= 3 : a_i > h},        v = h^-2 * sum_{i>=3, a_i <= h} a_i^2      (a coefficient equal to h is "small").

TARGET: Pr(sum a_i e_i > sqrt2) <= 1/8 (strict event).

H1 (Reduction (9); in this repo claim C-0013, CHECKED): with d_0 = a_1 - a_2, TARGET for the vector is equivalent to

    Pr(|R| <= h) >= Pr(|R| > sqrt2 - d_0) + Pr(|R| > sqrt2 + d_0) + Pr(|R| > 2 sqrt2 - h).            (9)

Closed central interval, strict tails. (If h = 0 the strict tail is 0.)

H2 (Theorem 3 of memos/external_round3.md; audited separately, NOT part of this packet): (9) holds if n >= 3 or v >= 10.

CLAIM OF THE DOCUMENT: (9) holds for n = 0, 1, 2 and every v >= 0. With H1 and H2 this gives TARGET for all vectors.

Scaled units (divide everything by h > 0): a = a_1/h, b = a_2/h, d = a - b, U = Var(R)/h^2. Then

    (1+a+b)^2 = 2(a^2+b^2+U),
    t_1 = 1,  t_2 = 1+2b = U + (d-1)^2/2,  t_3 = 1+2a = U + (d+1)^2/2,  t_4 = t_2+t_3-1 = 2U + d^2,

and (9) <=> the four two-sided strict tails Pr(|R/h| > t_i), i = 1..4, sum to at most 1.

---------------------------------------------------------------------------------------------------------------

## G1. Section 2 (sign-flip principle, grid tests) and Section 3 (n = 0)      [proofs: document lines 47-203; code: src/ext_round4/zero.cpp]

G1.1 Identity (F). X = sum_i w_i e_i, 0 < w_i <= c, X_i = X - w_i e_i, f bounded, lambda real. Then
    E[X f(X - lambda)] = sum_i w_i^2 E[ (f(X_i - lambda + w_i) - f(X_i - lambda - w_i)) / (2 w_i) ].

G1.2 Principle (S). Let Var X <= V* with V* > 0; f bounded and nondecreasing; J* bounded; G(x) = x f(x) + J*(x) >= 0 for all x. If
    2 V* [f(y) - f(x)] <= (y - x) [G(x) + G(y)]   for all 0 < y - x <= 2c,                                  (S)
then E J*(X - lambda) >= lambda E f(X - lambda). (Used with lambda = 0 for odd f and lambda >= 0 for f >= 0; also for the empty sum.)
   Determine exactly which hypotheses the conclusion needs, and whether each later use supplies them.

G1.3 Grid sufficiency. f is piecewise linear on a uniform grid of mesh 1/J with constant extensions outside a finite window; on every cell G is
bounded below by a constant g_i; the allowed separation 2c equals an integer number M of mesh steps. Claim: if the inequality
(S), with G replaced by the cell constants, holds at all pairs of grid corners (x in {i,i+1}, y in {j,j+1}, cells i <= j <= i+M, 0 < y-x <= M mesh steps),
then (S) holds for all real x < y <= x + 2c, including points on the exterior rays (move an exterior point to the nearest end of the window,
keep its exterior cell constant). Check: affineness after multiplying out, which polygon the corner tests cover, half-open cells, coincident points.

G1.4 If n = 0 and v <= 1/4 then (9) holds.

G1.5 Peeling and counts. Peel m residual weights 1 >= r_1 >= ... >= r_m >= 0 (zeros allowed as padding), b >= r_1; X = the rest of the residual
(variance v - sum r_i^2, all steps <= r_m... more precisely <= the cap in force). C = 2^m, T = 1+a+b, p = (a, b, r_1, ..., r_m). For each of the 4C sign rows eta:
    u_eta = eta.p - T,   N(y) = #{eta : u_eta + y > 0},   H(y) = N(y) + N(-y) - C.
Claims: (i) the original probability is E N(X)/(4C); (ii) TARGET <=> E H(X) <= 0; (iii) H <= 3C everywhere.

G1.6 Convex-combination observation: T = sqrt2 * sqrt(|p|^2 + Var X) >= sqrt2 |p|; hence for any convex combination of sign rows whose mean vector
has Euclidean norm <= sqrt2, the weighted mean of the scores u_eta is <= 0.

G1.7 Joint-counting caps. For y >= 0 count wins at both shifts: #{eta in group : u_eta + y > 0} + #{eta in group : u_eta - y > 0} (two copies when y = 0).
   (a) m = 3, group = rows with a positive and exactly one minus among (b, r_1, r_2, r_3) [4 rows]: count <= 5.
   (b) m = 4, group = rows with a single minus among the first four positions (a, b, r_1, r_2), or minuses exactly at the last two positions (r_3, r_4) [5 rows]: count <= 9.
   (c) m = 6, group = rows with exactly two minuses among the eight positions [28 rows]: count <= 42.
   (d) m = 8, group = rows with the first position (a) positive and exactly three minuses among the other nine [84 rows]: count <= 112.
   Rederive each from G1.6 and the standing constraints (a >= b >= r_1 >= ... >= r_m >= 0, r_1 <= 1, T as above). State exactly which constraints each cap needs,
   and whether it survives when thresholds are replaced by lower bounds or the vector is transformed as in G1.8.

G1.8 Reduction in d. For 1 <= d <= 2: replacing a by b + 2 - d (so d -> 2 - d), with b and the residual unchanged, gives a vector that still satisfies the
normalisation identity; t_1, t_2 are unchanged and t_3, t_4 weakly decrease; so (9) for the transformed vector implies (9) for the original.
For d >= 2: it suffices to use the threshold lower bounds evaluated at d = 2 (keeping b >= r_1 and the step cap 1).
Hence it suffices to treat d in [0,1] and one extra case standing for the whole ray d in [2, infinity).

G1.9 Threshold lower bounds on a box (v in [v_lo, v_hi], d in [d_lo, d_hi] or the ray with d_lo = 2 and min (d-1)^2 = 1; r_- = max_i (lower end of r_i), 0 if none peeled):
    tau_1 = 1,   tau_2 = max{1 + 2 r_-,  v_lo + (1/2) min_{box} (d-1)^2},
    tau_3 = max{tau_2 + 2 d_lo,  v_lo + (1/2)(1 + d_lo)^2},   tau_4 = tau_2 + tau_3 - 1.
Claim: t_i >= tau_i for every configuration in the box (after G1.8). Variance bound for X: U* = max{W^-2, v_hi - sum (lower end of r_i)^2}.
Upper bound for b on a finite d-interval: (v_hi + max(d-1)^2/2 - 1)/2. The unpeeled steps are <= min(cap, sqrt(U*)).

G1.10 Exhaustiveness. Mesh W = 256. Starting boxes: v-intervals of width 16/W covering [1/4, 10]; d-intervals of the same width covering [0,1]; plus the ray.
The recursion (peel the next largest step over closed intervals covering [0, cap]; or certify a smaller cap t/W and condition on the next largest step over
closed intervals covering the rest up to the original cap; or bisect) must cover EVERY residual with all steps <= 1 (any number of steps, real values, ties, zeros)
with (v, d) in the stated set. Check that no configuration escapes: closed boxes, shared boundaries, padding by zeros when fewer than m steps exist,
ordering constraints, the claim that a certificate at cap t/W covers every remaining sum with largest step <= t/W.

G1.11 Use of the conditional certificate (Section 6, audited by another reviewer; here only the interface): it is invoked when v_hi <= 7/2 and an upper bound c
for the first (largest) residual step satisfies 10000 c^2 <= 1156 v_lo. Claim: then c_* = (largest residual step)/sigma <= 17/50 < 347/1000 and s = h/sigma = 1/sqrt(v) >= sqrt(2/7) > 7/20,
which are the hypotheses of Section 6 (c_* <= 347/1000, s >= 7/20). Check that the code's c really bounds the largest step of the WHOLE residual.

G1.12 Cell bounds and tests. J in {8,16,32}; N* = 6J if v_hi <= 7/2, else 16J; for the step cap c' under test M = ceil(2 J c'), B = ceil(2 J^2 U*), D = 10^8.
H_i >= D*H(y) for i <= J|y| <= i+1 (0 <= i < N*), H_{N*} = 3 C D for |y| >= N*/J. A sign mask with threshold lower bound tau and S_+ (upper ends for positive
peeled signs minus lower ends for negative ones), q = tau - S_+, can win at +|y| only if (i+1)/J > q and at -|y| only if -i/J > q.
   Quadratic test: a nonnegative integer t with H_i <= t(2 i^2 - B) for 0 <= i <= N* implies E H(X) <= 0.
   Piecewise-linear test: nondecreasing integers F_i, F_0 = 0, f(i/J) = J F_i / D, odd extension, constant beyond N*; G_i = i F_i - H_i >= 0;
   corner tests B (F_y - F_x) <= (y - x)(g_i + g_j) with g_j = G_{max(j, -j-1)}. Claim: these are exactly the corner tests of G1.3 for (S) with J* = -H, V* = B/(2J^2), lambda = 0.
   Integer sizes: all products stay below 10^18 in absolute value (no 64-bit overflow).

---------------------------------------------------------------------------------------------------------------

## G2. Section 4 (n = 1) and Section 5 (n = 2)      [proofs: document lines 205-413; code: src/ext_round4/one.py, src/ext_round4/two.py]

### n = 1.  Scaled units; a >= b >= c > 1 are the three largest coefficients; Y = sum of the remaining signed coefficients, each <= 1; l = c - 1, d = a - b, v = Var Y, U = c^2 + v.
    t_2 = 1+2b = U + (d-1)^2/2,   t_3 = 1+2a = U + (d+1)^2/2,   t_4 = t_3 + 2b = 2U + d^2.

G2.1 (9) <=> Pr(l <= Y <= l+2) >= sum_{i=2..4} [Pr(Y > t_i - c) + Pr(Y > t_i + c)].

G2.2 Dominations. With z = Y - l:  t_2 - c - l >= A := max(2, v);  t_3 - c - l >= B := max(2, v + 1/2);  t_4 - c - l >= C := max(B + 2, 2v + 1);
and each t_i + c - l exceeds the corresponding bound by at least 2c >= 2. Hence it suffices to prove E H(z) >= 0, where
    H(z) = 1_{[0,2]}(z) - sum_{t in T} 1_{z > t},   T = (A, B, C, A+2, B+2, C+2).
By H2 only 0 <= v <= 10 is needed.

G2.3 Translated certificate principle. X = sum of independent signed steps u_i <= R/N, Var X <= V/N^2, y = X - lambda with lambda >= 0, J bounded.
If bounded nonnegative f, g satisfy  y f(y) + J(y) >= (V/N^2) g(y)  for all y, and  2(f(t) - f(s)) <= (t - s)(g(s) + g(t))  for 0 < t - s <= 2R/N,
then E J(y) >= lambda E f(y) >= 0. (Empty sum allowed.)

G2.4 Rectangles and the optional extra sign. w = largest step of Y (0 if none). Rows encode closed rectangles a_0/N <= v <= b_0/N, r/N <= w <= R/N whose union covers [0,10] x [0,1].
    A_0 = max(2N, a_0), B_0 = max(2N, a_0 + N/2), C_0 = max(B_0 + 2N, 2 a_0 + N), T_0 = (A_0, B_0, C_0, A_0+2N, B_0+2N, C_0+2N)   (T_0/N bounds the six thresholds below).
    r = 0: L = 0, X = Y, lambda = l, thresholds T_0.
    r > 0: L = R, Y = X + w e, lambda = l + R/N - w >= 0; given X the two values of z are y + R/N and y + R/N - 2w; the two central windows for y overlap;
           their union contains [-R/N, 2 + (2r - R)/N], their intersection contains [R/N, 2 - R/N]; threshold list = {q - R, q + 2r - R : q in T_0} with multiplicity.
    V = b_0 N - r^2.   J(y) = 1{-L <= Ny <= 2N + 2r - L} + 1{r > 0, R <= Ny <= 2N - R} - sum_{q} 1{Ny > q}.
    Claim: for r = 0, J <= H(z); for r > 0, J(y) <= 2 E[H(z) | X]. So E J(y) >= 0 implies E H(z) >= 0.

G2.5 Integer verification (statement of what must be checked): integers E >= 4, nondecreasing F_i >= 0 for -L <= i <= M = E N, F_{-L} = 0, S = 10^9, f(i/N) = F_i/S piecewise linear, constant outside;
    D_i = 1{i < 2N+2r-L} + 1{r > 0, R <= i < 2N-R} - #{q : q <= i},   G_i = min(i F_i, i F_{i+1}) + N S D_i   (-L <= i < M),   G_{-L-1} = 0,   G_M = M F_M - N S |T|;
    g(y) = N G_i/(V S) on i <= Ny < i+1; all G_i >= 0; corner tests 2V(F_q - F_p) <= (q - p)(G_i + G_j) for cells i <= j <= i + 2R.
    Claim: these imply the two hypotheses of G2.3 for all real points.

### n = 2.  Scaled units; a >= b >= c_1 >= c_2 > 1; Y = small-sign sum, Var Y = v, steps <= 1;
    x = c_1 - c_2, L = c_1 + c_2, Delta = c_1^2 + c_2^2 - L, U = v + Delta, d = a - b, Q(t) = Pr(Y > t), P_z = Pr(|Y - z| <= 1);
    t_2 = L + U + (d-1)^2/2 = 1 + 2b,  t_3 = L + U + (d+1)^2/2,  t_4 = 2L + 2U + d^2 = t_3 + 2b.

G2.6 (9) <=> P_x + P_L >= sum_{i=2..4} sum_{z in (L, x, -x, -L)} Q(t_i - z). For v = 0 it holds.

G2.7 Small shifted variance: if 0 < v + x^2 <= 1 then P_x >= 1/2 (via TARGET for a sum with fewer coefficients — strong induction on the number of coefficients — or via Keller-Klein Theorem 1.2),
     and the twelve cutoffs in increasing order satisfy s_j >= sqrt(j v), whence E #{cutoffs strictly below Y} <= 1/2; so G2.6 holds. Check the induction is well-founded (no circularity).

G2.8 Absorbing one tail: if v + x^2 >= 1, with r = c_2 - 1: Delta = x + x^2 + 2r(1+x+r); U - (L-1) = v - 1 + (c_1-1)^2 + (c_2-1)^2 >= 0; t_2 - L >= L - 1; U >= x + w for w = max(1, v);
     Q(t_2 - L) - P_L <= Q(max(t_2 - L, L + 1)).

G2.9 Tuple. After the replacement in G2.8 and the change of variable to Y - x, the twelve cutoffs are bounded below (after matching) by
     S(w) = (max(3,w), w+1/2, w+2, w+2, w+5/2, w+5/2, 2w+2, w+4, w+9/2, 2w+4, 2w+4, 2w+6).
     So with N_w(t) = #{entries of S(w) strictly below t} it suffices that E N_w(Y - x) <= P_x; by H2 only 1 <= w <= 10 is needed.

G2.10 Certificate (S2). H_l(t) = 1_{[-1,1]}(t) - N_{l/8}(t). On a box l/8 <= w <= u/8 it suffices to have g >= 0 nondecreasing with, for all 0 < z - y <= 2,
     (u/8) (g(z) - g(y))/(z - y) <= (z g(z) + H_l(z) + y g(y) + H_l(y))/2.
     Rows (l, u, J, B, G): M = 10J, g(i/J) = G_i/B for -J <= i <= M, piecewise linear, constant outside (g = 0 left of -1, 10 g(10) >= 12);
     A_i = i G_{i + 1{i<0}} + J B (1{-J <= i < J} - #{s in S(l/8) : J s < i+1}),  A_{-J-1} = 0,  A_M = M G_M - 12 J B;
     corner tests u J^2 (G_b - G_a) <= 4 (b - a)(A_i + A_j). Claim: A_i/(JB) bounds t g(t) + H_l(t) below on cell i and the tests imply (S2) for all real points.

---------------------------------------------------------------------------------------------------------------

## G3. Section 6 (conditional Chebyshev certificates) and circularity      [proofs: document lines 415-552; code: src/ext_round4/conditional.py, conditional_extension.py; interface in zero.cpp]

Setting: sigma^2 = Var R > 0, Z = R/sigma, s = h/sigma, d = (a_1 - a_2)/sigma, r = d/s, c_* = max_{i>=3} a_i / sigma, u_i = a_i/sigma (i >= 3), phi(t) = prod_i cos(t u_i).
Thresholds for Z:  s,  z = 1/s + s(1-r)^2/2,  y = 1/s + s(1+r)^2/2,  w = 2/s + s r^2.

G3.1 (first certificate) (9) holds whenever c_* <= 3/10 and s >= 3/10, with no restriction on the two leaders beyond the ordering a_1 >= a_2 >= a_3.   [wording corrected 21:13Z after auditor G3a's report; the earlier text said 'no other restriction']
G3.2 (extension) (9) holds whenever 3/10 < c_* <= 347/1000 and s >= 7/20.

Ingredients to rederive:
 (a) The four thresholds above are the thresholds of (9) in units of sigma. For s >= 2 the claim follows from the second moment.
 (b) Box lower bounds on s in [l,u], r in [p,q] (0 <= p <= q <= 1):  l;  z_0 = max(l, 1/u + l(1-q)^2/2);  y_0 = max(z_0 + 2 l p, 1/u + l(1+p)^2/2);  w_0 = max(y_0, 2/u + l p^2);
     and a single line p = q = 1 represents all r >= 1 (claimed: the three expressions are increasing in r there). In G3.2: first argument of z_0 becomes l + 3/5 and of w_0 becomes y_0 + 3/5.
 (c) c_* <= (z - s)/2, giving the further bound c_* <= (1/l + l((1-p)^2/2 - 1))/2 on a finite rectangle; rounding of c.
 (d) Low frequencies (t c < pi/2, m = floor(1/c^2)):  cos(tc)^m cos(t sqrt(1 - m c^2)) <= phi(t) <= exp(-t^2/2)   [concavity of x -> log cos(t sqrt x)].
 (e) High frequencies (omega = 7/10, t = j omega <= 21/2, t u_i <= 63/20 < 3pi/2): with k = #{i : t u_i > pi/2} (k <= 44), sign of phi(t) is (-1)^k unless zero, and
     |phi(t)| <= exp(-(t^2 + k pi^2 - 2 pi t min(kc, sqrt k))/2); enclosure of phi(t) by maximising separately over even and odd k.
 (f) Polynomial test: thresholds capped at 4; x_i >= cos(omega t_i); P(x) = 10^-9 sum_{j<=15} C_j T_j(x) >= sum_i 1{x <= x_i} on [-1,1]; then
     sum of the four two-sided tails <= 10^-9 sum_j C_j phi(j omega) + 2 sum_i exp(-(2pi/omega - t_i)^2/2)   [alias terms; E e^{tZ} <= e^{t^2/2}].
 (g) Bernstein-coefficient positivity test and the pi, cos, exp enclosures as used by the code.
 (h) G3.2 only: delta = pi/(2 * 15 omega), omega = 151/200, I = {i : u_i > delta}, k = |I| <= 52, D = sum_{i in I} u_i; rows: "k = 0, k > 16 or D <= sqrt k - 35/1000" and, for 1 <= k <= 16,
     D in [S,T] slices of width 1/1000; mu = D/k, V = 1 - D^2/k, G = sqrt(1 - S^2/k); every i in I has u_i in [max(S/k - G, delta), min(T/k + G, c)], every other u_i <= min(G, delta);
     single-lobe Taylor enclosure |cos(t mu)|^k e^{-t^2 V/(2 b^2)} <= |phi(t)| <= |cos(t mu)|^k e^{-t^2 V/2}; fallback rules; U bounds for sum over J = {i : t u_i > pi/2}.
     One polynomial per rectangle must pass against EVERY row (the true configuration lies in at least one row).

G3.3 Circularity. (i) Sections 6.1-6.2 use neither the n <= 2 results of Sections 3-5 nor Theorem 3 nor TARGET. (ii) Every invocation of the conditional certificate inside zero.cpp
(condition: v_hi <= 7/2 and 10000 c^2 <= 1156 v_lo, see G1.11) lies inside the proven domain c_* <= 347/1000, s >= 7/20, for every d >= 0.
(iii) The remark "for s < 7/20 and n <= 2, v >= (1 - n c_*^2)/s^2 > 6": is it used anywhere, and is it correct?
