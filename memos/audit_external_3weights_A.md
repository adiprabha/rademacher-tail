# Audit U (fresh), Task 4c(A): external three-weights proof, common estimate + Section 1

Under review: memos/external_proof_3weights.md (sha256 2eff3f98...b7de8b7), lines 16-215; src/verify_rademacher.py (sha256 fa37fe34...f9e1), check_tables and check_three_weights. Author external; status before audit PROPOSED.

## Verdicts
- Common estimate (ramp formula, criterion (1), tests (2)): **rederived, no gap**.
- Finite part (5), k <= 440: **rederived; cutoffs valid; replay and own re-implementation agree (14,100,680 triples, all strict)**.
- Large d >= 0 (k >= 441): **rederived line by line, no gap** (all 12 rows, j = 1, 2, parameters).
- Large d < 0 (k >= 441) incl. stochastic-domination step: **rederived line by line, no gap**; direction of domination correct; (7) tested exactly (0 failures).
- Equality criterion (6): **rederived; "if" direction proved blind; "only if" follows from strictness under (5)**.
- Theorem (A) as a whole: **no disputed step. Recommend CHECKED (reviewer: auditor U)**, provided the director accepts this audit as the independent rederivation. Agrees with independent exact enumeration on 34,266,078 tuples.
- first_disputed_step: none.

Order: Step A (blind) was done before opening the document; then B, C, D. Deviation: none. HINTS.md not opened.

## Definitions
a=K1>=b=K2>=c=K3>=1, k>=0, p0=a+b, e=a-b, V=k+c^2, H=sqrt2 N, s=H-p0, d=s-c, Q(t)=Pr(S>t). 8 Pr(X>sqrt2) = sum of Q over the 8 thresholds H-(+-a+-b+-c) = {s-c, s+c, H-e-+c, H+e-+c, H+p0-+c}.

## Proved blind (Step A, before reading)
1. s>0 (H^2-p0^2 = e^2+2V > 0). Hence only t1 = s-c can be negative; t3 = s+2b-c >= s+c.
2. Identity: sum of 8 tails = 1 - Pr(c-s <= S <= c+s) + (six tails from t3 on). So (A) <=> six tails <= central mass, equality iff both zero.
3. k=0: sum = 1 - [s>=c]; equality iff s<c. Case c>k, s<c-k: all six thresholds > c > k, equality. Case c<=k, c+k odd, s<1: s<1 <=> (a-b)^2+2c^2+2k <= 2a+2b, which forces k <= 2b-c^2 <= 2b-c < t3, so six tails vanish, central interval has no walk point, equality. So the "if" half of the criterion is proved without the large-k machinery.

## Step B findings (line references to the external memo)
- L24-30 ramp: largest grid point g<=t is p+2floor((t-p)/2), l=g+1; count of points in (g,m] gives 2Pr(U_m>t)=(1-l/W)_+, both parities, t at grid points (strict tail excludes t), W=1 (l>=1 gives 0), p=1 and t<1 (l=0 gives 1). l>=0, l>t-1 hold. E W^2 = 3k+1 since Var U_m = (W^2-1)/3. The binomial walk is symmetric unimodal on k mod 2 + 2Z, hence such a mixture with top m=k.
- L36-42: l nondecreasing makes the summands (1-l(z_i)/W) nonincreasing, so sum of positive parts = max_j(j-P_j/W). max_W of aW - uW^3/(3L^2) is (2/3)a^{3/2}L/sqrt u; a<=0 gives a strictly negative cubic (u>0) vs P_j>=0. Pointwise strict for W>=1 gives strict expectation; with E W^2 = 3L^2 the bound is r-u+u=r. OK for general r.
- L46-62 tests (2): V_j >= 2sqrt(ABK) >= 2n0 sqrt(AB) gives P_j > (1-f)V_j; with K/L^2 in [rho,1], V_j/L >= rho(AD+B/D). u=U: AM-GM + test 3. u=beta D^2 <= U: multiply by sqrt u; LHS affine, RHS (j-r+u)^{3/2} convex on [0,U] (positive base since j>r), so endpoint checks suffice: u=0 is test 2, u=U is AM-GM + test 3. Rational form of test 1 equivalent (f>=0). j<=r is NOT covered by (2) and is not claimed to be: the memo handles j=1,2 (r=2) and j=1 (r=1) separately (L155-157, L205-209); j <= r-u needs nothing.
- L73-80: listed order is sorted for all a>=b>=c (s+c<=H-e-c iff b>=c; H-e-c<=H-|e-c|; H+e+c<=H+p0-c iff c<=b). t1<0 iff e^2+c^2+2k<2p0c: correct. The (+,-,-) remark on L80 is true but unused.
- (3), (4), L98-108: all identities rederived; s<1 <=> e^2+2V<=2p0 by integrality; (5) interval [c-s,c+s] (length >=2, center c in [1,k)) contains a walk point. (6) and k=0 statement correct; (4,4,1,2) is an equality case.
- L112-146 finite: q=floor(s), z=q+1>s. u0: H-e>=V/s>V/z. v0: V/x+x/2 decreasing on (0,sqrt(2V)]; if z^2>2V the term is < z-c <= q+c. w0: H+p0>=2V/s. T(t)=P[(k-t+1)//2] equals #{S>t}; index never exceeds k+1 since t>=2-k. Loops (c in 1..k-1, q in 1..k-c-1) cover (5) (superset). Count = C(440,3) = 14,100,680, so the number printed is the loop count; the content is "no exception".
- L150-176 d>=0: u>1 forces U=2, s>L/sqrt2>14, l(d)>4s/7-1>s/2 >= RHS since u-1<=u/2 and u<=2D. j=2: P_2>2s-2, P_2>=2 since l(t)>=2 for t>=2. Rows: T_j sums rederived (T_7 = s+6H-c uses p0=H-s; T_8=8H). Constants: row3 min c^2/s-c=-s/4; row4 min(H-e,H-c)>=k/s; row5 -s/6, -s/12 -> 13/4; rows 7/8 minima 95/24, 4; at v=3/7: 229/49>=9/2, 268/49>=27/5. All rows pass (2) with (2,2,8/9,1,21), rho=1200/1201<=441/(441+1/3). Tight rows (slack 0): test3 j=4,8 (U=2), j=7 (U=1); test2 j=6. Allowed (tests are >=; strictness comes from P_j > ...). r=2 because the target is sum of 8 tails < 1 = r/2.
- L180-215 d<0 (director priority): x=c-s in (0,k); y = least support point >= x satisfies p<=y<x+2, y<=k. p_{z+2}/p_z = C(k,i-1)/C(k,i) = (k-z)/(k+z+2), decreasing in z; hence p_{y+2i}/p_{p+2i} nonincreasing (y>=p), normalized ratio has mean 1 under the S>=p law, tail averages <= 1, so S-y | S>=y is stochastically SMALLER than S-p | S>=p (correct direction; it is the IFR property of the log-concave binomial). (7): Pr(S>=x)=Pr(S>=y); S>x+v implies S-y>v-2; v>=2 makes {S>v-2+p} inside {S>=p}; Q is the strict tail. t3-x >= (H-e)+s-2c >= (k+(c-s)^2)/s, and >= 2s. Differences from t3: {0,2e,2c,2e+2c,2a,2a+2c}; matching 0->M, 2e->M (e may be 0: fine), 2c->M+2s, 2e+2c->M+2s, 2a->M+2s, 2a+2c->M+4s uses only c>s, a>=c, e>=0. Pr(S>=p)>=1/2 both parities. j=1: l(2s-2+p)=p+2floor(s)-1; 63 comes from 3L>63 (L>21) with u<=4D^2; endpoint values 31/63, 241/63; s>=5 uses u<=2D. Pairs (2,1)..(12,6) are prefix sums of (v_i) with M>=k/s, lambda=3; all pass (2) with (1,4,1,49/64,3,21). Example a=b=c=8, k=20: H^2=424, component values 1 and 24/21 verified by hand; motivational only.

## Worst example
Smallest strict margin in the blind box: (a,b,c,k)=(39,39,38,23), 1/8-Pr = 2^-26 (one sign pattern). Finite-reduction bound tightest at (k,c,q)=(440,438,1), relative margin 1.5e-130 (exact integer inequality, still strict).

## Not checked
Sections 2-3 of the memo and the other three script functions (only replayed). Group-4 table rows (Section 2) only arithmetic-checked. No large-k direct enumeration beyond k<=4850, a<=40.

## Run table (logs/runs.jsonl line; all exit 0; python 3.13.18; git_dirty true)
| line | command | range | wall s | output sha256 (16) | result |
|---|---|---|---|---|---|
| 255 | python3 scratchpad/xc.py | a<=5,k<=11 brute vs count formula | 1.6 | 2ce1d99ef7d79451 | 420 cases, 0 mismatch |
| 266 | python3 -m src.audU_A 40 50 3 | 1<=c<=b<=a<=40, 0<=k<=3a^2+50 | 138 | df8d08d44cc89e18 | 34,266,078 tuples (123,410 with c>k; 11,480 with k=0); 0 violations; 97,613 equalities; criterion mismatches 0 both directions |
| 275 | runpy src.verify_rademacher | all five checks | 33.8 | c25110bed91b89ed | 21 / 14100680 / 39800 / 2676500 / 16400 passed |
| 276 | python3 -m src.audU_B tables | 21 rows + constants | 0.05 | a829f7f0be213ab9 | 21/21, own test-1 form |
| 279 | python3 -m src.audU_B dom 150 | k<=150, x,v on 1/4 grid | 78 | 76c9b2fde470bcaf | (7): 18,541,450 instances, 0 failures; dominance 0 failures |
| 306 | python3 -m src.audU_B chain 40 441 | d<0,(5),a<=40,441<=k<=3a^2+50 | 1649 | 82899d7dbb67b9f2 | sum Q(v_i-2+p)<1/2 certified exactly on all 2,240,658 tuples; min margin 0.162 at (40,40,6,460) |
| 307 | python3 -m src.audU_B cutoffs 40 | a<=40,k<=440,(5) | 5 | 1fed636253441877 | 4,841,916 real tuples, cutoffs u0,v0,w0,q-c valid, 0 failures |
| 308 | python3 -m src.audU_B finite | k<=440 | 69 | 89c164356edb7195 | count 14,100,680, all strict |
An earlier Fraction-based chain run was killed by me after about 5 min (too slow) and left no record.

## Draft claims.jsonl record (not filed)
{"id": "C-TBD-A", "statement": "For integers K1>=K2>=K3>=1, k>=0, independent uniform signs, N^2=K1^2+K2^2+K3^2+k: Pr(K1e1+K2e2+K3e3+S > sqrt2 N) <= 1/8, with equality iff s < dist(K3,{-k,-k+2,...,k}), s=sqrt2 N-K1-K2; equivalently (K3>k and s<K3-k) or (K3<=k, K3+k odd, s<1).", "assumptions": "integer weights; S a sum of k unit signs", "boundaries": "the family (K1,K2,K3,1^k) only, all k>=0 incl. k=0 and K3>k; strict comparator; no other real vectors", "status": "CHECKED", "author": "external (memos/external_proof_3weights.md, Sec. common estimate + 1)", "reviewer": "auditor U (Phase 5 Task 4c(A))", "dependencies": [], "first_disputed_step": null, "provenance": "memos/audit_external_3weights_A.md; runs.jsonl lines 266 (df8d08d4), 275 (c25110be), 276, 279, 306, 307, 308 (89c16435)", "next_test": "extend the blind box (python3 -m src.audU_A 60 50 3) and check the d<0 chain for a<=60 at k in [441, 2a^2]", "created": "2026-12-21", "updated": "2026-12-21"}

## Falsification test / next step
`python3 -m src.runlog --range "a<=60, k<=3a^2+50" -- python3 -m src.audU_A 60 50 3` (about 18 min). Next step: director files the claim; the referee may mark (K,K,K,1^k) closed.
