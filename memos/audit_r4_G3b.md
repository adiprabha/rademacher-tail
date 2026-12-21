# Audit R4-G3b — Section 6 (conditional Chebyshev certificates) and circularity

Auditor: R4-G3b (independent reviewer; did not read any other memos/audit_r4_* file, any src/r4G* file not mine, or HINTS.md).
Object: memos/external_round4.md §6 (doc lines 415-552), src/ext_round4/conditional.py, conditional_extension.py, interface in zero.cpp.
Status labels as in CLAUDE.md. Written incrementally; sections 1-2 were filled last (21:26-21:32Z).

Timeline (date -u, 2026-12-21): start 20:33Z; packet §0+G3 read 20:36Z; Stage 1 proofs (section 3) written 20:37-20:39Z before opening the document or the scripts;
blind attack code frozen 20:56Z (sha256 dd65748f…, src/r4G3b_blind.py), its logged run ended 20:58Z; Stage 2 reading started 20:57Z (see deviations); Stage 3 21:00-21:30Z; memo closed 21:33Z.

Sources read (no network): memos/packet_round4.md §0 and §G3 (sha256 bdbca7fa… at reading time; line 159 was reworded by the director at 21:13-21:15Z, see section 2 note P1);
memos/external_round4.md (sha256 d9c7b6da…bcf6b9) lines 1-90, 120-149, 150-156, 415-552; src/ext_round4/conditional.py (94131abf…) and conditional_extension.py (3703c8f0…) in full, coefficient tables as data;
src/ext_round4/zero.cpp (fd4f3f05…) lines 1-55 and 150-226 only. Dated 21 December 2026 (document header). No URL fetched.

## 1. Verdict

**Group G3: NO DISPUTED STEP.**  `first_disputed_step: null`.

- G3.1 (c_* <= 3/10, s >= 3/10) and G3.2 (3/10 < c_* <= 347/1000, s >= 7/20): every analytic step was rederived blind or verified after reading; both scripts were read line by line and
  check exactly the inequalities of the text or stronger ones (section 4: no UNSAFE mismatch); both certificates were recomputed with my own code from the stored coefficient tables
  (own interval arithmetic, own enclosures from the text formulas, own exact Bernstein test, exact tiling): max certified four-tail bound 0.999996059 (§6.1; script value reproduced as an upper bound of mine)
  and 0.999995251 (§6.2, my row table; script 0.999995276). Recommended status for G3.1/G3.2: CHECKED by this reviewer (second independent reviewer G3a exists; reconciliation is the director's).
- Circularity: none. §6 and the two scripts use only elementary facts (list in section 3, Stage 3); no n <= 2 result, not Theorem 3, not TARGET, not even Reduction (9) (the certificates prove the four-tail inequality directly).
  Both domains force n = 0 (c_* <= 3/10 <= s, resp. c_* <= 347/1000 < 7/20 <= s), so §6 is a self-contained n = 0 statement.
- Interface: the acceptance test in zero.cpp line 190 implies c_* <= 17/50 and s >= sqrt(2/7), sigma > 0, for every d; that set lies inside G3.1 ∪ G3.2 (proof in section 3, Stage 3). This uses the box semantics
  "c/W >= (largest residual step)/h, v in [a.v.l, a.v.u]/W", read from zero.cpp lines 33-49, 176-190 and doc lines 126-148 but owned by group G1.
- Remark (iii) "s < 7/20 and n <= 2 imply v > 6": correct under the standing hypothesis c_* <= 347/1000 (needed, implicit in the text); NOT used by any proof step.
- Worst examples: (1) 13 equal steps at t = 15·151/200: t u = 3.14099, phi = -0.999998 (the generic exponent of §6.1 gives nothing; this is why §6.2 needs D-slices; the slice Taylor bound is exact there);
  (2) u = (3/10 ×11, 1/10): equality in the low-frequency lower bound at every low frequency (margin to the script's rounded value 9.5e-12 at j = 7);
  (3) 25 steps of 1/5 on the §6.1 leaf s in [167/160, 23/20], r in [1/2, 3/4] (c = 1/5): 1e-9 Σ C_j phi(jω) = 0.998528869 against the per-leaf bound 0.998530353 (gap 1.5e-6): the enclosures are essentially attained;
  (4) §6.1 at c = 3/10, t = 15ω = 10.5: 12 equal steps give phi = 0.929214 against the script's hi = 0.929353, 13 equal steps give -0.708113 against lo = -0.710272 (enclosure attained to 0.02 % / 0.3 %);
  (5) thinnest certified margin 1 - 0.999996059 = 3.9e-6 (§6.1), 4.7e-6 (§6.2); the scripts' outward rounding of the §6.1 and §6.2-row-1 enclosures loses at most 7e-8 per frequency (run B).
- Falsification tests run: blind enclosure attack (0 violations / 79 296 rigorous comparisons), configuration-vs-script-table truth test (0 / 2360 configurations, 1270 of 1271 rows hit), 4000 exact end-to-end vectors (0 violations),
  adversarial 3-scale search on all 233 leaves (0 violations), mutation test of the scripts' Bernstein verifier (0 false acceptances / 679).
- Interface, measured on an instrumented COPY of zero.cpp (statistics-only recorder, counters unchanged): 3087 accepted boxes, a.v.l >= 112 (v >= 7/16), a.v.u <= 896, exact max of c²/(W a.v.l) = 15625/135168 = 0.115597 <= 1156/10000;
  in no accepted box does any step upper bound (a.r[i].u, P.cap) exceed c; 1930 of the 3087 boxes allow c_* > 3/10, so G3.2 is genuinely needed; peeled-step counts m = 0: 223, m = 1: 1876, m = 6: 1, m = 7: 6, m = 8: 981.
- Next step: reconcile with G3a; the box semantics of zero.cpp (G1) is the only external input of the interface item. Next falsification test: replace src/r4G3b_iv.py by an independent interval library (none installed here) and rerun r4G3b_code / r4G3b_rows.

## 2. Per-item table

| item | result | where | note |
|---|---|---|---|
| (a) thresholds in units of sigma; s >= 2 by second moment | PROVED-BLIND | §3(a) | needs z >= s, i.e. a_2 >= 0 (ordering); doc line 427 says "all four thresholds are at least s" without the reason |
| (b) box lower bounds, r >= 1 line, 3/5 improvements | PROVED-BLIND | §3(b) | a_2 >= a_3 gives z - s = w - y = 2a_2/sigma >= 2c_* > 3/5: second LEADER vs largest residual step, correct. Exact sampling check, run A |
| (c) c_* <= (z-s)/2, box bound, rounding of c | PROVED-BLIND | §3(c) | blind warning (bound not valid on the r >= 1 line) is respected: doc line 435 and both scripts use the cap (3/10, 347/1000) on the line |
| (d) low-frequency two-sided bound | PROVED-BLIND | §3(d) | minimiser exists for each N, value independent of N; monotone in c by nesting; equality case tested |
| (e) high-frequency parity enclosure, k <= 44 | PROVED-BLIND | §3(e) | exact: 63/20 < 3pi/2, 44 < 441/pi² < 45; k = 0 and k = 45 included in the code |
| (f) polynomial majorant + alias terms | PROVED-BLIND | §3(f) | same capped t_i in x_i and in the alias term; strict tails only over-counted |
| (g) Bernstein test; pi/cos/exp/sqrt enclosures | criterion PROVED-BLIND; code VERIFIED-AFTER-READING | §4 | all 233 polynomials re-verified with own exact Bernstein code; 679 mutants rejected by the scripts |
| (h) §6.2 rows | variance identity, step interval, Taylor enclosure, case split: PROVED-BLIND; U bound for q<k via sqrt(q(1-delta²)), sharpened low-frequency bound: VERIFIED-AFTER-READING | §3(h), Stage 2 | k <= 51 in fact (52 delta² > 1); 18 990 table cells compared with own evaluation of the text formulas |
| G3.3 (i) no circularity | VERIFIED-AFTER-READING | Stage 3 | enumeration of facts used; scripts import fractions, math, functools only; no file I/O |
| G3.3 (ii) interface, union of domains | PROVED (after reading the invocation) | Stage 3 | depends on G1's box semantics for c and v |
| G3.3 (iii) remark v > 6 | VERIFIED-AFTER-READING: correct (with c_* <= 347/1000), not needed | Stage 3 | |

Packet/document slips found:
- P1 (packet, G3.1): as read at 20:36Z the packet said "with no other restriction on the two leaders"; the document (line 419) says "no restriction on the two leaders beyond the ordering". The ordering a_1 >= a_2 >= a_3 IS used
  (r >= 0, z >= s, c_* <= (z-s)/2). I worked throughout in the ordered setting of packet §0 and did not list this as a slip before I saw (21:24Z, via `git diff`) that the director had already reworded line 159 at 21:13Z.
- D1 (doc line 495): "at most 52 such indices by 53 delta² > 1" is true but not tight: 52 delta² = 1.0004 > 1, so k <= 51. Harmless (code loops to 52).
- D2 (doc lines 486-490): the displayed "> 6" needs c_* <= 347/1000 and 0 < s < 7/20; the hypothesis on c_* is only in the preceding sentence.
- D3 (doc line 536 vs code): text applies the first row's rule "for q < k"; code takes all q = 0..52 and adds q = k with U = T (superset, safe).
- No other difference between packet §0/§G3 and the document lines read.

---------------------------------------------------------------------------------------------------------------
## 3. Blind proofs (Stage 1; from memos/packet_round4.md §0 and §G3 only)

Notation. a_1>=a_2>=a_3>=...>=0, sum a_i^2=1, h=sqrt2-a_1-a_2 (>=0 by Cauchy-Schwarz, =0 iff a_1=a_2=1/sqrt2, then R=0 and (9) is trivial).
sigma^2=Var R=1-a_1^2-a_2^2>0, Z=R/sigma=sum u_i e_i, sum u_i^2=1, 0<=u_i<=c_*. phi(t)=E cos(tZ)=E e^{itZ}=prod cos(t u_i) (real, by symmetry).

### (a) thresholds; s>=2
Scaled by h: sqrt2/h=1+a+b, so the four thresholds of (9) are 1, 1+2b, 1+2a, 1+2a+2b, and
(1+a+b)^2=2/h^2=2(a^2+b^2+U) gives 1+2a+2b=d^2+2U, hence 1+2b=U+(d-1)^2/2, 1+2a=U+(d+1)^2/2, t_4=2U+d^2 (packet §0 formulas: reproduced).
Multiply by s=h/sigma, with U=1/s^2 and (packet's G3 r)=d_0/h: thresholds s, z=1/s+s(1-r)^2/2, y=1/s+s(1+r)^2/2, w=2/s+s r^2. PROVED.
Identities used later:  z-s = 2a_2/sigma >= 2c_* >= 0,   y-z = 2sr >= 0,   w-y = z-s.   Hence s<=z<=y<=w ALWAYS (this is a constraint on admissible (s,r), not a consequence of the formulas alone).
s>=2: all four thresholds >=2, Pr(|Z|>2)<=Pr(|Z|>=2)<=E Z^2/4=1/4, sum<=1. PROVED (non-strict <=1 is what (9) needs).

### (b) box bounds
s in [l,u], r in [p,q], 0<=p<=q<=1, l>0. Tails are nonincreasing in the threshold, so lower bounds on thresholds are what is needed.
 s>=l. z>=1/u+l(1-q)^2/2 (both terms monotone; needs q<=1) and z>=s>=l (constraint z-s=2a_2/sigma>=0). y>=1/u+l(1+p)^2/2 and y=z+2sr>=z_0+2lp. w>=2/u+l p^2 and w=y+(z-s)>=y_0. PROVED.
 r>=1: d/dr of z=s(r-1)>=0, of y=s(1+r)>0, of w=2sr>0; so every threshold at (s,r>=1) is >= the threshold at (s,1), and with p=q=1 the box formulas become
 z_0=max(l,1/u), y_0=max(z_0+2l,1/u+2l), w_0=max(y_0,2/u+l) — each still a valid lower bound for all r>=1 (z>=s>=l, z>=1/s>=1/u; y=z+2sr>=z_0+2l; w>=y, w>=2/s+s>=2/u+l). PROVED.
 G3.2 improvements: a_2>=a_3 (ordering) gives a_2/sigma>=c_*>3/10, so z-s=2a_2/sigma>3/5 and w-y=z-s>3/5: z>=l+3/5, w>=y_0+3/5. PROVED. (The comparison is second LEADER a_2 versus largest residual step a_3: correct direction.)
 WARNING recorded blind (to be checked in the code): the c-bound of (c) is NOT monotone in r for r>=1; a "p=q=1" line may not inherit c<=(1/l-l)/2.

### (c) c bound
2c_*<=2a_2/sigma=z-s=1/s+s((1-r)^2/2-1). For r in [p,q] within [0,1] the bracket is <=(1-p)^2/2-1<=-1/2<0, so the expression is decreasing in s and
c_*<=(1/l+l((1-p)^2/2-1))/2. PROVED for rectangles inside r<=1. For r>1 the bracket grows without bound: on the r>=1 line only the hypothesis c_*<=3/10 (resp. 347/1000) is available.
Rounding c up is harmless: every enclosure below is proved for ALL configurations with max u_i<=c, and that class grows with c (no monotonicity of formulas needed), provided the low/high classification is redone at the rounded c.

### (d) low frequency (t c<pi/2)
Upper: for 0<=y<pi/2, d/dy[log cos y+y^2/2]=y-tan y<=0, so cos y<=exp(-y^2/2); all factors lie in (0,1]; product <=exp(-t^2 sum u_i^2/2)=exp(-t^2/2). PROVED.
Lower: f(x)=log cos(t sqrt x) on [0,c^2] has f'(x)=-(t^2/2) tan(y)/y, y=t sqrt x, and tan(y)/y is increasing on [0,pi/2): f concave, f(0)=0.
For fixed N the feasible set K_{N,c}={x in R^N: sum x_i=1, 0<=x_i<=c^2} is a polytope whose vertices have all coordinates but at most one in {0,c^2}; a concave function attains its minimum over a polytope at a vertex;
vertex value = m f(c^2)+f(1-m c^2), m=floor(1/c^2) (when 1/c^2 is an integer the last term is f(0)=0), independent of N (padding by zeros, f(0)=0; K_{N,c} empty if N c^2<1). Hence
phi(t)>=cos(tc)^m cos(t sqrt(1-m c^2)), all factors positive because sqrt(1-mc^2)<c. PROVED. The minimum over K_c is nonincreasing in c (nested sets), so evaluating at a rounded-up c' (with t c'<pi/2) is still a lower bound.
Code must round sqrt(1-mc^2) UP and cos DOWN.

### (e) high frequency, omega=7/10
Exact checks: t c<=(21/2)(3/10)=63/20; 63/20<3pi/2 <=> pi>21/10. True. NOTE 63/20>pi (pi<3.15), so factors may pass the bottom of the negative lobe; irrelevant for the proof.
k=#{i: t u_i>pi/2}: k (pi/2t)^2<sum u_i^2=1, so k<(2t/pi)^2<=441/pi^2=44.68..., k<=44. (omega=151/200, t<=453/40: 4t^2/pi^2=51.98, k<=51; "k<=52" is true but not tight.)
Sign: cos<0 on (pi/2,3pi/2), >0 on [0,pi/2), =0 at pi/2. So phi(t)=0 or sign (-1)^k. PROVED.
Modulus: for every real y, |cos y|=cos(dist(y,pi Z)) and dist in [0,pi/2], so |cos y|<=exp(-dist(y,piZ)^2/2) for ALL real y (uses the inequality of (d), trivially true at dist=pi/2).
For i in I (pi/2<t u_i<3pi/2) dist=|t u_i-pi|; for i not in I dist=t u_i. Sum of squared distances = t^2-2 pi t D+k pi^2, D=sum_{i in I}u_i.
Need a LOWER bound of the exponent, i.e. an UPPER bound on D: D<=kc and D<=sqrt(k sum_I u_i^2)<=sqrt k. So |phi(t)|<=exp(-(t^2+k pi^2-2 pi t min(kc,sqrt k))/2). PROVED; exponent >=(t-pi sqrt k)^2>=0.
Enclosure valid for every admissible configuration: phi(t) in [-max_{k odd} B_k, max_{k even} B_k], k ranging over ALL integers 0<=k<(2t/pi)^2 (k=0 gives exp(-t^2/2) and must be included: a configuration of tiny steps has k=0 at every frequency;
a factor exactly at pi/2 gives phi=0 which lies in the interval). Any restriction of the k-range from below (e.g. k>=1/c^2) would be WRONG. Lower endpoint needs odd k>=1 (exists whenever t>pi/2).

### (f) polynomial test and alias terms
Let 0<=t_i<=T_i (true threshold), omega t_i<=pi (cap 4: 4*7/10=2.8<pi, 4*151/200=3.02<pi), x_i>=cos(omega t_i).
For t_i<|Z|<=2pi/omega-t_i: omega|Z| in (omega t_i, 2pi-omega t_i], where cos<=cos(omega t_i)<=x_i. Hence pointwise
 1{|Z|>T_i}<=1{|Z|>t_i}<=1{cos(omega Z)<=x_i}+1{|Z|>2pi/omega-t_i}.
If P>=sum_i 1{x<=x_i} on [-1,1] (in particular P>=0 on all of [-1,1]), E sum_i 1{cos(omega Z)<=x_i}<=E P(cos omega Z)=1e-9 sum C_j E cos(j omega Z)=1e-9 sum C_j phi(j omega) (T_j(cos th)=cos j th).
Hoeffding: E e^{lam Z}=prod cosh(lam u_i)<=e^{lam^2/2}, so Pr(|Z|>L)<=2 e^{-L^2/2} for L>=0, L=2pi/omega-t_i>0. PROVED.
Consistency requirement: the SAME t_i must be used in x_i>=cos(omega t_i) and in the alias term; alias term is increasing in t_i, so it needs the value of t_i actually used (or a larger one, e.g. 4) and a LOWER bound for pi.
Strictness: tails are strict, the majorant counts x<=x_i non-strictly: only over-counts. The final requirement is "<=1"; a strict "<1" test is stronger (safe).
Intervals for the positivity test: with x_(1)<=...<=x_(4) (x of w, y, z, s) need P-4>=0 on [-1,x_(1)], P-3>=0 on [x_(1),x_(2)], P-2 on [x_(2),x_(3)], P-1 on [x_(3),x_(4)], P>=0 on [x_(4),1].

### (g) Bernstein test
If all Bernstein coefficients of Q on [alpha,beta] are >=0 then Q>=0 there (basis functions >=0); subdivision keeps the criterion sufficient. Exact if done in rationals with rational endpoints. Enclosures of pi/cos/exp: to be read in the code.

### (h) G3.2 rows (omega=151/200, delta=pi/(2*15*omega)=pi/22.65=0.13870...)
t c<=(453/40)(347/1000)=3.929775<3pi/2 (<=> pi>2.61985): true. k=|I|<1/delta^2=51.98: k<=51 (<=52 true).
Variance identity: 1=sum u_i^2=k mu^2+sum_I(u_i-mu)^2+sum_{not I}u_i^2 with mu=D/k, so V=1-D^2/k=sum_I(u_i-mu)^2+sum_{not I}u_i^2>=0 (so D<=sqrt k), and D<=kc.
Step interval: for D in [S,T]: V<=1-S^2/k=G^2, so |u_i-mu|<=G for i in I, i.e. u_i in [S/k-G,T/k+G], intersected with (delta,c]; every other u_i<=min(G,delta). PROVED.
Taylor: g(y)=log|cos y| has g'=-tan y, g''=-1/cos^2 y in [-1/b^2,-1] wherever |cos|>=b>0. If t*[lo,hi] (the step interval, which contains t mu) lies in ONE open lobe of cos with |cos|>=b on it, and cos>=b on [0,t min(G,delta)], then
 sum_I g(t u_i)=k g(t mu)+sum_I g''(xi_i) t^2(u_i-mu)^2/2 (first-order terms cancel since sum_I(u_i-mu)=0), g(t u_i)=g''(xi)t^2u_i^2/2 for i not in I. Hence
 |cos(t mu)|^k e^{-t^2V/(2b^2)}<=|phi(t)|<=|cos(t mu)|^k e^{-t^2V/2}, and sign phi(t)=(sign cos(t mu))^k. PROVED.
 Hypotheses that matter: (1) single lobe is needed for the UPPER bound as well (counterexample without it: mu=0 lobe, a step at pi); (2) b must bound |cos| below on the small steps' interval too — at j=15, t delta=pi/2 exactly, so b>0 needs G<delta there;
 (3) the two-sided bound must then be optimised over mu in [S/k,T/k] and V in [max(0,1-T^2/k),1-S^2/k].
Case split completeness (my reconstruction): rows {k=0} u {k>16} u {1<=k<=16, D<=sqrt k-35/1000} u slices covering sqrt k-35/1000<D<=min(sqrt k,kc). Slices are empty unless kc>sqrt k-35/1000, i.e. k>=9 for c=347/1000 (8c=2.776<2.793).
Why needed (worst example found blind): 13 equal steps u=1/sqrt13=0.27735<=0.347 at t=15*151/200=11.325 give t u=3.14099~pi, phi(15 omega)~(-1)^13: the generic exponent (t-pi sqrt13)^2/2~0.
U bounds (my version): for J={i: t u_i>pi/2} subset of I, q=|J|: sum_J u_i<=min(q c, q hi, sqrt q, T-(k-q) lo) and for q=k: =D<=T. To be compared in Stage 2.
Guess for "sharpened low-frequency upper bound": log cos y<=-y^2/2-y^4/12 on [0,pi/2) and sum_I u_i^4>=D^4/k^3 (power mean): phi(t)<=exp(-t^2/2-t^4 D^4/(12k^3)), decreasing in D (use D>=S). To be compared in Stage 2.

### Blind numerical attack (code frozen 20:56Z, run ended 20:58Z; logs/r4G3b_blind.out)
Exact constants: all nine true (63/20 < 3pi/2; 63/20 > pi; 44 < 441/pi² < 45; 15·(151/200)·(347/1000) = 157191/40000 < 3pi/2; 51 < 1/delta² < 52; 4ω < pi for both ω; 8c < sqrt8 - 35/1000 and 9c > 3 - 35/1000 at c = 347/1000).
1110 admissible configurations (equal steps n = 9..5000; n big + dust; steps at the cap incl. the equality case 0.3×11 + 0.1; near pi/t, pi/2t ± 0.1 %, 3pi/2t for every j and both ω; steps just above/below delta; 300 random), rigorous phi (2^-96 grid intervals):
(d) 42 516 comparisons, (e) 36 780 comparisons + 36 780 sign checks, (h) 590 slice rows with 3922 Taylor upper / 3904 Taylor lower checks: **0 violations**. Smallest margins are at interval-width level (equality cases: (d) lower bound at the cap configuration, Taylor bounds at V = 0).

---------------------------------------------------------------------------------------------------------------
## Stage 2 — comparison with the document (lines 1-90, 150-156, 415-552; read 20:57-21:00Z)

Same argument as mine in (a)-(g) and in the structure of (h). Differences:
- (c): the document states "Use c = 3/10 for the line" (line 435) — resolves my blind warning. It also lifts c to >= 1/5 and rounds to 1/1000 (harmless: larger class).
- (e): "Including k = 45 is harmless" — agreed (superset of admissible k).
- (g): pi from 4(atan 1/2 + atan 1/3) with consecutive partial sums 24/25 (alternating, decreasing terms: brackets pi); cos partial sums of degree 22 and 6 (lower) and 24 (upper) — valid for the arguments used (<= 3.02, where terms decrease from the x²/2 term on);
  e^{-x} <= 1/Σ_{n<40} x'^n/n! with x' = min(x,25) rounded down to the 1e-9 grid, x' <= x. Returning 1 for x <= 0 is valid only because every exponent passed is a lower bound of a quantity that is >= 0 for the true configuration (Σ dist² >= 0, t²/2, (2pi/ω - t)²/2) — checked call by call.
- (h) U bounds: the document uses, for q < k, Σ_J u_i <= sqrt(q(1-delta²)) (Cauchy-Schwarz; at least one step of I, of square > delta², is omitted) and for q = k <= 16 in the first row D <= sqrt k - 35/1000; U = min(qc, max(sqrt q - 35/1000, sqrt(q(1-delta²)))) is then valid in the first row for EVERY (k, q <= k):
  q < k: second term; q = k <= 16: first term (row hypothesis; q = 0 trivial); q > 16: sqrt q. Rederived; VERIFIED-AFTER-READING. (My blind bound T - (k-q)·m_0 is also valid but not what is used.)
- (h) sharpened low-frequency bound: the document's is phi(t) <= cos(tS/k)^k exp(-t²(1-S²/k)/2): Taylor upper estimate with g'' <= -1 on [0, pi/2) (all arguments t u_i <= tc < pi/2, single lobe automatically), then d/dD[k log cos(tD/k) - t²(1-D²/k)/2] = t(x - tan x) <= 0, x = tD/k in [0, pi/2): maximum at D = S. Rederived; VERIFIED-AFTER-READING (my blind guess, a quartic refinement, is not what is used).
- Fallback (Taylor test unavailable, high frequency): q < k with the first row's U, q = k with U = T >= D. Valid; enclosure by parity of q.
- Hypotheses of the Taylor test as written (line 526): "t[m_0,m_1] entirely below pi/2 or entirely above it" + "positive lower bound b on |cos| there and on [0, t min(G,delta)]" — exactly the hypotheses I found necessary blind (single lobe: the upper end is < 3pi/2 because tc < 3pi/2; small steps' interval included).

---------------------------------------------------------------------------------------------------------------
## Stage 3 — circularity, interface, remark

(i) Facts used by §6.1-6.2 and by the two scripts (complete list): the algebra of §2 (thresholds; identity (1+a+b)² = 2(a²+b²+U)); the ordering a_1 >= a_2 >= a_3 >= 0; Chebyshev's inequality (s >= 2);
independence (E cos tZ = Π cos t u_i, E e^{λZ} = Π cosh λu_i); cos y <= e^{-y²/2} on [0, pi/2], monotonicity of tan(y)/y, concave minimisation over a polytope; |cos y| <= e^{-dist(y,piZ)²/2}; Cauchy-Schwarz; Taylor with -1/b² <= (log|cos|)'' <= -1;
cosh y <= e^{y²/2} and Chernoff; T_j(cos θ) = cos jθ; Bernstein-basis nonnegativity and de Casteljau; Machin-type series for pi, Taylor partial sums of cos and exp, (1-x/n)^n <= e^{-x}; integer square roots.
None is an n <= 2 result of §3-5, Theorem 3 (H2) or TARGET; Reduction (9) (H1) is not used either (what is proved is "sum of the four strict two-sided tails <= 1", which is (9) verbatim).
Code: `from fractions import Fraction`, `from math import comb, isqrt, factorial, gcd`, `from functools import lru_cache`; no file I/O, no import of one.py/two.py/zero.cpp/global_bound.py; verify.py runs the two scripts first, each in its own interpreter.

(ii) zero.cpp line 190: `if(a.v.u<=896 && 10000LL*sq(c)<=1156LL*a.v.l*W) { fourier++; return; }` with W = 256, `c = m ? a.r[0].u : P.cap` (line 189), all in units 1/W of the h-scaled variables.
Given the box semantics (v in [a.v.l, a.v.u]/W is the variance of the whole residual in units of h², n = 0 so U = v; the peeled steps are the largest residual steps in decreasing order and unpeeled steps are <= P.cap, so (a_3/h) <= c/W):
 sigma²/h² = v >= a.v.l/W >= 64/256 > 0 (main loop starts at i = 64), so sigma > 0;  s = h/sigma = v^{-1/2} >= (896/256)^{-1/2} = sqrt(2/7) > 7/20 (800 > 343);
 c_*² = (a_3/h)²/v <= (c/W)²/(a.v.l/W) = c²/(W a.v.l) <= 1156/10000, so c_* <= 17/50 < 347/1000. No condition on d enters, and G3.1/G3.2 hold for every r >= 0 (rectangles r in [0,1] + the r >= 1 line), hence for every d >= 0
 (for the reflected boxes of doc §3.2 as well: the reflected object satisfies 1+2b = v+(d-1)²/2, i.e. is a genuine ordered vector with the same b, v and residual; and G3 also applies to the unreflected vector directly).
 Union: {c_* <= 17/50, s >= sqrt(2/7)} = {c_* <= 3/10, s >= sqrt(2/7)} ∪ {3/10 < c_* <= 17/50, s >= sqrt(2/7)} ⊂ G3.1-domain ∪ G3.2-domain since sqrt(2/7) >= 7/20 >= 3/10 and 17/50 <= 347/1000. PROVED.
 Integer safety of the test: c <= 256, a.v.l < 2560: 10000·c² <= 6.6e8 and 1156·2560·256 < 7.6e8, no overflow.
 Why c bounds EVERY residual step of the box (from the lines read): `bounds` sets cap = min(cap, r.u) over all peeled ranges and P.cap <= cap; `cover` only pushes new peeled ranges inside [t, P.cap] and orders them (r[i].u <= r[i-1].u);
 hence r[i].u <= r[0].u = c for all i and the unpeeled cap P.cap <= c (m >= 1), or c = P.cap (m = 0). Confirmed on all 3087 accepted boxes by run r4G3b_zero (0 boxes with a step bound above c).

(iii) sigma² = Σ_{i>=3} a_i² <= n a_3² + h² v gives 1 <= n c_*² + v s², i.e. v >= (1 - n c_*²)/s². With n <= 2, c_* <= 347/1000, 0 < s < 7/20: v > (1 - 2·120409/10^6)/(49/400) = 6.1974… > 6. Correct.
 Not needed: §3 calls the certificate only at v <= 7/2 (then s >= sqrt(2/7)); the remark (doc lines 486-490, 552) only explains why the domain s >= 7/20 is "the slice needed".

---------------------------------------------------------------------------------------------------------------
## 4. Code versus text (conditional.py = "C1", conditional_extension.py = "C2"; both read in full)

| # | text (doc line) | code | verdict |
|---|---|---|---|
| 1 | start regions [3/10,2]×[0,1] + line r>=1 (427); §6.2: [7/20,2] (483) | `tree`: todo = [(l0,2,0,1,False),(l0,2,1,1,True)], l0 = 30/100 (C1), 35/100 (C2) | same |
| 2 | bisection keeping both halves; list consumed entirely (474) | split s if 2(u-l) >= q-p else r; LIFO; `i != len(certs)` raises; minimum size 2^-14 raises | same; text silent on split rule (irrelevant for soundness). Leaves reconstructed: C1 102 rect + 11 line certified, 7 rect skipped; C2 112 + 8 certified, 8 skipped; exact areas 17/10 and 33/20, no overlap, lines contiguous (run A) |
| 3 | thresholds l, z_0, y_0, w_0 (430-432); §6.2 l+3/5, y_0+3/5 (493) | `setup` identical formulas, exact Fractions | same (equal to my blind formulas on all 248 visited leaves; 6406 exact admissible samples, 0 violations) |
| 4 | c bound (z-s)/2 at (l,p); min with cap; skip if <= 0 (C1) / <= 3/10 (C2); line uses the cap (435, 493) | `c0 = min(cap, …) if not far else cap`; `if c0<=0` / `if c0<=F(30,100)`: skip | same; skipped leaves are infeasible (max of (z-s)/2 over the box is at (l,p)) and none is on the line |
| 5 | c rounded up to 1/1000, at least 1/5 (435); §6.2 grid {310,320,330,340,347}/1000 (493) | `max(F(1,5), ceil(c0*1000)/1000)`; `next(i >= c0)` | same (19 distinct c in C1, 5 in C2; all <= cap) |
| 6 | threshold cap 4; x_i = cos(ω t_i) rounded up by degree-24 partial sum then 1e-6 grid (453) | `cut`: `t=min(t,4)`; `ceil(Q*cosbd(w*t,True))` | same; x_i >= cos(ω t_i) verified rigorously for all 725 distinct thresholds (run B) |
| 7 | alias 2 exp(-(2pi/ω - t_i)²/2) with the capped t_i (459-466) | `ceil(H*2*expneg((2*pi0/w-t)**2/2))`, same capped t, pi0 <= pi | same; rounding up (pi lower bound → smaller argument → larger exp) |
| 8 | low frequency iff tc < pi/2 (437) | `2*t*c<=pi0` | code stricter (safe): borderline goes to the high branch, valid whenever tc < 3pi/2 |
| 9 | low bounds cos(tc)^m cos(t sqrt(1-mc²)) and e^{-t²/2}, m = floor(1/c²) (440) | `floor(1/(c*c))` exact; cos(tc) by degree-22 lower sum; second factor by 1 - z/2 + z²/24 - z³/720 with z = t²(1-mc²) (degree-6 lower sum, no square root); floor; upper `ceil(H*expneg(t*t/2))` | same, rounding outward (run B: script contains the exact formula value at all 19×16 (c,j); loss <= 7e-8) |
| 10 | high: max over even / odd k of exp(-(t²+kpi²-2pi t min(kc,sqrt k))/2), k <= 44, 45 harmless (445-451) | `range(0,46,2)` / `range(1,46,2)`; `u=min(c*k,(isqrt(k*H*H)+1)/H)`; `t*t+k*pi0**2-2*t*pi1*u` | same; k = 0 included; sqrt and pi rounded in the safe directions |
| 11 | sign of C_j selects endpoint (implicit in 462) | `z*(a if z<0 else b)` | same (text silent) |
| 12 | final bound < 1 (469, 547) | `if val>=H*H: return False` | code requires strict < 1 (safe; <= 1 would suffice) |
| 13 | Bernstein on intervals between successive 1,x_1..x_4,-1 with the integer subtracted; halves recursively (474) | `xx=[Q,*x,-Q]` must be sorted, x_1 < 1, x_4 > -1 (else raise); interval j gets `P[0]-j*H`; degenerate intervals skipped; `ok` depth <= 14, endpoint coefficient < 0 → fail | same; text silent on depth (safe). Coincident cuts handled as the text says (closed interval on the smaller-x side) |
| 14 | Bernstein coefficients Σ_{i<=j} p_i C(j,i)/C(15,i); halves by pairwise averaging (474) | `coeff` (times lcm), `bernstein` (affine substitution, integers), `ok` (unnormalised de Casteljau, common factor 2^15) | same; all exact integers |
| 15 | pi enclosure width 1e-10 (476) | pi0 < pi_approx(24) < pi_approx(25) < pi1 | same |
| 16 | e^{-x}: min(x,25) rounded down, reciprocal of degree-39 sum rounded up (476) | `expneg`, `expnum`/`ex` | same; x <= 0 → 1 (see Stage 2 note) |
| 17 | §6.2: delta = pi/(2·15ω), I, k <= 52 (495) | `delta=pi0/(2*d*w)` (lower bound) for m_0 and for sqrt(q(1-delta²)); `pi1/(2*d*w)` (upper) for the small steps | code outward in each use (safe) |
| 18 | first row: U = min(qc, max(sqrt q - 35/1000, sqrt(q(1-delta²)))) for q <= 16, min(qc, sqrt q) above (504-507) | `off`: `min(c*j, root(j) if j>16 else max(root(j)-eps, root(j*(1-delta**2))))`, j = 0..52 | same (run B: contains the exact formula value at all 5×16 (c,j)) |
| 19 | slices [sqrt k-(f+1)/1000, sqrt k-f/1000] ∩ (-inf, kc], 0 <= f < 35, 1 <= k <= 16 (512) | `S=g-1/H-(f+1)/1000`, `T=min(k*c, g-f/1000)`, g = (isqrt(kH²)+1)/H in (sqrt k, sqrt k+1e-9]; skip if S > T | code slices are supersets (safe); coverage of (sqrt k-35/1000, min(sqrt k, kc)] without gaps verified exactly (run rows) |
| 20 | G, m_0, m_1, small steps <= min(G,delta) (515-524) | `gap=root(V)` (upper), `m0=max(S/k-gap,delta)`, `m1=min(T/k+gap,c)` | same, outward |
| 21 | Taylor test: entirely below / above pi/2, b > 0 by endpoints incl. [0,t min(G,delta)] (526) | `2*t*m1<pi0` → sg = +1; `2*t*m0>pi1` → sg = (-1)^k; `bd=min(coslow(t*min(gap,pi1/(2dw))), …)`; `if bd>0` | same; at j = 15 with m_0 = delta the test is (correctly) unavailable |
| 22 | enclosure |cos tμ|^k e^{-t²V/(2b²)} … |cos tμ|^k e^{-t²V/2}, μ in [S/k,T/k], V in [max(0,1-T²/k), 1-S²/k], extremum at pi (529-534) | lower: `coslow(a)**k * z/q`, a = farthest distance from the lobe centre, (1-x/2^30)^(2^30) with floors, 0 if x >= 20; upper: `coshigh(b)**k * ex(t²(1-T²/k)/2)`, b = nearest distance (0 if pi inside) | same, outward (run rows: 10 523 + 1696 cells contain my Taylor enclosure) |
| 23 | fallback high: first row's rule for q < k and q = k with U = T (536) | `off(t,c)` (ALL q = 0..52) widened by `E(t,k,T)` on the parity of k | code superset (safe) |
| 24 | fallback low: original lower bound, upper cos(tS/k)^k e^{-t²(1-S²/k)/2} (536-540) | `normal(t,c)[0]`, `ceil(coshigh(t*S/k)**k*ex(t*t*(1-S*S/k)/2))` | same |
| 25 | one polynomial against every row, max after combining the 16 terms (544) | `max(sum(...) for row in rows)+H*sum(loss)` | same |
| 26 | cos arguments in [0,3], rounded outward by monotonicity (550) | `cosnum` raises unless 0 <= i <= 3H; `coslow` uses ceil, `coshigh` floor | same; every call has a nonnegative argument (checked call by call) |
| 27 | square roots between adjacent 1e-9 grid points (550) | `root` returns the upper neighbour; lower = root - 1/H where needed (S) | same |
| 28 | row table sanity | `-H<=a<=b<=H` else raise | text silent (safe) |

UNSAFE mismatches: **none**. Text-silent items (2, 11, 13 depth, 28) are all on the safe side.
Independent recomputation (own code; shares with the scripts only the CERTS tables, the visiting order needed to align them, and the cut values x_i, which are validated):
§6.1: 113/113 regions, value from my enclosures <= script value < 1, max 0.999996059; §6.2: 120/120 regions from my own 1271-row table, max 0.999995251 <= script 0.999995276;
P - j >= 0 on each of the 5 intervals for all 233 polynomials by my own exact Bernstein/de Casteljau code (at most 33 subdivision nodes) and at 41 exact rational points per interval.

## 5. Runs (all in logs/runs.jsonl; `python3 -m src.runlog … -- nice -n 10 python3 -m src.<module> …`; PYTHONDONTWRITEBYTECODE=1 for every run importing src/ext_round4)

| utc | module / args | what | result | wall s | output sha256 (file) |
|---|---|---|---|---|---|
| 20:58:25 | r4G3b_blind 20261221 300 | Stage 1 blind attack on packet (d),(e),(h) | 9/9 constants; 0 violations (79 296 + 36 780 sign + 7826 Taylor checks) | 118 | ec635753cff2 (logs/r4G3b_blind.out) |
| 21:07:20 | r4G3b_code all 20261221 300 | first Stage 3 run (phi(0) not yet special-cased; 10 slice offsets) | A,B,C,E OK, 0 violations | 123 | b2077bece7c8 (output overwritten by the next run; hash only) |
| 21:11:05 | r4G3b_code all 20261221 300 | A trees/tiling; B rounding directions; C own Bernstein + §6.1 values; E 2360 configurations vs script tables | all OK; 1270/1271 rows hit; 0 violations | 183 | 36840cc62c48 (logs/r4G3b_code.out) |
| 21:14:50 | r4G3b_e2e 20261221 4000 | exact four-tail sum vs certificate vs script bound | 4000 vectors (all n = 0; 2550 §6.1, 1450 §6.2, 947 on the line, 189 leaves): max tail 0.884766, max certificate 0.999433, 0 violations | 160 | cc54a11d662e (logs/r4G3b_e2e.out) |
| 21:15:52 | r4G3b_power 20261221 60 | sensitivity of the truth test (§6.1, c = 3/10) | as next row, without the per-frequency table | 20 | 75846249fb8a (overwritten by the next run; hash only) |
| 21:28:08 | r4G3b_power 20261221 60 | same + per-frequency tightness table | control 0; mutants: parity swap 25, low bound with one factor fewer 3110, upper bound ×(1-1e-6) 4 caught; "drop k = 0" 0 and "k >= floor(1/c²)" 0 NOT caught (see section 6); ratio (extreme phi found)/(script bound): 0.01-0.03 at j = 8, 9; 0.17-0.58 at j = 10, 11; 0.74-1.000 at j = 12..15 | 20 | 828f6130ef20 (logs/r4G3b_power.out) |
| 21:16:52 | r4G3b_mut | scripts' verify() on non-majorants | 233 lowered polynomials + 446 wrong-box pairs: 0 accepted | 12 | 00f641028b19 (logs/r4G3b_mut.out) |
| 21:19:43 | r4G3b_rows | §6.2 table vs text formulas | 18 990 cells consistent | 92 | ce41c46d01be (overwritten by the next run; hash only) |
| 21:22:03 | r4G3b_rows | same + independent §6.2 certificate values | 0 cells outside; 0 unsafe Taylor uses; coverage exact; 120 regions max 0.999995251 | 100 | fe62a218258d (logs/r4G3b_rows.out) |
| 21:30:10 | r4G3b_zero <scratch> | instrumented COPY of zero.cpp (one statistics call at line 190; original file untouched, sha256 fd4f3f05… before and after) | counters identical to the shipped run (conditional 3087); interface checks 5/5 true; max c_*² bound 15625/135168; no step bound above c | 9 | 112bf72a9d98 (logs/r4G3b_zero.out) |
| 21:23:47 | r4G3b_adv 20261221 60000 | NUMERICAL (float) search, 60 000 three-scale configurations per leaf, best confirmed rigorously | 0 above any per-leaf bound; closest 1.5e-6 (§6.1), 4.7e-4 (§6.2) | 44 | a0737daf11c3 (logs/r4G3b_adv.out) |

Unlogged trial invocations (not evidence): two aborted performance trials of r4G3b_blind (killed after 10 and 5 min, before any comparison output), two profiling runs, r4G3b_iv self-tests, single-part trials `r4G3b_code A`, `B`, `C` (same results as the logged run), `r4G3b_e2e 7 150` (0 violations).
Environment: Python 3.13.18, Linux 6.18.44, 4 cpus, no mpmath/gmpy2 (own rational interval module src/r4G3b_iv.py: pi by Machin, cos/exp by exact partial sums + remainder, 2^-96 outward rounding).

## 6. What I did NOT check

- Sections 2-5 and 7 of the document, one.py, two.py, global_bound.py, and zero.cpp outside lines 1-55 and 150-226. In particular the box semantics used in (ii) (that `a.r[0].u` / `P.cap` bound the LARGEST residual step and `a.v` the total residual variance, and the d-reflection of doc §3.2) is G1's.
- Reduction (9) (H1) and Theorem 3 (H2): not used by §6, not examined.
- The numerical truth test cannot detect a wrongly restricted k-range in the §6.1 high-frequency enclosure: mutant "drop k = 0" is provably equivalent (k = 2 beats k = 0 exactly when tc > pi/2), and mutant "k >= floor(1/c²) = 11" changes only hi at j = 8, 9
  (maximiser k = 10), where the configurations I found reach only 2-3 % of the bound. (At j = 12..15 the enclosure is attained to within 26 %..0.02 %, so sign, parity and exponent errors there are detected.) The k-range is certified by proof and code reading (item 10), not by experiment.
- No formal proof-assistant check; my interval module is itself unaudited (its use is cross-validated only by agreement with the scripts' independent enclosures to 7e-8 and by the exact equality cases).
- 1 of the 1271 §6.2 rows was not hit by an explicit configuration in run E (all rows are covered by the formula-level comparison of run rows).
- Floating point appears only in configuration GENERATORS and in run adv's search (labelled NUMERICAL); every reported comparison is exact or by rigorous intervals.

Protocol deviations: (1) Stage 2 reading began at 20:57Z, about one minute before the blind numerical run finished (code frozen and hashed at 20:56Z; blind proofs written 20:37-20:39Z). (2) Beyond the assigned line ranges I read doc lines 120-149 (§3.2 parameter coverage) and zero.cpp lines 1-55, 150-175 to interpret `c`, `a.v`, `P.cap`;
a keyword grep also displayed truncated doc lines 30, 45, 203, 413, 587, 748-749. (3) At 21:24Z `git log -- memos/packet_round4.md` showed me a commit subject stating that the G3a audit had returned "no disputed step"; all my Stage 1-3 checks behind the verdict were complete before that (run r4G3b_adv ended 21:23:47Z; only the tightness table of r4G3b_power and the interface statistics run r4G3b_zero came later), and I did not open any G3a file.
(4) Trial runs listed above were not logged through src.runlog. (5) Three output files (first runs of r4G3b_code, r4G3b_rows, r4G3b_power) were overwritten by reruns of the same module (hashes of all runs are in runs.jsonl).

## 7. Draft claims.jsonl records (for the director; I did not edit claims/claims.jsonl)

{"id": "C-G3.1-draft", "statement": "Let a_1>=a_2>=a_3>=...>=0 (finitely many), sum a_i^2=1, R=sum_{i>=3} a_i e_i with independent uniform signs, sigma^2=Var R>0, h=sqrt2-a_1-a_2, d_0=a_1-a_2. If a_3/sigma<=3/10 and h/sigma>=3/10 then Pr(|R|>h)+Pr(|R|>sqrt2-d_0)+Pr(|R|>sqrt2+d_0)+Pr(|R|>2sqrt2-h)<=1 (all four tails strict), i.e. inequality (9); for h/sigma<=2 the sum is <=999996059169648829/10^18.", "assumptions": "none beyond the ordering; no use of C-0013, C-0062 or the target", "boundaries": "c_*=a_3/sigma<=3/10 and s=h/sigma>=3/10 only (this forces n=0); every d_0>=0; s>=2 by Chebyshev, 3/10<=s<=2 by 113 degree-15 certificates (omega=7/10). Does not cover sigma=0, c_*>3/10, s<3/10.", "status": "CHECKED", "author": "external round 4 (memos/external_round4.md lines 415-476, src/ext_round4/conditional.py)", "reviewer": "auditor R4-G3b (memos/audit_r4_G3b.md); second reviewer G3a separately", "dependencies": [], "first_disputed_step": null, "provenance": "python3 -m src.r4G3b_code all 20261221 300 (logs/r4G3b_code.out, sha256 36840cc62c48…); python3 -m src.r4G3b_e2e 20261221 4000 (cc54a11d662e…); python3 -m src.r4G3b_mut (00f641028b19…); records in logs/runs.jsonl", "next_test": "instrumented copy of zero.cpp printing the extreme (c^2/v_l, v_u) over accepted boxes; independent interval library when available", "created": "2026-12-21", "updated": "2026-12-21"}
{"id": "C-G3.2-draft", "statement": "Same setting. If 3/10<a_3/sigma<=347/1000 and h/sigma>=7/20 then the sum of the four strict two-sided tails in (9) is <=1; for h/sigma<=2 it is <=999995276479364489/10^18.", "assumptions": "none beyond the ordering (a_2>=a_3 is used: z-s=w-y=2a_2/sigma>3/5)", "boundaries": "3/10<c_*<=347/1000 and s>=7/20 only (forces n=0); every d_0>=0; 120 degree-15 certificates (omega=151/200), each tested against 211-281 simultaneous rows. Does not cover s<7/20 or c_*>347/1000.", "status": "CHECKED", "author": "external round 4 (memos/external_round4.md lines 478-552, src/ext_round4/conditional_extension.py)", "reviewer": "auditor R4-G3b (memos/audit_r4_G3b.md); second reviewer G3a separately", "dependencies": [], "first_disputed_step": null, "provenance": "python3 -m src.r4G3b_rows (logs/r4G3b_rows.out, sha256 fe62a218258d…: 18990 table cells vs text formulas, independent values max 0.999995251); python3 -m src.r4G3b_code all 20261221 300 (36840cc62c48…); python3 -m src.r4G3b_e2e 20261221 4000 (cc54a11d662e…)", "next_test": "as C-G3.1-draft", "created": "2026-12-21", "updated": "2026-12-21"}
{"id": "C-G3.3-draft", "statement": "Every box accepted by the test at src/ext_round4/zero.cpp line 190 (a.v.u<=896 and 10000 c^2<=1156 a.v.l W, W=256) contains only configurations with sigma>0, a_3/sigma<=17/50 and h/sigma>=sqrt(2/7), which lie in the union of the domains of C-G3.1-draft and C-G3.2-draft for every d>=0; C-G3.1/2 use no n<=2 result, not Theorem 3 and not the target.", "assumptions": "box semantics of zero.cpp: c/W bounds the largest residual step in units of h, [a.v.l,a.v.u]/W bounds the residual variance in units of h^2, n=0 (owned by the G1 audit)", "boundaries": "interface and circularity only; does not certify the other tests of zero.cpp", "status": "CONDITIONAL", "author": "external round 4", "reviewer": "auditor R4-G3b", "dependencies": ["C-G3.1-draft", "C-G3.2-draft"], "first_disputed_step": null, "provenance": "memos/audit_r4_G3b.md Stage 3 (proof); zero.cpp sha256 fd4f3f05…", "next_test": "G1 audit of the peeling semantics", "created": "2026-12-21", "updated": "2026-12-21"}
