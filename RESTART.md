# RESTART — Phase 5, after round 5; round 6 in progress (2026-12-21 23:07Z)

**Strongest precise claim: C-FINAL.** For every real vector a ≠ 0 with iid uniform signs, Pr(Σ aᵢεᵢ > √2·‖a‖₂) ≤ 1/8 (strict event; attained). This is TARGET in full.

**Status: CHECKED under the repo's labels** (claims/claims.jsonl; memos/proof_status.md is the single source of truth, including its "Update after round 5"). No reviewer has disputed any step. Computer-assisted; no human reading, no formalisation; every reviewer is a model run in one session.

**Structure (route A).** Sorted unit vector, h = √2−a₁−a₂, n = #{i ≥ 3: aᵢ > h}, v = h⁻²Σ_{i≥3, aᵢ≤h} aᵢ². Strong induction on the number of nonzero coefficients: K1 Reduction (C-0013); K2 Theorem 3, n ≥ 3 or v ≥ 10 (C-0062; three audits + two lemma-level blind proofs); K3 n = 0, v ≤ 10 (C-0068; two audits + cross-validation; independent cover C-0069 with its own audit); K4 n = 1 (C-0065); K5 n = 2 (C-0066); K6 §6 certificates (C-0067), used by K3.
**Route B (C-0072).** N ≤ 3 direct; a₁+a₂+a₃ ≥ √2 by the stopping lemma (C-0071, from Nichols's preprint, verified here); otherwise n = 0: K2 (n = 0 half) and K3. Avoids K4, K5 and the n ≥ 3 half of K2.
Fallback if both fall: Theorem P++ (C-0048).

**Open hypotheses.**
- Equality criterion C-0057: tail = 1/8 iff the central interval is empty. Round 6: "⇐" proved directly (C-0073), "⇒" where Theorem 3 applies (C-0075), for n = 0 with v ≤ 1/4 (C-0076) and N ≤ 4 (C-0073, C-0078) — all PROPOSED, audits running. Open: E2′ (n = 0, 1/4 < v < 10; a tightened cover is being tried) and E3′ (n ∈ {1,2}, v < 10, nonempty centre; first attempt reduced it to the set G of C-0079, second attempt running).
- Inclusive form C-0081 (PROPOSED): Pr(X ≥ √2‖a‖) ≤ 1/8 unless √2a/‖a‖ is in the convex hull of the boundary sign patterns.
- Whether the competing preprint's three "Region" hypotheses hold (not audited here).

**Counterevidence.** None: 313M exact evaluations with n ≤ 2 (C-0064, C-0070) and earlier scans, maximum 1/8; no equality case with a nonempty centre in 1.08M exhaustive in-region vectors and 754k random ones (C-0080).

**Weakest points.** K3 → K6 (both n = 0 covers rest on the §6 certificates at their black-box leaves). A known checker hole (missing F row skipped, C-0068), pinned by a direct count. The lemma decomposition of Theorem 3 given to the blind reviewers was written after reading the proof. The stopping lemma's label note (C-0071).

**Next falsification test.** (1) Finish round 6: audits of C-0073..C-0081; the E3′ gap (second pass); the tightened n = 0 cover. (2) Patch the two round-4 leaf checkers to fail on a missing F row and re-run. (3) Decide the 9 n = 1, 2 table mutants with a third verifier. (4) Formalise the stopping lemma and the route-B assembly (short). (5) Human reading of memos/external_round3.md 2112–2433 and memos/external_round4.md.

**Resume.** "Read RESTART.md, memos/proof_status.md, PHASES.md, CLAUDE.md and the Phase 5 section of logs/decisions.md (usage table: which calls returned); then continue round 6 from memos/packet_round6.md." First commands: `python3 -m pytest tests -q` and `python3 -m src.runlog --range "external round4 verify" -- python3 -m src.ext_round4.verify` (needs `c++`, about 25 s).
