# Audit T3-F1: external Theorem 3 (memos/external_round3.md lines 2108-2433)

Auditor: T3-F1 (Fable). Started 2026-12-21T20:33:36Z; Stage 2 began 20:46Z; last run 21:24Z; memo completed 21:26Z.
Subject: sha256(memos/external_round3.md) = ab80bb8347138d75af70... (as on disk at 21:02Z).

## 1. Verdict and one-page summary

**Definitions.** Signs iid uniform +-1. a >= b >= 0 two largest magnitudes, R = residual, V = Var R,
H = sqrt(2(a^2+b^2+V)), h = H-a-b, d = a-b; t2 = H-d, t3 = H+d, t4 = 2H-h.
(9): Pr(|R| <= h) >= Pr(|R| > t2) + Pr(|R| > t3) + Pr(|R| > t4) (closed centre, strict tails).
v = h^-2 * sum_{i>=3, |a_i|<=h} a_i^2, n = #{i>=3: |a_i| > h} (a weight == h is small).

**Precise claim audited.** THEOREM 3: (9) holds whenever v >= 10 or n >= 3; any finite number of real weights.

**Verdict: CHECKED** (by this reviewer; status label per CLAUDE.md). `first_disputed_step`: null.
Every displayed step of lines 2128-2433 was rederived by me; 4 steps needed a one-line repair (all
trivial, listed in section 3: R1 line 2176, R2 line 2290, R3 line 2316, R4 line 2320); every numerical
constant and table entry was recomputed with my own exact-rational / interval code and agrees
(section 4); no constant is wrong or even marginally short. Nothing was left unreproduced.
Honest scope of "rederived": my blind stage produced the key lemma (identity, remainder bound, a (25)-type
bound) and a complete proof only of the sub-case n = 0, v >= 10 (by a different route); the cases with large
weights were rederived step by step AFTER reading, following the document's architecture ((27) in particular
I did not find blind).
The theorem concludes (9); turning (9) into the target needs the equivalence C-0013, which I was told not
to audit (I used it only as a cross-check of my code: 8*strict hits = 4*((2^m - centre)+t2+t3+t4), exact).

**External inputs of the proof (director's question, received ~21:07Z).** Does the proof (lines 2128-2433) invoke
the target inequality, (9) for a different vector, Tomaszewski / Keller-Klein, or any other statement about
sign sums not proved inside those lines?  **None.**  Complete list of what the proof uses from outside
those lines:
- line 2247 ("This uses (10)"): the algebraic identity (10) of lines 587-603 (2hH = h^2+d^2+2V and the three
  threshold formulas). Pure algebra, no probability; rederived in section 2.1. Only d >= 0 is used
  (not that a, b are the two largest).
- notation Q_X(t) = Pr(X > t) (defined at line 1019; notation only).
- elementary real analysis: tanh u <= u (u >= 0), e^u/cosh u <= 2, concavity/chord bound for a quadratic,
  convexity of exp, Taylor remainder for e^t, Bernstein-coefficient bound for a quadratic on [0,1],
  C(2r-1,r)+C(2r-1,r-1) = C(2r,r).
- about the signs, only: independence of the e_i, and symmetry of each e_i (used as "Y and -Y have the same
  law" at line 2185 and as conditioning on Y_i at line 2162). No concentration inequality (no Hoeffding,
  Chernoff, Littlewood-Offord, small-ball or anti-concentration theorem) is quoted: (23)-(25), (27) are proved
  inside the lines. No induction on the number of weights, no use of (9) or of the target for any other vector.
So the proof is self-contained in the sense needed for a downstream strong induction on the number of coefficients.

**Sources read.** No network access was used; no URL. Local only: CLAUDE.md, TARGET.md,
memos/external_round3.md lines 568-614, 2108-2127 (Stage 1), 2128-2433 (Stage 2), a grep hit at line 1019
(definition of Q), src/enum.py, src/poly.py, src/runlog.py, claims/README.md, and the id/status/author/reviewer
fields of claims/claims.jsonl (see section 8, deviation D2).

**Worst example.** Equality (as 0 >= 0): (10,10,3,3,3) and (7,7,3,3,3,1), both n = 3, centre = 0 and all
three tails = 0, i.e. Pr = 1/8 exactly. With NONZERO tails the smallest centre/tails ratio I found is 3
(needs >= 1): (372,228,190,186,182,88,3), n = 3, v ~ 0.247, centre 12/32, tails 4/32.

**Falsification tests run (all exact).** 1,762,477 exhaustive + 46,000 random/boundary vectors + 91,050
hill-climb evaluations: 0 violations of the theorem. Proof chain instantiated link by link on 14 fixed +
2,600 random admissible vectors (62,307 links; 1,464 of the random vectors have nonzero tails; (25) applied
to a nonzero tail 2,700+ times) and (23)/(24)/(25)/(27) as stand-alone lemmas on 1,500 + 3,000 small parts:
0 failures (section 6). A consequence of the proof NOT claimed by the statement (weights == h counted as
large) was attacked separately on 16,981 newly admissible vectors: 0 violations.

**Next step.** (i) Record this verdict on C-0062 (draft in section 7). (ii) The downstream use "for n <= 2
only v <= 10 remains" is valid; in fact only v < 10 remains (v = 10 is covered, every n >= 3 is covered for
all v >= 0). (iii) Next falsification test for the downstream use: exact search restricted to n <= 2,
v in [9, 10), where Theorem 3 gives nothing, and around the by-product equality vector (313,217,104,32,32)
(section 7).

## 2. Stage 1 record (blind; proof not opened)

Files read in Stage 1: CLAUDE.md, TARGET.md, memos/external_round3.md lines 568-614 and 2108-2127,
src/enum.py, src/poly.py, src/runlog.py, claims/README.md. Nothing else.

### 2.1 Normalisation (rederived)

(10) rederived: H = h+a+b and H^2 = 2a^2+2b^2+2V give 2hH = h^2+d^2+2V, hence
t2 = H-d = h+2b = V/h+(d-h)^2/(2h), t3 = H+d = h+2a = V/h+(d+h)^2/(2h), t4 = 2H-h = (2V+d^2)/h. OK.
Units h = 1 from now on (h > 0; h = 0 forces a = b, V = 0, R = 0, (9) is 1 >= 0).
Residual R = L + Y, Y = sum w_i e_i with 0 <= w_i <= 1, sum w_i^2 = v (small part),
L = sum_{j<=n} c_j e_j with c_j > 1 (large part), V = v + sum c_j^2, M = sum of all residual magnitudes.
Free parameters: residual and d >= 0; then a+b = (d^2+2V-1)/2, b = ((d-1)^2+2V-2)/4, constraint b >= max residual weight.
So t2 = V+(d-1)^2/2 >= V, t3 = V+(d+1)^2/2 >= V+1/2, t4 = 2V+d^2 >= 2V.

### 2.2 Blind lemmas (all proved by me before opening the proof)

L0 (vanishing tails). If M <= V (units h=1) then all three strict tails are 0, so (9) holds as "centre >= 0".
  Proof: |R| <= M <= V <= t2 <= t3 <= t4 and the tails are strict.
  Consequence: EMPTY SMALL PART (v = 0), any n >= 0: M = sum c_j < sum c_j^2 = V, so (9) holds.
  More generally (9) is trivial unless sum w_i(1-w_i) > sum c_j(c_j-1).
  Both mandatory equality vectors are of this type: centre = 0 and tails = 0 (0 >= 0). So any proof for
  n >= 3 cannot rely on a positive lower bound for the centre; it must bound tails BY the centre.

L1 (derivative identity). For any f and F(t) = E[e^{tY} f(Y)], Y_i = Y - w_i e_i:
  F'(t) = sum_i w_i tanh(t w_i) F(t) + sum_i (w_i / (2 cosh(t w_i))) E[ e^{t Y_i} (f(Y_i+w_i) - f(Y_i-w_i)) ].
  Proof: condition on Y_i; (e^{u}f+ - e^{-u}f-)/2 - tanh(u)(e^{u}f+ + e^{-u}f-)/2 = (f+ - f-)/(2cosh u).

L2 (remainder bound). Let f = ramp of slope 1/2 on W = [x-1, x+1] (0 below, 1 above), p(x) = Pr(Y in W)
  (closed window), D = x+1, t >= 0. Then 0 <= remainder <= 2 v e^{tD} p(x).
  Proof: f(Y_i+w_i)-f(Y_i-w_i) in [0, w_i] (1/2-Lipschitz); it is nonzero only if the open segment
  (Y_i-w_i, Y_i+w_i), of length <= 2, meets (x-1,x+1); then at least one endpoint lies in the closed W
  (else the segment would have length > 2), and Y_i - w_i < x+1 so
  e^{tY_i}/cosh(tw_i) < e^{tD} e^{tw_i}/cosh(tw_i) <= 2e^{tD}. Each endpoint is a value of Y with
  conditional probability 1/2, so E[1{nonzero}] <= 2 p(x). Summing w_i * (1/2) * 2e^{tD} * w_i * 2p gives 2 v e^{tD} p.
  (This is the step the launch message says has an omitted justification; I confirmed the repair
  "Y_i < x+1+w_i, e^{tw}/cosh(tw) <= 2" independently, before reading the proof. My blind constant was 2v;
  the document's case split - difference <= w_i/2 when Y_i > x+1 - gives v. See step table, line 2176.)

L3 (tail-vs-window; my guess at what (25) is). With q(x) = Pr(Y > x+1), tanh(u) <= u gives
  F' <= t v F + 2 v e^{tD} p, so F(t) <= e^{vt^2/2}(F(0) + 2 v p J_t), J_t = int_0^t e^{sD - v s^2/2} ds.
  F(0) = E f(Y) <= p + q and F(t) >= e^{tD} q. Hence for D > 0 and 0 < t < 2D/v:
      q(x) <= p(x) (1 + 2 v J_t) / (e^{tD - v t^2/2} - 1).
  (The document's (25) has the same skeleton but bounds F(0) by (1+v)p via (24), which is better.)

L4 (window lower bound by full tilting). (F/prod cosh(t w_i))' = remainder / prod cosh(t w_i), and
  prod cosh(t w_i) >= cosh(t)^v for w_i <= 1 (log cosh(u)/u^2 is decreasing). So
  E_t f - E_0 f <= 2 v p(x) int_0^t e^{sD} cosh(s)^{-v} ds. As t -> inf, E_t f -> f(sum w_i) = 1 when
  sum w_i >= x+1 (true if v >= x+1 since sum w_i >= sum w_i^2), and E_0 f <= 1/2 for x >= 0. Hence
      p(x) >= 1 / (4 v I(x+1, v)),  I(D,v) = int_0^inf e^{sD} cosh(s)^{-v} ds   (x >= 0, v > x+1).

### 2.3 Blind proof of the case n = 0, v >= 10 (complete, my own route and constants)

Tails by Hoeffding: Pr(|Y| > T) <= 2 exp(-T^2/(2v)), with t2 >= v, t3 >= v+1/2, t4 >= 2v:
RHS(9) <= 2 e^{-v/2}(1 + e^{-1/2} + e^{-15}) for v >= 10. Centre: p(0) >= 1/(4 v I(1,v)) >= 1/(4 v I(1,10)).
e^{v/2}/v is increasing for v >= 2, so it suffices that e^5/10 > 8 I(1,10)(1+e^{-1/2}+e^{-15}).
Certified by interval arithmetic (src/audT3F1_blind.py, logs/audT3F1_blind.out):
I(1,10) in [0.53766, 0.54361]; 14.8413 > 6.9866. At v = 10: centre >= 0.04598 > 0.02155 >= tails.
Status of this sub-case from my side: proved blind in full, by a route different from the document's
(my route quotes Hoeffding; the document's does not - see section 1, external inputs).

### 2.4 Not proved blind

- n >= 1 with v >= 10 (large weights present), and n >= 3 with 0 < v < 10. Plan I wrote down: condition on
  the signing of L; centre = E_L p(-L); each tail = E_L Pr(Y > T - L); use L3 to charge every tail signing
  to "balanced" signings and count multiplicities. Crux expected: (i) number of balanced signings;
  (ii) L3's constant must beat ~2^n / #balanced; (iii) small v, where L4 is unavailable.
  The document follows exactly this plan; its (27) is the ingredient I did not find blind (the j = 0 terms
  need constant 2, which (25)/L3 cannot give).
- Blind side-check (exact ints, exploration only): #signings of n weights with |sum| <= max weight was
  >= C(n, n//2) in every trial n <= 12. Not needed: the document uses the cruder "equal numbers of + and -".

### 2.5 Blind falsifier (exact integer arithmetic; src/audT3F1_fals.py, src/audT3F1_hill.py)

All decisions are comparisons of integer squares with 2S; cross-checked against src/enum.py
(8*strict hits == 4*((2^m - centre) + t2 + t3 + t4)) on the mandatory vectors.

| run | result |
|---|---|
| mandatory (10,10,3,3,3) | n=3, v=0, centre 0/8, tails 0; strict hits 4/32 = 1/8 exactly. Equality 0 = 0. |
| mandatory (7,7,3,3,3,1) | n=3, v~0.2846, centre 0/16, tails 0; strict hits 8/64 = 1/8 exactly. Equality 0 = 0. |
| v = 10 exactly: (11,9,2^10), (17,11,2^10) (weights == h, counted small), (22,18,2^40) | admissible via v>=10 (v==10 detected exactly); slack 252/1024, 252/1024, 399617690334/2^40 |
| exhaustive gcd-1 non-increasing vectors: len 5 <=40, len 6 <=24, len 7 <=16, len 8 <=12, len 9 <=9 | 1,762,477 tested, 253,569 admissible (all via n>=3), 0 violations; 74,416 equalities, ALL with zero tails |
| random seeds 1,2 (6 styles, 40,000 vectors, len<=44) | 14,529 admissible (2,953 via v>=10), 0 violations; smallest slack with nonzero tails ~0.11 |
| boundary seed 7 (rational h: v==10 exactly 2,704 times, a weight == h 4,990 times) | 6,000 tested, 4,841 admissible, 0 violations |
| hill-climb seed 11 (minimise centre/tails with tails>0), 91,050 evaluations | 0 violations; smallest ratio 3 at (372,228,190,186,182,88,3) |

Stage 1 closed and proof (lines 2128-2433) first opened at 2026-12-21T20:46Z (Stage 1 took ~13 min of the 45 allowed).

## 3. Step table, lines 2128-2433

Notation of the document: units h = 1; Y small part (weights w_i <= 1, variance v); Z large part, n weights
b_l > 1; L = sum b_l; Delta = sum (b_l^2 - b_l); p_x = Pr(|Y-x| <= 1); f = ramp; F(t) = E[e^{tY} f(Y)];
Q_Y(T) = Pr(Y > T). "rederived" = derived by me from the preceding lines without relying on the text.
The accounting identities behind (28) and behind the v >= 10 total were also checked as exact rational
identities for n <= 9 (logs/audT3F1_misc.out, part b).

| lines | content | status |
|---|---|---|
| 2133 | scale by h | rederived. Implicit h > 0; h = 0 iff a = b and V = 0, then (9) is 1 >= 0 and v is 0/0, n = 0 (hypothesis void). |
| 2135-2144 | R = Y + Z; L, Delta; scaled variance v + L + Delta | rederived (V/h^2 = v + sum b_l^2). Split matches the statement: weight == h goes to Y. |
| 2146-2160 | p_x (closed window), ramp f, F | definitions; identical to my blind L2 choice. |
| 2162-2172 | F' - sum w_i tanh(t w_i) F = (1/2) sum w_i E[e^{tY_i}/cosh(t w_i) (f(Y_i+w_i) - f(Y_i-w_i))] | rederived blind (L1); also verified as an identity on 9,000 (instance, t) pairs (lemma run). |
| 2174 | positive difference needs an endpoint in [x-1,x+1]; probability <= 2 p_x | rederived blind (L2). Needs the CLOSED window and w_i <= 1; holds with equality allowed (w_i = 1). |
| 2176 | difference <= w_i if Y_i <= x+1; <= w_i/2 if Y_i > x+1 and then the exponential factor <= 2e^{t(x+1)} | **rederived with repair R1.** Y_i > x+1: f(Y_i+w_i) = 1 and f(Y_i-w_i) > 1 - w_i/2, so difference < w_i/2. Omitted justification: a positive difference forces Y_i - w_i < x+1, so Y_i < x+1+w_i and e^{tY_i}/cosh(t w_i) < e^{t(x+1)} e^{t w_i}/cosh(t w_i) <= 2 e^{t(x+1)} (e^u/cosh u = 2/(1+e^{-2u}) <= 2). The suggested repair is CONFIRMED (I had derived it blind). Also implicit: t >= 0, and for Y_i <= x+1 the factor is <= e^{t(x+1)} since cosh >= 1. Both cases give integrand_i <= w_i e^{t(x+1)} 1{difference > 0}. |
| 2178-2183 | (23): F' - v t F <= v e^{t(x+1)} p_x | rederived: (1/2) w_i * w_i e^{t(x+1)} * 2 p_x summed over i = v e^{t(x+1)} p_x; left side uses tanh(t w_i) <= t w_i and F >= 0. **The constant is exactly the stated one (v, not 2v).** Valid for t >= 0 and every real x. Sharp: lhs/rhs up to 0.988 observed. |
| 2185-2191 | (24): v p_x >= E[1_{Y>0} Y (f(Y) - f(-Y))] | rederived: (23) at t = 0 is E[Y f(Y)] <= v p_x; symmetry of Y folds the negative half. |
| 2193-2198 | Q_Y(x+1) <= v p_x/(x+1); F(0) <= (1+v) p_x | rederived. For y > x+1 (x >= 0): f(y) = 1, f(-y) = 0, so g(y) = y > x+1. F(0) <= p_x + Q_Y(x+1) and x+1 >= 1. Uses x >= 0. |
| 2200-2214 | (25): Q_Y(T) <= C_eta(D,v) e^{-Dz} p_x | rederived in full: (F e^{-vt^2/2})' <= v p_x e^{t(x+1)-vt^2/2}; integrate over [0,D]; F(D) >= e^{DT} Q_Y(T) because T >= x+1; e^{t(x+1)} <= e^{D Delta} e^{(1+eta)t} for t <= D because x <= Delta+eta; -DT <= -D(v+Delta+z). Exponent bookkeeping gives exactly e^{(D^2/2-D)v} e^{-Dz}. Hypotheses needed: D > 0, x >= 0, Delta >= 0, T >= x+1, T >= v+Delta+z, x <= Delta+eta. |
| 2216-2224 | balanced assignment, x = abs(Z) <= Delta + eta | rederived, and true for EVERY balanced assignment: Z = sum_+ (b_l-1) - sum_- (b_l-1) + (#plus - #minus), and sum (b_l - 1) <= Delta as b_l >= 1. |
| 2226-2236 | B_2r = B_2r-1 = C(2r,r); 2^n Pr(abs(Y+Z) <= 1) >= B_n p | rederived (2 C(2r-1,r) = C(2r,r); p_x = p_{-x} by symmetry; drop the unbalanced assignments). Counts verified by enumeration n <= 12. |
| 2238-2247 | (26): thresholds >= v+Delta+2j, +1/2, +n | rederived from (10): t2 >= V, t3 >= V + 1/2 (uses d >= 0), t4 >= 2V; Z <= L - 2j; V = v+L+Delta; L >= n. Verified exactly on every (assignment, threshold) of 2,614 vectors. |
| 2249-2271 | case v >= 10 | rederived. All thresholds >= v + Delta >= Delta + eta + 1 >= x+1. C_eta(1,v) <= e^{-v/2}(1+v+v e^{2/v}) <= e^{-v/2}(1+9v/4) < 1/6 (e^{1/5} <= 5/4; decreasing for v > 14/9; at v = 10 it is 23.5/e^5 and 23.5/141 = 1/6 exactly). Sum over assignments: sum_j C(n,j) e^{-2j} = (1+e^{-2})^n; the not-displayed factor is 2 C (1 + e^{-1/2} + e^{-n}) < (1/3)(2 + e^{-1/2}) = 0.8689 < 1 for all n >= 0. (1+e^{-2})^n <= 2^{n/2} <= B_n. Covers v = 10 exactly and every n >= 0 (n = 0: x = 0, B_0 = 1). |
| 2273-2290 | (27), branch v >= x+1 | **rederived with repair R2**: "(24) immediately" needs one line: T = v + Delta >= max(v, x+1), so for y > T, g(y) = y > T and T Q_Y(T) <= v p, hence Q_Y(T) <= p; Q_Y(T+1/2) <= Q_Y(T). |
| 2292-2318 | (27), branch v < x+1 | **rederived with repair R3.** g(y) >= (v+c) min((v+c)/2, 1) for y > T + c: verified in both sub-cases (x+y >= 1: f(-y) = 0 and y-x+1 > v+c using x <= Delta+1; x+y < 1: f(y)-f(-y) = y exactly). Lower bounds v - 1/2 and v: (v-1)^2 >= 0 and (v-1/2)^2 >= 0. Pointwise inequality: y >= x+1: beta g = 2y/(x+1) >= 2; window: 0 <= alpha; 1 <= 2 - beta/2; 2 <= 2. Missing case R3: 0 < y < x-1 is not mentioned; there the left side must be 0, true because T >= Delta >= x - eta >= x - 1. Then expectation + (24): alpha p + beta v p = 2p. |
| 2320-2334 | (28) | **rederived with repair R4**: 2^n RHS(9) = 2 sum_sigma sum_k Q_Y(t_k - Z_sigma). j = 0, k = 2,3: 2 * 2p = 4p by (27). j >= 1, k = 2,3: C q^j (1 + e^{-D/2}), summing to ((1+q)^n - 1)(1+e^{-D/2}). k = 4: C q^j e^{-nD}. Not stated in this case (R4): (25) needs T >= x+1; true since j >= 1 gives T >= Delta + 2 and k = 4 gives T >= Delta + n >= Delta + 3, while x <= Delta + 1. |
| 2336-2341 | constants table (9, 61/5; 3, 31/8) | reproduced two ways (document's method; my own direct grid bound). Section 4. |
| 2345-2351 | row v >= 7/2, D = 3/2 | rederived: D^2/2 - D = -3/8; integral <= (3/2) e^{(1+eta)^2/(2v)}; monotone decrease for v >= 7/2 checked from the derivative (both brackets negative); values at 7/2 reproduced. |
| 2353-2380 | I_eta(v) table and trapezoid bound | rederived: D = 2 gives D^2/2 - D = 0 so C_eta(2,v) = 1 + v + v I_eta(v); chord gap of the concave exponent on a step of 1/3 is (v/2)(1/6)^2 = v/72; convexity of exp. All 16 entries reproduced (three ways). |
| 2382-2396 | convexity in v, Bernstein coefficients | rederived (formula for the middle coefficient re-derived and checked as a polynomial identity); maxima 87/10 <= 9 and 61/5 = 61/5. |
| 2398-2408 | rational enclosure of e^t | rederived (geometric tail with ratio t/22); checked against my interval exp on t = k/8, 0 <= t <= 8. |
| 2410-2419 | four final rational expressions < 6 | reproduced exactly: 5.96307, 5.94454, 5.89458, 5.95779; each auxiliary bound (55/54, 11/8, 1/400, 21/20, 3/2, 1/80, 1/2000) verified. |
| 2421-2431 | G_n for n >= 5 | rederived: G_n dominates all four combinations (2C <= 122/5, 1+q <= 21/20, 1+e^{-D/2} <= 3/2, e^{-nD} <= e^{-15/2} <= 1/1000); G_5 = 14.143, G_6 = 16.480 < 20; 2G_n - G_{n+2} = A + Bc r^n (2 - r^2) > 0 since 32.8704 > 32.6; B_{n+2}/B_n = 2(2r+1)/(r+1) >= 2. |
| 2433 | conclusion | follows: 2^n RHS(9) <= bracket * p <= B_n p <= 2^n * centre, for every v >= 0 when n >= 3 and every n >= 0 when v >= 10. |

Repairs in one place: R1 (line 2176, omitted justification of the factor 2e^{t(x+1)}; also t >= 0);
R2 (line 2290, T >= max(v, x+1)); R3 (line 2316, the case 0 < y < x-1); R4 (line 2320, T >= x+1 for the
remaining thresholds). None changes a constant. No step is disputed.

## 4. Constants table

Method codes: X = exact Fractions; IV = my outward-rounded interval arithmetic (src/audT3F1_iv.py, 192-bit
fixed point, own exp/sqrt/quadrature, self-tested against 39-digit values of e, pi, ln 2, tanh(1/2));
T = the document's own rational Taylor enclosure, implemented by me; G = my direct monotone grid bound
(independent of the document's route: I_eta decreasing in v, so on a cell [v1,v2] the value is
<= e^{(D^2/2-D)v1}(1+v2+v2 I_eta(v1))). All from logs/audT3F1_consts.out (91 checks, 0 failed; the run
was repeated after I sped up my exp routine and printed byte-identical output, same sha256).

| constant (line) | document | my value | method |
|---|---|---|---|
| B_n, n = 0..12 (2229) | C(2r,r) | 1,2,2,6,6,20,20,70,70,252,252,924,924 by enumeration | X |
| e^5 > 141 (2261) | > 141 | 148.413159... | IV, T |
| e^{2/v} <= 5/4, v >= 10 (2258) | implicit | e^{1/5} = 1.221403 | IV |
| C_eta(1,v) < 1/6, v >= 10 (2258) | < 1/6 | bound 0.158342 at v=10; true C_0(1,10) in [0.10899, 0.10908], C_1(1,10) in [0.12170, 0.12188] | IV |
| 2C(1+e^{-1/2}+e^{-n}) < 1 (2263-2266, implicit) | implicit | <= 0.868844 | IV |
| 1 + e^{-2} < sqrt 2 (2269) | stated | 1.135335 (square 1.28899 < 2) | IV |
| B_n >= 2^{n/2} (2269) | stated | B_n^2 >= 2^n for n <= 400 + C(2r,r) >= 2^r | X |
| e^{4/7} < 9/5 (2351) | stated | 1.770795 | IV |
| e^{1/7} < 7/6 (2351) | stated | 1.153565 | IV |
| C_0(3/2,v) <= 3, v >= 7/2 (2341) | 3 | document's bound at 7/2: 2.859680; G: sup <= 2.295724 | IV, G |
| C_1(3/2,v) <= 31/8, v >= 7/2 (2341) | 31/8 = 3.875 | document's bound at 7/2: 3.754592; G: sup <= 3.154886 | IV, G |
| I_0(i/2), i = 0..7 (2361-2370) | 13/2, 41/10, 29/10, 11/5, 9/5, 3/2, 13/10, 6/5 | trapezoid bounds 6.448105, 4.079118, 2.841984, 2.146538, 1.725860, 1.453380, 1.265906, 1.130148; true values <= 6.3934, 4.0645, 2.8252, 2.1217, 1.6945, 1.4175, 1.2268, 1.0885 | IV, T, quadrature |
| I_1(i/2), i = 0..7 (2361-2370) | 28, 151/10, 9, 59/10, 21/5, 16/5, 13/5, 11/5 | trapezoid bounds 27.784358, 15.041401, 8.944324, 5.834896, 4.136300, 3.141432, 2.518600, 2.104376; true values <= 26.835, 14.797, 8.859, 5.773, 4.071, 3.072, 2.447, 2.032 | IV, T, quadrature |
| closed forms I_0(0) = e^2 - 1, I_1(0) = (e^4-1)/2 | <= 13/2, <= 28 | 6.389056, 26.799075 | IV |
| C_0(2,v) <= 9 on [0,7/2] (2340) | 9 | max Bernstein coefficient 87/10; G: sup <= 8.350959; true C_0(2,7/2) in [8.2947, 8.3095] | X, G |
| C_1(2,v) <= 61/5 on [0,7/2] (2340) | 61/5 | max Bernstein coefficient 61/5 exactly (at v = 7/2: 1 + (7/2)(1 + 11/5)); G: sup <= 11.729852; true C_1(2,7/2) in [11.568, 11.611] | X, G |
| 1+e^{-4} <= 55/54; 1+e^{-1} <= 11/8; e^{-6} <= 1/400 (2414) | stated | e^4 = 54.598 >= 54; e = 2.71828 >= 8/3; e^6 = 403.43 >= 400 | IV |
| 1+e^{-3} <= 21/20; 1+e^{-3/4} <= 3/2; e^{-9/2} <= 1/80 (2415) | stated | e^3 = 20.0855 >= 20; e^{3/4} = 2.117 >= 2; e^{9/2} = 90.017 >= 80 | IV |
| e^{-8} <= 1/2000 (2416) | stated | e^8 = 2980.96 | IV |
| n=3, D=2 bracket (2414) | < 6 | 37558757/6298560 = 5.963070; with exact exponentials 5.931583 | X, IV |
| n=3, D=3/2 bracket (2415) | < 6 | 15218011/2560000 = 5.944536; exact exponentials 5.890204 | X, IV |
| n=4, D=2 bracket (2416) | < 6 | 14850937/2519424 = 5.894576; exact exponentials 5.860517 | X, IV |
| n=4, D=3/2 bracket (2417) | < 6 | 190649243/32000000 = 5.957789; exact exponentials 5.913180 | X, IV |
| G_5, G_6 < 20 (2431) | < 20 | 14.143046, 16.480199 | X |
| G_{n+2} < 2 G_n (2431) | stated | Bc(2-r^2) = 32.870399 > 32.6 = -A, all n >= 0; also numerically 5 <= n <= 300 | X |
| e^{-nD} <= 1/1000, n >= 5 (2427) | implicit | e^{15/2} = 1808.04 | IV |
| B_{n+2} >= 2 B_n (2431) | stated | n <= 400 and ratio 2(2r+1)/(r+1) | X |
| (28) bracket < B_n, 5 <= n <= 60, both rows | via G_n | largest bracket/B_n = 0.3586 at n = 5, D = 2 | IV |
| Taylor enclosure (2398-2406) | stated | contains my interval e^t at t = k/8, 0 <= t <= 8 | X vs IV |

Tightest places: C_1(2,v) <= 61/5 is attained by the Bernstein bound (true sup <= 11.73); final n = 3
brackets 5.963 and 5.945 against 6; e^3 = 20.086 >= 20; e^5 > 141 exactly what line 2258 needs. All hold.

## 5. Boundary / convention findings

- **v = 10 exactly: covered.** Case v >= 10 uses only non-strict facts at v = 10 (bound 23.5/e^5 < 1/6, monotone
  decrease for v >= 10). Instantiated on vectors with v == 10 detected exactly, e.g. (11,9,2^10), (17,11,2^10),
  (22,18,2^40) and 2,704 random ones (falsifier) / chain runs.
- **Weight equal to h: counted small, and the proof needs exactly that reading of "small" to be <= .**
  Line 2174 uses 2w_i <= 2 together with the CLOSED window; with an open centre the step would fail at w_i = 1.
  Conversely the large part only ever uses b_l >= 1 (lines 2224, 2238-2245), so the proof also covers the
  variant in which weights == h are counted as large. That variant (not claimed by the statement) was attacked:
  0 violations (logs/audT3F1_conv_41.out, part A). So the convention at the boundary is harmless either way.
- **n counted strictly (> h):** as stated; see previous item.
- **n >= 3 with any v >= 0: covered.** Rows 0 <= v <= 7/2 (D = 2) and v >= 7/2 (D = 3/2) cover all v >= 0
  (v = 7/2 is in both). (27) holds for all v >= 0 (two branches).
- **Empty small part (v = 0):** Y = 0, F constant, (23) is 0 <= 0, C_eta(2,0) = 1; p = 1{x <= 1}; all links are
  equalities or trivial. My L0 gives this case directly (tails vanish).
- **Equality cases (10,10,3,3,3), (7,7,3,3,3,1):** p = 0 (every balanced assignment has abs(Z) = b_1 and the
  closed window [b_1 - 1, b_1 + 1] contains no atom of Y: b_1 = 2.295 with Y = 0, resp. b_1 = 1.6005 with atoms
  +-0.5335), so the chain reads 2^n RHS(9) = 0 <= bracket * 0 = B_n * 0 <= 2^n centre = 0: tight at every link,
  as 0 = 0. The numerical comparisons bracket < B_n are not tight there but are multiplied by p = 0. The proof
  is therefore consistent with non-strictness: it never divides by p and never needs p > 0.
- **d = 0:** only d >= 0 is used (t3 >= V + 1/2). Fine. The proof never uses that a, b are the two largest.
- **h > 0 small / large weights much bigger than h:** Delta is then huge but C_eta(D,v) does not depend on
  Delta (the factor e^{D Delta} cancels in (25)). Checked on (1000,999,30,29,28,2,1) and (100000,100000,3,3,3).
- **h = 0:** R = 0; v undefined; not an admissible case; (9) trivially true.
- **Downstream use "for n <= 2 only v <= 10 remains":** correct; in fact only v < 10 remains.

## 6. Runs (all logged in logs/runs.jsonl by src.runlog; hash = first 16 hex of output sha256)

All commands were run from the repo root as `python3 -m src.runlog --range "..." [--seed S] -- <command>`
(heavy ones under `nice -n 10`, `timeout 580`). Output file = logs/audT3F1_<name>.out.

| utc | command | seed | exit | wall s | output sha256 | result |
|---|---|---|---|---|---|---|
| 20:36:49 | `python3 -m src.audT3F1_fals mandatory` | - | 0 | 0.04 | 10525faa2e2337cc | both mandatory vectors: n=3, 0 >= 0, hits exactly 1/8; v==10 vectors pass |
| 20:37:06 | `python3 -m src.audT3F1_fals exh 5 40` | - | 0 | 8.3 | 7e54beb342dedf86 | 1,036,667 tested, 163,017 admissible, 0 violations |
| 20:37:11 | `python3 -m src.audT3F1_fals exh 6 24` | - | 0 | 5.0 | b5d28d9319785ac0 | 460,900 / 69,952 / 0 |
| 20:37:14 | `python3 -m src.audT3F1_fals exh 7 16` | - | 0 | 2.5 | 3e1b6edb24418c23 | 166,747 / 16,156 / 0 |
| 20:37:15 | `python3 -m src.audT3F1_fals exh 8 12` | - | 0 | 1.5 | 0261b9844cde674a | 74,129 / 3,840 / 0 |
| 20:37:16 | `python3 -m src.audT3F1_fals exh 9 9` | - | 0 | 0.6 | e9c9ee31fe3d1f6c | 24,034 / 604 / 0 |
| 20:37:22 | `python3 -m src.audT3F1_fals rand 1 20000` | 1 | 0 | 5.8 | 798317cf4dbf6952 | 7,264 admissible, 0 violations |
| 20:37:27 | `python3 -m src.audT3F1_fals rand 2 20000` | 2 | 0 | 5.8 | a553ae75968f765c | 7,265 admissible, 0 violations |
| 20:37:28 | `python3 -m src.audT3F1_fals boundary 7 6000` | 7 | 0 | 0.9 | fff890cb9303fa44 | 4,841 admissible (v==10 exact 2,704x; weight==h 4,990x), 0 violations |
| 20:42:35 | `python3 -m src.audT3F1_blind` | - | 0 | 3.4 | 6f2a36ce218db444 | my blind n=0, v>=10 proof constants certified |
| 20:44:35 | `python3 -m src.audT3F1_hill 11 60 1500` | 11 | 0 | 230.9 | ed818bbfd4c2bf8c | 91,050 evaluations, 0 violations, min centre/tails = 3 |
| 20:54:12 | `python3 -m src.audT3F1_consts` | - | 0 | 139.0 | c83e4799bab9d29f | 91 checks, 0 failed |
| 21:13:44 | `python3 -m src.audT3F1_consts` (rerun, faster exp) | - | 0 | 27.0 | c83e4799bab9d29f | identical output |
| 21:14:36 | `python3 -m src.audT3F1_chain fixed` | - | 0 | 0.6 | 032e5e0a4fd95231 | 14 fixed vectors, 333 links, 0 failed |
| 21:15:27 | `python3 -m src.audT3F1_misc` | 5, 3 | 0 | 0.4 | 2e7d5723043f1b19 | side checks (a) exploration, (b) accounting identities, (c) by-product equality vector |
| 21:16:03 | `python3 -m src.audT3F1_chain vec 21 500` | 21 | 0 | 86.9 | a1800969638696f5 | 500 vectors, 11,966 links, 0 failed; 222 with nonzero tails |
| 21:18:45 | `python3 -m src.audT3F1_chain vec 22 500` | 22 | 0 | 161.9 | 3fda6f9f4ffc2dd6 | 500 / 11,999 / 0; 200 with nonzero tails |
| 21:20:10 | `python3 -m src.audT3F1_chain vec 23 500` | 23 | 0 | 85.2 | 51c8841b66ea780c | 500 / 11,927 / 0; 233 with nonzero tails |
| 21:21:04 | `python3 -m src.audT3F1_chain lemma 31 1500` | 31 | 0 | 53.9 | 91bcb1e044f88229 | identity 9,000; per-i bound 42,948; (23) 9,000; (24) 1,500; (25) core 18,000: 0 failed |
| 21:21:16 | `python3 -m src.audT3F1_conv 41 20000 3000` | 41 | 0 | 11.7 | 98038aa3c14af2db | A: 16,981 newly admissible, 0 violations; B: (27) 9,000 cases + 57,144 pointwise, 0 failed |
| 21:23:21 | `python3 -m src.audT3F1_chain vec 24 500` | 24 | 0 | 53.5 | 32c884a415c46832 | 500 / 11,978 / 0; 209 with nonzero tails (non-vacuity counters added) |
| 21:24:03 | `python3 -m src.audT3F1_chain vecT 51 600` | 51 | 0 | 22.4 | 8c3dd20ccd7d715d | 600 tail-heavy vectors, 14,104 links, 0 failed; (25) applied to a nonzero tail 2,644 times |

Superseded runs, kept in runs.jsonl for the record (same commands, earlier code states):
20:59:06 chain fixed (032e5e0a..., identical output); 21:01:32 chain vec 21 **exit 1** (cee70701...,
kept as logs/audT3F1_chain_vec_21_aborted.out): 2 "failures", both on vectors with empty small part
(2792,2312,680,640,560,560,560,440) and (131,80,33,32,31,23), at my link "integrated (23)", which for v = 0 is
the exact EQUALITY F(D) = F(0) of one irrational number with itself - a certain "<=" between two enclosures of
the same number cannot succeed. Checker artifact, not a defect of the proof; fixed by testing overlap when
v == 0 exactly (61 such links in seeds 21-24). 21:03:34, 21:07:41, 21:10:28 chain vec 21/22/23 and 21:11:54
lemma, 21:12:09 conv: same results as the final runs (0 failures); they were repeated only because I replaced
two float tolerances in decision code by exact Fraction comparisons.

Notes: logs/audT3F1_chain_vec_21_aborted.out is the COMPLETED 21:01:32 run (exit 1), the file name
notwithstanding. The final runs "chain fixed", "vec 21-23", "lemma 31" and "conv 41" used the chain code
as it was at 21:14Z; "vec 24" and "vecT 51" used the same code plus diagnostics-only counters and the
targeted generator (the listed sha256 of src/audT3F1_chain.py is that last state).

Chain diagnostics (floats, printing only): largest lhs/rhs seen - (23): 0.988 (it is sharp; e.g. one weight
w = 1, x slightly above 0 gives ratio -> 1 at t = 0); per-i bound: 0.986; (24): 0.918; (25) as used: 0.029;
(25) core with T = x+1: 0.296; (27): 1/2; first link B_n p <= 2^n centre: frequently an equality;
end to end tails/centre: 1/3 at most.

Code (sha256 prefix): src/audT3F1_fals.py 628a8448a98aa03d, audT3F1_hill.py 19cd7a7ef8313e8c,
audT3F1_iv.py e0ef5f9a7b9c10ef, audT3F1_blind.py 239ce8b6141111a9, audT3F1_consts.py 3d56cc90c6638e1f,
audT3F1_chain.py 47d27dd0ea597f18, audT3F1_conv.py 9a5be16fd896ef1d, audT3F1_misc.py 5ea9ac6b5f6179ca.

## 7. Draft claims.jsonl record (for the director; I did not edit claims/claims.jsonl)

The existing record for this theorem is C-0062. Proposed update of its fields from this audit (the director
should merge the reviewer field with what is already there):

```json
{"id": "C-0062",
 "statement": "External Theorem 3 (memos/external_round3.md lines 2112-2433). For every finite real weight vector with a >= b >= 0 the two largest magnitudes, R = sum_{i>=3} a_i e_i, V = Var R, H = sqrt(2(a^2+b^2+V)), h = H-a-b, d = a-b, t2 = H-d, t3 = H+d, t4 = 2H-h, v = h^-2 * sum_{i>=3, |a_i|<=h} a_i^2 and n = #{i>=3 : |a_i| > h}: if v >= 10 or n >= 3 then Pr(|R| <= h) >= Pr(|R| > t2) + Pr(|R| > t3) + Pr(|R| > t4) (closed centre, strict tails, non-strict >=; equality 0 = 0 at (10,10,3,3,3) and (7,7,3,3,3,1)).",
 "assumptions": "Finite number of real weights; iid uniform signs; h > 0 (h = 0 iff a = b and V = 0, then the inequality is 1 >= 0 and v is undefined). A weight with |a_i| = h is small. The proof uses only d >= 0, not that a, b are the two largest. Conversion to Pr(sum a_i e_i > sqrt(2) |a|) <= 1/8 needs C-0013.",
 "boundaries": "Covers v = 10 exactly (any n >= 0) and every n >= 3 with any v >= 0. NOT covered: n <= 2 with v < 10. Not covered: infinite sequences.",
 "status": "CHECKED",
 "author": "external round 3 (memos/external_round3.md lines 2112-2433)",
 "reviewer": "auditor T3-F1 (memos/audit_T3_F1.md, auditor model Fable, 2026-12-21): blind stage 20:33-20:46Z (proved blind: identity (10), the derivative identity, the remainder bound incl. the line-2176 repair, a (25)-type bound, and the case n = 0, v >= 10 by its own route), then every displayed step of lines 2128-2433 rederived; four one-line repairs (2176, 2290, 2316, 2320), none changing a constant; all 91 constant checks reproduced with own exact-rational / interval code; proof chain instantiated link by link on 2,614 admissible integer vectors (62,307 links, 0 failures) and the lemmas (23),(24),(25),(27) stress-tested separately (0 failures). No disputed step. Proof is self-contained: no use of the target, of (9) for another vector, of Tomaszewski/Keller-Klein or of any quoted concentration inequality; only identity (10) (pure algebra) from outside the lines. Disclosure: at 21:02Z, after its rederivation and constants run, this auditor saw the existing reviewer field of C-0062 while listing claim ids.",
 "dependencies": ["C-0013"],
 "first_disputed_step": null,
 "provenance": "memos/audit_T3_F1.md; logs/runs.jsonl output sha256 prefixes c83e4799bab9d29f (python3 -m src.audT3F1_consts), 032e5e0a4fd95231 (chain fixed), a1800969638696f5 / 3fda6f9f4ffc2dd6 / 51c8841b66ea780c / 32c884a415c46832 (chain vec 21-24), 8c3dd20ccd7d715d (chain vecT 51), 91bcb1e044f88229 (chain lemma 31), 98038aa3c14af2db (conv 41), 10525faa2e2337cc (fals mandatory), ed818bbfd4c2bf8c (hill 11)",
 "next_test": "Exact search in the complement n <= 2, 9 <= v < 10 (where Theorem 3 is silent) and around the by-product equality vector (313,217,104,32,32) (n = 1, two weights == h, v = 2, Pr = 1/8 exactly).",
 "created": "2026-12-21", "updated": "2026-12-21"}
```

By-product (not part of Theorem 3; EXACT-FINITE, logs/audT3F1_misc.out part c): (313,217,104,32,32) has
H = 562, h = 32, strict hits 4/32 = 1/8 exactly, with n = 1 and two residual weights exactly equal to h
(v = 2). It lies OUTSIDE Theorem 3's hypotheses as stated (n = 1, v < 10), so the remaining region n <= 2,
v < 10 contains equality cases and any argument for it must be non-strict as well. (It is covered by the
proof-implied variant in which weights == h count as large; the convention run found 39 such equalities.)

## 8. What I did NOT check; deviations; uncovered regions

Not checked:
- The equivalence of (9) with the target (C-0013): excluded by instruction. I rederived it in two lines and
  used it only as a consistency check of my own code (exact identity 8*strict = 4*((2^m - centre)+t2+t3+t4) on
  the mandatory vectors; centre and tail counts of the chain agree with the independent falsifier on all 2,614
  vectors).
- Anything in memos/external_round3.md outside lines 568-614 and 2108-2433 (except the grep hit at line 1019).
- My interval library is unreviewed. Its checks: self-test against 39-digit constants; agreement with the
  document's rational Taylor enclosure at 65 points; the I-table also verified with that rational enclosure
  alone (no use of my exp).
- Infinite weight sequences. Real (irrational-ratio) vectors are covered by the proof only; all my numerical
  instances are integer vectors (h irrational or rational) or rational small parts.

Uncovered regions of my numerical work (for logs/uncovered.md - I did not write to that shared file):
- falsifier: exhaustive only for length <= 9 with small entries (5: <=40, 6: <=24, 7: <=16, 8: <=12, 9: <=9);
  the v >= 10 region (needs >= 12 weights) only by random / structured sampling (2,953 + 4,841 admissible).
- chain instantiation: n <= 9 large weights; analytic links (F, (23), (24)) only when the small part has
  <= 400 distinct sums (all of seeds 21-24, 560 of the 600 targeted vectors).
- direct sup bounds for C_eta: grids of 140 cells on [0,7/2] and step 1/8 on [7/2,40] plus an analytic tail.

Deviations from the protocol (all disclosed):
- D1. Stage 1 used 13 of the 45 minutes; it was closed once the blind proof of the n = 0, v >= 10 case,
  the lemmas L0-L4 and the falsifier results were recorded.
- D2. At 21:02Z, to choose the format of the draft record, I listed the id / status / author / reviewer
  fields of claims/claims.jsonl and thereby saw the reviewer field of C-0062 (an earlier auditor's verdict
  on this same theorem: CHECKED, no disputed step, line-2176 repair supplied). My line-by-line rederivation
  (20:46-20:50Z) and the constants run (20:54Z) were complete before that; the Stage 3 runs and the
  wording of this memo came after. I did not open memos/audit_T3.md, memos/audit_T3_F2.md, any src/audB3_* or
  src/audT3F2_* file, any logs/audB3_* or logs/audT3F2_* file, or HINTS.md.
- D3. One grep on memos/external_round3.md for the definition of Q returned line 1019 (outside the assigned
  proof lines); notation only.
- D4. First chain run of seed 21 exited 1 because of an artifact of my checker (section 6). While fixing it I
  stopped my own leftover processes of that batch (seed 22, started 21:01Z, never completed; no log record).
- D5. Floats: printed diagnostics only. Two float tolerances had slipped into decision code of the chain
  checker (interval-width tests); replaced by exact Fraction comparisons and the affected runs repeated.
  src/audT3F1_iv.py has a `log` routine seeded by a float (then verified by interval exp); it is used only in
  the library self-test, in no audit check.
- No network access was used. No git add/commit/push. claims/claims.jsonl, the external documents and other
  people's files were not edited.
