# Uncovered regions

Status as of Phase 0 (2026-12-21). Nothing below is evidence for or against the target beyond the stated range.

- **All-real check (src/allreal.py):** covers real vectors of length n ≤ 11 only (see logs/runs.jsonl for the run that closed). n ≥ 12 is uncovered. Tree growth was about 25x per unit of n at n = 9 → 10.
- **Disproof harness (src/search.py):** scanned only sorted positive integer lists with steps 1..6 and length 1..14 (38,759 lists). Uncovered: any step > 6, any length > 14, multiscale lists, and everything the prior baseline in HINTS.md claims (steps 1–8, length ≤ 24), which has NOT been reproduced here.
- **Pair/triple certificate grid:** mixtures limited to total weight ≤ 10 (pairs) and ≤ 8 (triples), plus a 30-step integer iteration. A node these cannot certify is branched further, never assumed closed; a branch that still cannot close is reported as open (INCONCLUSIVE).
- **Not reviewed:** src/allreal.py and its two facts (prefix order; majorant certificate) were written and tested by the director only. No auditor has rederived them, so the n ≤ 11 result is EXACT-FINITE, not CHECKED.
- **Literature:** nothing read in Phase 0. memos/literature_todo.md is untouched.
- **Blocked fetches:** see logs/blocked.md (github.com returned 403 on a reachability probe).
- **Aborted runs (no record in runs.jsonl):** two earlier n = 11 runs of src/allreal.py with weaker pruning (no clique-cover bound) were killed by the director on 2026-12-21 before finishing — a serial run after about 37 CPU-minutes and a 3-worker run after about 18 minutes. Neither reported an open node or a counterexample before being stopped; neither is evidence of anything.

## constructions worker (Phase 1), 2026-12-21
- Exhaustive sorted-list scans cover only: entries<=40 len<=6; <=24 len<=8; <=12 len<=14; <=10 len<=17; <=8 len<=20; <=5 len<=40; <=3 len<=60. Everything else (e.g. entries 13..24 with len 9..14, entries >40) is unscanned.
- Block scans: R=1 values<=60 mult<=12 m<=400; R=2 values<=20 mult<=5 m<=200; R=3 values<=12 mult<=3 m<=120. Four or more distinct big values, tails of 2s/3s other than ones: unscanned.
- 589,812 equality cases from the entries<=40,len<=6 scan were not reclassified (subcube vs fixed=2).
- Hill climbing/perturbations are random samples (seeds 20261221, 4242), not coverage.
- geometry memo (2026-12-21): src.geom_upsets n=9 (shifted up-sets of size 65) timed out at 200 s, not completed, not logged; exact-finite all-real coverage from that method is n<=8 only.

## constructions worker (Phase 3), 2026-12-21
- Exhaustive (C counter src/c/cons3_enum.c, cross-checked by src.cons3_ctest) now covers sorted lists: entries<=60 len<=7; <=40 len<=9; <=24 len<=13; <=16 len<=16; <=12 len<=20; <=8 len<=28; <=4 len<=50. Unscanned: entries 25..40 at len>=10, 17..24 at len>=14, 13..16 at len>=17, entries>60, any n>60 (counter limit).
- Head/tail scans: heads of 2..3 arbitrary values only up to 160 (100 for {1..5}-tails, 120 for {1,2}^21..32), tails only from {1,2,3}^<=20, {1..5}^<=11, {2,3}^<=24, {1,2}^21..32; heads of 4..5 values only up to 48/40 with tails {1,2,3}^<=10 / {1..6}^<=5. Heads of >=6 free values: unscanned.
- Multiscale boxes only K in {30,60,120}, dominant deltas <=4 (subcube), <=6 (pair), <=3 (arc, 4 ratios x/y only), tails {1,2,3}^<=8, <=2 medium weights (<=1 for arc). Other K, larger deltas, medium weights > K/2 (subcube/arc): unscanned.
- Threshold-atom neighbourhoods: only K in {8,10,12,20}, radius 1..3 (see logs/cons3_atoms*.out), tails <= 8 small weights from 1..8.
- E-plane: only 22 residual lists, integer scale s<=16 (mesh 1/s in residual units), head pairs <= 2400. Rational (h,d) points needing larger denominators or other residuals: unscanned (sampling, not coverage of the (h,d) plane).
- First runs of heads23/multiscale/epairs used a build with a V[64] array overflow (jobs with >64 values). All three were rerun after the fix (same digests for heads23/multiscale; epairs first run had 145 crashed jobs). Only the reruns count.

## route_lp (Phase 3, interval LP, 2026-12-21) — src/lp_cert.py, logs/lp_cert_VFT.out
- Grid x = Q/h^2 in [0,6] (step 1/4, refined to 1/16), mu = m/h in [0,2] (step 1/8, refined to 1/32). 303 cells certified, 4079 failed (uncovered), 127 empty (mu^2 > x).
- Uncovered: every failed cell listed as FAIL in logs/lp_cert_VFT.out. In particular: mu < 5/8 with x > X(mu) (X from 1/4 at mu~0 to 5/4 at mu=5/8); 5/8 <= mu <= 1 with x in (X1(mu), X2(mu)) (e.g. mu~3/4: x in (3/2, 3)) and x > X3(mu) (~4.8 at mu=1); mu in [1, 3/2] outside a band of width ~3/4 (e.g. mu in [1,33/32]: only x in [9/8, 29/16]); all of mu > 3/2; all of x > 6. Also all cells touching x in [mu^2, mu^2 + 1/8] for mu >= 1 (boundary cells failed).
- Not attempted: E with exact d (3-D cells), second peel, reflection constraints inside the exact certifier.

## analysis worker, Phase 4 route_gauss (Theorem G), 2026-12-21 — src/gauss_cover.py, logs/gauss_cover.out
- Theorem G covers mu <= kappa(x) for all x > 0 (kappa_BE >= min(0.182 sqrt x, 47/1024) CONDITIONAL on Tyurin; kappa_self >= min(0.123 sqrt x, 25/1024) PROPOSED). Cells: logs/gauss_cert_cells.txt.
- Union G-BE + Theorem R + LP(all OK cells), sampled on rectangles 1/32 x 1/256, x <= 40, mu <= 1: uncovered starts at mu = 11/256 (x in (1.06,1.13)); e.g. mu in [1/16,17/256]: x in (0.59,1.5); mu in [1/8,33/256]: (0.56,3.44); mu in [1/4,9/32]: (0.81,6.31); mu in [1/2,17/32]: (1.13,7.41); mu ~ 3/4: (1.56,3.06) U (3.56,9.81); mu in [253/256,1]: (2.19,3.13) U (4.81,40+). 50,974 of 325,087 feasible sample rectangles uncovered. Full list: logs/gauss_cover.out.
- Union G-self + R + LP(t1=t2=0 cells only): uncovered starts at mu = 3/128; 56,012 of 325,087 uncovered.
- Not examined at all: mu > 1, x > 40 (only Theorem R / LP statements apply there).

## route_lp2 (Phase 4, duality, 2026-12-21) — src/lp2_cert.py, logs/lp2_cells.json (coverage map)
- Grid examined: mu strips [3/32+k/16, 5/32+k/16] up to 3/2; x cells 1/4 (x<4) / 1/2, from 0 to the Theorem R threshold z0(c)^2 (c = smallest table c >= mu1), or to 8 for mu1 > 99/100. Per-strip wall cap 28 s (run 1) and 10 s (run 2), descending x for mu < 31/32.
- **fail** (57 cells, LP2+LP3 with V,F+-,H,W,T exhausted at mesh 1/16): lower edge of the new region in every strip with mu in [5/32, 31/32] (e.g. mu~1/2: x in [5/2,13/4]; mu~0.9: x in [7/4,13/4]); plus x in [7,8] for mu in [31/32,37/32].
- **not-run** (217 cells, budget): for mu < 31/32 every x between the old LP-1 edge X(mu) and the fail band (e.g. mu in [3/32,5/32]: x in [1/2,2]; mu~3/4: x in [3/2,3]); for mu in [31/32,3/2] everything except the old LP-1 band and the 3 failed [7,8] cells.
- Never examined: mu in (0, 3/32) (other worker), mu > 3/2, x > 8 for mu > 99/100.
- Inline real-residual validation hit only run-1 certificates (3307 hits); run-2 cells (mu < 5/16 at x ~ 2) had 0 integer hits with entries <= 4, length <= 8.

## analysis worker, Phase 4 round 2, route_gplus (Theorem G+), 2026-12-21 — src/gplus_cert.py, logs/gplus_cert_{A,B}.out
- Theorem G+ (PROPOSED) covers mu <= kappa_plus(z) only for z = sqrt(x) in [1/2, 8) (cells 1/512, mu step 1/1024; envelope kappa_plus >= 5/32 after refining z in [585/512,587/512]). z < 1/2 and z >= 8 are not claimed by G+ (the unit-vector corollary uses LP-0 / Theorem R there).
- Uncovered: mu > kappa_plus(x) outside LP-1/LP-2/Theorem R cells, nonempty from mu ~ 0.156 at x ~ 1.3-1.6. The union map was NOT recomputed (src/gauss_cover.py not rerun with kappa_plus).
- Tests: T1 lemma points subsampled (<= 300 per law) for 15 large random laws; T3 only shapes 1^n, 2^a1^b, 3^a2^b1^c and a few others; not generic many-distinct-weight residuals at the kappa boundary.

## n = 12 all-real run (director, 2026-12-21, 05:42:40Z–07:42:40Z)
`timeout 7200 python3 -m src.allreal 12 12 --workers 3 --frontier 3000` hit its 2 h limit (exit 124; logs/runs.jsonl record 2026-12-21T07:42:40Z; logs/allreal_n12.out). Last progress line: subtree 680 of 4,138, 4,815,391 nodes, 0 open. **n = 12 is NOT covered**: at least 3,458 of the 4,138 frontier subtrees were not finished (the progress line is printed every 20 completed subtrees, so the exact number finished is between 680 and 699). No open branch and no counterexample was reported in the finished part. Which subtrees finished is not recorded, so the partial run proves nothing about any specific region. The record's git_commit is from run end and the tree was dirty; src_sha256 is in the record.

## analysis worker, Phase 4 round 2, route_gauss3 (Theorem G3), 2026-12-21 — src/gauss3_cert.py, logs/gauss3_cells.txt, logs/gauss3_test.out
- G3 (PROPOSED) is void when |a4| >= h (proved: window bound <= 0), i.e. the whole deep-lattice regime (ii) is untouched.
- Table/band forms: no certificate for s = sqrt(Q3) < 1/16 (not examined), and kappa_cell <= 0 for 830 of 24,716 boxes. Float summary at box centres (logs/gauss3_summary.out): the 435 such boxes whose centre has s >= 1/16 all have centre s < 1/4, and 432 of them have rho = (a+b+c-sqrt2)/s >= 0; the other 395 have centre s < 1/16. Every box with centre s < 1/4 and rho >= 2 fails. Band envelope only for s >= 1/8.
- Family (K,K,K,1^k): uncovered k in [~1.9K, k0(K)] with k0 = 434, 456, 495, 550, 696, 1072 for K = 15, 20, 25, 30, 40, 60 (logs/gauss3_ranges.out); near-tight uncovered members at the lower end, e.g. (60^3,1^114) exact slack 0.00093.
- Tested families only: F1 (K,K,K,1^k) K <= 40 (+ K = 60, 80 sampled), F2 (K,L,M,1^k) sampled, F3 (K,L,M,2^p,1^q) sampled; generic many-distinct-weight tails not tested. G+ (route_gplus) was not included in the prior-coverage union.
- k-step form G_k: per-vector only; no region certificate for k >= 4.
- Prop 4.2 route (memos/route_prop42.md, analysis worker, Phase 5 Task 1): covers a_1 <= 3089/12500 = 0.24712 (CONDITIONAL on Keller-Klein Prop 4.2). Uncovered by this route: every unit vector with a_1 > 3089/12500. Not improvable much at x = sqrt2 with this inequality: float optimum over (T,q) is a_1 ~ 0.247126 (T ~ 12.846, q ~ 0.2018).

## route_coupled (Phase 5 T2, duality, 2026-12-21) — src/lp3_coupled.py, src/lp3_entropy.py
- 57 lp2 FAIL cells: KK17/KK18/BD rows change nothing (proved redundant, memos/route_coupled.md Lemma B); M6/M8 certify none; ENT (CONDITIONAL, Haagerup) certifies 3: [13/8,7/4]x[25/32,27/32], [7/4,15/8]x[27/32,29/32], [2,17/8]x[29/32,31/32]. The other 54 FAIL cells remain uncovered.
- FAIL cell [2,9/4]x[25/32,27/32] is provably out of reach of every family used here (exact fake PT-ENT at (2,13/16), memos/obstruction_table.md).
- 217 not-run cells of logs/lp2_cells.json (incl. 5/32 < mu < 1, x below X2(mu)): NOT run with M/ENT rows (budget). KK/BD rows are useless there by Lemma B.
- Two-peel LP3 with ENT: not run.

## auditor X blind rederivation of (A) (memos/rederive_A.md), 2026-12-21
- Blind coverage: k<=143 exact enumeration (src/rdA_fin.py), k>=400 cell certificate + lemmas (src/rdA_cert.py, eps0=1/20).
- NOT covered blind: 261 <= k <= 399 except k=300,399 (exact enumeration done k<=260). Stage 2 relies on the external argument there.

## constructions worker, Phase 5 Task 4d (cons6), 2026-12-21 — src/cons6_search.py, src/cons6_check.py, memos/constructions_4d.md
- Exhaustively covered (integer weights only, exact): S1 (a,b;c^3,1^k) and S3 j=2,4,5 (a,b;c^j,1^k): 2<=c<=25, c<=b<=a<=60, a-12<=b, plus b=a<=150, k<=40. S2 (a,b;c,d,1^k): 2<=d<=c<=25, c<=b<=a<=100, a-40<=b, plus b=a<=150, k<=40. S3 (a,b;c,c,d,1^k): 2<=c,d<=25, max(c,d)<=b<=a<=60, a-12<=b, b=a<=150, k<=40. (a,b;c,c,c,d): same a,b box, 2<=c<=25, 1<=d<=25. GEN: any multiset of <=5 weights in 2..10 plus 1^k (k<=10), max<=b<=a<=40 (all b).
- NOT covered: a > 60 with b < a (a > 100 for S2) except b = a <= 150; b < a-12 (S1/S3); c,d > 25; k > 40; residuals with two distinct non-one weights plus a repeated block beyond c,c,d / c,c,c,d; non-integer (real) weights except via scaling; weights with 2..k mixed blocks of 2s, 3s etc. beyond GEN's 5-weight / entries<=10 box.
- logs/cons6_eq_S2wide.txt.gz (65 MB) deleted after checking (logs/cons6_check_D.out); regenerate with `python3 -m src.cons6_search S2 100 40 150 25 40` (~60 s).

## constructions worker, round 4 random falsification of the n in {0,1,2} claim (cons7), 2026-12-21 — src/cons7_*.py, src/cons7_eval.cpp, memos/constructions_r4.md
- Random/adversarial evidence only, lengths 3..22 (no L > 22), integer weights <= ~4e9 (i.i.d. generators mostly <= 1e6). No exhaustive box is claimed.
- v >= 10 thin: ~1.9e6 of 2.52e8 i.i.d. samples (n=0: 1.16e6, n=1: 4.7e5, n=2: 3.1e5); since every small entry is <= h, v <= L-2-n <= 20 at L <= 22, so v > 20 is not reachable at all here.
- Lengths 17..22 are ~15% of i.i.d. samples (~3.8e7 total, of which only ~7.7e6 have n in {1,2}); L = 3 is n in {0,1} only by definition.
- Not sampled: real weights with irrational ratios beyond integer approximation at resolution ~1e-6 relative; exact boundary ties S^2 = 2N2 only where integer generators hit them (small-integer generator G7, G4).
- Hill-climb (G8/G10) is local and unrestarted beyond ~1.3e4 restarts total; landscape is a union of plateaus, so absence of excess is weak evidence there.

## director, round 4 freeze (2026-12-21 21:35Z)
- If C-FINAL (claims/claims.jsonl; memos/proof_status.md) is confirmed, no region of TARGET (strict event) is uncovered. At freeze C-FINAL is PROPOSED: the assembly has not been independently rederived. Until then the unconditional coverage is Theorem P++ (C-0048) plus Theorem 3 (C-0062) plus the round-4 cases as separate CHECKED components (C-0065, C-0066 in inductive form, C-0067, C-0068).
- Inclusive event Pr(X >= sqrt2) <= 1/8: covered only for a_max <= 1/4 (C-0054); everything else uncovered (and it is false for two equal weights).
- Section 7 of memos/external_round4.md (a_max^2 <= 14161/80000, strict improvement; src/ext_round4/global_bound.py) was run but not audited: no claim filed.
- T2 (C-0061) remains PROPOSED: two of its five box verifiers were re-run, not reimplemented.
- 22:04Z update: the assembly audit (memos/audit_assembly.md) found no gap; C-FINAL is CHECKED under the repo's labels with the policy caveat recorded in memos/proof_status.md. On that label no region of TARGET (strict event) is uncovered. Verified only after reading (so uncovered on a literal reading of the CHECKED rule): Theorem 3's (27) and large-weight part, exhaustiveness of the n = 0 recursion, the sharpened low-frequency bound of section 6.2.

## worker CV
- 2026-12-21 22:35Z, independent n = 0 cover (memos/cover_n0.md, PROPOSED): zero unresolved boxes for n = 0, 1/4 <= v <= 10, d in [0,1] u [2,inf) (d in (1,2) by the d -> 2-d reduction). The checker src/r5CV_check.cpp accepted 560,392 nodes. Assumed, not covered here: the black-box conditional theorem (Section 6) and Theorem 3 (v > 10).

## constructions, round 5 (cons8), 2026-12-21 — src/cons8_eval.cpp, memos/constructions_r5.md
- JOB 1 (certificate domain): random+climb only, 6.78M exact in-domain evaluations at L=11..60 (residual sum <= 2e5); exhaustive only for (L,max weight) = (11,16),(12,13),(13,12),(14,10),(15,9),(16,8),(18,6),(20,5). NOT covered: L > 60, larger/generic weights, any exhaustive box beyond these.
- JOB 2 (nonempty centre): L=23..30 covered only by 2 seeded lineages (plus 2 extra seeds at L=23,26), ~13.4k evals per L per lineage; unseeded starts never reached the 1/8-2^-L plateau. Exhaustive nonempty-centre boxes only L=4..16 with small max weights (see memo). NOT covered: L > 30, other lineages.
- JOB 3: random samples only around the four sharp bases (x1000, +-1..300, <=5 appended weights <= 1000); no exhaustive local box, no appended weights > 1000, no scale beyond 1000.

## director, round 5 close and round 6 start (2026-12-21 23:07Z)
- C-FINAL covers every real vector; nothing is uncovered for the target itself. Not covered by any check: a human reading; a formalisation; a cover of n = 0 that avoids the §6 black box.
- Checker hole (C-0068): a missing F row is skipped by both round-4 leaf checkers. Covered for the real dumps by a direct count (82,203 of 82,203 present); the checkers themselves are not patched.
- n = 1, 2 tables: 9 single-value mutants accepted by both reviewers' verifiers, validity undecided.
- Equality criterion (C-0057): uncovered are E2′ (n = 0, 1/4 < v < 10) and E3′ (n ∈ {1,2}, v < 10, nonempty centre); within the stopping-lemma approach, the set G of C-0079. Exact searches cover N ≤ 8 with small entries in the region a₃ ≥ h and random vectors up to length 16 only.
- Inclusive form (C-0081): the exceptional set (√2a in the hull of the boundary patterns) is not characterised; whether every exceptional vector exceeds 1/8 is unknown.
- Competing preprint: its three "Region" hypotheses, its code and its Lean files were not checked or run; thresholds √3 and 2 are outside this repo's results.
- E3′ escalation (memos/equality_E3_escalation.md, PROPOSED): proof not yet rederived by a reviewer; exact scans cover only N=5 entries ≤ 24, N=6 entries ≤ 14, N=7 entries ≤ 10 (n ∈ {1,2}); random step-by-step tests N ≤ 10, entries ≤ 1000; n = 2 at v = 10 exactly is outside the step; Sections 4–5 of external_round4.md were relied on as audited, not re-audited.
- Theorem X audit by reviewer XA (memos/audit_eq_XA.md): Sections 4–5 of external_round4.md and C-FINAL were inputs, not re-audited; exact tests cover integer vectors only (random: length 4..12 for the conclusion, up to 19 small entries for the chain; exhaustive: N=5 entries ≤ 20, N=6 entries ≤ 12); the author's code src/r6X_e3.py, its outputs and its "Lemma P" were not read or rerun; n = 2 with v = 10 and c₁ = c₂ is outside both proofs.
- Theorem X audit by reviewer XB (memos/audit_eq_XB.md): Sections 4–5 of external_round4.md (as audited) and C-FINAL were inputs, not re-audited; (S2) was only spot-tested at the pairs of the test instances. Exact tests cover integer vectors only (conclusion: random length 4..12; chain: up to 10 entries or lattice small parts of any length; exhaustive: N=6 entries ≤ 12 and N=7 entries ≤ 9). n = 2 with x = 0 at v = 10 exactly is not covered by either proof (outside Theorem X). The escalation worker's code src/r6X_e3.py and its logged counts were not re-run or read.
- (M) = C-0083 audit by reviewer CVB (memos/audit_cover_n0_eps.md): the cover itself leaves no region open (1/4 ≤ v ≤ 10, d ∈ [0,1] ∪ [2,∞), reflection for 1<d<2); not re-derived here: the two section-6 black-box certificates (statement and script maxima only), A6/A7/A8. Falsification is by sample: 5,600 exact rational traces, integer scan N ≤ 8 entries ≤ 10, N ≤ 13 entries ≤ 5, N ≤ 22 entries ≤ 3; margins ε > 3·10⁻⁶ unexamined.

## EASM (assembly of Theorem E), 2026-12-22T00:02Z
- src/r6EASM_test.py seed 20261221: thin coverage of c0>0 with SumT>0 in case C3a (n in {1,2}, v>=10): 0 vectors; C2a (n=0, v<=1/4): 3 vectors; C4 (n>=3): 168 vectors. Lengths > 14 covered only by (160,158,18,1^15) and one signed/permuted copy with a zero. Entries are integers <= 7000 in absolute value; no real (irrational) vectors.
- The tail for length <= 14 is by full sign enumeration (numpy int64 holding integer sums); N > 14 by dict convolution only.

## director, close of round 6 (2026-12-22 00:07Z)
- Target and equality criterion: every real vector is covered by a CHECKED statement. Not covered by any check: human reading; formalisation.
- Equality criterion, exact evidence: exhaustive only for N ≤ 8 with small entries in the region a₃ ≥ h; random vectors up to length 16 (one family and one named vector beyond). In the assembly test, 'nonempty centre with nonempty far tail' is thin for n ∈ {1,2} with v ≥ 10 (0 vectors), n = 0 with v ≤ 1/4 (3) and n ≥ 3 (168).
- Margin for n = 0: only ε = 3·10⁻⁶ is certified; without the §6 black box the cover does not close at 10⁻³ (rows v ∈ [0.75, 1.56]); those exploratory runs were not checker-verified.
- Carried over, unchanged: checker hole of C-0068 (not patched); nine undecided n = 1, 2 table mutants; exceptional set of the inclusive form; the competing preprint's analysis; thresholds √3 and 2.
