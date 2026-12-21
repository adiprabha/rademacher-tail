# Competing preprint: Nichols, "Sharp strict tails of Rademacher sums by simultaneous induction" (referee, 2026-12-21 22:15–22:22Z)

Third-party, unverified material. Nothing below is evidence for or against any claim of ours. Its statements carry only the label "claimed by the author". No code from the clone was run (no python, g++ or lake). Nothing was copied into this repo. Fetches: logs/referee_v3_fetchlog.tsv. Inputs: logs/fetch_competing.tsv.

**FLAG (identifier, not mathematics).** The upload is **not** an arXiv paper. arXiv 2612.05340 is an unrelated cs.CV paper ("MechParser…", Chen, Lu, Yuan, Leung, Gao, [v1] 3 Dec 2026; abs page sha256 61ff8a3a…, v1 PDF 8,136,362 bytes, sha256 78455665…, different from the upload). Page 1 of the upload carries the stamp `hexagon:2612.05340v1` (pdftotext of the upload, p. 1, line 7). So "2612.05340v1" is a **Hexagon** (hexagonmath.org) identifier. Hexagon is not a permitted host, and its record was not fetched. Their bibliography uses the same scheme for Barritz ("Hexagon 2612.03467v1", .tex l.379), while arXiv 2612.03467 is an unrelated paper by Kun Fang (our memos/referee_reconciled_v2.md row 35). **No mathematical contradiction was found** between their exact statements and ours (section E).

## A. Record
- **Title and author.** "Sharp strict tails of Rademacher sums by simultaneous induction", Connor Nichols, independent researcher, Boulder CO, ORCID 0009-0009-0445-5006 (.tex l.24–28; CITATION.cff).
- **Versions.** The repo's v2.2 is dated "20 December 2026" (.tex l.28). The clone holds one commit, 04380feb…dd755, dated 2026-12-20 23:45:52 −0800 = **2026-12-21 07:45:52Z**. The repo PDF is 12 pp, sha256 7f3c8d4e…, with CreationDate 2026-12-20 12:00:00 UTC (a fixed stamp). The upload is 12 pp, sha256 aaf373eb…, with CreationDate **2026-12-21 08:09:44 UTC** (PDF metadata only; the Hexagon posting date is not verified).
- **Upload compared with repo PDF.** A word-level diff of the pdftotext output differs only by the Hexagon stamp plus six hyphenation or spacing changes. The statements are identical. **There is no arXiv v1.** The author's own v1, v2 and v2.1 are not public in the clone. Their content is known only from CHANGELOG.md:
  - v1: "three sequential reductions", a strip mesh, a capped chamber and five ratio covers;
  - v2: these were replaced by the simultaneous induction, the .073 gap and the 135-polynomial traversal;
  - v2.1: zero-variance charge for the last two singletons corrected; separation and partition hypotheses added; five Lean results added;
  - v2.2: attribution pass; Lowther's plateau [2, 3/√2) added as an unnumbered corollary; ORCID added. The proof, inputs and Lean are stated to be unchanged (CHANGELOG l.5–9).
- **Our dates.** C-FINAL was frozen 2026-12-21 21:35Z and relabelled CHECKED at 22:04Z (logs/decisions.md l.165, l.168; memos/proof_status.md l.1).
- **Author's verification statement.** "AI systems generated the proof and verification code under the author's direction … no human mathematical audit or peer review" (.tex l.34). §7 (.tex l.363) names OpenAI ChatGPT ("GPT-6.3 Astra") as the generator of §§2–6, the programs, the certificates, the Lean code and the drafts. It also says "Anthropic Claude (Opus 5.5) checked references, reran the earlier certificates … Those checks concern version 1 only." An "independent AI audit" of v2 found five issues, which were fixed in v2.1 (l.366). Lean: "No claim of a complete Lean proof is made" (l.360).
- **Licence.** "No project-wide license has been selected" (THIRD_PARTY.md l.3). We therefore quote sparingly and copy nothing.

## B. Main theorem (claimed by the author)
- **Theorem 1 (.tex l.45–54; PDF p.1).** With F(t) = sup over n ≥ 1 and real a with ‖a‖₂ = 1 of P(Σaᵢεᵢ > t), they claim:
  - F = 1/8 on [√2, √3);
  - F = 1/16 on [√3, 2);
  - F(2) = 9/256.
- **Corollary (p.2).** F = 9/256 on [2, 3/√2).
- **Events.** Strict wins; "a tie counts as a loss". Losses are used inclusively in the proof.
- **Class.** All finite real lists, zeros and signs allowed. Lean `HP.tail` is defined over `Fin n → ℝ` with energy 1 and a strict `<` (Statement.lean l.50–62).
- **Attaining examples.**
  - 3 equal weights (√2 branch);
  - 4 equal and 7 equal (√3 branch);
  - 8 equal (2 and the plateau);
  - extensions by zeros plus an ℓ¹-small perturbation (l.70).
  - They state: "No claim is made of certificate minimality or a classification of all equality cases" (claims.md l.22).
- **Relation to TARGET.** The upper half of their √2 branch at t = √2 is exactly our TARGET and C-FINAL: same strict comparator, all n, real coefficients, ‖a‖₂ = 1. They treat [√2, √3) as a range, obtained from monotonicity and the 3-equal witness. That is the same equivalence as our C-0002. The Lean target states only the three endpoints (Specification.lean l.14–15).
- **Name and citation.** They write "Problem 1 and Conjecture 6.1 of Hollom and Portier [§6], using the journal numbering" (l.43), citing RSA 67 (2025) no. 1, e70024. literature.md l.8 adds "Problem 1 and Conjecture 6.1 on page 21", "Theorem 1.3 on page 2", read from a Cambridge repository copy. That host is not on our allowed list and was not fetched.
- **Our citation of record.** C-0002 cites arXiv 2306.07811v1, Conjecture 6.2, p. 23 (opened). The journal "Conjecture 6.1" rests on the external review plus the Zenodo PDF p. 2 (literature_todo l.36).
- **Verdict on our notes: no correction needed.** Their journal locator is consistent with ours. It is third-party data, not verification, so our "STILL BLOCKED" grading stays. Their three-endpoint content equals our transcription of arXiv v1 Conj 6.2 (referee_reconciled_v2 l.35).

## C. Method
**Induction.** They choose a counterexample of least length over all three endpoints at once (l.75). Their `HP.jointReduction` is strong induction on list length (Joint.lean l.57–81). This is the same as our induction on nonzero coefficients, because zeros are dropped.

**Region hypotheses.** For k ∈ {2,3,4}, `Region k c` is the following statement. Take a sorted unit list of length > k+1 with S_{k+1} < √k, and suppose all three bounds hold on every strictly shorter list. Then P(X > √k) ≤ c (Joint.lean l.9–13). Lean proves Region 2 ∧ Region 3 ∧ Region 4 ⇒ HP.Conjecture61.

**Black boxes (l.82–87).**
- Keller–Klein, Adv. Math. 407 (2022), Thm 1.2 [arXiv 2006.16834v4]: P(Y > 1) ≤ 1/4.
- Bentkus–Dzindzalieta, Bernoulli 21 (2015) 1231–1237, Thm 1.1: P(Y ≥ z) ≤ Φ̄(z)/(4Φ̄(√2)), rounded to 3.18 Φ̄(z).
- Hollom–Portier, Thm 1.3: inclusive lower bounds, used as the "loss table" (l.226–232).
- Also cited, but proved in the paper: the central bound P(|S| ≤ 1) ≥ (1+8q)^{-1/2} (Lemma 3, a spectral proof after Huang–Klurman–Pohoata, DJS and Kleitman).

**Proof steps.**
- Lemma 2 (stopping with a shifted head; PDF p.3): a shortest violation has S_{k+1} < √k.
- Lemma 4 (p.4): the gap √k − S_k > 0.073.
- Lemma 5 (p.5): append r signs and charge r gains to one inclusive loss, by minimality at √(r−1). This is the "simultaneous" step: √3 uses √2, and 2 uses √3.
- Prop 6 (p.5): for k = 3, 4, S_{k+4} − 2a₁ < √k, by singleton.py (1,029 and 531 nodes).
- §5: Lemma 7 (weighted matching, p.7) and the projection bound, which forces ‖a − u‖² > 1/D from high-row counts on an integer direction d. Lemma 8 (p.8) turns that separation into a bound on |Π cos(Waᵢ)| on a band.
- §6: a box traversal over the coefficients ≥ c (c = 0.160 for k = 2, 0.125 for k = 3, 4), with an interval for the variance of the unmarked tail. Leaves are closed by one of:
  - the spectral test: a 46-harmonic cosine majorant from cos{2,3,4}.txt, evaluated against the characteristic function;
  - conditional head estimates;
  - exclusions (Lemma 2, Lemma 4, Prop 6).
- **Node counts (p.10).** These are the node counts of these traversals (cover.cpp), k = 2, 3, 4 in that order:

  | k | threshold | nodes | roots | polynomials |
  |---|---|---|---|---|
  | 2 | √2 | 83,032 | 40 | 20 |
  | 3 | √3 | 1,711,048 | 65 | 65 |
  | 4 | 2 | 921,206 | 65 | 50 |

  The author claims no open box at 160 bits and at 224 bits.
- Their price U includes C₃ and C₄ for z ≥ √3, 2 (l.89). So as written, **the √2 branch also uses the √3 and 2 bounds on shorter lists**.

**Lean (read, not built).**
- 0 `sorry`; 0 `axiom` declarations in formal/*.lean.
- 74 pinned axiom reports, all [propext, Classical.choice, Quot.sound]: audit 61, expected 6, joint 2, repairs 5.
- Proved: the statement (Specification.target = HP.Conjecture61 by rfl), the lower witnesses, the joint reduction, `threeForOne` (the r = 3 case of Lemma 5) and five local lemmas (Repairs).
- **Assumed:** the three Region hypotheses, which are explicit premises of jointReduction. They contain all the analysis, all three external inputs and the whole computation. Formalization.md l.24 says so itself.

**Step map**

| Ours | Theirs | Relation |
|---|---|---|
| K1 Reduction (9), C-0013 (condition on 2 largest signs; h = √2−a₁−a₂) | row thresholds t_I = T−S_m+2a(I), budget 2^mC (§1) | same idea, general head length; our (E)/(S) cut formulas have no counterpart |
| case split by n = #{i≥3: aᵢ>h} | Lemma 2 at k = 2: S₃ < √2 ⇔ a₃ < h ⇔ **n = 0** for a minimal counterexample | **different idea, independent route**: if correct it makes K4 (n=1), K5 (n=2) and the n ≥ 3 half of K2 redundant; it uses only minimality at √2 and Cauchy–Schwarz |
| K2 Theorem 3, v ≥ 10 | Lemma 3/4 + Gaussian price B (Bentkus–Dzindzalieta) inside the cover | partial counterpart, different idea; theirs needs an external input, ours none |
| K3 (n=0, v ≤ 10) cover, 175,834 nodes | k = 2 traversal, 83,032 nodes | same type (computer cover with ch.-f. certificates), different construction; it is the counterpart of **our weakest link K3→K6** but carries the same kind of risk (author data and a program) |
| K6 conditional ch.-f. certificates (233 regions) | spectral test: cosine majorants, Lemma 8 lattice-separation band bound | same family, different details (period PT, 46 harmonics, projection-separation) |
| peeling and mixture certificates, LP (C-0019/20/31) | Lemma 5 append, Lemma 7 matching, Prop 6 | different; no direct counterpart |
| induction on nonzero coefficients | joint induction on length over 3 endpoints | same at √2; theirs couples the endpoints |

External dependencies: ours none (inductive variant). Theirs: Keller–Klein Thm 1.2, Bentkus–Dzindzalieta Thm 1.1, Hollom–Portier Thm 1.3, plus their C++/Python/Arb programs.

## D. Our results not in theirs
Every one of our results whose conclusion is "P(X > √2) ≤ 1/8 on a region" follows **trivially** from their Theorem 1 if it is correct. That is true of the following: C-FINAL; C-0062 (Theorem 3); C-0052 and C-0049 families (K1,K2,1^k) and (K1,K2,K3,1^k); C-0050 lattice-unimodal (P9–P11); C-0061 T2; C-0048 P1–P7; C-0065–68. None of these appears in their paper. What their theorem does **not** give:

**Proof structure**
- No computer cover outside n = 0, and no external input (C-FINAL's inductive variant).
- Theorem 3 (C-0062) as a stand-alone non-computer region theorem (n ≥ 3 or v ≥ 10).

**Closed-slab and inclusive bounds**
- T4 (C-0053/54): the closed-slab constant 75263587/10⁸ and the **inclusive** bound P(Y ≥ √2) < 1/8 for a_max ≤ 1/4. Not implied, because their result is strict only and the inclusive version is false in general.
- C-0063 (inclusive, a_max ≤ 1/√15) and C-0042/43 (strict inequality "<" and the inclusive variant). Not implied.

**Equality and exact values**
- The equality criteria: C-0008, C-0012, C-0040, C-0052's "iff".
- The exact values: C-0058, e.g. 7/64 for (11,11;11,5⁴) and 103/1024 for (4,4;4,1⁹).
- Conjecture C-0057 ("equality iff empty central interval"). They disclaim any classification.

**Obstructions**
- C-0015 (one-step), C-0022 (two-step), C-0028 and C-0033, C-0047 (fake laws), C-0059 (narrow, CHECKED), C-0060 (broad, REFUTED). These are not in theirs. Their obstruction.md is the analogue at √3 and 2 only.

**LP and duality**
- C-0019/20/21/31/32/44/46. Not in theirs.

**Endpoint conventions**
- The inclusive counterexample (1,1) → 1/4 (TARGET l.4) is not stated by them. They cite Pinelis for inclusive tails (l.72) and treat ties as losses throughout.

**Exact data**
- C-0001 (all real n ≤ 11), C-0010 (n ≤ 8), C-0007 (equal weights to 3000), C-0009/16/17/56 (integer searches), C-0064 (306M vectors).
- They use no search as a premise (claims.md l.22). The only search reported is a v1 random search (l.363).

**Theirs, not ours**
- The √3 (1/16) and 2 (9/256) branches, the plateau [2, 3/√2), and the 7-equal equality case at √3.
- The perturbation argument for extremiser families.
- Lemma 2 (a minimal counterexample has n = 0) and Lemma 3 (P(|S| ≤ 1) ≥ (1+8q)^{-1/2}).
- The gap .073, the append lemma, weighted matching and the lattice-separation cosine bound.
- Lean: the statement, the reduction and threeForOne.
- Non-sign-law obstructions at √3 and 2.
- Literature not in our notes: Lowther blog (Conj 5, 7, Lemma 6), Huang–Klurman–Pohoata, Kleitman, Dzindzalieta–Juškevičius–Šileikis, Fang–Huang, Koegler, Henry, Javanmard–Mirrokni–Woodruff, Rudelson–Vershynin.

## E. Cross-checks (exact; own checker src/referee_competing_xcheck.py)
Checker: sha256 c1d914c4…, output sha256 1f8fc628…, logs/runs.jsonl at 22:18Z and 22:19Z.
- **Their witnesses: all agree.**
  - 3 equal at √2: 1/8.
  - 4 equal at √3: 1/16. 7 equal at √3: 8/128 (l.70).
  - 8 equal at 2: 9/256. 8 equal at 3/√2: 1/256, so the 8 one-minus rows tie (l.62).
  - 11 equal: 67/2048 at both √3 and 2 (obstruction.md l.27).
  - Equal weights n ≤ 200: max 1/16 at √3 (equality only at n = 4, 7) and 9/256 at 2 (equality only at n = 8). Neither bound is exceeded.
- **Our exact values: all ≤ 1/8, as their theorem requires.** Values recomputed: C-0058 and the C-FINAL witnesses; 1/8 for (15,15,5,2), (313,217,104,32,32) and (160,158,18,1¹⁵).
- **Literature: agreement, no contradiction.**
  - Barritz figures (l.91; literature.md l.15–18) match our Zenodo 23287043 reading (referee_reconciled_v2 row 32): 23/200, 43/400 → 1597/12800, 6/25 → 31/250, 41/100, 2/5, a₈ ≥ 3/10 → 31999/256000.
  - Keller–Klein Problem 9.1 and Thm 1.2 match literature_todo l.8–13.
  - Pinelis SPL 99 (2015) 131–134 matches l.19.
  - The 2509.02410v3 comment agrees.
  - Their Barritz identifier is the Hexagon id, not arXiv (see FLAG).
- **No contradiction found.** Not compared: their Lemma 2 against our data (no counterexample exists to test it on); the Bentkus–Dzindzalieta wording (our 1307.3451v2 notes were not reopened).

## F. What to do (facts)
- **Cite it.** Cite it as an unrefereed, AI-generated preprint: Nichols, v2.2, 20 Dec 2026, GitHub MostlySubsonic/strict-rademacher-tails, commit 04380feb, also posted as hexagon:2612.05340v1. **Not** as arXiv 2612.05340. It claims our TARGET as the first of three branches. It was committed about 14 h before our C-FINAL freeze (07:45Z against 21:35Z on 21 Dec). Nothing in the material read cites our work, and nothing of ours cites theirs.
- **If their proof is correct.** C-FINAL's statement becomes known, and all our region results (Theorem 3, T2, P++, families) become special cases. These would remain independent contributions:
  - a proof with no external inputs;
  - Theorem 3's non-computer coverage;
  - T4's quantitative closed-slab constant and its inclusive bound (C-0053/54, C-0063);
  - the equality criteria and exact values, and conjecture C-0057;
  - the obstructions and the LP/duality analysis;
  - the exact datasets.
- **If their proof fails.** Nothing of ours is affected.
- **Cheapest useful check: their Lemma 2 at k = 2.** It is about 15 lines and claims that a minimal counterexample has n = 0. A blind referee of ours could test it from the statement. If it holds, our case analysis collapses to n = 0 (K3 + K6, plus K2 for v ≥ 10), and the K4/K5 audits are no longer load-bearing.
