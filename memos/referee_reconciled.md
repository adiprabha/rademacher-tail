# Referee reconciliation, Phase 5 Task 0 (2026-12-21, fetches 17:29–17:41Z)

Inputs: memos/referee.md (ours, Phase 1), memos/referee_external.md (external, treated as data). Downloads are in the session scratchpad `dl/` and `dl2/`. sha256: K1 2006.16834v4 bf7b852f…914e986; B1 1307.3451v2 a31a2896…ba03c; P1 1204.1761v1 a1fb3200…87317; P2 1007.2137v3 23e1f659…5fc; M1 1404.7657v1 5c29dd39…11e3; Barritz Zenodo PDF 1cb65af8…f7ac11 (md5 8f1cb926…edbb matches the Zenodo API checksum). Pages are printed pages; for K1 the PDF page equals the printed page.

## 0. Prop 4.2 / Lemma 3.2 / B1 transcription: no discrepancy that changes a formula

- **K1 Prop 4.2, p. 14 (35), definitions p. 15. The external transcription matches exactly.** Hypotheses: a1 ≥ … ≥ an > 0, Var X = 1, T > 0, q ∈ [0,1], x ∈ ℝ. Conclusion: Pr[Z<x] − Pr[X<x] ≤ ∫₀^q |k|g(Tu)du + ∫_q^1 |k|h(Tu)du + ∫₀^q k·exp(−(Tu)²/2)du + ∫₀^x φ(u)du.
  - k = (1−u)sin(πu−Tux)/sin(πu) − sin(Tux)/π.
  - g(v) = e^{−v²/2} − cos(a1 v)^{1/a1²} if a1v ≤ π/2, and e^{−v²/2}+1 otherwise.
  - h(v) = e^{−v²/2} if a1v ≤ θ; (−cos(a1v))^{1/a1²} if θ ≤ a1v ≤ π; 1 otherwise.
  - θ = 1.778 ± 10⁻⁴ is the root of e^{−y²/2}+cos y on [0,π].
  - The LHS is strict (Pr[X<x]), so the complement P(X ≥ x) ≤ 1 − Φ(x) + R is **inclusive**.
  - **Three cautions for the implementers. None is a transcription error.**
    1. The third integral is signed and runs over [0,q] only. The fourth term equals Φ(x) − ½ ≈ 0.42 at √2. The bound is useful only because the third integral nearly cancels it. Barritz p. 12 writes the result as P(X ≥ x) ≤ ½ + S1 + S2 + S3.
    2. R depends on a1 itself, not on a bound for it. To cover all vectors with a_max ≤ M you need R nondecreasing in a1. K1 B.1 p. 36 asserts this without proof ("otherwise, the lower bound only gets better"). Barritz p. 12 gives a proof. I rederived it independently: log cos(y)/y² decreases on (0,π/2), log(−cos y)/y² increases on (π/2,π), and h is continuous at a1v = θ and at a1v = π. This rederivation is PROPOSED.
    3. θ is given only to ±10⁻⁴. The g/h branch switch at a1v = θ must be enclosed.
- **K1 Lemma 3.2, p. 8 (17)–(18): matches.** X is symmetric with Var X = 1 (equality, not ≤). Grid: 0 = c₀ ≤ … ≤ cₙ = 1 = d₀ ≤ … ≤ d_m ≤ d_{m+1} = ∞.
  - (17): Σ_{i<n}(1−c_i²)P[X∈⟨c_i,c_{i+1}⟩] ≥ Σ_{i=1}^m (d_i²−d_{i−1}²)P[X ≥ d_i]. The right-hand events are **inclusive**.
  - (18): the same left side ≥ Σ_{i=1}^m (d_i²−1)P[X∈⟨d_i,d_{i+1}⟩].
  - The brackets are the half-atom brackets of (6), p. 5. The proof is in A.5, p. 35, (79)–(83).
  - My exact-rational random test found 0 violations in 3846 symmetric laws; (17) is attained with equality (src/referee_lemcheck.py, run output sha256 ff63bbc7…).
- **B1, arXiv 1307.3451v2 (Bernoulli 21(2) 1231–1237): matches in substance. Two precision points.**
  1. Lemma 2.1 (p. 3) is stated with exponent **s > 0** (the external writes p) and 0 ≤ a ≤ b, for **any** random variable Y. (2.3): a^s P{|Y| ≥ a} + (b^s − a^s)P{|Y| ≥ b} ≤ E|Y|^s. (2.4): for symmetric Y, a^s P{Y ≥ a} + (b^s − a^s)P{Y ≥ b} ≤ E|Y|^s/2. Both are inclusive.
  2. The p. 3 sum, P{S_n ≥ 1}+P{S_n ≥ √2}+P{S_n ≥ √3}+⋯ ≤ 1/2, is printed **for the Rademacher sum S_n** (Σa_i² ≤ 1), as an unproved "for example". **It is not printed for a general symmetric unit-variance Y**, which is how Task 2 states it. The general version is true: Σ_k 1{|Y| ≥ √k} = ⌊Y²⌋ ≤ Y², then take expectations and use symmetry. It is inclusive (≥) and needs only E Y² ≤ 1. That derivation is my own and is PROPOSED.

## 1. Factual disagreements between the two passes

| # | item | ours (Phase 1) | external | verified today | verdict |
|---|---|---|---|---|---|
| D1 | citation of record | arXiv v1 Conj 6.2 p. 23 verified; journal "Conj 6.1 p. 21" not read | journal Conj 6.1 p. 21 read, text identical to v1 | Wiley still 403 (17:32Z, logged) | journal text per external review, not opened by us |
| D2 | is Barritz Thm 4.1 conditional? | lumped "6-support chamber" with the conditional results | 4.1, 5.1, 5.2, 8.1 elementary; 2.1, 2.2, §10 conditional; 9.1 computational | Zenodo PDF p. 1 abstract ("elementary atom-preserving alternatives … six-support classification"), pp. 2–3, 5, 13 | **external correct**; ours imprecise |
| D3 | Barritz copy read | Zenodo PDF | Hexagon-served PDF, not byte-verified | Zenodo PDF sha256 1cb65af8…, the same as Phase 1; every external §5.2 locator checked | external §5.2 page refs correct for the Zenodo copy |
| D4 | Bentkus–Dzindzalieta | known only second-hand (projecteuclid blocked) | read the arXiv reprint | arXiv 1307.3451v2 opened | external correct, with the 2 caveats in §0 |
| D5 | Pinelis P1 example size | "n = 10" | "11 nonzero terms" | P1 p. 3 (3), (7): 10 copies plus t, so 11 nonzero | both correct |
| D6 | Berry–Esseen constant | C-0006 uses Tyurin 0.5606 → 0.0826 | K1 p. 14 C ≤ 0.56; K2 C ≤ 0.5583 → ρ ≤ 0.083 | K1 p. 14 "C ≤ 0.56, obtained in [40]" verified. K2 not reachable (sciencedirect 403). 0.5583 is also stated second-hand in M1 p. 6 ("as announced in [28]") | 0.56 verified via K1 (→ 0.08277). 0.5583 rests on the external review plus a secondary citation in M1 (→ 0.08302) |
| D7 | A.6 status | "exception case needs a tweak, not audited" | lists 9 types; "the appendix changes the prefix flip" | K1 p. 36 verified | **external slightly overstates**: A.6 is a proof sketch ("one can track the proofs"), the A<B<−A fix is only suggested ("This can be fixed by tweaking"), and the paper uses non-half types **only** through Lemma 3.7 with open intervals. Mixed types: only (27), p. 11 |
| D8 | rademacher-prod | blocked | README inspected, trees not | still 403 (17:32Z) | external only |
| D9 | P1 journal ref (SPL 99 (2015)) | not stated | stated | not visible in the v1 PDF or abs page | UNVERIFIED |
| D10 | (1.5) attribution | — | Z1 Dzindzalieta 2014 | P2 p. 3 attributes P(S_n ≥ x) ≤ 1/4+(1/8)(1−√(2−2/x²)) on (1,√2] to Bentkus–Dzindzalieta [11]. K1 p. 2 credits Dzindzalieta | attribution ambiguous; formula consistent |

No disagreement found on constants, the strict-F definitions, Problem 9.1 (K1 p. 28, F = 1/4 on [1,√2), half-open), Thm 3.1 (14)–(15) (p. 7), bracket (6) (p. 5), Theorem 1.3 (4) open intervals (p. 3), Lemmas 3.6/3.7 (22)/(24) (p. 10), or (27) (p. 11).

## 2. Sources the external pass opened that ours had not; status today

- **H2 Wiley (Conj 6.1 p. 21):** NOT opened by us (403, logged). The citation of record is **Hollom–Portier, Random Structures & Algorithms 67(1), e70024, doi 10.1002/rsa.70024, Conjecture 6.1, p. 21. Its text is per the external review; we have not opened it.** The version we verified is arXiv 2306.07811v1 Conjecture 6.2, p. 23. Barritz p. 2 independently calls it "Conjecture 6.1".
- **B1:** opened and verified; see §0.
  - Thm 1.1 (1.1), p. 1: P{S_n ≥ x} ≤ c*·P{η ≥ x} for all x, Σa² ≤ 1, c* = (4P{η ≥ √2})⁻¹ ≈ 3.178. It is inclusive.
  - Equality at x = √2 for (ε1+ε2)/√2: p. 2.
  - (2.6)–(2.7), p. 3: |P{S_n ≥ x} − I(x)| ≤ c_L τ with c_L ≤ 0.56.
- **P1:** verified pp. 1–5. M(x) = sup P(a·ε ≥ x) is inclusive. Φ denotes the Gaussian tail. (1): M ≥ Φ. p. 2: M = M= = 1/2 on (0,1]. Prop 1 (7): n = 10, x = √(37/5), t = √(5/37). (8): i.i.d. Berry–Esseen with C = 0.4748 and threshold 50640. p. 4 (12): (n+1)/2^{n+1}, which is 11/2048 at n = 10.
- **P2:** verified.
  - Thm 1.1 (1.7)–(1.8), p. 4: P(S_n ≥ x) ≤ I(x) + Cφ(x)/(9+x²) < I(x)(1+C/x) for x > 0, C = 5√(2πe)P(|Z|<1) = 14.10.
  - Cor 1.4, p. 5: the same bound for self-normalized V_n under orthant symmetry.
  - (1.3), p. 2: the c3 = 2e³/9 bound.
  - At √2 the bound is ≈ 0.2668, which is useless for T.
- **Keller–Klein endpoint audit:** see §0 and D7. The external transcription of Thm 3.1, (6), A.6 and (27) is correct, with the D7 qualification.
- **M1 Thm 1.3, p. 5: verified.** For Bin(n,½), G normal with mean n/2 and sd τ = σ = √n/2, d = ‖F−G‖∞:
  - d = Φ(1/(2τ)) − ½ for odd n, and ½·f(n/2) = 2^{−n−1}·C(n,n/2) for even n;
  - d < 1/(σ√(8π)) = **1/√(2πn)**;
  - |F(s)−G(s)| < d for s ≠ ⌊n/2⌋, and |F(s−)−G(s−)| < d for s ≠ ⌈n/2⌉, so the bound holds for every s and for left limits;
  - the "except" proviso is for N = 2 only (hypergeometric), so it does not apply to the binomial.
  - It covers equal weights only. For (K1,K2,1^k), apply it to each of the 4 shifted binomial tails.
  - k = 75 gives I(√2)+1/√(150π) = 0.1247155 < 1/8.

Full source list (URL, page, theorem, access date): memos/literature_todo.md.
