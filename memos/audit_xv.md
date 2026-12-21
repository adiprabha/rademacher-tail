# Audit XV: cross-validation and mutation testing of the round-4 reviewers' verification code

Auditor XV. 2026-12-21, 22:14Z to 23:00Z (`date -u`). Not blind: I read external_round4.md sections 2-3 and the parts of 4-6 I needed, zero.cpp, the G1a/G1b/G3a/G3b memos and code, and the G2a/G2b entry points. I did not open blind_L1/L2 or cover_n0. Every run is in logs/runs.jsonl (15 r5XV records). Outputs are in logs/r5XV_*.out.

## Definitions
A **checker** is a reviewer's verification code. A **mutant** is the dump or table with one change that breaks the proof (judged by me: by construction, or with my own exact code src/r5XV_cert.py and src/r5XV_exh.py). A **hole** is an invalid mutant that some checker accepts. A quantity is **trusted** when a checker reads it from the dump or script and never recomputes it or bounds it.

## Precise claim (status: CHECKED for the code-audit scope only, NUMERICAL for the sampled mutation scope)
For n = 0 the two reviewers' dumps are the same tree. Each checker accepts the other's dump. My independent structural checker accepts all 175,834 nodes. The only invalid mutant that either n = 0 checker accepts is a deleted F row (that leaf is then silently not verified). For the real tree this is closed by direct counts. For Section 6 and for n = 1, 2, no invalid mutant was accepted. Nothing I found weakens G1a, G1b, G3a, G3b, G2a or G2b.

## P1: the n = 0 tree
* (a) Same tree. `src.r5XV_cmp cmp` normalises both formats (G1a id = G1b id - 1; P1/P2/C/AQ/AL/B/S; which-coordinate codes mapped). Over 175,834 node records (box, kind, cap, c, J, t|z, V, bisection point, peel t, certificate kind) there are 0 differences. F-row hashes are equal for all 82,203 PL certificates. Converting G1b's dump to G1a format (T and V filled from the text, H from G1b's scorer) gives a file byte-identical to G1a's dump1.txt (sha256 e3df320a...). So the program's thresholds, variances and H rows equal both reviewers' text formulas. G1a→G1b gives G1b's file except the unused bisection width field.
* (b) Cross-run, full (no part left over):
  * G1b `tree` on G1a's dump: PASSED.
  * G1b `leaves` on G1a's dump: 161,142 ok, 0 bad, 0 nof. Output hash cd95438a..., identical to G1b's own run.
  * G1a `tree` on G1b's dump: TREE OK. Hash d7f371b8..., identical to G1a's own run.
  * G1a quad/linall: the input is byte-identical to dump1.txt, so G1a's logged runs apply. I did not repeat them.
* (c) Checkers against the text. Thresholds tau_i, U* with the 1/W² floor, b_max, strict cell tests, caps 5/9/42/112 as min(grouped, cap), H_N = 3CD, the quadratic test and the corner sets all match l.128-197 in both checkers. The interface test is v_hi ≤ 896 = 7W/2 and 10000c² ≤ 1156·v_lo·W, with c ≥ hi_1 after closure (m ≥ 1) or c a valid cap (m = 0). G1a requires c == hi_1. G1b additionally derives c_* ≤ 17/50 and s² ≥ 2/7.
* (c) Trusted, not recomputed:
  * **F row present.** Both checkers count a PL certificate without an F row and do not fail (G1a `lin`/`linall`: `if n.F is None: continue`, and the count is printed but not asserted; G1b: 'nof' is not a failure). For the real dumps it is pinned: every DL leaf and every PE with t > 0 has exactly one F row (82,203 needed, 82,203 present, 0 missing; checked directly).
  * **J, and G1a's N.** Harmless: validity holds for any J and N because H is recomputed and H_N = 3CD covers the rest.
  * **t and F.** Witnesses, not trusted facts.
  * **The cap, and G1a's T, V, M, B and H.** Not trusted: each is recomputed, or checked as an inequality in the safe direction.
  * **The tree/leaves split.** Tree mode only checks that a certificate is named, so a tree-only run proves nothing about leaves (a process point, not a hole). Both reviewers did run their leaf modes on all 161,142 certificates.
* (d) Mutation testing (src/r5XV_mut.py). The checkers are imported unchanged, with their readers monkeypatched. Tree mutants ran on reduced trees: all 2,652 roots, plus the full subtrees of 25 random roots (run 1) or 12 random plus 3 bisection-containing roots (run 2). The other roots became stand-in leaves; the checks are node-local. In total 946 mutants, of which 882 are invalid. The classes:
  * T1: gaps inside, at the bottom and at the top of a peel range (140).
  * T2: bisection gap (30).
  * T3: deleted child (80).
  * T4: non-empty box marked pruned (80).
  * T5: cap one below the least legal cap (84).
  * T6a: non-trigger leaf relabelled as conditional (50).
  * T6b: conditional c below hi_1 (42).
  * T6c: conditional v_lo lowered (20).
  * T7: deleted root (10).
  * T8: peel prefix narrowed (30).
  * C1-C6, single leaves: quadratic t changed by ±1 to ±1e9; one F value changed by ±1 to ±1e6; leaf box enlarged; certificate swapped between leaves; J changed; F row deleted (380 in total).

  **Survivors.**
  * C6, F row deleted (10 of 10, accepted by both checkers): a real hole in both. Analysed above; the real tree is unaffected.
  * T5 on bisection nodes (12, accepted by G1b and by my checker, rejected by G1a): these mutants are actually valid. A bisection node's cap is never used, since both children recompute their own. I reclassified them.
  * T6c with the trigger still holding (12) and T6b with c - 1 ≥ hi_1 (2): valid mutants. My containment-based checker accepts them; G1a's and G1b's equality checks reject them.
  * Every other invalid mutant was rejected by G1a, by G1b and (tree classes) by my checker.
* (e) Own checker. src/r5XV_exh.py was written from l.98-163. It uses containment rather than equality, an exact emptiness test (order, Σlo² > v_hi·W, lo_1 > W, b_max < 0, 4W·lo_1 > 4W·b_max), cap validity, the trigger, closed covering of [t, cap] (or [0, cap]), root covering of [64,2560] × ([0,256] ∪ ray), and reachability. On all 175,834 nodes of both dumps it reports 0 failures and every node reachable. The verdicts agree with G1a and G1b on every node: 393 pruned boxes are all empty (383 by b < s_1, 10 by variance); 3,087 conditional leaves; all caps valid.

## P2: Section 6, 233 regions
* (a) Region trees. G3a (own traversal) and G3b (own traversal) give the same 113 + 120 regions, the same c, thresholds and coefficient lists, in the same order. Both take only the coefficient lists, the None/list tree shape (and G3b the script's cut points) from the scripts.
  * Cut points: G3b uses the script's `cut()` x_i and checks x_i ≥ cos(ωt) rigorously. G3a computes its own x_i, rounded up to 1e-6.
  * Row tables are NOT identical. G3a's 6.2 slices use S = sqrt_lo(k) - (f+1)/1000. G3b replicates the script: S = (isqrt(kH²)+1)/H - 1/H - (f+1)/1000, which is lower by up to 1e-9. Both slice families cover (√k - 35/1000, min(√k, kc)], and each verifier proves bound ≤ 1 against its own rigorous table.
* (b) Mutation (src/r5XV_m6.py): 190 mutants, 92 invalid by my truth (a 401-point exact rational grid per interval, and the bound with both tables). The classes: single coefficients changed by ±1 to ±1e9; boundary-probing raises of C_j aimed at pushing G3a's bound across 1; region merges (an internal node made a leaf with its first leaf's coefficients); swaps. Survivors: 0. G3a and G3b disagree on one mutant: bound 1 - 3.7e-10 with G3a's table (accept) and 1 + 1.2e-9 with G3b's (reject). That is the slice difference above, not a soundness issue.

## P3: n = 1 and n = 2
Text l.272-291 and l.395-414 versus the code: both verifiers check 2V(F_q - F_p) ≤ (q-p)(G_i+G_j) over i ≤ j ≤ i+2R with endpoints in [-L, M], and uJ²(G_b - G_a) ≤ 4(b-a)(A_i+A_j). G2a adds trivially true exterior pairs. G2b also checks D_i against the exact infimum of J.

Mutation (src/r5XV_m12.py): 52 mutants (25 for n = 2 on the full table; 25 single-row mutants for n = 1; 2 full-table n = 1 coverage mutants). Both verifiers reject 43, both accept 9, and they never disagree. The 9 accepted mutants are ±1 to ±1e6 changes to one F or G value. I did not independently decide whether they are valid (no third verifier for n = 1, 2), so they are not counted as holes.

## Worst example
A PL leaf whose F row is missing from the dump is reported OK by both n = 0 checkers. The real dumps have none.

## Falsification test
Delete any F line in either dump and rerun `linall` or `leaves`: OK is printed. Then compare the printed totals against 82,203.

## Next step
* Make G1a `linall` and G1b `leaves` assert that every PL certificate has its F row.
* Build a third n = 1/n = 2 verifier, to decide the 9 jointly accepted mutants.

## Not checked
* Section 6 mathematics and its row-table derivations.
* Sections 4-5 beyond the corner-test formulas.
* G3b's Part E sampling.
* Full-tree reruns of each mutant (sub-trees only).
* The first mutation run 2 (seed 2, 25 sampled roots): killed by me after 17 minutes. The kill pattern also matched the logger, so there is no runs.jsonl record. It was rerun with 15 roots (logged).
