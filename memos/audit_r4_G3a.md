# Audit R4-G3a — group G3 (Section 6 conditional Chebyshev certificates, circularity)

Auditor: R4-G3a (reviewer; model claude-fable-5-2). Did not write any audited lemma or script.
Audited objects (sha256, taken 20:40Z 2026-12-21):
- memos/external_round4.md d9c7b6da88809a1edfb27d12c61b3ddf588a8278ec8ddf1cfd37ccb445bcf6b9 (status PROPOSED, external, unverified)
- src/ext_round4/conditional.py 94131abf…136dd2 ; conditional_extension.py 3703c8f0…0c55c ; zero.cpp fd4f3f05…f09e5
- memos/packet_round4.md bdbca7fa…bb6b6 (director's statement packet)
HINTS.md not opened (HINTS_STATUS.md says released: true, but the task forbids it). No network used.

Timeline (date -u): start 20:33Z; Stage 1 text 20:36-20:42Z, Stage 1 run finished 20:43Z; Stage 2 (document lines 1-90, 148-156, 415-552) 20:44-20:47Z;
Stage 3 20:47-21:12Z. Section 3 (blind proofs) was written first and is left as written; sections 0-2 and 3b-7 were written after Stage 3.

## 0. One page

Definitions. a_1 >= a_2 >= a_3 >= ... >= 0 finitely many, sum a_i^2 = 1, h = sqrt2 - a_1 - a_2, R = sum_{i>=3} a_i e_i, sigma^2 = Var R > 0,
Z = R/sigma = sum u_i e_i, c_* = a_3/sigma, s = h/sigma, r = (a_1 - a_2)/h, z = 1/s + s(1-r)^2/2, y = 1/s + s(1+r)^2/2, w = 2/s + s r^2.
Precise claim audited (G3). For every such vector:
  G3.1  c_* <= 3/10 and s >= 3/10              =>  Pr(|Z|>=s) + Pr(|Z|>=z) + Pr(|Z|>=y) + Pr(|Z|>=w) <= 1   (closed tails; implies (9));
  G3.2  3/10 < c_* <= 347/1000 and s >= 7/20   =>  the same.
  G3.3  the proof of G3.1/G3.2 uses neither Sections 3-5, nor Theorem 3, nor TARGET; every box accepted by the conditional branch of zero.cpp
        (line 190) consists of n = 0 vectors with sigma > 0, c_* <= 17/50, sqrt(2/7) <= s <= 2.
Proof status. Every analytic step (a)-(h) rederived (section 3, 3b); no missing implication found; first_disputed_step: none.
All 113 + 120 finite certificates re-verified with own code (Sturm instead of Bernstein, 1e-40 enclosures instead of 1e-9): CHECKED by this auditor,
subject to the director's reconciliation with the second G3 auditor.
Sources read (all local, no network): memos/packet_round4.md sections 0 and G3 (2026-12-21); memos/external_round4.md lines 1-90, 120-131, 140-156, 415-552
(sha256 d9c7b6da…, dated 21 December 2026; statements at lines 419, 427-435, 437-451, 453-476, 480-552); src/ext_round4/conditional.py and
conditional_extension.py in full; src/ext_round4/zero.cpp lines 1-52 and 140-226; verify.py and verification.txt. No URL was fetched.
Worst example. Tightest certified region by own bound: 6.1 s in [4783/5120, 15/16], r in [0, 1/128], c = 3/10: 1 - 3.952e-06 (script's overall maximum 1 - 3.941e-06);
6.2 s in [2249/2560, 4531/5120], r in [0, 1/64], c = 347/1000, row (k = 11, D in [sqrt 11 - 1/1000, sqrt 11]): 1 - 4.749e-06 (script's overall maximum 1 - 4.724e-06).
Largest TRUE value found by exact search (thresholds aligned to atoms): closed four-tail sum 499/512 = 0.974609 for the vector (2,2,1^10)/sqrt18
(10 equal residual steps, c_* = 0.3162, s = 2/sqrt10, r = 0, n = 0, v = 5/2, so v <= 7/2 and c_*^2 <= 1156/10000: the kind of vector the zero.cpp branch hands to G3.2); equivalently
Pr(sum >= sqrt2) = 499/4096 (closed), Pr(sum > sqrt2) = 99/2048 (strict).  So the supremum of the CLOSED four-tail sum over G3's domain is >= 0.9746: the closed-tail statement proved by the certificates has at most 2.6% room.
Sharpness of an ingredient: the lower bound of (d) is attained (equal steps with 1/c^2 integer), so its rounding direction is tested exactly.
Falsification tests run (all passed): explicit vectors against the scripts' enclosures (two seeds, 3582 vectors, 85520 (vector,row,frequency) comparisons, rigorous);
exact closed four-tail sums on 63338 grid triples and on 913496 atom-aligned triples (2758 residual laws); mutation of all 233 certificates (script's Bernstein test agrees with Sturm on 1864 mutants).
Next step. Director: reconcile with the other G3 auditor; G1 must confirm that in zero.cpp `a.r[0]` is the largest residual step and `P.cap` bounds every
unpeeled step (I checked `bounds()` and the push loop of `cover()` only as far as the interface needs).

## 1. Verdict

**No disputed step in group G3.**  first_disputed_step: none.
- G3.1 and G3.2: the analytic glue is correct, and both scripts check the inequalities the text states (never a weaker one).
- G3.3 (i) no circularity; (ii) the zero.cpp invocation lies inside the proven domain for every d >= 0 (finite d-boxes, the ray, and the
  d -> 2-d transformed vectors, which are genuine ordered vectors); (iii) the remark is correct in its context (it needs c_* <= 347/1000), is false
  as an unconditional statement, and is used nowhere.
- UNSAFE code/text mismatches: none.  Non-blocking remarks: R1-R7 at the end of section 4.
- Packet slip: G3.1 in the packet says "with no other restriction on the two leaders"; the document (line 419) says "no restriction on the two
  leaders beyond the ordering".  The ordering a_1 >= a_2 >= a_3 IS used (z >= s, c_* <= (z-s)/2, the +3/5 terms).  No other slip found in G3.

## 2. Per-item table

| item | result | where | note |
|---|---|---|---|
| (a) thresholds, s >= 2 | PROVED-BLIND | doc 419-427 | s >= 2 needs z >= s, i.e. a_2 >= 0 (true; the text gives no reason at 427) |
| (b) box bounds, line r >= 1, +3/5 | PROVED-BLIND | doc 427-435, 493; setup() | every argument of every max valid; line valid for all s in the box |
| (c) c_* <= (z-s)/2, rectangle bound, rounding up, 1/5 | PROVED-BLIND | doc 435, 493 | safe by class inclusion; not applied on the line (code uses 3/10 resp. 347/1000 there) |
| (d) low frequencies | PROVED-BLIND | doc 437-443 | lower bound attained; code evaluates it with m from the same rounded c |
| (e) high frequencies, sign, parity enclosure | PROVED-BLIND | doc 445-451 | k = 0 is in the even maximum; infeasible k only widen |
| (f) polynomial test, alias, cap 4 | PROVED-BLIND | doc 453-470 | bounds closed tails; final test may be <= 1 (code: < 1) |
| (g) Bernstein, pi/cos/exp enclosures | PROVED-BLIND (method), VERIFIED-AFTER-READING (code) | doc 474-476, 550 | every rounding direction correct (table in section 4) |
| (h) 6.2 rows | pieces PROVED-BLIND (identity, step interval, Taylor enclosure, signs, both U bounds, coverage argument); row list and fallbacks VERIFIED-AFTER-READING | doc 495-544 | k <= 51 in fact |
| G3.3 (i) circularity | VERIFIED-AFTER-READING | doc 415-552, both scripts | external facts listed in 3b |
| G3.3 (ii) interface | VERIFIED-AFTER-READING (proved in 3b) | zero.cpp 33-49, 176-190; doc 124, 150-156 | c_* <= 17/50, s in [sqrt(2/7), 2], sigma > 0 |
| G3.3 (iii) remark | VERIFIED-AFTER-READING | doc 486-490, 552 | correct given c_* <= 347/1000; unused |
| NOT-CHECKED | - | - | see section 6 |

---------------------------------------------------------------------------------------------------
## 3. Blind proofs (Stage 1; written 20:36Z-20:42Z from packet sections 0 and G3 only, before opening the document or scripts; only this time stamp was corrected afterwards)

Notation as in the packet: sigma^2 = Var R > 0, Z = R/sigma = sum u_i e_i, sum u_i^2 = 1, 0 <= u_i <= c_*,
s = h/sigma, d = (a_1-a_2)/sigma, r = d/s, phi(t) = E cos(tZ) = prod cos(t u_i).

### (a) thresholds, s >= 2.  PROVED-BLIND
sigma > 0 forces h > 0 (h = 0 iff a_1 = a_2 = 1/sqrt2 iff sigma = 0).  From a_1+a_2 = sqrt2-h, a_1-a_2 = d_0,
a_1^2+a_2^2 = 1-sigma^2:  (sqrt2-h)^2 + d_0^2 = 2 - 2 sigma^2, hence sqrt2 = (h^2+d_0^2+2 sigma^2)/(2h), i.e.
sqrt2/sigma = 1/s + s/2 + s r^2/2.  Therefore
  (sqrt2 - d_0)/sigma = 1/s + s(1-r)^2/2 = z,   (sqrt2 + d_0)/sigma = 1/s + s(1+r)^2/2 = y,   (2sqrt2 - h)/sigma = 2/s + s r^2 = w.
(9) <=> Pr(|Z|>s)+Pr(|Z|>z)+Pr(|Z|>y)+Pr(|Z|>w) <= 1 (non-strict; closed centre = complement of strict tail).
Structural identities (all exact):  y - z = 2 s r;  w = y + z - s;  z - s = 2 a_2/sigma.
Hence, for every genuine ordered vector (a_2 >= a_3 >= 0):  z >= s + 2 c_* >= s,  y >= z,  w >= y + 2c_* >= y.
s >= 2: all four thresholds are >= s >= 2 and Var Z = 1, so by Chebyshev the sum is <= 4 * (1/4) = 1. OK (non-strict suffices).
Remark: the s >= 2 argument USES z >= s, i.e. a_2 >= 0. For r near 1 the formula alone gives z = 1/s < 1.

### (b) box bounds.  PROVED-BLIND (with one caveat on what "line" may use)
For s in [l,u], r in [p,q], 0 <= p <= q <= 1:  z >= 1/u + l(1-q)^2/2 (termwise), z >= s >= l;  y = z + 2sr >= z_0 + 2lp and
y >= 1/u + l(1+p)^2/2;  w >= y >= y_0 and w >= 2/u + l p^2.  All four are valid.
Line: for fixed s, z = 1/s + s(r-1)^2/2 is increasing in r on r >= 1, y and w are increasing in r >= 0.  So for r >= 1 and
s in [l,u]: z >= max(l, 1/u), y >= max(z_0 + 2l, 1/u + 2l), w >= max(y_0, 2/u + l): exactly the p=q=1 formulas.  This holds
for every s in the box (the monotonicity is for fixed s; the box bound then minimises over s termwise).
CAVEAT: the rectangle bound on c in (c) is NOT monotone the right way on the line (z - s grows with r), so the line may only
use the global bound on c_* (3/10 resp. 347/1000). [To be checked in the code.]
G3.2 replacements: there c_* > 3/10, so z >= s + 2c_* > l + 3/5 and w = y + (z - s) > y_0 + 3/5. Valid.

### (c) c bound and rounding.  PROVED-BLIND
c_* = a_3/sigma <= a_2/sigma = (z-s)/2.  On a rectangle, z - s = 1/s + s((1-r)^2/2 - 1) with (1-r)^2/2 - 1 <= -1/2 < 0 for r in [0,1]:
decreasing in s and in r, so c_* <= (1/l + l((1-p)^2/2 - 1))/2.  (If this number is <= 0 the rectangle contains no vector.)
Rounding c UP is safe for every use, by one argument: every enclosure used is a statement "for ALL u with sum u^2 = 1 and
max u_i <= c"; the class grows with c, so a statement proved for the class at c' >= c_* applies to the true vector. Thus I need each
formula to be valid for the class at the value of c at which it is evaluated (not monotone in c): the low-frequency lower bound with
m = floor(1/c'^2) computed from the SAME c' (d), the high-frequency bound at c' (e). Raising c to 1/5 is the same argument.
Conditions that depend on c and must be re-decided at c': "t c' < pi/2" for the low-frequency branch, "t c' < 3pi/2" for (e).

### (d) low frequencies.  PROVED-BLIND
f(x) = log cos(t sqrt x) on [0,c^2], t c < pi/2.  f'(x) = -(t^2/2) g(t sqrt x), g(th) = tan(th)/th;  g' = (2 th - sin 2th)/(2 th^2 cos^2 th) > 0,
so f' is decreasing: f concave, f(0) = 0.  With x_i = u_i^2 in [0,c^2], sum x_i = 1 (pad with zeros, f(0)=0, so the number N of
coordinates is irrelevant): a concave function on the polytope {0 <= x_i <= c^2, sum = 1} is minimised at a vertex; a vertex has at
most one coordinate strictly inside (0,c^2), so it has k coordinates c^2 and one equal to 1 - k c^2 in [0,c^2], i.e. k = m = floor(1/c^2)
(if 1/c^2 = M is an integer the two descriptions k = M, remainder 0 and k = M-1, remainder c^2 are the same point and the formula
gives cos(tc)^M * cos(0)).  If fewer than m+1 nonzero steps exist the vertex description is unchanged (zeros are padding; feasibility
needs N c^2 >= 1).  Hence  cos(tc)^m cos(t sqrt(1 - m c^2)) <= phi(t), all factors positive since t sqrt(1-mc^2) <= tc < pi/2.
True c_* <= c: the true vector belongs to the class at c, so the bound at the rounded c applies (no monotonicity of the formula used).
Upper bound: (log cos)'' = -sec^2 <= -1 on (-pi/2,pi/2), log cos(0) = 0, (log cos)'(0) = 0 => cos x <= exp(-x^2/2) for |x| <= pi/2;
product gives phi(t) <= exp(-t^2 sum u_i^2 / 2) = exp(-t^2/2).  Needs every t u_i <= pi/2: true when t c < pi/2.

### (e) high frequencies.  PROVED-BLIND
|cos y| = cos(dist(y, pi Z)) <= exp(-dist(y,pi Z)^2/2) for EVERY real y (dist in [0,pi/2], by the bound of (d); at dist = pi/2 it reads 0 <= ...).
For 0 <= y_i = t u_i < 3pi/2:  dist = y_i if y_i <= pi/2, = |pi - y_i| if y_i > pi/2.  With J = {y_i > pi/2}, k = |J|:
 sum dist^2 = sum y_i^2 + k pi^2 - 2 pi sum_J y_i = t^2 + k pi^2 - 2 pi t sum_J u_i,  and sum_J u_i <= k c, sum_J u_i <= sqrt(k sum_J u_i^2) <= sqrt k.
So |phi(t)| <= B(k) := exp(-(t^2 + k pi^2 - 2 pi t min(kc, sqrt k))/2).  (Exponent >= (t - pi sqrt k)^2/2 >= 0, so B(k) <= 1 for every k,
feasible or not.)  Requirement t u_i < 3pi/2: omega = 7/10, j <= 15, c <= 3/10 gives t c <= 63/20 = 3.15 < 4.712. OK.
Sign: cos y_i > 0 on [0,pi/2), = 0 at pi/2, < 0 on (pi/2, 3pi/2): phi(t) = 0 or sign phi(t) = (-1)^k.
k <= 44: i in J => u_i > pi/(2t) >= pi/21, so k (pi/21)^2 < 1, k < 441/pi^2 = 44.68.  (In general k < 4 t^2/pi^2.)
ENCLOSURE needed by (f): numbers lo_j <= phi(j omega) <= hi_j, used as C_j phi <= max(C_j lo_j, C_j hi_j).  Since k is unknown:
  hi_j = max over EVEN feasible k (k = 0 included: B(0) = exp(-t^2/2)) of B(k)   (>= 0),
  lo_j = - max over ODD feasible k of B(k)                                         (<= 0).
Even k: 0 <= phi <= B(k) <= hi_j; odd k: lo_j <= -B(k) <= phi <= 0; a factor exactly at pi/2 gives phi = 0 in [lo_j, hi_j]. So "maximise
separately over even and odd k" delivers exactly the required two-sided enclosure, PROVIDED (1) the even maximisation includes k = 0 or a
k with B(k) >= B(0) [note: if t c > pi/2 and c <= 3/10 then B(2) >= B(0)], (2) the k-range contains every feasible k (taking all
k <= 44 is safe: infeasible k only widen), (3) for C_j < 0 the bound used is |C_j| * max_odd B, for C_j > 0 it is C_j * max_even B.
When t c < pi/2 only k = 0 occurs and (d) gives the tighter [L, exp(-t^2/2)], L > 0; using either enclosure is valid.
pi enters the exponent with both signs: a rigorous evaluation needs k pi_lo^2 - 2 pi_hi t M (or pi-interval arithmetic), sqrt k rounded up, exp rounded up.

### (f) polynomial test.  PROVED-BLIND
Let t_i (i=1..4) be lower bounds for the true thresholds T_i, replaced by min(t_i, 4): tails are decreasing in the threshold, so
lowering a threshold only increases the bounded quantity (capping is safe).  omega t_i <= 4 omega < pi for omega = 7/10 (2.8) and 151/200 (3.02).
For |Z| in [t_i, 2pi/omega - t_i]:  omega|Z| in [omega t_i, 2pi - omega t_i]  =>  cos(omega Z) <= cos(omega t_i) <= x_i.  Hence
  1{|Z| > T_i} <= 1{|Z| >= t_i} <= 1{cos(omega Z) <= x_i} + 1{|Z| > 2pi/omega - t_i}.
Hoeffding: E e^{lambda Z} = prod cosh(lambda u_i) <= e^{lambda^2/2}, so Pr(|Z| > A) <= 2 e^{-A^2/2} for A > 0 (here A >= 2pi/omega - 4 > 4.3).
P(cos(omega Z)) = 10^-9 sum_j C_j T_j(cos omega Z) = 10^-9 sum_j C_j cos(j omega Z), and E cos(tZ) = Re prod E e^{i t u_i e_i} = phi(t). So
  sum_i Pr(|Z| > T_i) <= E P(cos omega Z) + 2 sum_i e^{-(2pi/omega - t_i)^2/2} = 10^-9 sum_j C_j phi(j omega) + alias.
The inequality even bounds the closed tails Pr(|Z| >= T_i); strictness is irrelevant, and the final comparison may be "<= 1".
The alias term must use the same (capped) t_i as x_i (it is increasing in t_i), a LOWER bound for pi and an UPPER bound for exp;
x_i must be an UPPER bound for cos(omega t_i).  sum_j C_j phi(j omega) <= C_0 + sum_{j>=1} max(C_j lo_j, C_j hi_j) with independent
per-frequency enclosures (sup of sum <= sum of sups).

### (g) Bernstein test and accuracy.  PROVED-BLIND (as a method; code details in Stage 3)
Since thresholds are ordered (l <= z_0 <= y_0 <= w_0, preserved by capping and by a monotone rounding of cos), x_1 >= x_2 >= x_3 >= x_4 and
sum_i 1{x <= x_i} equals 4 on [-1,x_4], 3 on (x_4,x_3], 2 on (x_3,x_2], 1 on (x_2,x_1], 0 on (x_1,1].  It suffices that P >= 4,3,2,1,0 on the CLOSED
intervals [-1,x_4],[x_4,x_3],[x_3,x_2],[x_2,x_1],[x_1,1]; coincident x_i give degenerate intervals that are implied by the neighbours (a jump
of 2 or more), so they may be skipped or tested, both are sound.
Bernstein: Q of degree n on [a,b], Q(a + (b-a)v) = sum_i q_i v^i, coefficients beta_k = sum_{i<=k} C(k,i)/C(n,i) q_i; Q = sum beta_k C(n,k) v^k (1-v)^(n-k),
so all beta_k >= 0 => Q >= 0 on [a,b]; midpoint subdivision is de Casteljau (repeated averaging of neighbours), left half = first entries of each
level, right half = last entries; beta_0 = Q(a), beta_n = Q(b) are true values, so a negative endpoint coefficient is a genuine failure.
Sound in exact rational arithmetic with no accuracy requirement at all.  Accuracy requirements elsewhere (directions):
 x_i: cos rounded UP;  alias: pi DOWN, exp UP;  branch test t c < pi/2: pi DOWN;  low-frequency lower bound: sqrt UP, cos DOWN, product DOWN
 (all factors positive);  upper bounds: exp UP with exponent rounded toward smaller magnitude (pi-interval as in (e), sqrt k UP).
 Any enclosure wider than necessary is safe; the absolute accuracy needed is only that the final sum stays <= 1.

### (h) Section 6.2.  Pieces PROVED-BLIND; row/sub-case bookkeeping only sketched in the packet (finished in Stage 2/3)
omega = 151/200, t <= 15 omega = 11.325, t c <= 11.325 * 0.347 = 3.93 < 3pi/2: (e) applies verbatim.
delta = pi/(2*15 omega) = 0.13870: i in I iff 15 omega u_i > pi/2, so for every t = j omega, J_t = {t u_i > pi/2} is a subset of I.
k = |I| < 1/delta^2 = 51.98, so k <= 51 (claimed 52: safe overestimate).
Identity: sum_I (u_i-mu)^2 + sum_{not I} u_i^2 = sum u_i^2 - 2 mu D + k mu^2 = 1 - D^2/k = V. OK.  (So D <= sqrt k.)
With D in [S,T] (S >= 0): V <= 1 - S^2/k = G^2, |u_i - mu| <= G for i in I, mu in [S/k, T/k], hence u_i in [max(S/k - G, delta), min(T/k + G, c)]
for i in I (and u_i > delta, u_i <= c by definition), and u_i <= min(G, delta) for i not in I.  OK.
Single lobe: let g = log|cos|, g'' = -sec^2 in [-1/b^2, -1] wherever |cos| >= b > 0.  If t*[m_0,m_1] lies in ONE open lobe (n-1/2)pi..(n+1/2)pi
(n = 0 or 1) and b <= |cos| on t*[m_0,m_1] and on [0, t min(G,delta)], then Taylor at t mu (mu in [m_0,m_1] as an average) for i in I and at 0 for
i not in I gives  log|phi(t)| = k g(t mu) + g'(t mu) t sum_I (u_i - mu) + (t^2/2)[sum_I g''(xi_i)(u_i-mu)^2 + sum_{not I} g''(xi_i) u_i^2],
the first-order term vanishes (sum_I (u_i - mu) = 0), so
  |cos(t mu)|^k e^{-t^2 V/(2 b^2)} <= |phi(t)| <= |cos(t mu)|^k e^{-t^2 V/2},   sign phi(t) = + (lobe 0) or (-1)^k (lobe 1).
BOTH directions need the single-lobe hypothesis (g is periodic; the quadratic upper bound fails across a zero of cos).
At j = 15, t delta = pi/2: the lower bound needs min(G, delta) < delta or b = 0 makes it vacuous; an implementation must not use b from the
I-interval only.  mu and V are only known through D in [S,T]: mu in [S/k,T/k], V in [1 - T^2/k, 1 - S^2/k]: the enclosure must take
the min/max of |cos(t mu)| over the mu-interval, V_max in the lower bound and V_min (>= 0) in the upper bound.
Generic bound in a slice (my own derivation, to compare): with q = |J_t| <= k and U >= sum_J u_i:  |phi| <= exp(-(t^2 + q pi^2 - 2 pi t U)/2),
valid choices U = q m_1; U = T - (k-q) m_0 (q < k) or U = T (q = k); U = sqrt q.  For the row "D <= sqrt k - 35/1000": q = k gives U = sqrt k - 35/1000;
q < k leaves at least one element of I outside J, so sum_J u_i^2 < 1 - delta^2 and U = sqrt(q (1 - delta^2)) is valid.  k = 0 cannot occur in G3.2 (c_* > delta).
Coverage: a configuration has k in 0..51; either it is in the generic row (k = 0, k > 16, or D <= sqrt k - 35/1000) or 1 <= k <= 16 and
sqrt k - 35/1000 < D <= sqrt k, which must be covered by the union of the slices [S,T] for that k [to be checked in the code].  The enclosures are valid for
each row's sub-class, so if the SAME polynomial passes (f) with every row's enclosures, (f) holds for the configuration.  Sufficient.

### G3.3 blind
(iii) Var R = sigma^2 = (sum over the n large residual coefficients, each <= a_3 = c_* sigma) + v h^2, so v >= (1 - n c_*^2)/s^2 (correct identity).
With n <= 2, c_* <= 347/1000, s < 7/20: v > (1 - 2*0.120409)/0.1225 = 6.197 > 6.  Correct, but it NEEDS c_* <= 347/1000 as a hypothesis.
(ii) blind expectation: for n = 0, v = 1/s^2 exactly and c_* = (a_3/h)/sqrt v.  "v <= 7/2" gives s >= sqrt(2/7) = 0.5345 >= 7/20; "10000 c^2 <= 1156 v_lo" gives
c_* <= 34/100 <= 347/1000 provided c is an upper bound of a_3/h and 0 < v_lo <= v.  Risk to check: v_lo = 0 with c = 0 (sigma = 0) passes the inequality trivially.
(i) to be decided from the text and scripts.

### Stage 1 numerical attack (rigorous enclosures, own code src/r4G3a_iv.py + src/r4G3a_blind.py)
Run finished 20:43:12Z (logs/r4G3a_blind_s20261221.out, seed 20261221, logged in logs/runs.jsonl). Status NUMERICAL (random sampling of
inequalities that are proved above; every comparison is rigorous, outward-rounded rationals, 0 inconclusive):
- 10000 random boxes/(s,r) incl. the r >= 1 line and the +3/5 variants: 0 violations of (b),(c).
- omega = 7/10, class c <= 3/10: 3994 low-frequency and 2681 high-frequency (config, j) pairs, k up to 44: 0 violations of (d), of the sign rule,
  of |phi| <= B(k), of the parity enclosure. Slack 0 occurs (equal steps, 1/c^2 integer): the lower bound of (d) is attained, as it should be.
- omega = 151/200, class c <= 347/1000: 3455 + 3205 pairs, k up to 51: 0 violations.
- (h): 414 near-equal configurations (k = 1..16) in their width-1/1000 slice, 5751 single-lobe (config, j) checks: 0 violations of the step
  intervals, the sign, or the two-sided Taylor enclosure; identity for V holds (0 failures); 399 (config, j) pairs were not single-lobe (skipped).
(Stage-1 text above was actually written 20:36Z-20:42Z; Stage 2 started 20:44Z.)

---------------------------------------------------------------------------------------------------
## 3b. Stage 2 comparison and Stage 3 proofs (written after reading; 20:44Z-21:10Z)

Stage 2. The document's arguments for (a)-(g) are the ones found blind (same concavity argument, same distance bound, same alias argument,
same Bernstein formula).  For (h) the document's two U-bounds are exactly the two derived blind (sqrt q - 35/1000 for q = k, sqrt(q(1-delta^2)) for
q < k).  New after reading, each rederived here:

(h1) First row (k = 0, k > 16, or D <= sqrt k - 35/1000), high frequency, q = |J_t|:  U(q) = min(qc, V(q)), V(q) = sqrt q for q > 16 and
     max(sqrt q - 35/1000, sqrt(q(1-delta^2))) for q <= 16.  Proof that sum_J u_i <= U(q): always <= q c.  If q < k some i in I\J has u_i^2 > delta^2, so
     sum_J u_i^2 < 1 - delta^2 and Cauchy-Schwarz gives sqrt(q(1-delta^2)) (<= sqrt q).  If q = k: J = I, sum_J u_i = D; then D = 0 (k = 0), or
     D <= sqrt k (k > 16), or D <= sqrt k - 35/1000 (row hypothesis).  The q < k part never uses the row hypothesis ("valid for any D").
(h2) Slices.  If 1 <= k <= 16 and D > sqrt k - 35/1000 then, since D <= sqrt k and D <= k c_* <= k c, D lies in
     [sqrt k - (f+1)/1000, sqrt k - f/1000] ∩ (-inf, kc] for some 0 <= f < 35.  The code's S = root(k) - 10^-9 - (f+1)/1000 is <= the exact left end and
     T = min(kc, root(k) - f/1000) >= the exact right end (root rounds up by at most 10^-9), so the code's slices are supersets.  Every vector is in a row.
(h3) Single lobe.  S/k >= (sqrt k - 36/1000)/k >= 0.2477 > delta for k <= 16 and T/k <= c, so [S/k, T/k] is inside [m_0, m_1]: the mu-interval lies in
     the same lobe as the step interval, |cos(t mu)| is unimodal there with maximum at the lobe centre (0 or pi), and min/max over the mu-interval are
     the far endpoint / the near endpoint or 1 if pi is inside.  The code's far distance max(|t m_0 - pi1|, |t m_1 - pi0|) is >= max_i |x - pi| on the
     interval (case split on which side of pi each endpoint lies), its near distance max(0, tS/k - pi1, pi0 - tT/k) is <= the true one.  b uses
     delta_hi = pi1/(30 omega) for the non-I steps and delta_lo = pi0/(30 omega) in m_0: both in the safe direction.  At j = 15 with G >= delta the
     code's b is <= 0 and the fallback is used, as it must be.
(h4) Fallbacks.  t c < pi/2: phi <= cos(tD/k)^k exp(-t^2(1 - D^2/k)/2) (upper Taylor bound, single lobe automatic), whose log has D-derivative
     -t tan(tD/k) + t^2 D/k <= 0, so D = S maximises; lower bound = class bound (d).  Otherwise: enclosure of the first row (its q < k entries are
     valid for any D, its other entries only widen) together with q = k, U = T (sum_J u_i = D <= T), placed in the even or odd maximum by parity of k.
(h5) `E`/`ex`/`expneg` return 1 when their argument is <= 0.  Safe at every call site: the alias exponent and t^2/2 are positive by construction,
     and every other use is an upper bound for a quantity (|phi| or exp(-t^2 V/2), V >= 0) that is <= 1 anyway.

G3.3 (i) Circularity.  External facts used by the text of Section 6 and by the two scripts (exhaustive list):
  normalisation sum a_i^2 = 1 and the ordering a_1 >= a_2 >= a_3 >= 0 (thresholds, z >= s, c_* <= (z-s)/2);  Chebyshev (s >= 2);
  E cos(tZ) = prod cos(t u_i);  cosh y <= exp(y^2/2) (alias terms);  tan y >= y, monotonicity of tan(y)/y, (log|cos|)'' = -sec^2, Cauchy-Schwarz;
  T_j(cos x) = cos(jx);  Bernstein basis nonnegativity and de Casteljau;  alternating-series remainders;  pi/4 = atan(1/2) + atan(1/3);  1 - y <= e^-y.
  None is an n <= 2 result, Theorem 3, Reduction H1 or TARGET.  Section 6 proves the four-tail form of (9) directly.  The scripts import only
  fractions, math, functools; they share no code or data with one.py, two.py, zero.cpp, global_bound.py; verify.py runs them as separate processes.
  The certificate is invoked in exactly one place outside Section 6: zero.cpp line 190 (grep; one.py and two.py contain no reference).

G3.3 (ii) Interface (zero.cpp line 190: `if(a.v.u<=896 && 10000LL*sq(c)<=1156LL*a.v.l*W) { fourier++; return; }`, W = 256, c = `m ? a.r[0].u : P.cap`).
  Units 1/W.  Boxes: v in [a.v.l, a.v.u]/W inside [1/4, 10] (main(): i = 64..2559), v = Var(R)/h^2 (n = 0: the residual is the small part, U = v).
  c/W is an upper bound for the largest residual step in h-units: with peeled steps it is the upper end of the first (largest) peeled interval and
  `bounds()` caps the unpeeled steps by every peeled upper end; with no peeled step it is P.cap = min(W, bound on b, ceil sqrt(v_hi W^2)), each of which
  bounds every step (steps <= h since n = 0; steps <= a_2; step^2 <= variance).  Hence for every vector in an accepted box
    c_*^2 = (a_3/h)^2 / v <= (c/W)^2 / (a.v.l/W) <= 1156/10000,  c_* <= 17/50 < 347/1000;   s = 1/sqrt v >= sqrt(2/7) = 0.5345 > 7/20 (v <= 896/256 = 7/2);
    sigma^2 = v h^2 >= h^2/4 > 0 (v >= 1/4, h > 0);  s <= 2.
  The test does not involve d, and Section 6 covers every r = d >= 0 (rectangles r in [0,1], line r >= 1) for every ordered pair of leaders.  Finite d-boxes
  and the ray hold genuine vectors.  A d -> 2-d transformed vector (a' = b + 2 - d, same b, same residual, 1 <= d <= 2) satisfies the normalisation
  identity 1 + 2b = v + (d'-1)^2/2, has a' >= b >= r_1, the same v, the same steps in h-units, hence the same sigma/h, c_*, s: it is a genuine ordered
  unit vector (after scaling) inside the domain of G3.1/G3.2, and its thresholds are <= those of the original.  So every accepted configuration is covered.
  Assumed from G1 (not audited here): the semantics of the box (that `a.r` lists the largest residual steps in decreasing order and that the v-range
  contains the true v).

G3.3 (iii) v h^2 = sigma^2 - (sum of the n large squares) >= sigma^2 (1 - n c_*^2), so v >= (1 - n c_*^2)/s^2 for every vector.  With n <= 2,
  c_* <= 347/1000, s < 7/20: v > 0.759182/0.1225 = 6.197 > 6.  Without c_* <= 347/1000 the statement "s < 7/20 and n <= 2 imply v > 6" is FALSE:
  (0.63, 0.63, sqrt 0.2062) has h = 0.15421, a_3 = 0.45409 > h, n = 1, v = 0, s = 0.3396.  In the document the hypothesis is implicit (the sentence
  follows "covers all c_* <= 347/1000").  The remark is not used in any proof step (zero.cpp forces s >= sqrt(2/7) by v <= 7/2; no other caller).

## 4. Code versus text

Both scripts were read in full (conditional.py 369 lines; conditional_extension.py lines 1-191 and 439-451 line by line, the 246 data lines 192-438
checked by regular expression: 126 `None`, 120 lists of 16 integers).

| # | inequality / convention | text (doc line) | code | verdict |
|---|---|---|---|---|
| 1 | start regions | 3/10 <= s <= 2, 0 <= r <= 1, plus line r = 1 for r >= 1 (427); 7/20 in 6.2 | `todo=[(3/10,2,0,1,False),(3/10,2,1,1,True)]`; 35/100 in 6.2 | same |
| 2 | bisection, closed boxes, coverage | "bisected along one coordinate, keeping both halves" (474) | closed halves [l,m],[m,u]; split s iff 2(u-l) >= q-p; own walk: leaves tile the start regions exactly (measure identity), 113 + 7 skipped / 120 + 8 skipped | same; split rule and stack order: text silent (cannot affect soundness) |
| 3 | list consumption | one entry per nonempty visited region; list fully consumed (474) | `C=certs[i]` only after setup() is not None; `i!=len(certs)` raises | same |
| 4 | threshold lower bounds | l, z_0, y_0, w_0 (430-432); +3/5 in 6.2 (493) | setup() lines 97-99 / 164-166 | same (own setup equals script setup on all 233 leaves) |
| 5 | cap at 4 | 453 | `t=min(t,4)` in cut(), used for x_i AND alias | same |
| 6 | c bound, skip, rounding | min(bound, 3/10), skip if <= 0, round up to 1/1000, raise to 1/5, line 3/10 (435); 6.2: skip if <= 3/10, round up into {310,...,347}/1000, line 347/1000 (493) | setup() | same |
| 7 | low-frequency branch | t c < pi/2 (437) | `2*t*c<=pi0` (pi0 < pi) | code stronger (safe): a frequency with pi0/2 < tc < pi/2 would get the high-frequency rule |
| 8 | low-frequency lower bound | cos(tc)^m cos(t sqrt(1-mc^2)), m = floor(1/c^2) | degree-22 lower cos at tc (6.2: argument rounded up to 1e-9), degree-6 lower bound of cos(sqrt z) in z = t^2(1-mc^2), floor | same, rounded down (safe); degree-6 bound valid since z <= pi^2/4 |
| 9 | low-frequency upper bound | exp(-t^2/2) | expneg / ex: exponent rounded down, reciprocal of degree-39 partial sum, ceil | same, rounded up |
| 10 | high-frequency exponent | t^2 + k pi^2 - 2 pi t min(kc, sqrt k) (448) | `t*t+k*pi0**2-2*t*pi1*u`, u = min(ck, (isqrt(k H^2)+1)/H) | same, rounded toward the larger bound (safe) |
| 11 | even/odd maximisation | odd and even k separately, k <= 44, 45 harmless (451) | odd k in 1..45 -> lo = -ceil(max); even k in 0..44 -> hi = ceil(max); k = 0 included | same |
| 12 | use of enclosure | (implicit) | `z*(a if z<0 else b)`: C_j < 0 uses lo_j, C_j >= 0 uses hi_j | correct enclosure use |
| 13 | 6.2 first row | 501-510, q up to 52 | off(): q in 0..52, U as in the text, delta^2 from below, roots from above | same |
| 14 | 6.2 slices | 512: f = 0..34, intersect with (-inf, kc] | S = root(k) - 1e-9 - (f+1)/1000, T = min(kc, root(k) - f/1000), skip if S > T | code slightly wider (safe) |
| 15 | 6.2 single-lobe test | 526-534 | local(): lobes decided with pi0 / pi1, b from both intervals, V_max in the lower and V_min in the upper bound, extremum at pi | same, outward |
| 16 | 6.2 fallback, high frequency | first row's rule for q < k and q = k with U = T (536) | first row over ALL q <= 52, plus q = k with U = T | code wider (safe) |
| 17 | 6.2 fallback, low frequency | 536-542 | `normal(t,c)[0]`, `coshigh(t*S/k)**k*ex(...)` | same |
| 18 | row combination | max over rows after summing the 16 terms (544) | `max(sum(...) for row in rows)` | same |
| 19 | alias terms | 2 sum exp(-(2pi/omega - t_i)^2/2) (463) | `ceil(H*2*expneg((2*pi0/w-t)**2/2))` per threshold, pi from below | same, rounded up |
| 20 | x_i | cos(omega t_i) rounded up, degree 24, grid 1e-6 (453) | `ceil(Q*cosbd(w*t,True))` | same (checked: x_i >= cos(omega t_i) on all 932 values) |
| 21 | Bernstein intervals | between successive values of 1, x_1..x_4, -1; integer j subtracted (474) | `bernstein([P[0]-j*H]+P[1:], b, a)` for j = 0..4, skipped when a == b; raises unless cuts are ordered and inside (-1,1) | same |
| 22 | Bernstein coefficients, subdivision | sum_i p_i C(j,i)/C(15,i); pairwise averaging (474) | coeff[k][i] = C(k,i) M / C(15,i); sums with shifts (scaled averages); depth <= 14; a negative endpoint coefficient rejects | same |
| 23 | pi | width 1e-10 from atan(1/2) + atan(1/3) (476) | pi0 < S_24 < S_25 < pi1 checked at import | same |
| 24 | final comparison | "< 1" (469, 547) | `if val>=H*H: return False` | same (strict; <= 1 would suffice) |
| 25 | region counts, largest bound | 113, 999996059169648829/1e18; 120, 999995276479364489/1e18 | replayed: identical | same |

UNSAFE entries: none.  Numerical confirmation of the table: in all 304 (6.1) + 20336 (6.2) cells (c, row, j) the script's interval contains the
interval computed from the text formulas at 1e-40 precision (logs/r4G3a_cells.out): the code is never tighter than the text.

Non-blocking remarks.
R1 (doc 427) "all four thresholds are at least s" needs z - s = 2 a_2/sigma >= 0; the reason appears only at 435/493.
R2 (doc 495) "at most 52": in fact |I| <= 51 (1/delta^2 = 51.98).  Safe.
R3 (doc 486-490, 552) strict inequality needs c_* <= 347/1000; unused remark (G3.3 (iii)).
R4 (doc 476) the "degree 6" polynomial is a bound for cos(sqrt z) in the variable z; valid here because z <= (pi/2)^2.
R5 (code) expneg/ex/E return 1 for nonpositive arguments; safe at every call site (3b (h5)) but it is a convention the text states only for 6.2 (550).
R6 (code) coslow/coshigh raise outside [0,3]; all calls stay inside (the replay does not raise).
R7 (text) traversal order of the tree is not specified; it only determines which polynomial is tried on which region.

## 5. Runs (all logged in logs/runs.jsonl; python 3.13.18; own code src/r4G3a_*.py; rigorous = outward-rounded exact rationals)

| utc | command | seed | wall s | output (sha256 prefix) | result |
|---|---|---|---|---|---|
| 20:37:39 | python3 -m src.r4G3a_iv | 20261221 | 0.4 | logs/r4G3a_iv_selftest.out (4e2559827bb1debf) | library self-test vs floats (sanity) OK |
| 20:42:44 | python3 -m src.r4G3a_blind 20261221 500 | 20261221 | 211.8 | logs/r4G3a_blind_s20261221.out (4c898801d883466a) | Stage 1: 0 violations (details in section 3) |
| 20:51:37 | python3 -m src.r4G3a_verify 61 | - | 4.5 | logs/r4G3a_verify61.out (06df3e11659ef12e) | ALL 113 regions: Sturm P >= step, bound <= 1; max 1 - 3.952e-06 |
| 20:52:03 | python3 -m src.r4G3a_verify 62 | - | 20.0 | logs/r4G3a_verify62.out (b14c5973f48ca835) | ALL 120 regions, 211-281 rows each; max 1 - 4.749e-06 |
| 20:54:21 | python3 -m src.r4G3a_cells | - | 33.0 | logs/r4G3a_cells.out (b776678ff96e5deb) | 20640 cells: script never tighter than text; setup/x_i/alias agree on 233 leaves |
| 20:56:31, reruns 21:12:27, 21:12:54 | python3 -m src.r4G3a_sturmtest | 7 | 1.7 | logs/r4G3a_sturm_selftest.out (69b86c3a5c3966cd, identical output in all three runs) | Sturm routine: dips, touching roots, 200 random degree-15 cases OK. The file was rewritten with a main guard before the third run (the second run, made after a failed rewrite, used the original file) |
| 20:58:25 | python3 -m src.r4G3a_attack 20261221 1500 | 20261221 | 237.2 | logs/r4G3a_attack_s20261221.out (8484ece425d22340) | 2310 vectors, 55008 comparisons, 0 violations, 0 inconclusive, every vector has a row |
| 21:00:05 | python3 -m src.r4G3a_fals | - | 13.9 | logs/r4G3a_fals.out (5396f5e3dd07c5b9) | EXACT-FINITE: 63338 triples, max closed four-tail sum 7795/8192 |
| 21:00:12 | python3 -I -m src.ext_round4.conditional (and _extension) | - | 0.0 | logs/r4G3a_replay6{1,2}.out, overwritten | FAILED INVOCATIONS (exit 1: -I removes cwd from sys.path); my error, repeated below |
| 21:00:21 | python3 -m src.ext_round4.conditional | - | 1.1 | logs/r4G3a_replay61.out (1f1be6cec907df8b) | "Certified boxes 113", 999996059169648829/1e18 |
| 21:00:28 | python3 -m src.ext_round4.conditional_extension | - | 6.2 | logs/r4G3a_replay62.out (ea6ef28fdaa7ea2d) | "Certified boxes 120", 999995276479364489/1e18 |
| 21:01:56 | python3 -m src.r4G3a_mutate | - | 43.0 | logs/r4G3a_mutate.out (7c6f2e2f60def1f1) | 1864 mutants: script Bernstein test == own Sturm test (1120 accept, 744 reject, 0 disagreement); bound test rejects 430 of 699 raised-C_0 mutants |
| 21:05:09 | python3 -m src.r4G3a_attack 424242 800 | 424242 | 129.8 | logs/r4G3a_attack_s424242.out (94715b7868b1a510) | 1272 vectors, 30512 comparisons, 0 violations, 0 inconclusive, every vector has a row |
| 21:11:02 | python3 -m src.r4G3a_fals2 | - | 119.7 | logs/r4G3a_fals2.out (e7ba9d353b9b8119) | EXACT-FINITE: 2758 laws, 913496 atom-aligned triples, max closed four-tail sum 499/512 at (2,2,1^10)/sqrt18; no counterexample |
| 21:11:50 | python3 -m src.r4G3a_worst | - | 0.1 | logs/r4G3a_worst.out (e1eabd4a264bae7c) | EXACT-FINITE: (2,2,1^10): Pr(S >= 6) = 499/4096, Pr(S > 6) = 99/2048 (4096 patterns) |

Status labels: the analytic statements are proofs (section 3, 3b); verify61/verify62/cells/mutate are EXACT-FINITE re-verifications of all regions;
blind/attack are NUMERICAL sampling with rigorous comparisons; fals/fals2/worst are EXACT-FINITE evaluations on finite families (no coverage claim).  Uncovered regions: none inside G3's stated domain
(the tree tiles it); sampling runs do not claim coverage.

## 6. Not checked

- Sections 2-5 and 7 of the document; one.py, two.py, global_bound.py (only grepped for references to the conditional certificate).
- zero.cpp beyond `bounds()` (lines 33-49), `cover()` and `main()` (176-225); `prove`, `scores`, `candidate`, `verify` not analysed; zero.cpp not compiled or run.
  The box semantics used in G3.3 (ii) (decreasing peeled steps, v-range contains the true v) is G1's subject.
- H1 (Reduction (9), C-0013) and Theorem 3 (C-0062): not needed by Section 6, not re-audited.
- Vectors with infinitely many nonzero coefficients (outside the packet's setting); sigma = 0 (outside G3; trivial).
- My interval library is validated only by float self-tests and by agreement with the scripts' independently coded enclosures in 20640 cells;
  no proof-assistant formalisation.  Python 3.13.18 only.
- The Stage 3 verifier was written after I had read the scripts, so it is independent in code and method (Sturm, 1e-40 enclosures, own row builder)
  but not blind; the Stage 1 code was written blind.
- How the certificate vectors were found (floating-point LP) is irrelevant to soundness and was not examined.

### Protocol deviations
1. Two logged invocations with `python3 -I -m ...` failed (exit 1, no module `src` in isolated mode) before the correct replays; their output files were overwritten by the replays.
2. Beyond the lines listed for Stage 2/3 I read document lines 120-131 and 140-148 (the d -> 2-d paragraph and the n = 0 box description) and zero.cpp
   lines 1-52 and 140-226 (constants, `bounds()`, tail of `candidate`, `prove`, `cover`, `main`): needed to prove G3.3 (ii); nothing else of Sections 3-5.
3. The Stage 3 verifier takes the tree traversal order from the scripts (the text is silent) and parses the CERTS data out of the scripts; the cells,
   attack and mutation runs import the external modules read-only (this may have refreshed the git-ignored src/ext_round4/__pycache__/*.pyc; the
   sources are unchanged, sha256 rechecked at 21:00Z).
4. src/r4G3a_iv.py was patched once (cos(0) returned exactly) after the blind, verify61, verify62 and cells runs; both versions are sound enclosures;
   each run's src_sha256 is in logs/runs.jsonl.
5. The Sturm unit test was first executed once from the scratchpad without logging, then re-run logged (table above).
6. Notes on coverage are kept in this memo, not in logs/uncovered.md (not among my files): sampling runs (blind, attack) and the grid of the exact
   four-tail scan make no coverage claim; the certificate re-verification covers all 233 regions.
7. HINTS.md not opened; no other audit_r4_* memo or r4G* file of another auditor opened (file names of a parallel G3 auditor were visible in `git status`).
   No network. No git add/commit/push. claims/claims.jsonl untouched.

## 7. Draft claims.jsonl records (for the director; not written to claims/claims.jsonl)

{"id": "C-R4-G3", "statement": "For every finite real vector a_1 >= a_2 >= a_3 >= ... >= 0 with sum a_i^2 = 1 and sigma^2 = Var(sum_{i>=3} a_i e_i) > 0, put Z = R/sigma, c_* = a_3/sigma, s = h/sigma, r = (a_1-a_2)/h, z = 1/s + s(1-r)^2/2, y = 1/s + s(1+r)^2/2, w = 2/s + s r^2. If (c_* <= 3/10 and s >= 3/10) or (3/10 < c_* <= 347/1000 and s >= 7/20) then Pr(|Z| >= s) + Pr(|Z| >= z) + Pr(|Z| >= y) + Pr(|Z| >= w) <= 1 (closed tails), hence inequality (9) holds for the vector.", "assumptions": "iid uniform signs; finitely many coefficients; ordering a_1 >= a_2 >= a_3 (used: z >= s, c_* <= (z-s)/2); sigma > 0. No use of C-0013, C-0062, Sections 3-5 of memos/external_round4.md or TARGET.", "boundaries": "All r >= 0 (rectangles 0 <= r <= 1 and the line r >= 1), all s >= 3/10 resp. 7/20 (s >= 2 by Chebyshev), endpoints c_* = 3/10, 347/1000, s = 3/10, 7/20 included, atoms allowed. Not covered: c_* > 347/1000; s < 7/20 when c_* > 3/10; s < 3/10; sigma = 0.", "status": "CHECKED", "author": "external round 4 (memos/external_round4.md lines 415-552; src/ext_round4/conditional.py, conditional_extension.py)", "reviewer": "auditor R4-G3a (memos/audit_r4_G3a.md): ingredients (a)-(g) rederived blind from memos/packet_round4.md, (h) rederived in pieces blind and completed after reading; all 113 + 120 certificates re-verified with own code (Sturm test, 1e-40 enclosures); no disputed step. Pending the director's reconciliation with the second G3 auditor.", "dependencies": [], "first_disputed_step": null, "provenance": "python3 -m src.r4G3a_verify 61 (logs/r4G3a_verify61.out, sha256 06df3e11659ef12e...); python3 -m src.r4G3a_verify 62 (logs/r4G3a_verify62.out, b14c5973f48ca835...); python3 -m src.r4G3a_cells (logs/r4G3a_cells.out, b776678ff96e5deb...); replays logs/r4G3a_replay61.out, logs/r4G3a_replay62.out; all in logs/runs.jsonl 2026-12-21", "next_test": "formalise the 233 certificates with an independent interval package (e.g. Arb) on another machine; extend the atom-aligned exact four-tail search (current maximum 499/512 at (2,2,1^10)/sqrt18) to r aligned with atoms and to residuals with unequal non-commensurable steps", "created": "2026-12-21", "updated": "2026-12-21"}

{"id": "C-R4-G3-IF", "statement": "Every box on which src/ext_round4/zero.cpp (sha256 fd4f3f05...) takes the conditional branch (line 190: a.v.u <= 896 and 10000 c^2 <= 1156 a.v.l W, W = 256) contains only n = 0 vectors with sigma^2 = v h^2 >= h^2/4 > 0, c_* <= 17/50 and sqrt(2/7) <= s <= 2, for finite d-boxes, the ray d >= 2 and d -> 2-d transformed vectors; hence (9) holds on these boxes by C-R4-G3.", "assumptions": "Box semantics of zero.cpp as described in Section 3.2 of the document (a.r lists the largest residual steps in decreasing order, P.cap bounds every unpeeled step, the v-range contains v); this semantics is audited by group G1, not here.", "boundaries": "Only the conditional branch; nothing about the other branches of zero.cpp.", "status": "CHECKED", "author": "external round 4 (document lines 124, 150-156)", "reviewer": "auditor R4-G3a (memos/audit_r4_G3a.md section 3b)", "dependencies": ["C-R4-G3"], "first_disputed_step": null, "provenance": "src/ext_round4/zero.cpp lines 33-49 and 176-190 read 2026-12-21; proof in memos/audit_r4_G3a.md section 3b", "next_test": "instrument a copy of zero.cpp to print (v range, c) for the 3087 conditional boxes and recheck c_*^2 <= 1156/10000 and v <= 7/2 in exact arithmetic", "created": "2026-12-21", "updated": "2026-12-21"}
