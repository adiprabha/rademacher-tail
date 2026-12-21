# Audit R4-G3b — Section 6 (conditional Chebyshev certificates) and circularity

Auditor: R4-G3b (independent reviewer; did not read any other memos/audit_r4_* file, any src/r4G* file not mine, or HINTS.md).
Object: memos/external_round4.md §6 (doc lines 415-552), src/ext_round4/conditional.py, conditional_extension.py, interface in zero.cpp.
Status labels as in CLAUDE.md. Written incrementally; sections 1-2 were filled last (21:30Z).

Timeline (date -u, 2026-12-21): start 20:33Z; packet §0+G3 read 20:36Z; Stage 1 proofs (section 3) written 20:37-20:39Z before opening the document or the scripts;
blind attack code frozen 20:56Z (sha256 dd65748f…, src/r4G3b_blind.py), its logged run ended 20:58Z; Stage 2 reading started 20:57Z (see deviations); Stage 3 21:00-21:24Z; memo closed 21:35Z.

Sources read (no network): memos/packet_round4.md §0 and §G3 (sha256 bdbca7fa… at reading time; line 159 was reworded by the director at 21:13Z, see section 2 note P1);
memos/external_round4.md (sha256 d9c7b6da…bcf6b9) lines 1-90, 120-149, 150-156, 415-552; src/ext_round4/conditional.py (94131abf…) and conditional_extension.py (3703c8f0…) in full, coefficient tables as data;
src/ext_round4/zero.cpp (fd4f3f05…) lines 1-49 and 150-226 only. Dated 21 December 2026 (document header). No URL fetched.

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
  (4) thinnest certified margin 1 - 0.999996059 = 3.9e-6 (§6.1), 4.7e-6 (§6.2); total rounding of the scripts is below 7e-8 per term (run B).
- Falsification tests run: blind enclosure attack (0 violations / 79 296 rigorous comparisons), configuration-vs-script-table truth test (0 / 2360 configurations, 1270 of 1271 rows hit), 4000 exact end-to-end vectors (0 violations),
  adversarial 3-scale search on all 233 leaves (0 violations), mutation test of the scripts' Bernstein verifier (0 false acceptances / 679).
- Next step: reconcile with G3a; the box semantics of zero.cpp (G1) is the only external input of the interface item. A cheap further falsification test: instrument a COPY of zero.cpp to print max 10000c²/(1156 v_l W) and v-range over the 3087 accepted boxes.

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

### Blind numerical attack: see runs table (src/r4G3b_blind.py), results appended below once run.
