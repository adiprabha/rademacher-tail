# Audit C2 (Phase 5, Task 4d): T2 two-value residuals, OBS peel obstruction, EQ (7,7,3,3,3,1)

Source: memos/external_round3.md lines 535-2108 (PROPOSED, external). Verifier: src/ext_two_blocks.py (verbatim; code lines checked against the doc's blocks, only the import lines are merged).
Order followed: Step A blind (exact values, falsifier, OBS formalisation) before opening the document. One deviation: a first box-domain sampling run used too large k and was killed after about 10 CPU-min with no output (not logged). The rerun is logged.

## Verdicts
| claim | verdict | recommended status |
|---|---|---|
| Exact values 7/64, 103/1024, 1/8 | reproduced by two independent codes (audC2_exact sign-sum DP; src.poly) | EXACT-FINITE |
| EQ: Pr(7,7,3,3,3,1) = 1/8 exactly | reproduced. Mechanism: b=7 >= G/2=5, R=(3,3,3,1) has no atom at 0, h=sqrt252-14 < 2 = min positive R, so Pr = Pr(R>0)/4 = 1/8. Same mechanism as (a,a,1^odd). Infinitely many siblings, e.g. (5,5,3,1) and (10,10,3,1) are also exactly 1/8 | EXACT-FINITE |
| OBS (as the source states it, line 906) | CHECKED in this narrow form: the one-level uniform-mixture certificate that peels the minimal set {11}, resp. {4}, and uses only E W^2 fails on both vectors. Derived independently (Step A), and it matches the source's two-point laws exactly | CHECKED (narrow) |
| OBS as summarised ("the mixture method cannot finish the problem as formulated") | NOT proved. Deeper peels succeed on both vectors (see below) | REFUTED as worded. Keep only the narrow form |
| T2 main (m>=1, real a>=b>=A>=2 integer) | every analytic step rederived, and all constants exact-checked. 3 of 5 finite checks reimplemented with matching counts. Box verifier (2 checks) reviewed for design but not reimplemented | PROPOSED (one step short of CHECKED) |
| T2 m=0, and the special cases (3,2,1^k), (5,3,1^k) for large k | rest on the lattice theorem C-0050 (PROPOSED). (3,1^k) is the case A=3, m=1 of T2 itself | CONDITIONAL on C-0050 |

first_disputed_step: exact values none; EQ none; OBS-narrow none; OBS-as-summarised: the generalisation itself (lines 849-947 treat only the minimal peel); T2 none (no step failed). Erratum, not disputed: in (15), line 1126, the first condition as written, (1-λj/(2N√(a_j b_j)))ρ >= η, is not what the AM-GM argument gives. The argument gives ρ - λj/(2N√(a_j b_j)) >= η. Both hold for the constants of 6.2 (λ=1, N=20, η²=8/9) and of 6.5 (λ=3, N=21, η=7/8), checked exactly.

## Step A(iii) formalisation of OBS (blind) and result
For (a,b;R), let τ = sqrt(2S). Peel a sub-multiset P. The rest U must be lattice-unimodal: its support is a full symmetric arithmetic progression of step h and its pmf is unimodal. Class K(U): mixtures of uniforms on W centred atoms of the same progression, with W of the same parity as #atoms(U) and E W² = M = 12 Var U/h² + 1. This is the source's C = 3Var/δ² + 1 with h = 2δ. The certificate is sup over K of the average over σ in {±1}^P of Σ_c Pr(s_σ + U' > τ - c), required to be <= 1/2. The objective is linear and there is one moment constraint, so the sup is the upper concave envelope of g(W) in the variable W² at M (two-point laws). Exact Fractions (src/audC2_obs.py, all sub-multisets). Variants: W unbounded (up to 300), or W <= #atoms(U), the source's "allowed radii".

| vector | peel | U | sup (unbounded W) | sup (W <= atoms) |
|---|---|---|---|---|
| (11,11;11,5^4) | {11} | 5B_4 | 31/56 FAIL (W=1 w.p. 3/4, W=7 w.p. 1/4) | 11/20 FAIL (W=1,5 half each) = source's 11/10 eight-tail |
| | {11,5}, {11,5,5}, {11,5^3}, {5^4} | 5B_3 ... 11ε | 7/16 ok, the exact value | 7/16 ok |
| (4,4;4,1^9) | {4} | B_9 | 8/15 FAIL (W=2 w.p. 37/40, W=18 w.p. 3/40) | 21/40 FAIL (W=2 w.p. 3/4, W=10 w.p. 1/4) = source's 21/20 |
| | {4,1} | B_8 | 145/272 FAIL | 31/60 FAIL |
| | {4,1,1} and deeper, {1^9} | B_7 ... | 599/1280 ok (and below) | 73/160 ok |
| (7,7;3,3,3,1) | {1} | 3B_3 | 43/80 FAIL | 1/2 ok (tight) |

All other peels leave a U that is not lattice-unimodal. The source's Theorem 1 (two-point criterion, lines 775-810) is the standard one-constraint LP duality and is correct. Its failure numbers (lines 871-947) are reproduced exactly. What is excluded: certificates that use only normalisation, the radii set and E W² after the first peel that reaches unimodality. What is not excluded: deeper peeling (it works here at depth 2 and 3), and any certificate that also uses the binomial or log-concave structure of U (Section 5, (13)), tail domination, or more than one moment.

## T2 proof review (rederived line by line)
- (9) and (10): rederived. 2hH = h² + d² + 2V, t2 = h+2b = V/h + (d-h)²/(2h), and so on. (11): G(G-2b) <= V implies t2 >= G. The table of k ranges is correct. For (3,2,1^k), (11) actually gives k <= 3; the source claims only k=0, which is harmless.
- Real leaders to finite parameters: every bound uses only lower bounds on t_i from (10), with b >= A, d >= 0 and h in [q,q+1) or [q,q+2) (parity), and integer-valued walks satisfy Pr(R>t) = Pr(R>floor t). So enumerating q covers all real a >= b >= A. In the box rows, K and s are real intervals and A enters only through D/A <= v. Correct.
- 6.1 (14) and (15): rederived. The max_W of (j-1+u)W - uW³/(3L²) gives (14). Affine-vs-convex endpoint argument correct. Erratum noted above.
- 6.2 (h>=A, K>=400): shifted-uniform representation (layer cake per residue mod 2A, midpoint |c|<1, the expand/contract identity α = (W+1)/(2W)), E W² <= 3K+1, the count min(W, floor t), the partial sums (1,1),(2,2),(2,4) (using t2+t3 >= 2V/h + h), and j=1. All correct.
- 6.3: Chebyshev for s >= 2√K is correct. Domain split: K<16 with A<=6 (direct, s<8), K<16 with A>=7 (box, v=37 >= 256/7), 16<=K<400 (box, v=128, s<=40 >= 2√K). Complete. Box design: lower thresholds for branches 0-4, smoothing by uniform noise on [-D/A, D/A], the pairing via t1+t4 = t2+t3 = 2H with DH >= j, piecewise-linear G, the cubic test F <= 0 and 4T³ <= 27NF², and the n-bisection. All sound as read.
- 6.4 (m>=2, h<A): D0, the geometric decay (17) with ρ < e^-2 < 1/7, the coarse conditioning, the central masses, the growth of middle coefficients, (18)-(21), the (6,1) exception, k>=400 via (22), the table of rows. All rederived and the constants checked exactly.
- 6.5 (m=1): the trivial cases, the k<=440 thresholds shifted by ±A, and the k>=441 seven-threshold list 2h, M, M, M+2h, M+2h, M+2h, M+4h with pairs (2,1)...(12,6). Rederived.

## Checks: reproduced and UNCHECKED
| source check | count (source) | my reimplementation (src/audC2_recheck.py, own law and exact rational thresholds) |
|---|---|---|
| check_one_below | 7,026,250 | 7,026,250, 0 failures (21 s) |
| check_below | 79,401 | 79,401, 0 failures (2 s) |
| check_direct | 190,200 | 190,200, 0 failures (15 s) |
| check_upper_small | 555 boxes | NOT reimplemented |
| check_upper_large | 40,559 boxes | NOT reimplemented |

UNCHECKED: (1) an independent box verifier for 6.3 rows 2-3 (A>=7 with K<16; all A with 16<=K<400). The design is reviewed; the code was not reproduced. Only falsification ran: 11,700 exact random points, 0 violations, max Pr 0.12199. (2) C-0050 for m=0 and for the large-k special families. Nothing else is unchecked.

## Blind falsifier (src/audC2_falsify.py), exact integer arithmetic
Box: A=2..8, m=0..12, k=0..80, leaders p/q with q in {1,2,3,4}, b in [A, G/2], a in [b, (G-b)/(√2-1)+2], where G = Am+k. Outside this box Pr <= 1/8 holds rigorously: if 2b >= G only the ++ pattern can hit, so Pr <= Pr(R>0)/4 <= 1/8; and if a > (G-b)/(√2-1), the patterns +- and -+ (and --) cannot hit. Points tested: 29.4M (q=1), 86.2M, 228.3M and 341.4M (coprime q=2,3,4). 0 violations.
Equality cases (Pr = 1/8 exactly): 1,037 / 4,388 / 9,548 / 14,844. The residuals involved are exactly: (A^m) with m odd (k=0); (A^3,1) for A>=5; (A^5,1) for A>=7; and (1^k) with k odd (m=0). All have Pr(R=0)=0. Examples: (4,3,2,2,2), (3,3,2,2,2), (3,5/2,2,2,2), (10,8,5,5,5,1). Equality holds on whole rectangles of real (a,b), not at isolated points, and also throughout 2b >= G whenever Pr(R=0)=0 and h < min positive R. So T2 has zero slack on open sets.

## Runs (logs/runs.jsonl, output sha256 prefix)
audC2_exact 6ecc99f7; audC2_falsify q=1..4: 364b9e03, d73d519f, 36f5deae, f77a3cfa; audC2_obs aabb8614; audC2_recheck below/direct/one: ef53fcf7, d3e22f27, 566bc7ad; audC2_boxsample (seed 20261221) 06df364f; audC2_consts (59 exact constant checks, all pass) eeca5b5b.

## Draft claims.jsonl records
{"id":"C-T2-EQ","statement":"Pr(7e1+7e2+3e3+3e4+3e5+e6 > sqrt2*sqrt(126)) = 1/8 exactly (strict); also (5,5,3,1),(10,10,3,1). Mechanism: 2b>=sum|R|, Pr(R=0)=0, h<min positive R.","assumptions":[],"boundaries":"finite vectors listed","status":"EXACT-FINITE","author":"external round3","reviewer":"auditor C2","dependencies":[],"first_disputed_step":null,"provenance":"python3 -m src.audC2_exact (sha 6ecc99f7); src.poly cross-check","next_test":"classify all equality cases with Pr(R=0)>0 (none found)","created":"2026-12-21","updated":"2026-12-21"}
{"id":"C-OBS","statement":"For (11,11;11,5^4) and (4,4;4,1^9), the one-level uniform-mixture certificate that peels the minimal set ({11}, resp. {4}) and uses only normalisation, radii and E W^2 fails (two-point laws W=1,5 half each: 11/20>1/2; W=2,10 at 3/4,1/4: 21/40>1/2), although Pr = 7/64 and 103/1024. Deeper peels ({11,5}; {4,1,1}) succeed.","assumptions":["lattice class = same progression and parity, W<=#atoms or unbounded"],"boundaries":"Does NOT show that peel/mixture methods fail in general: excludes only the minimal-peel, second-moment-only certificate","status":"CHECKED","author":"external round3","reviewer":"auditor C2","dependencies":[],"first_disputed_step":"the summary's generalisation 'cannot finish as formulated' is not proved (source line 906 is the accurate scope)","provenance":"python3 -m src.audC2_obs 300 (sha aabb8614)","next_test":"find a vector on which every peel depth short of full enumeration fails","created":"2026-12-21","updated":"2026-12-21"}
{"id":"C-T2","statement":"For integer A>=2, m>=1, k>=0 and real a>=b>=A: Pr(a e1+b e2+A S_m+S_k > sqrt2*sqrt(a^2+b^2+mA^2+k)) <= 1/8 (strict comparator).","assumptions":["m>=1; m=0 needs C-0050"],"boundaries":"all real leaders a>=b>=A; equality on open (a,b)-sets","status":"PROPOSED","author":"external round3","reviewer":"auditor C2 (partial)","dependencies":["C-0050 for m=0 and for the (3,2,1^k),(5,3,1^k) corollaries"],"first_disputed_step":null,"provenance":"memos/external_round3.md 1045-2100; src/ext_two_blocks.py; src/audC2_recheck.py (shas 566bc7ad, ef53fcf7, d3e22f27); src/audC2_consts.py (eeca5b5b)","next_test":"independent re-implementation of block_cover (rows 2-3 of 6.3); then CHECKED","created":"2026-12-21","updated":"2026-12-21"}
