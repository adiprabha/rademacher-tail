# Audit T3-F2 — external round 3, Theorem 3 (v >= 10 or n >= 3 implies (9))

Auditor: T3-F2 (second, independent reviewer). Model: claude-fable-5-2. Date: 2026-12-21, started 20:33Z.
Files of mine: memos/audit_T3_F2.md, src/audT3F2_{fals,const,chain,slack}.py, logs/audT3F2_*.out.
Not read (per protocol): memos/audit_T3.md, memos/audit_T3_F1.md, src/audB3_*, src/audT3F1_*, logs/audB3_*, logs/audT3F1_*, HINTS.md.

STATUS OF THIS MEMO: COMPLETE.

## 0. One-page summary

- Definitions. Signs iid uniform +-1; a >= b >= 0 the two largest magnitudes; R = sum_{i>=3} a_i e_i; V = Var R;
  H = sqrt(2(a^2+b^2+V)); h = H-a-b; d = a-b; t_2 = H-d, t_3 = H+d, t_4 = 2H-h.
  (9): Pr(|R| <= h) >= Pr(|R| > t_2) + Pr(|R| > t_3) + Pr(|R| > t_4).
  v = h^-2 sum_{i>=3, |a_i|<=h} a_i^2; n = #{i>=3 : |a_i| > h}.
- Precise claim audited. For every finite real weight list with h > 0: (v >= 10 or n >= 3) implies (9).
- Proof status. Every displayed step of memos/external_round3.md lines 2128-2433 rederived by me; five steps
  needed a one-line repair that the document omits (section 1: R1-R5); none is disputed. All 16 table entries,
  both row constants, the four final brackets and the n >= 5 induction reproduced with my own exact rational code.
- Self-containedness (director's question, section 10). The proof invokes no statement about sign sums that is not
  proved inside lines 2128-2433: none. Its only input from outside those lines is the algebraic identity (10)
  (line 2247), plus definitions and h > 0.
- Sources read. memos/external_round3.md (local file, sha256 ab80bb8347138d75..., 4623 lines), lines 568-614,
  2108-2433, plus one grep hit at line 1019 (definition Q_T(t) = Pr(T > t)); read 2026-12-21. No URL was fetched.
- Worst example found (exact). (6,4,3,3,3,2), (4,3,2,2,2,1,1), (12,9,7,7,7,4), (51,31,21,21,21,20): tails/centre = 1/3
  (e.g. centre 6/16 against tails 2/16), n = 3, v < 1. Under v >= 10 with n <= 2 the largest tails/centre seen is
  4/429 ~ 0.0093. Equality in (9) under the hypothesis occurs only as 0 = 0 (3,873,942 instances, all with n >= 3).
- Falsification tests run. 570,552,047 exact integer vectors (161,733,580 inside the hypothesis) and 12,500 exact rational
  configurations: no violation of Theorem 3; per-inequality attacks on (23), (24), (25), (26), (27), (28): no failure
  inside the stated hypotheses, failures exactly where a hypothesis is dropped (t < 0, x < 0, x > Delta+1).
- Next step. Nothing further is needed for Theorem 3 itself. Downstream must handle n <= 2, v < 10 and h = 0 separately.

## 1. Verdict

**CHECKED.**  `first_disputed_step: null`.

What this covers: Theorem 3 exactly as stated in the task (closed centre, strict tails, v >= 10 inclusive, a weight equal
to h counted as small, n counted with strict >, any finite number of real weights, no lattice assumption), for h > 0.
For h = 0 the quantity v is undefined (0/0); that case is V = 0, d = 0, where (9) is the trivial 1 >= 0 (document line 587).

Basis: (i) I rederived every step by hand (section 3 gives the derivation, not just a tick); (ii) every numerical constant
was recomputed with my own exact rational code and my own enclosure of exp (section 4); (iii) the two rows of the C_eta
table were additionally confirmed by a second, different rigorous method (interval sweep in v, section 4, block G);
(iv) each inequality of the chain was attacked separately in exact arithmetic where possible (section 5).

How much of this was blind: in Stage 1 (section 2.1) I derived, before opening the proof, the trivial region v = 0,
the threshold shift behind (26), and the differential inequality (23) with the same constant and the same case analysis.
I did NOT find blind the elimination of F(0) through (24), inequality (27), or the balanced-signing count; those were
rederived step by step after reading.

Repairs (the argument as written is incomplete at these points; each repair is one or two lines and is mine):
- R1 (line 2181, (23)): the inequality needs t >= 0, which the document does not state. It is false for t < 0 (exact
  counterexamples in logs/audT3F2_t23_s14.out, test T4n). It is only ever used on [0, D], so nothing breaks.
- R2 (line 2176): "the exponential factor is at most 2e^{t(x+1)}" is unjustified in the document. Confirmed: a positive
  difference with Y_i > x+1 forces Y_i - w_i < x+1, so e^{tY_i}/cosh(t w_i) < e^{t(x+1)} e^{t w_i}/cosh(t w_i) < 2e^{t(x+1)}
  for t >= 0. (I had derived exactly this, blind, in Stage 1, section 2.1(c).) The companion claim "difference <= w_i/2"
  needs w_i <= 1 (so that Y_i - w_i > x >= x-1 lies on the linear part of f).
- R3 (line 2290): "follows immediately from (24)" needs: for y > T >= v >= x+1, g(y) = y > v, hence
  1_{y>T} + 1_{y>T+1/2} <= 2 g(y)/v on y > 0.
- R4 (line 2316): the pointwise inequality is not argued for 0 < y < x-1; there the left side is 0 because
  y < x-1 <= Delta <= T.
- R5 (line 2266): the bound by (1+e^-2)^n p uses that each of the three factors e^{-z} in (26) is <= e^{-2j}, so the sum
  is <= 3 C e^{-2j} p and 6C < 1.

Not reproduced: nothing in the logical chain. Two items were confirmed only in the weaker sense stated: (a) inequality
(25) was rederived by hand and attacked numerically with a float value of C_eta (171,363 instances, max ratio 0.35), not with
interval arithmetic; (b) the document's own Taylor enclosure of exp (lines 2398-2408) was verified analytically and for
consistency with mine on t = 0, 1/20, ..., 8, but I did not use it: all constants were checked with my own enclosure.

## 2. Stage 1 record (blind)

Stage 1 began 2026-12-21T20:33:36Z (`date -u`). Files opened in Stage 1: CLAUDE.md, TARGET.md,
memos/external_round3.md lines 568-614 and 2108-2127 only, src/enum.py, src/poly.py, src/runlog.py, claims/README.md.

### 2.1 Blind rederivation (written before opening the proof)

Units h = 1 (h > 0). S = small part (weights 0 < w_i <= 1, variance v), L = large part (n weights u_j > 1, all <= b),
V = v + U, U = sum u_j^2. From (10): t_2 = 1+2b = V + (d-1)^2/2 >= V, t_3 = t_2 + 2d, t_4 = 2V + d^2.
By symmetry of R, (9) <=> Pr(|S+L| <= 1) >= 2 sum_j Pr(S+L > t_j).

(a) Trivial region (PROVED by me): if v = 0 then max R = sum u_j < sum u_j^2 = V <= t_2, so all three tails are empty
and (9) is 0 <= centre. This is the mechanism behind both mandatory vectors being "equality": they are 0 = 0
(centre empty, tails empty), see 2.2. Any proof for n >= 3 must therefore bound the tails by something that
vanishes when no balanced signing puts S+L in [-1,1]; a bound of the form tail <= C * Pr(window) does that, a bound
with an additive Chernoff term does not.

(b) Shift of the tail threshold (PROVED): for a sign pattern tau of L, S + L_tau > t_2 forces
S > v + sum_j (u_j^2 - tau_j u_j) + (d-1)^2/2, and u_j^2 - u_j > 0, u_j^2 + u_j > 2.

(c) Differential inequality (PROVED by me, blind; this is what I expect (23) to be). Fix x, let
f(y) = clamp((y-x+1)/2, 0, 1) and G(t) = E[e^{tS} f(S)]. With Y_i = S - w_i e_i the exact identity
  E[e_i e^{tS} f(S)] = tanh(t w_i) G(t) + E[ e^{tY_i} (f(Y_i+w_i) - f(Y_i-w_i)) / (2 cosh(t w_i)) ]
holds for every real t (uses e^{tw}(1-tanh tw) = e^{-tw}(1+tanh tw) = 1/cosh tw). Hence
  G'(t) = (sum w_i tanh(t w_i)) G(t) + sum_i w_i E[ e^{tY_i} Delta_i / (2 cosh(t w_i)) ],  Delta_i = f(Y_i+w_i)-f(Y_i-w_i) in [0,w_i].
For t >= 0: w tanh(tw) <= t w^2, so the first term is <= t v G(t) (false for t < 0: there w tanh(tw) >= t w^2).
Delta_i = 0 unless x-1-w_i < Y_i < x+1+w_i ("zone"). If Y_i <= x+1: e^{tY_i}/cosh <= e^{t(x+1)} (t >= 0) and Delta_i <= w_i.
If x+1 < Y_i < x+1+w_i: Y_i - w_i > x >= x-1 (needs w_i <= 1) so Delta_i = (x+1+w_i-Y_i)/2 < w_i/2 while
e^{tY_i}/cosh(t w_i) <= e^{t(x+1)} e^{t w_i}/cosh(t w_i) <= 2 e^{t(x+1)}. So always
Delta_i e^{tY_i}/cosh(t w_i) <= w_i e^{t(x+1)} 1{zone}. On the zone at least one of S = Y_i +- w_i lies in [x-1,x+1]
(needs 2 w_i <= 2), so Pr(Y_i in zone) <= 2 p(x), p(x) := Pr(x-1 <= S <= x+1). Result:
  G'(t) <= t v G(t) + v e^{t(x+1)} p(x)      (t >= 0, all w_i <= 1).                         [my (23)]
Integrating: e^{-v eta^2/2} G(eta) <= G(0) + v p(x) I_eta(x), I_eta(x) = int_0^eta e^{s(x+1) - v s^2/2} ds, and
G(eta) >= e^{eta T} Pr(S >= T) for T >= x+1, G(0) = E f(S) (= 1/2 at x = 0; <= 1/2 for x >= 0).
The requirement "t >= 0" and "w_i <= 1 = half-width of the window" are both essential; my constant in front of
v e^{t(x+1)} p(x) is 1. If the document has a smaller constant it needs a finer case analysis and I will test it.

(d) What I could NOT prove blind (plan only): elimination of the additive G(0) term (needs either a lower bound on p(x)
from the same inequality via G(eta) >= prod cosh(eta w_i) - e^{eta(x+1)}, or the absorption
[e^{eta(x+1)-v eta^2/2} - 1] Pr(S >= x+1) <= p(x)(1 + v I_eta)), and the combinatorial comparison of tail sign patterns of L
with centre ("balanced") sign patterns for arbitrary unequal real large weights (e.g. (1.01,1.01,50), where no signing
has |L| small). Expected weak points to examine in Stage 2: (i) validity range of t; (ii) G(0); (iii) monotonicity in
x / D / v used to reduce to a finite table; (iv) balanced signing for odd n and unequal weights; (v) extension to all n;
(vi) v tiny but positive with n >= 3 (e.g. one small weight 1/2 and three large weights 1.01: tail threshold falls
INSIDE the window [x-1,x+1] with x ~ 1; centre 3/8 vs tails 1/8).

### 2.2 Falsifier (own code src/audT3F2_fals.py; exact integer decisions; see docstring for the reductions)

Mandatory vectors (logs/audT3F2_vectors.out): (10,10,3,3,3): N=454, h~1.3073, n=3, v=0, centre 0, tails 0, strict tail
4/32 = 1/8 exactly, (9) holds with equality 0=0. (7,7,3,3,3,1): N=252, h~1.8745, n=3, v~0.2846, centre 0, tails 0,
strict tail 8/64 = 1/8 exactly, equality 0=0. Both confirmed against src/enum.py. 2996 random vectors: my scalar
evaluator, my vectorised evaluator and src/enum.py agree (identity 2*strict = total - centre + tails).

Searches (all exact, no violation of Theorem 3, no violation of (9) even outside the hypothesis):
- exhaustive a <= 12, residual length 1..8: 646,555 vectors, 18,895 in hypothesis (all n >= 3, v < 10);
  1,027 equalities, all 0=0; largest tails/centre = 1/3 at (12,9,7,7,7,4).
- mix (ones/twos/threes + up to 2 extra weights in 2..8, b <= 60, d <= 40): 126,678,930 grid points; hypothesis classes
  n=0,v>=10: 421,503; n=1,v>=10: 889,645; n=2,v>=10: 745,060; n>=3,v<10: 39,918,248; n>=3,v>=10: 629,476;
  9,066 points with v = 10 EXACTLY (convention v >= 10 inclusive exercised); largest tails/centre:
  n=0: 0.0083, n=1: 0.0038, n=2: 0.0016, n>=3 & v<10: 1/3 (at (4,3,2,2,2,1,1)), n>=3 & v>=10: 0.0002.
Observation (NUMERICAL): at v ~ 10 the truth has a factor >= 100 of room; the only tight cases under the hypothesis are
0 = 0 with n >= 3, and the largest positive ratio seen is 1/3 (three large weights just above h, tiny small part).
So the falsifier cannot discriminate a correct proof from an incorrect one near v = 10; the line-by-line check is the audit.

- random quasi-real, seed 31, scale M=12 (h near 12; large weights M+1.. 6M; d in {0,1,2,6,12,24,36,60,108}):
  6,919,191 grid points; hypothesis classes n=0,v>=10: 75,568; n=1: 123,861; n=2: 111,377; n>=3,v<10: 3,087,181;
  n>=3,v>=10: 270,088; 15 points with v = 10 exactly; no violation; largest ratios 0.0082 / 0.0036 / 0.0018 / 1/3 / 0.0009.
  (This run started before a cosmetic edit of the script that added a "weight == h" counter; the src digest in
  logs/runs.jsonl for this run is that of the edited file. Decisions are unaffected.)

### 2.3 Stage 2 start

Proof (memos/external_round3.md lines 2128-2433) first opened at 2026-12-21T20:42:35Z (`date -u` printed 20:42:35Z in the
same tool batch as the first Read of those lines). Stage 1 lasted about 9 minutes of wall clock (limit 45). The
falsifier script was not changed after the proof was opened; three more falsifier runs (rand 32, rand 33, mix_B, section 7)
were executed later with that unchanged script.

## 3. Step table for lines 2128-2433

Notation as in the document: units h = 1; Y = small part (weights w_i in [0,1]), Z = large part (n weights b_l > 1),
L = sum b_l, Delta = sum (b_l^2 - b_l); p_x = Pr(|Y-x| <= 1); f(y) = clamp((y-x+1)/2, 0, 1); F(t) = E[e^{tY} f(Y)];
Q_Y(T) = Pr(Y > T) (definition found at line 1019 of the document).
Status codes: RD = rederived; RR = rederived with a repair (given); CR = cannot rederive. There is no CR row.

| lines | step | status | my derivation / repair |
|---|---|---|---|
| 2133 | scale by h | RD | needs h > 0; h = 0 iff V = 0 and d = 0 (from 2hH = h^2+d^2+2V), treated at line 587, v undefined there |
| 2135-2144 | R = Y+Z, scaled variance v+L+Delta | RD | v + sum b_l^2 = v + L + Delta. Zero weights go to Y. Only w_i <= 1 and b_l >= 1 are ever used, so a weight equal to h may sit in either part |
| 2146-2160 | p_x, f, F for x >= 0 | RD | definitions |
| 2162-2172 | identity for F'(t) | RD | E[e_i e^{tY} f(Y) given Y_i] - tanh(t w_i) E[e^{tY} f(Y) given Y_i] = (1/2) e^{tY_i} [e^{tw}(1-tanh) f_+ - e^{-tw}(1+tanh) f_-] = e^{tY_i}(f_+ - f_-)/(2 cosh t w_i), because e^{tw}(1-tanh tw) = e^{-tw}(1+tanh tw) = 1/cosh tw. Valid for all real t. Verified exactly 3,576 times (T4) |
| 2174 | positive difference needs an endpoint in [x-1,x+1]; probability <= 2 p_x | RD | f_+ > f_- forces Y_i+w_i > x-1 and Y_i-w_i < x+1; if neither endpoint were in the window then 2w_i > 2. Pr(Y in window) = (1/2)Pr(Y_i+w_i in window) + (1/2)Pr(Y_i-w_i in window) >= (1/2)Pr(some endpoint in window). Tight (ratio 1 attained, T4b) |
| 2176 | Y_i <= x+1: difference <= w_i; Y_i > x+1: difference <= w_i/2 and exponential factor <= 2e^{t(x+1)} | RR (R2) | f is (1/2)-Lipschitz over an interval of length 2w_i. For Y_i > x+1 with positive difference: Y_i - w_i in (x, x+1), so difference = (x+1+w_i-Y_i)/2 < w_i/2 (needs w_i <= 1) and Y_i < x+1+w_i gives e^{tY_i}/cosh(t w_i) < 2e^{t(x+1)} (needs t >= 0). For Y_i <= x+1 the factor is <= e^{t(x+1)} (needs t >= 0). In both cases factor times difference <= w_i e^{t(x+1)} |
| 2178-2183 | (23): F' - v t F <= v e^{t(x+1)} p_x | RR (R1) | sum_i (w_i/2) * w_i e^{t(x+1)} * 2 p_x = v e^{t(x+1)} p_x, and sum w_i tanh(t w_i) <= v t with F >= 0. Both the tanh step and the exponential step need t >= 0; the document does not say so. Any real x is allowed here. Constant 1 is optimal at t = 0 (ratio 47/48 attained, T1) |
| 2185-2191 | (24) | RD | (23) at t = 0 is E[Y f(Y)] <= v p_x; symmetry of Y turns E[Y f(Y) 1_{Y<0}] into -E[Y f(-Y) 1_{Y>0}] |
| 2193-2198 | Q_Y(x+1) <= v p_x/(x+1); F(0) <= (1+v) p_x | RD | for y >= x+1 and x >= 0: f(y) = 1, f(-y) = 0 (as -y-x+1 <= -2x <= 0), so the integrand in (24) is y >= x+1; the integrand is >= 0 elsewhere. F(0) <= Pr(x-1 < Y <= x+1) + Pr(Y > x+1) <= p_x (1 + v/(x+1)). Needs x >= 0 (false for x < 0: T2c) |
| 2200-2214 | (25) and the definition of C_eta(D,v) | RD | (e^{-vt^2/2} F)' <= v p_x e^{t(x+1)-vt^2/2} on [0,D]; F(D) >= e^{DT} Pr(Y > T) since f = 1 above x+1 <= T; F(0) <= (1+v) p_x. So Q_Y(T) <= e^{-DT+vD^2/2} p_x [1+v+v int_0^D e^{t(x+1)-vt^2/2} dt]. With x <= Delta+eta: e^{t(x+1)} <= e^{D Delta} e^{t(1+eta)} on [0,D]; with T >= v+Delta+z: e^{-DT} <= e^{-Dv-D Delta-Dz}; and e^{-D Delta}(1+v) <= 1+v. This is exactly C_eta(D,v) e^{-Dz} p_x. z may have either sign. Properties of C_eta used later: increasing in eta; no monotonicity in v or D is used (the document bounds the sup over v-ranges instead) |
| 2216-2224 | balanced signing, x = abs(Z) <= Delta+eta, eta = n mod 2 | RD | Z = sum s_l (b_l-1) + sum s_l; abs(sum s_l) = eta for a balanced signing; abs(sum s_l (b_l-1)) <= sum (b_l-1) <= sum b_l(b_l-1) = Delta because (b_l-1)^2 >= 0. Holds for EVERY balanced signing, in particular the p-minimising one |
| 2226-2236 | B_{2r} = B_{2r-1} = C(2r,r); 2^n Pr(abs(Y+Z) <= 1) >= B_n p | RD | even n: C(2r,r); odd n = 2r-1: C(2r-1,r)+C(2r-1,r-1) = C(2r,r). Pr(abs(Y+Z_s) <= 1) = p_x with x = abs(Z_s) by symmetry of Y; drop the unbalanced signings. n = 0: one (empty) signing, x = 0, B_0 = 1 |
| 2238-2247 | (26) | RD | from (10) in units h = 1: t_2 = V+(d-1)^2/2 >= V, t_3 = V+(d+1)^2/2 >= V+1/2, t_4 = 2V+d^2 >= 2V, V = v+L+Delta. With j minus signs Z <= L-2j (b_l >= 1). Third: 2V-L+2j = v+Delta+2j+V and V >= L >= n |
| 2251 | v >= 10: all thresholds exceed x+1 | RD | threshold >= 10+Delta > Delta+2 >= x+1 |
| 2253-2261 | C_eta(1,v) <= e^{-v/2}(1+v+v e^{2/v}) <= e^{-v/2}(1+9v/4) < 1/6 | RD | (1+eta)t - vt^2/2 <= 2t - vt^2/2 <= 2/v; e^{2/v} <= e^{1/5} < 5/4; d/dv[e^{-v/2}(1+9v/4)] = e^{-v/2}(7/4-9v/8) < 0; value at 10 is 23.5 e^{-5} < 1/6 iff e^5 > 141 (exact: section 4, A1-A4) |
| 2263-2271 | twice the three-tail sum times 2^n <= (1+e^-2)^n p <= B_n p | RR (R5) | 2 sum_j C(n,j) * 3 C e^{-2j} p = 6C (1+e^-2)^n p; (1+e^-2)^2 < 2; C(2r,r) >= 2^r. Covers v = 10 and every n >= 0 |
| 2275-2288 | (27): Q_Y(T) + Q_Y(T+1/2) <= 2p, T = v+Delta | RD | see next three rows; needs only 0 <= x <= Delta+1 |
| 2290 | case v >= x+1 | RR (R3) | repair in section 1 |
| 2292-2306 | beta = 2/(x+1), alpha = 2 - beta v > 0; g(y) >= (v+c) min((v+c)/2,1) for y > T+c; hence >= v-1/2 (c=0) and >= v (c=1/2) | RD | x+y >= 1: f(-y) = 0, f(y) >= min(1,(v+c)/2) because y-x+1 > v+c (uses x <= Delta+1), and y > v+c. x+y < 1: f(y)-f(-y) = y, g = y^2 > (v+c)^2. Last two bounds are (v-1)^2 >= 0 and (v-1/2)^2 >= 0 |
| 2308-2318 | pointwise inequality and conclusion | RR (R4) | y >= x+1: beta g = beta y >= 2. Window, y <= T: 0 <= RHS. Window, T < y <= T+1/2: RHS >= 2 - beta/2 >= 1. Window, y > T+1/2: RHS >= 2. Below the window: repair R4. Expectation over {Y > 0} (T >= 0) and (24): alpha p + beta v p = 2p. Tight to 0.9945 pointwise (T3b) |
| 2320-2334 | (28) | RD | j = 0, thresholds 1-2: 2p by (27). j >= 1, thresholds 1-2: C e^{-2jD}(1+e^{-D/2}) p; threshold 3, all j: C e^{-(2j+n)D} p. (25) applies: v+Delta+2j >= Delta+2 >= x+1 for j >= 1, v+Delta+n >= Delta+3 >= x+1. Sum over signings and doubling gives the bracket |
| 2336-2341 | table of C_0, C_1 for D = 2 (0 <= v <= 7/2) and D = 3/2 (v >= 7/2) | RD | exact: section 4, blocks B, C, D and independently G. The two ranges cover every v >= 0 |
| 2345-2351 | second row | RD | C_eta(3/2,v) <= phi(v) = e^{-3v/8}(1+v+(3/2) v e^{c/v}), c = (1+eta)^2/2; phi'(v) e^{3v/8} = (5/8-3v/8) + e^{c/v}(3/2-3c/(2v)-9v/16), both brackets < 0 for v >= 7/2; phi(7/2) < 3 resp. 31/8 |
| 2353-2380 | I_eta(i/2) table via 6-panel chord bound | RD | a concave quadratic exceeds its chord by at most (v/2)(1/6)^2 = v/72 on a panel of length 1/3; convexity of exp gives the trapezoid. All 16 entries hold |
| 2382-2396 | convexity of I_eta in v, Bernstein coefficients | RD | e^{-vt^2/2} is convex in v; my own expansion of 1 + ((i+s)/2)(1 + M_i(1-s) + M_{i+1}s) equals the stated Bernstein form (checked as a polynomial identity at 5 points per cell); maxima 87/10 <= 9 and 61/5 |
| 2398-2408 | Taylor enclosure of exp | RD | tail sum_{k>=21} t^k/k! <= t^21/21! * sum_m (t/22)^m, valid for 0 <= t < 22 |
| 2410-2419 | four final brackets < 6 = B_3 = B_4 | RD | exact values 5.963070, 5.944536, 5.894576, 5.957789 (section 4, E) |
| 2421-2431 | n >= 5: G_n, G_5 < G_6 < 20, G_{n+2} < 2G_n, B_{n+2} >= 2B_n | RD | G_n dominates the bracket for n >= 5 (122/5 >= every 2C, 21/20 >= 1+q, 3/2 >= 1+e^{-D/2}, e^{-nD} <= e^{-15/2} < 1/1000). G_n = c0 + c1 r^n, r = 21/20; 2G_n - G_{n+2} = c0 + c1(2-r^2) r^n >= c0 + c1(2-r^2) > 0. B_{n+2}/B_n = 2(2r+1)/(r+1) >= 2. Induction from n = 5 and n = 6 covers all n >= 5. This induction is on the two number sequences G_n, B_n only |

## 4. Constants table (my code: src/audT3F2_const.py, output logs/audT3F2_const.out, sha256 e8f659ee1f0648d7)

All comparisons are between Fractions. exp is enclosed by my own routine (45-term Taylor sum with geometric remainder,
reciprocal for negative arguments; self-test against 40 digits of e). Decimal values are floats for display only.

| constant | document | mine | method |
|---|---|---|---|
| e^{1/5} | <= 5/4 (implicit in 1+9v/4) | 1.221403 <= 5/4 | enclosure |
| e^5 | > 141 | 148.4132 > 141 | enclosure |
| e^{-5}(1+90/4) | < 1/6 | 0.158342 < 0.166667 | enclosure |
| 1+e^{-2} | < sqrt 2 | 1.135335, square < 2 | enclosure |
| B_n >= 2^{n/2} | stated | B_n^2 >= 2^n for n = 0..400, plus C(2r,r) >= 2^r | exact integers + argument |
| I_0(i/2), i=0..7 | 13/2, 41/10, 29/10, 11/5, 9/5, 3/2, 13/10, 6/5 | stated 6-panel bound gives 6.44810, 4.07912, 2.84198, 2.14654, 1.72586, 1.45338, 1.26591, 1.13015; each <= table | document's formula evaluated with my enclosure |
| I_1(i/2), i=0..7 | 28, 151/10, 9, 59/10, 21/5, 16/5, 13/5, 11/5 | 27.78436, 15.04140, 8.94432, 5.83490, 4.13630, 3.14143, 2.51860, 2.10438; each <= table | same |
| true I_0(i/2) | not given | in [6.36247,6.38909], [4.05299,4.06017], [2.81595,2.82139], [2.11248,2.11844], [1.68569,1.69169], [1.40916,1.41499], [1.21886,1.22449], [1.08089,1.08634] | my 240-panel rigorous upper and lower sums |
| true I_1(i/2) | not given | in [26.57637,26.79970], [14.69017,14.76976], [8.81281,8.83950], [5.74231,5.75851], [4.04581,4.06020], [3.05019,3.06310], [2.42794,2.43950], [2.01512,2.02556] | same |
| sup over 0 <= v <= 7/2 of C_0(2,v) | <= 9 | max Bernstein coefficient 87/10; independent interval sweep: <= 8.3325 | Bernstein (document's route) and sweep (mine) |
| sup over 0 <= v <= 7/2 of C_1(2,v) | <= 61/5 | max Bernstein coefficient 61/5 exactly; independent sweep: <= 11.6666 | same |
| e^{1/7}, e^{4/7} | < 7/6, < 9/5 | 1.153565, 1.770795 | enclosure |
| sup over v >= 7/2 of C_0(3/2,v) | <= 3 | envelope at 7/2: 2.85968; independent sweep on [7/2,12]: <= 2.2349, envelope(12) = 0.3529 | envelope + monotonicity (document), sweep (mine) |
| sup over v >= 7/2 of C_1(3/2,v) | <= 31/8 | envelope at 7/2: 3.75459; sweep: <= 3.0591, envelope(12) = 0.3806 | same |
| e^{-4} <= 1/54, e^{-3} <= 1/20 | 55/54, 21/20 | e^4 = 54.5982, e^3 = 20.0855 | enclosure |
| 1+e^{-1} <= 11/8, 1+e^{-3/4} <= 3/2 | 11/8, 3/2 | hold | enclosure |
| e^{-6} <= 1/400, e^{-9/2} <= 1/80, e^{-8} <= 1/2000 | 1/400, 1/80, 1/2000 | e^6 = 403.429, e^{4.5} = 90.017, e^8 = 2980.96 | enclosure |
| bracket n=3, D=2 | < 6 | 37558757/6298560 = 5.963070 | exact rational |
| bracket n=3, D=3/2 | < 6 | 15218011/2560000 = 5.944536 | exact rational |
| bracket n=4, D=2 | < 6 | 14850937/2519424 = 5.894576 | exact rational |
| bracket n=4, D=3/2 | < 6 | 190649243/32000000 = 5.957789 | exact rational |
| same brackets with enclosed exponentials instead of rounded rationals | not given | 5.931583, 5.890204, 5.860517, 5.913180 | enclosure |
| B_3 = B_4, B_5 = B_6 | 6, 20 | 6, 20 | exact |
| e^{-15/2} | <= 1/1000 (implicit) | e^{7.5} = 1808.04 | enclosure |
| G_5, G_6 | G_5 < G_6 < 20 | 14.14305, 16.48020 | exact rational |
| G_{n+2} < 2G_n | stated for n >= 5 | c0 = -163/5, c1(2-r^2) = 32.870399, sum > 0: holds for all n >= 0 | algebra; also G_n < B_n checked directly for n = 5..400 |
| B_{n+2} >= 2B_n | stated | ratio 2(2r+1)/(r+1) for r = 1..300; n = 0..400 direct | exact |

No constant of the document is wrong. Smallest margins: bracket n=3, D=2 (5.963 < 6); I_1(1) (8.944 <= 9); C_1 row
(61/5 attained exactly by a Bernstein coefficient).

## 5. Per-inequality attack results (src/audT3F2_chain.py; exact unless marked float)

Small parts: up to 13 weights k/den, den in {5,6,7,12,20,30}; x on the half-lattice so that window ends fall on and
between atoms. For (23) with t != 0, e^{t/den} = rho^2 with rational rho, which makes e^{tY}, cosh, tanh and
e^{t(x+1)} rational, so the test is exact.

| inequality | instances | failures | max lhs/rhs | remark |
|---|---:|---:|---|---|
| identity for F' (line 2166), t > 0 and t < 0 | 3,576 | 0 | equality | exact rational identity |
| (23) pre-tanh form, t > 0, x >= 0 | 1,214 | 0 | 0.847 | single weight 1, x = 1/10, small t |
| per-atom: factor times difference <= w_i e^{t(x+1)} | 24,303 | 0 | 0.980 | |
| Pr(difference > 0) <= 2 p_x | 6,016 | 0 | 1 (attained) | tight |
| Y_i > x+1: difference <= w_i/2 | 2,674 | 0 | 23/24 | |
| Y_i > x+1: e^{tY_i}/cosh(t w_i) <= 2e^{t(x+1)} (the omitted sentence) | 2,674 | 0 | 0.900 | confirmed |
| (23) pre-tanh form with t < 0 (NOT claimed) | 1,192 | 662 | 2.6e7 | t >= 0 is necessary (repair R1) |
| (23) pre-tanh form with x < 0, t > 0 (not needed) | 1,170 | 0 | 0.871 | (23) itself does not need x >= 0 |
| (24) | 30,000 | 0 | 47/48 | Y = +-1, x = 1/24: constant 1 in (23)/(24) cannot be lowered |
| Pr(Y >= x+1) <= v p_x/(x+1) | 30,000 | 0 | 81/98 | |
| F(0) <= (1+v) p_x, x >= 0 | 30,000 | 0 | 49/81 | |
| F(0) <= (1+v) p_x with x < 0 (NOT claimed) | 29,497 | 11,075 | 3290 | x >= 0 is necessary; the proof has x = abs(Z) |
| (25), D in {1, 3/2, 2}, eta in {0,1}, all atoms T >= x+1, smallest admissible Delta (float C) | 171,363 | 0 | 0.349 | float exploration; loose by a factor of about 3 |
| (27), tightest admissible Delta | 54,000 | 0 | 29/44 | six weights 7/30, x = 16/15 |
| pointwise inequality of line 2311, atoms y > 0 | 233,441 | 0 | 180/181 | nearly tight |
| (27) with x beyond Delta+1 (NOT claimed) | 54,000 | 1,443 | 128.5 | x <= Delta+1 is necessary; guaranteed by the balanced signing |
| end-to-end on exact rational configurations (h = 1, H rational): (10), (26) for every signing, x <= Delta+eta for every balanced signing, count = B_n, 2^n centre >= sum over balanced >= B_n p, thresholds >= x+1, (27) at the minimiser, p = 0 implies tails = 0, (9) | 12,500 | 0 | 2^n tails/(B_n p) <= 1/3 | classes: v<10,n>=3: 8,323; v>=10,n=0: 1,247; n=1: 1,230; n=2: 1,216; v>=10,n>=3: 484 |
| same configurations: 2^n tails <= p times bracket with the true C (float), bracket <= B_n (float) | 12,500 | 0 | bracket/B_n = 0.9725 (n=3, v=3.5); first case 0.568 (n=0, v=10) | float exploration |

Where the chain is tight and where it is loose:
- (23)/(24) constant: tight (47/48). (27): the constant 2 is not attained in my search (max 0.66) but the pointwise
  inequality behind it is tight (0.9945).
- (28) against B_n: with the true C_eta the bracket reaches 0.9725 B_3 at v = 7/2 (float); with the document's rational
  constants 0.9938 B_3. There is essentially no room for n = 3, 4; for n >= 5 the room is large (<= 0.35 B_n).
- The theorem itself is far from tight: observed tails/centre <= 1/3 for n >= 3 and <= 0.0093 for v >= 10, n <= 2.

Could the hypothesis be weakened? (float exploration, logs/audT3F2_slack.out, NUMERICAL only)
- "v >= 10": with the document's D = 1 but the true C_eta instead of e^{-v/2}(1+9v/4), and without rounding
  1+e^{-1/2}+e^{-n} up to 3, the first-case argument closes for v >= 8.67 (n = 0, the binding case), v >= 6.97 (n = 1),
  v >= 6.59 (n = 2). Optimising D does not help for n = 0. So 10 is about 15% above what this method can give.
- "n >= 3": cannot be lowered by this method. The term 4 from (27) alone exceeds B_1 = B_2 = 2.
- The proof never uses that the large weights are <= b, nor that a, b are the two largest weights; it uses only (10).

## 6. Boundary and convention findings

1. v = 10 exactly is covered: every step of the first case is non-strict in v and the final comparison is strict at
   v = 10 (0.158342 < 1/6). Exercised exactly on 9,638 integer vectors and 551 rational configurations with v = 10.
2. A weight equal to h is "small" (w = 1). The proof needs w_i <= 1 for Y and only b_l >= 1 for Z, so the theorem is
   also true with the opposite convention; nothing changes at the boundary. Exercised on 464,266 integer vectors
   (N a perfect square and some residual weight = h) and 8,210 rational configurations.
3. n is counted with strict >. Consistent with item 2.
4. h > 0 small: the statement is scale-invariant; no step depends on the size of h. h = 0: v is 0/0 and the theorem
   says nothing; (9) is trivial there. Downstream text that says "for n <= 2 only v <= 10 remains" should add "and h > 0".
5. Empty small part (v = 0): every formula is valid with empty sums; C_eta(D,0) = 1; for n >= 1 all three tails are
   empty because max R = L < V <= t_2.
6. Single small weight, zero weights, repeated weights: no special role. Zero weights sit in Y with w = 0.
7. n >= 3 with any v >= 0: rows "0 <= v <= 7/2" and "v >= 7/2" overlap at 7/2 and cover [0, infinity); both parities
   of n are covered (eta = n mod 2; C_1 for odd n, C_0 for even n; common bound for n >= 5).
8. Strictness: the proof bounds Pr(Y >= T) as well as Pr(Y > T), so strict tails are not essential to the proof. The
   closed centre IS essential: with an open window, (24) already fails for Y = +-1 (one weight equal to h), x = 0, where
   E[Y f(Y)] = 1/2 but the open window (-1,1) has probability 0. This matches the convention "weight equal to h is small".
9. Mandatory vectors: (10,10,3,3,3) and (7,7,3,3,3,1) both give strict tail exactly 1/8 and (9) as 0 = 0 with n = 3;
   in the proof this is p = 0 (no balanced signing puts Y+Z in [-1,1]), which forces every tail term to vanish.

## 7. Runs (all logged in logs/runs.jsonl; hash = first 16 hex of output_sha256)

| command | seed | wall s | exit | output sha256 | output file |
|---|---|---:|---:|---|---|
| `python3 -m src.audT3F2_fals vectors` | 20261221 | 2.0 | 0 | feb7b9ae3a975474 | logs/audT3F2_vectors.out |
| `python3 -m src.audT3F2_fals exh 12 8` | none | 24.4 | 0 | 37e1da2acab606a4 | logs/audT3F2_exh_12_8.out |
| `python3 -m src.audT3F2_fals mix 12 10 10 0 8 2 60 40` | none | 27.6 | 0 | eec78176835e652f | logs/audT3F2_mix_A.out (*) |
| `python3 -m src.audT3F2_fals rand 31 6000 12` | 31 | 7.7 | 0 | b082b469a694dec9 | logs/audT3F2_rand_31_M12.out (*) |
| `python3 -m src.audT3F2_fals rand 32 12000 7` | 32 | 9.6 | 0 | 7b24b5482cf5d6b9 | logs/audT3F2_rand_32_M7.out |
| `python3 -m src.audT3F2_fals rand 33 5000 20` | 33 | 7.4 | 0 | db1eb08064446f6a | logs/audT3F2_rand_33_M20.out |
| `python3 -m src.audT3F2_fals mix 5 5 5 5 8 3 50 60` | none | 125.0 | 0 | 9cd081056c1d9e53 | logs/audT3F2_mix_B.out (*) |
| `python3 -m src.audT3F2_const` (final, with block G) | none | 18.1 | 0 | e8f659ee1f0648d7 | logs/audT3F2_const.out |
| `python3 -m src.audT3F2_const` (first version, without block G; superseded) | none | 2.8 | 0 | 9c0512c6300eb2bc | overwritten by the final run |
| `python3 -m src.audT3F2_chain t0 11 3000 12` | 11 | 16.0 | 0 | ac5fc8a815415c18 | logs/audT3F2_t0_s11.out |
| `python3 -m src.audT3F2_chain t0 21 2000 7` | 21 | 8.2 | 0 | 5dee54d02efcf519 | logs/audT3F2_t0_s21.out |
| `python3 -m src.audT3F2_chain t27 12 6000 12` | 12 | 13.7 | 0 | ce7d8ebb999aac7f | logs/audT3F2_t27_s12.out |
| `python3 -m src.audT3F2_chain t27 13 3000 30` | 13 | 13.6 | 0 | 6b73063dc5a11942 | logs/audT3F2_t27_s13.out |
| `python3 -m src.audT3F2_chain t23 14 800 12` | 14 | 10.6 | 0 | abf90e2c0b67579e | logs/audT3F2_t23_s14.out |
| `python3 -m src.audT3F2_chain t23 24 500 5` | 24 | 4.4 | 0 | 4aef2389fa615b0e | logs/audT3F2_t23_s24.out |
| `python3 -m src.audT3F2_chain t25 15 1500 12` | 15 | 24.4 | 0 | dd3727ecd7b6cdec | logs/audT3F2_t25_s15.out |
| `python3 -m src.audT3F2_chain chain 16 6000 12` | 16 | 78.4 | 0 | 7e95b3b132d251f2 | logs/audT3F2_chain_s16.out |
| `python3 -m src.audT3F2_chain chain 17 4000 6` | 17 | 31.6 | 0 | 693a37fab9b68777 | logs/audT3F2_chain_s17.out |
| `python3 -m src.audT3F2_chain chain 18 2500 20` | 18 | 27.0 | 0 | fa29754792ac19dc | logs/audT3F2_chain_s18.out |
| `python3 -m src.audT3F2_slack` (float exploration) | none | 221.6 | 0 | 3a1f924a74c3df01 | logs/audT3F2_slack.out |

(*) These three files have one extra final line `exit=0` appended by my shell after the logged run; the logged hash is
that of the file without its last line (`head -n -1 FILE | sha256sum` reproduces it; I checked all three).
Unlogged: five short smoke runs of src.audT3F2_chain (seed 1, 40-300 trials) used only to debug the script, and one
run `mix 6 6 6 6 9 3 50 60` that I started and killed after about a minute because it would have exceeded the
10-minute limit (replaced by mix_B). None of these is cited as evidence.

Falsifier totals: 570,552,047 integer vectors checked exactly; 161,733,580 satisfy the hypothesis
(v >= 10 with n = 0: 726,642; n = 1: 1,345,004; n = 2: 1,121,064; n >= 3: 158,540,870); 0 violations of Theorem 3;
0 violations of (9) outside the hypothesis; equalities: 3,873,942, all 0 = 0, all with n >= 3 and v < 10.

## 8. Draft claims.jsonl record (not written to claims/claims.jsonl; id to be assigned or merged by the director)

```json
{"id": "C-XXXX", "statement": "External round 3, Theorem 3. Signs iid uniform +-1; a >= b >= 0 the two largest magnitudes of a finite real weight list; R = sum_{i>=3} a_i e_i; V = Var R; H = sqrt(2(a^2+b^2+V)); h = H-a-b > 0; d = a-b; t_2 = H-d, t_3 = H+d, t_4 = 2H-h; v = h^-2 sum_{i>=3, |a_i| <= h} a_i^2; n = #{i>=3 : |a_i| > h}. If v >= 10 or n >= 3 then Pr(|R| <= h) >= Pr(|R| > t_2) + Pr(|R| > t_3) + Pr(|R| > t_4) (closed centre, strict tails).", "assumptions": "h > 0 (for h = 0, v is undefined and (9) is trivial). Algebraic identity (10) of the external document (rederived). No lattice assumption. Does not use that the large weights are <= b. The proof is self-contained: it uses no statement about sign sums beyond independence and symmetry of the signs (no induction on the number of coefficients, no use of the target or of (9) for another vector, no Tomaszewski/Keller-Klein).", "boundaries": "Covers v = 10 exactly, every n >= 3 with every v >= 0, weights equal to h (counted small; the proof also covers the opposite convention), empty small part, zero and repeated weights, any finite number of real weights. Does NOT cover n <= 2 with v < 10, h = 0, or infinite sums. The equivalence of (9) with Pr(a e_1 + b e_2 + R > H) <= 1/8 is C-0013 and is not part of this claim.", "status": "CHECKED", "author": "external document memos/external_round3.md lines 2108-2433 (sha256 ab80bb8347138d75)", "reviewer": "auditor T3-F2 (memos/audit_T3_F2.md): every step rederived, five one-line repairs R1-R5 (t >= 0 in (23); justification of the factor 2e^{t(x+1)}; case v >= x+1 of (27); region y < x-1 in the pointwise inequality; factor-3 accounting in the first case); all constants recomputed exactly", "dependencies": [], "first_disputed_step": null, "provenance": "python3 -m src.audT3F2_const -> logs/audT3F2_const.out sha256 e8f659ee1f0648d7 (all constants, exact); python3 -m src.audT3F2_chain {t0,t27,t23,t25,chain} -> logs/audT3F2_{t0,t27,t23,t25,chain}_*.out (per-inequality attacks, hashes in memo section 7); python3 -m src.audT3F2_fals {vectors,exh,mix,rand} -> logs/audT3F2_{vectors,exh_12_8,mix_A,mix_B,rand_*}.out (570,552,047 exact integer vectors, 0 violations)", "next_test": "Interval-arithmetic (not float) evaluation of (25) on a grid of (x, T, v); adversarial hill-climb over real weights on the ratio 2^n*tails/(B_n p) for n = 3, 4 near v = 7/2, where the proof's bracket is within 3% of B_n.", "created": "2026-12-21", "updated": "2026-12-21"}
```

`dependencies` is empty because Theorem 3, as a statement about (9), depends on no other claim; using it for the
target additionally needs C-0013, which is the director's to record.

## 9. What I did NOT check, and deviations from the protocol

Not checked:
- The equivalence (9) <=> Pr(a e_1 + b e_2 + R > H) <= 1/8 (C-0013). My code asserts the counting identity
  2*strict = total - centre + tails on 2,996 integer vectors (against src/enum.py) and on 12,500 rational
  configurations (from scratch); that is a consistency check of my evaluators, not an audit of C-0013.
- Anything in memos/external_round3.md outside lines 568-614 and 2108-2433 (line 587, the h = 0 remark, was read but
  not audited beyond the two-line argument in section 6 item 4).
- (25) with rigorous interval arithmetic (hand derivation complete; numerics in floats only).
- The region the theorem leaves open (n <= 2, v < 10) and how downstream uses the theorem. In particular I did not
  read or check the downstream induction that the director's question in section 10 refers to.
- Weight lists that are not commensurable were not tested numerically (all numerical inputs are integer or rational);
  the proof makes no use of commensurability.
- I did not run `python3 -m pytest tests -q`; I added files only and changed none.
- I did not compare with the other reviewer (files not read).
Uncovered numerical regions (not appended to logs/uncovered.md, which is not my file): integer falsifier limited to
residuals of at most 58 weights with small entries (ones to fours plus at most 3 extra weights <= 9, or random at scales
7, 12, 20), a, b <= about 150, d <= 108; per-inequality attacks limited to at most 13 small weights with denominators
<= 30 and at most 8 large weights.

Deviations:
1. One grep in memos/external_round3.md outside the permitted line ranges (pattern for the definition of Q; the only
   line it printed outside the proof was 1019, "Q_T(t) = Pr(T > t)"). Needed to fix the notation Q_Y.
2. Stage 1 took 9 minutes, not 45; the remaining falsifier families were run after the proof was opened, with the
   unchanged script.
3. src.audT3F2_slack (float exploration) ran for about two minutes concurrently with the mix_B falsifier: two of my
   processes at once, both niced. I had misjudged its cost.
4. One oversized run was started and killed by me (see section 7); no process of mine is left running.
5. Three output files carry an appended `exit=0` line (section 7).
6. The rand-31 run's `src_sha256` in logs/runs.jsonl is that of the script after a counter was added while it ran.
7. HINTS_STATUS.md reads `released: true`; I nevertheless did not open HINTS.md, as instructed for this audit.
8. Some of my files appear in commits b6b8a81 / 0fcfd51 made by another session while I was working; I ran no git
   add/commit/push.

## 10. Self-containedness of the proof (question added by the director during the audit, received about 21:08Z)

Question: does the proof of Theorem 3 (lines 2128-2433) anywhere invoke the target inequality, inequality (9) for a
different vector, Tomaszewski / Keller-Klein, or any other statement about sign sums that is not proved inside those lines?

**Answer: none.**

Evidence. (i) My line-by-line rederivation (section 3) supplies every step from definitions and elementary calculus.
(ii) A text search of lines 2128-2433 (run at 21:09Z; not a logged run, the command is)
`sed -n '2128,2433p' memos/external_round3.md | grep -n -i -E "induct|tomaszewski|keller|klein|hoeffding|chernoff|bernstein|bennett|littlewood|erd|target|theorem|lemma|proposition|corollary|supplied|known|by \(|uses|\(9\)|\(1[0-9]\)|\(2[0-2]\)|section|above|earlier|previous|recall|two-value|1/8"`
returns five lines: 2247 "This uses (10)"; 2341 (a table row, matched on "31/8"); 2382 ("Bernstein coefficients" of a
quadratic polynomial, not Bernstein's inequality); 2398 ("the numerical bounds above"); 2433 ("This completes the proof
of Theorem 3"). So the proof contains exactly one cross-reference to anything outside itself: (10) at line 2247.

Everything the proof takes from outside lines 2128-2433:

| line | external input | kind | status |
|---|---|---|---|
| 2247 | identity (10), document lines 595-603: t_2 = V/h + (d-h)^2/(2h), t_3 = V/h + (d+h)^2/(2h), t_4 = (2V+d^2)/h | algebra in a, b, V only (from 2hH = h^2+d^2+2V); not a statement about sign sums | rederived by me; asserted exactly on 12,500 rational configurations |
| 2133 | h > 0, needed to scale by h | hypothesis; h = 0 is the trivial case of document line 587 | section 6 item 4 |
| 2196 | the symbol Q_Y, defined at document line 1019 as Q_T(t) = Pr(T > t) | notation | no content |
| 2114-2127 | definitions of v, n and the conclusion (9) | (9) appears only as the conclusion, for the SAME vector | no content |

What the proof uses about the signs, all of it definitional: the signs are independent and uniform, so that
(a) e_i is independent of Y_i = Y - w_i e_i (line 2162), (b) Y and Z are independent and each is symmetric
(lines 2185, 2235, and the reduction of two-sided to one-sided tails). The tail and small-ball estimates (23), (24),
(25), (27) are proved inside the lines; no concentration or anti-concentration inequality is cited.

Induction. The proof never removes a coefficient and never applies Theorem 3, (9) or the target to a shorter or
different weight vector. The only induction is at lines 2421-2431 and concerns the two number sequences G_n and B_n
(G_{n+2} < 2G_n, B_{n+2} >= 2B_n); it involves no sign sum. Here n is the number of large weights of the one given
vector, and the argument treats that vector in a single pass for every n.

Two related facts that a strong induction on the number of coefficients may want (both follow from section 3):
the proof does not use that a and b are the two largest weights or that the large weights are <= b, only (10) with
d >= 0; and it needs no normalisation of the weight vector.

Note on line 585 (outside the proof): the document says there that it "uses the supplied equivalence (9) throughout".
Inside lines 2128-2433 that equivalence (target <=> (9), our C-0013) is never used; the proof establishes (9) itself.

Limit of this answer: it is about lines 2128-2433 only. I did not read the downstream induction and do not certify
that Theorem 3 is applied there with the hypotheses it actually has (h > 0, v and n computed for the same vector).
