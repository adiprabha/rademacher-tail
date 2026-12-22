# Status of the equality theorem (C-0057) — 2026-12-22 00:07Z (assembled and audited)

**Theorem E.** For every real a ≠ 0: Pr(Σ aᵢεᵢ > √2‖a‖) = 1/8 if and only if, for the sorted normalised absolute values, no signed sum R of the coordinates from the third on lies in [−h, h], h = √2 − a₁ − a₂ (the central interval is empty: c₀ = 0). Then Σ_{i≥3} aᵢ < √2 − (a₁ − a₂), the tail set is exactly {ε₁ = ε₂ = +, R > 0}, and no sign pattern is on the boundary.

| piece | claim | status | reviewed by | computer-assisted? |
|---|---|---|---|---|
| "if" direction; N ≤ 3; h = 0 | C-0073 | CHECKED | EA (blind) | no |
| "only if", n ≥ 3 or v ≥ 10 | C-0075 | CHECKED | EA (blind) | only the exact constant tables of Theorem 3's lemma chain (C-0062) |
| n = 0 ⇒ c₀ > 0; n = 0, v ≤ 1/4 strict | C-0076 | CHECKED | EA (blind) | no |
| n = 0, 1/4 ≤ v ≤ 10: margin 3·10⁻⁶ | C-0083 | CHECKED | CVB (own checker; derivations before reading) | **yes**: cover of 561,018 nodes; margin from the §6 certificates (C-0067) |
| n ∈ {1,2}, v < 10 strict | C-0084 | CHECKED | XA, XB (blind, independent) | tables of §4–5 (84 + 16 rows; C-0065, C-0066); uses C-FINAL once |
| reduction to the two cases above | C-0077 | CHECKED | EA (blind) | no |
| assembly of Theorem E | C-0057 | CHECKED | EASM (blind from the component statements; 214,074 exact vectors through the case split, 54,590 equality cases, 0 violations) | no |

Related, not needed for the theorem: granularity (C-0074); defect identity of the stopping lemma (C-0078); no boundary patterns at equality and the inclusive form (C-0081); cone structure and the dual form (C-0082); conditional strictness via stopping events (C-0079, superseded once C-0057 holds); exact evidence (C-0080, C-0070, C-0064, C-0056).

**Not a criterion.** "Every tail pattern has + on the two largest coordinates" and "tail set = {ε₁ = ε₂ = +, R > 0}" follow from equality but do not imply it ((1,1,1,1): tail 1/16). My packet listed the first as an equivalent form; the assembly auditor corrected it.

**How the last case was closed.** The case n ∈ {1,2} failed two worker passes (stopping-lemma defect identity: gap = set G; cone structure: gap restated). One escalation (logs/escalations.md) closed it by tracing strictness through the original §4–5 certificates: for n = 1 a slack factor c − 1 > 0 (director's suggestion, verified); for n = 2 a factor 8v/u < 1 that §5 discards (the worker's). Two auditors each found a proof before reading it.

**Weakest links.** (1) C-0083 → C-0067: the uniform margin for n = 0 exists only through the §6 certificates (worst certified bound 1 − 3.94·10⁻⁶); without them the cover does not close even at 10⁻³. (2) C-0084 rests on §4–5 as audited and on C-FINAL. (3) Everything inherits C-FINAL's caveats (memos/proof_status.md): computer-assisted, no human reading, no formalisation, all reviewers are model runs in one session.

**Not done.** Human reading; formalisation; exhaustive exact checks beyond N = 8 with small entries; a margin for n = 0 that avoids §6; characterisation of the exceptional set of the inclusive form (C-0081).
