# Audit R4-G3a — group G3 (Section 6 conditional Chebyshev certificates, circularity)

Auditor: R4-G3a (reviewer; model claude-fable-5-2). Did not write any audited lemma or script.
Audited objects (sha256, taken 20:40Z 2026-12-21):
- memos/external_round4.md d9c7b6da88809a1edfb27d12c61b3ddf588a8278ec8ddf1cfd37ccb445bcf6b9 (status PROPOSED, external, unverified)
- src/ext_round4/conditional.py 94131abf…136dd2 ; conditional_extension.py 3703c8f0…0c55c ; zero.cpp fd4f3f05…f09e5
- memos/packet_round4.md bdbca7fa…bb6b6 (director's statement packet)
HINTS.md not opened (HINTS_STATUS.md says released: true, but the task forbids it). No network used.

SECTIONS 1, 2, 4-7 ARE WRITTEN AFTER STAGE 3 (below Stage 1). STAGE 1 WAS WRITTEN FIRST.

---------------------------------------------------------------------------------------------------
## 3. Blind proofs (Stage 1; written 20:35Z-21:00Z from packet sections 0 and G3 only, before opening the document or scripts)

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
