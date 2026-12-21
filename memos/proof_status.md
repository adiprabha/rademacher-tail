# Proof status of C-FINAL (frozen 2026-12-21, after audits (A) and (B) returned)

**C-FINAL.** For every real vector a ≠ 0 and iid uniform signs, Pr(Σ aᵢεᵢ > √2·‖a‖₂) ≤ 1/8 (strict event). The bound is attained.

**Status: PROPOSED.** Every component below is CHECKED; the weakest link is the assembly, which no independent reviewer has yet rederived (audit running: memos/audit_assembly.md). Nothing here has been read by a human or formalised.

Labels as in CLAUDE.md. "CHECKED" means: a reviewer who did not write the step rederived it from a statement-only packet and reproduced the finite computations with code of their own. It does not mean formally verified. The external scripts printing "All checks passed" (logs/ext_round4_verify.out, byte-identical to the author's verification.txt) is recorded but is not the basis of any label.

## Assembly (memos/packet_final.md)

Reduce to a sorted nonnegative unit vector; h = √2−a₁−a₂ ≥ 0; n = #{i ≥ 3: aᵢ > h}; v = h⁻²·Σ_{i≥3, aᵢ≤h} aᵢ².
Strong induction on the number of nonzero coefficients (only K5 uses the induction hypothesis).

| case | covered by |
|---|---|
| Var R = 0 or h = 0 | K1 |
| h > 0 and (n ≥ 3 or v ≥ 10) | K1 + K2 |
| n = 0, v ≤ 10 | K1 + K3 (which uses K6) |
| n = 1, v ≤ 10 | K1 + K4 |
| n = 2, v ≤ 10 | K1 + K5 (target for vectors with fewer nonzero coefficients) |

## Dependencies

| | statement | claim | status | checked by | residual risk / not done |
|---|---|---|---|---|---|
| K1 | Reduction (9): target ⇔ Pr(\|R\|≤h) ≥ three two-sided strict tails | C-0013 | CHECKED | auditor, Phase 2 (memos/audit_reductionE.md); rederived again in passing by the first T3 auditor and by G1b (n = 0) | one dedicated audit only, on the earlier auditor model; elementary (conditioning on two signs) |
| K2 | Theorem 3 (round 3): (9) if n ≥ 3 or v ≥ 10 | C-0062 | CHECKED | three audits: B3 (earlier model), T3-F1, T3-F2 (new model, blind to each other); constants reproduced three times by independent exact code (55 / 91 / full tables); chain instantiated on 2,614 vectors; 570M-vector falsifier | nobody rediscovered the whole proof blind (blind stages 31, 13, 9 min; the large-weight part and inequality (27) were verified after reading); five one-line expository repairs (e.g. (23) needs t ≥ 0), none changing a constant; F1 saw B3's verdict after its rederivation |
| K6 | Section 6: (9) if c\* ≤ 3/10, s ≥ 3/10, or 3/10 < c\* ≤ 347/1000, s ≥ 7/20 | C-0067 | CHECKED | G3a, G3b (independent): enclosures, parity bookkeeping, alias terms proved blind; all 233 regions re-verified with own code (Sturm; own Bernstein; exact tiling) | two sub-bounds of §6.2 verified after reading; auditors' interval libraries unaudited; certificate tables and visiting order shared with the scripts |
| K3 | Sections 2–3: (9) for n = 0, v ≤ 10 | C-0068 | CHECKED (depends on K6 for 3,087 boxes) | G1a, G1b (independent): (F), (S), grid sufficiency, caps 5/9/42/112, d → 2−d, τᵢ proved blind; exhaustiveness by induction + all 175,834 nodes machine-checked; all 161,142 certificates re-verified by own checkers; no unsafe code/text mismatch | both verified the tree produced by the author's program (via own instrumented copies), not an independently generated cover; never-executed code paths read only |
| K4 | Section 4: (9) for n = 1, v ≤ 10 | C-0065 | CHECKED | G2a, G2b (independent): dominations A, B, C and the two-window argument proved blind; own verifiers reproduce 84 rows / 1,034,734 | between-grid-point inequalities rest on the affine/corner argument plus sampling (no second exact algorithm) |
| K5 | Section 5: (9) for n = 2, v ≤ 10, given the target for fewer nonzero coefficients | C-0066 | CHECKED (inductive form) | G2a, G2b: absorption, tuple S(w), bound Aᵢ proved blind; induction well-founded (auxiliary vector has ≥ 2 fewer nonzero coefficients); own verifiers reproduce 16 rows / 28,800 | G2a's blind proof of (S2) dropped a needed condition (found on reading; the document and two.py have it); G2b found the induction route only after reading |
| — | Assembly: case split, conventions, identity of definitions across the two documents, induction | C-FINAL | **PROPOSED** | piecewise only: self-containment of K2 (F1, F2), of K6 (G3a, G3b), of K4 (G2a); interface K3→K6 (G1a, G1b, G3a, G3b) | **no independent rederivation of the assembly yet** (auditor ASM running) |

## Finite computations and who re-verified them independently

| script | what it checks | independent re-verification |
|---|---|---|
| zero.cpp | n = 0 cover and certificates | G1a and G1b: own checkers on dumped trees (tiling, pruning, all certificates, corner count) |
| one.py | n = 1 certificates | G2a, G2b: own verifiers written from the text, same counts; mutation tests |
| two.py | n = 2 certificates | G2a, G2b: same |
| conditional.py, conditional_extension.py | Section 6 polynomials | G3a (Sturm), G3b (own Bernstein, own row table): all 233 regions |
| Theorem 3 tables | Cη, Iη, brackets, Gₙ < Bₙ | B3, F1, F2: own exact code |
| global_bound.py (Section 7) | independent bound a_max² ≤ 14161/80000 | **not audited; not used by C-FINAL** |

## External inputs

- None in the inductive variant. Keller–Klein Theorem 1.2 (Tomaszewski) is an optional replacement for the induction in one branch of K5 (0 < v + x² ≤ 1); its wording was confirmed at arXiv 2006.16834v4 p. 2, its proof is not audited here.
- Not used by C-FINAL: T2, T4 (C-0053), Theorem P++ (C-0048), Section 7.

## Evidence that is not proof

- C-0064: 306M exactly evaluated vectors with n ≤ 2 (252M seeded random, 54M adversarial), maximum exactly 1/8; all 50.2M equality hits have an empty central interval.
- Theorem 3 falsifiers: 570M vectors (F2), 1.9M (F1), about 0.9M (B3): no violation.
- End-to-end chain samples: 28,472 vectors (G2b), 4,000 (G3b), 215,779 laws (G1a).

## Document slips found (none affects the proof)

- §6.2: "s < 7/20 and n ≤ 2 imply v > 6" is false without c\* ≤ 347/1000 (e.g. (0.63, 0.63, √0.2062)); used nowhere. "At most 52 indices" should be 51.
- Theorem 3: (23) needs t ≥ 0 (unstated); lines 2176, 2290, 2316, 2320 omit one-line justifications.
- §2: "f nondecreasing" is not needed for (S) itself (only for the cell bounds). §3.1: cap 5 is not a consequence of the convex-combination observation alone.

## What would raise the status

1. Assembly audit (running) → C-FINAL CHECKED under the repo's labels if it finds no gap.
2. Beyond the repo's labels: a human reading of Theorem 3 and Sections 2–6; an independently generated n = 0 cover; formalisation of the finite certificates and of the glue in a proof assistant.
