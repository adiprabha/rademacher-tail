# Referee memo, Phase 1 (literature + independent checker), 2026-12-21

**Definitions.** X = Σ a_i ε_i, Σ a_i² = 1, ε uniform on {±1}^n. F(x) := sup_X P(X > x) (strict), the function Keller–Klein call F in Problem 9.1 and Hollom–Portier call F in Problem 6.1. Target T: F(√2) ≤ 1/8. For integer w: strict hit ⇔ y = w·ε > 0 and y² > 2|w|².

**Precise claim (referee).** (R1) T is *equivalent* to the first bullet of Hollom–Portier arXiv:2306.07811v1 Conjecture 6.2 ("F(x) = 1/8 for x ∈ [√2, √3)"). (R2) In every source I actually read, T is stated as **open**; none proves or refutes it. Status of T: CONJECTURAL. Status of R1: proof below, author referee, needs a second reviewer before CHECKED.

**Proof of R1.** F is nonincreasing. e(3) = (1,1,1)/√3 gives P(X > x) = 1/8 for every x < √3, so F ≥ 1/8 on [√2, √3). Hence "F = 1/8 on [√2, √3)" ⇔ F(√2) ≤ 1/8 = T. The bullets for [√3, 2) and x = 2 in Conj 6.2 are strictly stronger than T and are not needed. **First missing implication for T itself:** no source gives an argument for general coefficients. The nearest partial results are Barritz (Zenodo, 2026), which are AI-produced and *conditional by the author's own statement*: a3 ≥ 41/100, a 6-support chamber, and a8 ≥ 3/10. Edelman (arXiv:2508.13226) Thm 1 would imply T (see the table), but Pinelis (arXiv:2509.02410) says the result in v1 is incorrect and the proof in v2 is incorrect. It is not usable.

**Sources actually read (fetched 2026-12-21 UTC with curl; HTTP 200 unless noted).**
- arXiv 2306.07811v1 (abs+pdf): Problem 6.1 and Conjecture 6.2 on p.23 (§6). Strict ">" in F. Normalisation: the class 𝒳 (the §1 text defines f via Var(X)). Matches the todo's "Conj 6.2 p.23".
- arXiv 2006.16834v4 (abs+pdf): Thm 1.2 (p.2) is Tomaszewski, Pr[|X| ≤ 1] ≥ 1/2. Display (2) gives Pr[X > t] ≤ 1/4 for all t ≥ 1, tight for t < √2. §9 Problem 9.1 says "F(x) = 1/4 for all x ∈ [1, √2)", half-open, so √2 is excluded. Thm 3.1 (p.7) is segment comparison. Prop 4.2 (p.14) is a Berry–Esseen-type bound. App. A.6 (p.35–36) is about segment types (open/closed/half) for the comparison lemmas. It contains an exception case (Lemma 3.6, A < B < −A) that the paper says it does not use. None of these concern √2.
- arXiv 1204.1761v1 (pdf): disproves Edelman's conjecture that M(x) = sup P(a·ε ≥ x) (inclusive) equals the equal-weight sup. The counterexample (Prop. 1) is at x = √(37/5) ≈ 2.72, n = 10, far from √2.
- arXiv 2508.13226v2 (pdf): Thm 1 claims that equal-weight k-sparse vectors maximise the mid-tail, "and by implication strict tails".
- arXiv 2509.02410v3 (pdf): says 2508.13226 v1's main result is incorrect and v2's proof is incorrect, citing Pinelis 2015 Prop 1 and Zhubr 2012.
- arXiv 2612.03467 (abs): **unrelated paper** (Kun Fang, "Entanglement cost of simulating qubit channels", 2 Dec 2026). The "Barritz 2612.03467" id is NOT an arXiv id.
- Zenodo record 23287043 (API JSON + PDF, sha256 1cb65af8…f7ac11), also reached via doi.org/10.5281/zenodo.23287043 → 200. R. Barritz, "Coefficient Regimes and Tail Compensation for Rademacher Sums at sqrt(2)", 10 Oct 2026, version 2.0-candidate.2. p.1 says "The unrestricted conjecture is not proved". p.13 §10 says "The full strict endpoint conjecture … not claimed". It cites the target as "Hollom and Portier's Conjecture 6.1" (journal numbering). It is AI-written (ChatGPT/Codex) with "no qualified human technical assessment or formalization". Support zips were not downloaded.
- Zenodo 23779015 (Barritz, "weighted Bernoulli sums ≤ 7 terms", metadata only): a different problem (a lower bound on mean exceedance).
- arXiv abstracts only: 2611.40315, 2608.17802, 2608.29703, 2609.21101, 2401.09998, 2212.01525. None concerns the strict tail at √2.
- arXiv API listing queries (17 queries; terms: Tomaszewski, Rademacher sums, upper tail, weighted Bernoulli sums, self-normalized, Student/Rademacher, cube slab, randomly signed sums, signed sums, Rademacher+Lean, Hollom). Zenodo search (4 queries, one gave HTTP 500, plus creator:Barritz). No hit states T as proved or refuted. No formalization (Lean/Isabelle) of T or Tomaszewski found. The only "registry" hits are Barritz's self-described AI-assurance records.

**Not read (blocked/failed, logged in logs/blocked.md):** doi:10.1002/rsa.70024 (Wiley 403), so the journal Conj 6.1 p.21 is unverified. doi:10.3150/14-BEJ603 (projecteuclid not allowed), so Bentkus–Dzindzalieta is known only second-hand via KK's citation of Dzindzalieta [15]. github.com/LawrenceHollom/rademacher-prod (403). hexagonmath.org and aixiv.online were not attempted (not permitted). Absence in these searches is not evidence of novelty.

**Checker.** `src/referee_check.py` (sha256 c88dadac…d222) was written from TARGET.md only. It computes an exact dict convolution of the signed-sum distribution and imports nothing from src. Results:
- Comparison against src.enum, src.poly and src.search.margin on 395 lists (8 fixed plus random n ≤ 12, entries −6..6, seed 20261221; 5 all-zero lists dropped): **0 mismatches** in strict fraction, inclusive fraction and the disproof flag. Run output sha256 8677c847…300a, run twice. Script at /tmp/claude-0/s/575874993120/scratchpad/compare.py (sha256 0c474099…bc9).
- It reproduces the Barritz values: (2,2,2,2,1,1) strict 3/64, inclusive 1/8; (2,1,1,1,1,0) strict 1/32, inclusive 5/32; 8 equal weights 9/256 and 37/256. Run 4b4a2551…8f8f.

**Worst example.** The maximum strict fraction found is exactly 1/8, attained by e(3) and by 163 of 5004 nonincreasing integer lists (entries 1..6, n ≤ 9), e.g. (6,6,1). Run f0c7f25c…a51, EXACT-FINITE for that range only. Among equal weights e(k), k ≤ 60, the runner-up is k = 11 at 29/256 (run 63b4575c…755e). Near the atom-heavy vectors (10·v* ± 2 with 2 tail weights; 10·(2,2,2,2,1,1) ± 2 with 1 tail weight; 93,750 lists) the maximum strict fraction is 1/8 and 7/64 (run aae50a50…4f4c). Hand calculation near v*: perturbing the 1-weights splits the threshold atom 4/32, and at most 3 of the 4 atom patterns cross, which gives exactly 1/8. This is NUMERICAL plus a hand calculation, not a proof.

**Falsification test.** Look for strict > 1/8 near vectors with a large threshold atom at √2 and inclusive mass > 1/8, for example v* = (2,1,1,1,1)/√8 (inclusive 5/32) and its extensions by several small tail weights, in the regime a3 < 0.41 that Barritz leaves open. Use exact integer neighbourhoods with 3–6 tail coordinates.

**Next step.** (i) The director or a second reviewer rederives R1 from the Conj 6.2 text. (ii) The director requests human access to doi:10.1002/rsa.70024 to confirm the journal numbering and wording of Conj 6.1. (iii) Run the falsification test above.

| source | fetched | locator | statement (endpoint) | relation to T |
|---|---|---|---|---|
| Hollom–Portier arXiv 2306.07811v1 | yes 200 | §6 Conj 6.2, p.23 | F(x)=1/8 on [√2,√3), F=1/16 on [√3,2), F(2)=9/256; F strict sup | bullet 1 ⇔ T; whole conj stronger; open |
| Hollom–Portier RSA e70024 | no (403) | Conj 6.1 p.21 per todo | not read | unknown |
| Keller–Klein arXiv 2006.16834v4 | yes 200 | Thm 1.2 p.2, (2); §9 Prob 9.1 | P(X>t) ≤ 1/4, t ≥ 1; F=1/4 on [1,√2) | weaker; different interval |
| Pinelis arXiv 1204.1761v1 | yes 200 | Prop 1 | equal-weight sup conjecture false at x=√(37/5) (≥) | different endpoint; warns against equal-weight heuristics |
| Edelman arXiv 2508.13226v2 | yes 200 | Thm 1 | sup over w of mid-tail attained at e(k) | would imply T; disputed |
| Pinelis arXiv 2509.02410v3 | yes 200 | whole | 2508.13226 v1 result wrong, v2 proof wrong | removes Edelman as support |
| Barritz Zenodo 23287043 | yes 200 | Thms 2.1, 2.2, 4.1, §10 | partial, conditional; "unrestricted conjecture is not proved" | weaker (restricted domains); AI-produced; T open |
| "arXiv 2612.03467" | yes 200 | abs | unrelated quantum paper | not a source for T |
| Bentkus–Dzindzalieta BEJ603 | no (host blocked) | — | not read | unknown |
| rademacher-prod (GitHub) | no (403) | — | not read | unknown |

Repo files opened: TARGET.md, CLAUDE.md (in context), HINTS_STATUS.md, memos/literature_todo.md, claims/README.md, src/enum.py, src/poly.py, src/search.py, src/runlog.py, logs/blocked.md (appended), logs/runs.jsonl (tail only, appended via runlog), src/referee_check.py (own).
