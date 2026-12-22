# Proof status of C-FINAL (frozen 2026-12-21 21:35Z; revised 22:04Z after the assembly audit)

**C-FINAL.** For every real vector a ≠ 0 and iid uniform signs, Pr(Σ aᵢεᵢ > √2·‖a‖₂) ≤ 1/8 (strict event). The bound is attained.

**Status: CHECKED under the repo's labels, as applied in this session — with a policy caveat (below).** No reviewer disputed any step of any component or of the assembly. Nothing has been read by a human or formalised.

**What the label means here, and the policy choice behind it.** The standard applied is the one set for the second reviewers of T3/T4 ("statement first, then proof"): a non-author works from a statement-only packet first, then goes through the proof line by line, and reproduces every finite computation with code of their own. Most steps were proved blind; the following were **verified only after reading, by every reviewer who looked at them**:
- Theorem 3: inequality (27), the F(0) elimination via (24), the balanced-signing count and the large-weight part (all three auditors);
- Section 3: exhaustiveness of the recursion (both auditors; it cannot be stated without the code);
- Section 6.2: the sharpened low-frequency upper bound (both auditors);
- Section 5: (S2) by G2a only (G2b proved it blind); the induction route by G2b only (G2a proved it blind).
Read literally, CLAUDE.md's "rederived from the statement alone" is not met for the first three items; on that reading C-0062, C-0068 and C-FINAL would be PROPOSED. This is flagged for the user; the registry carries the same note.

The external scripts printing "All checks passed" (logs/ext_round4_verify.out, byte-identical to the author's verification.txt) is recorded but is not the basis of any label.

## Assembly (memos/packet_final.md; audited in memos/audit_assembly.md)

Reduce to a sorted nonnegative unit vector; h = √2−a₁−a₂ ≥ 0; n = #{i ≥ 3: aᵢ > h}; v = h⁻²·Σ_{i≥3, aᵢ≤h} aᵢ².
Strong induction on the number of nonzero coefficients (only K5 uses the induction hypothesis, for a vector with ≥ 2 fewer).

| case | covered by |
|---|---|
| Var R = 0 or h = 0 | K1 |
| h > 0 and (n ≥ 3 or v ≥ 10) | K1 + K2 |
| n = 0, v ≤ 10 | K1 + K3 (which uses K6; for 1 < d < 2 via the reflected vector d → 2−d, same nonzero count, covered directly) |
| n = 1, v ≤ 10 | K1 + K4 |
| n = 2, v ≤ 10 | K1 + K5 (target for vectors with fewer nonzero coefficients) |

## Dependencies

| | statement | claim | status | checked by | residual risk / not done |
|---|---|---|---|---|---|
| K1 | Reduction (9): target ⇔ Pr(\|R\|≤h) ≥ three two-sided strict tails; Var R = 0 ⇒ target | C-0013 | CHECKED | auditor, Phase 2 (memos/audit_reductionE.md); rederived from scratch by ASM (identity exact on 340,250 vectors); in passing by seven other auditors | elementary (conditioning on two signs) |
| K2 | Theorem 3 (round 3): (9) if n ≥ 3 or v ≥ 10 | C-0062 | CHECKED (see policy caveat) | three audits: B3 (earlier model), T3-F1, T3-F2 (new model, blind to each other); constants reproduced three times by independent exact code; chain instantiated on 2,614 vectors; 570M-vector falsifier; self-contained (F1, F2) | nobody rediscovered the whole proof blind (blind stages 31, 13, 9 min); (27) and the large-weight part verified after reading by all three; six one-line repairs in the union, one of them a missing hypothesis ((23) needs t ≥ 0; false for t < 0; only used for t ≥ 0); thin margin at n = 3 (bracket 5.963 against 6); F1 saw B3's verdict after its rederivation |
| K6 | Section 6: (9) if c\* ≤ 3/10, s ≥ 3/10, or 3/10 < c\* ≤ 347/1000, s ≥ 7/20 | C-0067 | CHECKED | G3a, G3b: enclosures, parity bookkeeping, alias terms proved blind; all 233 regions re-verified with own code (Sturm; own Bernstein; exact tiling) | G3a verified the row list and fallbacks after reading, G3b the U bound for q < k and the sharpened low-frequency bound; G3b saw a commit subject with G3a's verdict after its verdict-relevant checks; auditors' interval libraries unaudited and run only by their authors; certificate tables and visiting order are the author's data |
| K3 | Sections 2–3: (9) for n = 0, v ≤ 10 | C-0068 | CHECKED **by composition**: each auditor's verdict was conditional on K6 (3,087 boxes), and K6's interface on their box semantics; ASM confirmed the composition is valid and acyclic | G1a, G1b (independent): (F), (S), grid sufficiency, caps 5/9/42/112, d → 2−d, τᵢ proved blind; all 175,834 nodes machine-checked; all 161,142 certificates re-verified by own checkers (corner count recomputed by G1a only); no unsafe code/text mismatch | **weakest link (ASM):** exhaustiveness verified after reading; the cover is the tree produced by the author's program (validated node by node via the auditors' own instrumented copies, never regenerated independently); never-executed code paths read only |
| K4 | Section 4: (9) for n = 1, v ≤ 10 | C-0065 | CHECKED | G2a, G2b (independent): dominations A, B, C and the two-window argument proved blind; own verifiers reproduce 84 rows / 1,034,734; self-contained (both) | between-grid-point inequalities rest on the affine/corner argument plus sampling (no second exact algorithm) |
| K5 | Section 5: (9) for n = 2, v ≤ 10, given the target for fewer nonzero coefficients | C-0066 | CHECKED (inductive form) | G2a, G2b: absorption, tuple S(w), bound Aᵢ proved blind; induction well-founded; own verifiers reproduce 16 rows / 28,800 | as K4; see policy caveat for (S2) and the induction route |
| — | Assembly: case split, conventions, identity of definitions across the two documents, induction | C-FINAL | CHECKED | ASM: proved blind from the packet (7-minute blind stage), 340,250-vector exact case-split test with all boundaries hit, statement matching across packet / registry / sources (seven wording discrepancies, none affecting a hypothesis) | exactly one independent rederivation |

## Finite computations and who re-verified them independently

| script | what it checks | independent re-verification |
|---|---|---|
| zero.cpp | n = 0 cover and certificates | G1a and G1b: own checkers on trees dumped from own instrumented copies (tiling, pruning, all certificates); corner count 816,860,953 recomputed by G1a |
| one.py | n = 1 certificates | G2a, G2b: own verifiers written from the text, same counts; mutation tests |
| two.py | n = 2 certificates | G2a, G2b: same |
| conditional.py, conditional_extension.py | Section 6 polynomials | G3a (Sturm), G3b (own Bernstein, own row table): all 233 regions |
| Theorem 3 tables | Cη, Iη, brackets, Gₙ < Bₙ | B3, F1, F2: own exact code |
| global_bound.py (Section 7) | independent bound a_max² ≤ 14161/80000 | **not audited; not used by C-FINAL** (Section 7 claims more than C-FINAL: strict improvement on that range) |

Nothing load-bearing rests only on running the author's code. Author-generated *data* validated independently but not regenerated: the n = 0 tree, the Section 6 tables and visiting order, the one.py / two.py tables.

## The proof rests on these and nobody has checked them

- the auditors' own verification code (interval arithmetic, Sturm, Bernstein, certificate checkers), each run only by its author;
- compiler, interpreter, CPU; the never-executed paths of zero.cpp (read, not exercised).

## External inputs

- None in the inductive variant. Keller–Klein Theorem 1.2 (Tomaszewski) is an optional replacement for the induction in one branch of K5 (0 < v + x² ≤ 1); wording confirmed at arXiv 2006.16834v4 p. 2; proof not audited here.
- Not used by C-FINAL: T2, T4 (C-0053), Theorem P++ (C-0048), Section 7.

## Evidence that is not proof

- C-0064: 306M exactly evaluated vectors with n ≤ 2 (252M seeded random, 54M adversarial), maximum exactly 1/8; all 50.2M equality hits have an empty central interval. ASM: 340,250 vectors, 60,594 equality cases, same pattern.
- Theorem 3 falsifiers: 570M vectors (F2), 1.9M (F1), about 0.9M (B3): no violation. Equality under Theorem 3's hypothesis occurs also with n ≤ 2, v ≥ 10 ((160,158,18,1¹⁵)).
- End-to-end chain samples: 28,472 vectors (G2b), 4,000 (G3b), 215,779 laws (G1a).

## Document slips found (none affects the proof)

- §6.2: "s < 7/20 and n ≤ 2 imply v > 6" is false without c\* ≤ 347/1000 (e.g. (0.63, 0.63, √0.2062)); used nowhere. "At most 52 indices" should be 51.
- Theorem 3: (23) is false for t < 0 and the hypothesis t ≥ 0 is not stated (it is only used for t ≥ 0); lines 2176, 2266, 2290, 2316, 2320 omit one-line justifications.
- §2: "f nondecreasing" is not needed for (S) itself (only for the cell bounds). §3.1: cap 5 is not a consequence of the convex-combination observation alone (it needs T = 1+a+b, the ordering and the step cap).
- §5 says "number of coefficients" where the induction is on nonzero coefficients.

## What would raise confidence further

1. Lemma-level blind proofs of the items verified only after reading (Theorem 3's (27) and large-weight part; §6.2's sharpened bound).
2. Cross-validation or audit of the auditors' verification code; an independently generated n = 0 cover.
3. A human reading of Theorem 3 and Sections 2–6; formalisation of the finite certificates and of the glue.

## Update after round 5 (2026-12-21 23:07Z)

Round 5 attacked the items listed above under "nobody has checked" and "would raise confidence". No reviewer disputed any step; C-FINAL's status is unchanged.

| dependency | what round 5 added | what it did not add |
|---|---|---|
| K2 Theorem 3 (C-0062) | Two independent reviewers (L1, L2) proved every lemma of the chain (T1–T10 of memos/packet_round5.md, including (27), the F(0) elimination and the large-weight part) and the scaled theorem blind from lemma statements; each supplied the passage from the original units and the case v ≥ 10, n ≤ 2, which my packet omitted. ~188,000 exact checks, 0 violations. (23) needs t ≥ 0 (L2's counterexample for t < 0; the proof uses t ≥ 0 only). 61/5 has zero slack in the author's method (true supremum ≤ 11.811). | The decomposition into lemmas was written by the director after reading the proof. |
| K6 Section 6 (C-0067) | S1–S3 of §6.2 proved blind by L1 and L2 (S2 as stated covers the q < k branch only). XV: the two round-4 reviewers obtain identical 233 regions independently; 92 invalid mutants, 0 survivors. | The two reviewers' slice tables differ by ≤ 1e-9 at ω = 151/200 (each proves the bound against its own). |
| K3 n = 0 (C-0068) | XV: both reviewers checked the same tree (byte-identical after conversion), cross-runs pass, a third exhaustiveness checker written from the text passes all 175,834 nodes; 882 invalid mutants. **Independent cover** (C-0069, CHECKED): generated from the text of §2–3 alone (560,392 nodes, 0 unresolved), accepted by the worker's checker and by a third checker written by its auditor (CVA); 123 mutants, 0 survivors; caps shown to be necessary (negative control). | **Known hole:** both round-4 leaf checkers skip a piecewise-linear certificate whose F row is missing; the real dumps have all 82,203 rows (XV's direct count). Checkers not patched. Both covers still use K6 on their black-box leaves (3,087 and 6,215). |
| K4, K5 (C-0065, C-0066) | XV: both verifiers implement the text's corner inequality; 43 of 52 table mutants rejected by both. | 9 single-value mutants accepted by both, validity undecided; no cross-run. |
| Assembly | RB proved the second route's assembly blind (11,271 exact vectors through the case split). | — |

**Second route (C-0072, CHECKED with C-0071's label note).** Induction on the number N of nonzero coordinates: N ≤ 3 direct; a₁+a₂+a₃ ≥ √2 by the stopping lemma (C-0071; C. Nichols's preprint v2.2 §2, case k = 2 — a third party's lemma, verified here); otherwise n = 0, where v ≥ 10 is the n = 0 case of K2 and v ≤ 10 is K3 (or C-0069). It does not use K4, K5 or the n ≥ 3 half of K2. Label note: the only complete proof of the lemma written before reading came from a packet that named the method; a hint-free blind attempt failed (stopped early twice) and then verified the proof line by line.

**Falsification (C-0070).** 6.98M further exact evaluations, maximum 29/256 in domain; with a nonempty centre the maximum is exactly 1/8 − 2⁻ᴸ for every length tried (exhaustive boxes L = 4..11, climbs to L = 30).

**Still not done.** Any human reading; any formalisation; a cover that avoids the §6 black box; patching the two checkers; deciding the 9 table mutants; §7/global_bound.py (not used). Every reviewer is a model run in one session on one day.

**Competing preprint (memos/referee_competing.md).** Nichols, v2.2, repo commit 04380feb (2026-12-21 07:45:52Z) claims the same bound and two further thresholds, with all analysis in three "Region" hypotheses not audited by us. No exact result of ours contradicts it. Nothing of it is committed here and none of its code was run; one lemma of it (C-0071) is used, with attribution, in the second route only.

## Update after round 6 (2026-12-22 00:07Z)

C-FINAL: unchanged (CHECKED; no step disputed). Round 6 added the **equality theorem** (C-0057, formerly CONJECTURAL): tail = 1/8 iff no signed sum of the coordinates from the third on lies in [−h, h]. Dependency table, weakest links and what is not done: memos/equality_status.md. It uses C-FINAL's components as follows: Theorem 3's lemma chain (K2) for n ≥ 3 or v ≥ 10; the independent n = 0 cover's method with a tightened budget and the §6 margins (K6) for n = 0; sections 4–5 with their tables (K4, K5) and C-FINAL itself for n = 1, 2. So it adds no independent support to C-FINAL and inherits all of its caveats.

By-products reviewed in round 6 that bear on C-FINAL: (i) dual form (C-0082): C-FINAL ⇔ every set of more than 2^(N−3) sign vectors in {−1,1}^N has a convex combination of norm ≤ √2; (ii) inclusive form (C-0081): Pr(X ≥ √2‖a‖) ≤ 1/8 unless √2a/‖a‖ lies in the convex hull of the boundary patterns; (iii) the stopping lemma works with any head {1,2,k} (C-0082) and has an exact defect identity (C-0078); (iv) the section-6 maxima were re-run a third time (CVB) with matching hashes.

Still open on the C-FINAL side (unchanged): the checker hole of C-0068 (not patched), the nine undecided n = 1, 2 table mutants, no human reading, no formalisation.
