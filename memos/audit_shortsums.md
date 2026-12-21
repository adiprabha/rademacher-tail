# Audit E: short sums (P1 = C-0005, P2 = minimality lemma, P3 = C-0008)

Auditor E, Phase 3. Step 1 written after reading only TARGET.md and CLAUDE.md. I opened the authors' memos only after this section was written.

## Rederivation from statement alone

Setup. Σa_i² = 1, a₁ := max|a_i| > 0 (WLOG a₁ ≥ 0 by sign symmetry), R = Σ_{i≥2} a_iε_i, σ² = 1 − a₁². R is symmetric and independent of ε₁. So Pr(S>√2) = ½Pr(R>√2−a₁) + ½Pr(R>√2+a₁). Both thresholds are ≥ 0 because a₁ ≤ 1 < √2, so each term is ½Pr(|R|>·). That gives the one-step reduction Pr = ¼(G1+G2), where G1 = Pr(|R|>√2−a₁) and G2 = Pr(|R|>√2+a₁). Also G2 ≤ G1, since √2+a₁ ≥ √2−a₁.

**P1.** Assume Σ|a_i| ≤ √2+2a₁.
(i) G2 = 0. We have |R| ≤ Σ_{i≥2}|a_i| = Σ|a_i| − a₁ ≤ √2+a₁, and the event in G2 is strict (|R| > √2+a₁). So G2 = 0, including when the hypothesis holds with equality.
(ii) G1 ≤ ½. (√2−a₁)² − σ² = 2a₁² − 2√2a₁ + 1 = (√2a₁−1)² ≥ 0, and √2−a₁ > 0, so √2−a₁ ≥ σ. If σ > 0, X = R/σ is a unit-variance Rademacher sum. Then G1 ≤ Pr(|R|>σ) = 1 − Pr(|X|≤1) ≤ ½ by Tomaszewski (inclusive form). If σ = 0, then R ≡ 0 and G1 = Pr(0 > √2−a₁) = 0.
So Pr(S>√2) ≤ ¼(½+0) = 1/8. The hypothesis is used only to get G2 = 0, while G1 ≤ ½ holds for every vector. Status: CONDITIONAL on Tomaszewski (Keller–Klein).
Corollary. Let n be the number of coordinates, zeros included, and t = a₁. Then t² ≥ 1/n, and by Cauchy–Schwarz Σ_{i≥2}|a_i| ≤ √((n−1)(1−t²)). So Σ|a_i| − 2t ≤ f(t) := √((n−1)(1−t²)) − t. f decreases on [1/√n, 1], so its maximum is f(1/√n) = (n−2)/√n, attained by the flat vector. The hypothesis is automatic iff (n−2)/√n ≤ √2 ⇔ n²−6n+4 ≤ 0 ⇔ n ≤ 3+√5 ≈ 5.236. So **the largest such n is 5**: n = 5 gives 3/√5 ≈ 1.342 < √2, and n = 6 gives 4/√6 ≈ 1.633 > √2 at the flat vector. The corollary "every n ≤ 5" is right and sharp for this method. The target itself still holds for the flat n = 6 vector: 7/64.

**P2.** (a) "G1 ≤ ¼ alone implies the target": correct, because G2 ≤ G1 gives G1+G2 ≤ 2G1 ≤ ½, so Pr ≤ 1/8.
(b) Smallest counterexample has a₁ < 2√2/3. Suppose a₁ ≥ 2√2/3. Then (√2−a₁)² − 2σ² = 3a₁² − 2√2a₁ = a₁(3a₁−2√2) ≥ 0, so √2−a₁ ≥ √2σ. If σ = 0, G1 = 0. Otherwise R/σ is a unit vector with strictly fewer nonzero coordinates (a₁ ≠ 0). By minimality and symmetry, G1 ≤ Pr(|R/σ| > √2) = 2Pr(R/σ > √2) ≤ 2·(1/8) = ¼. Then (a) gives the contradiction. The bound is strict: a₁ = 2√2/3 itself is excluded. A minimal counterexample exists by well-ordering if any counterexample exists. Status: CHECKED (elementary; uses only the one-step reduction).

**P3.** Weights (a, a, 1^m), T = sum of m signs (T ≡ m mod 2, |T| ≤ m), Σw² = 2a²+m, u := √(4a²+2m). A hit means y > u. Split on the two big signs:
- (+,+): y = 2a+T. For y > 0 the condition y² > u² ⇔ T(T+4a) > 2m. If T ≥ 1: T(T+4a) ≥ 4a+1 > 2m whenever m ≤ 2a. T = 0 fails. If −2a < T < 0, then T(T+4a) < 0, so it fails. For T ≤ −2a, y ≤ 0, so it fails.
- (+,−) and (−,+): y = T ≤ m, and m² ≤ 4a² < u² when m ≤ 2a, so there is no hit.
- (−,−): y = T−2a ≤ m−2a ≤ 0, so there is no hit.
So for 0 ≤ m ≤ 2a the hits are exactly {(+,+), T ≥ 1}, and the fraction is ¼·Pr(T ≥ 1).
- m odd: Pr(T≥1) = ½, so the fraction is **exactly 1/8**. The hit count is 2^m/2 = 2^{m+2}/8, as claimed.
- m even ≥ 2: Pr(T≥1) = ½(1 − C(m,m/2)2^{−m}) < ½, so the fraction is **< 1/8**.
- m = 0: the fraction is 0.
For m = 2a+1: u² = 4a²+4a+2 = (2a+1)²+1.
- (+,+): T = 1 gives 4a+1 > 4a+2, which is false. T ≥ 3 gives a hit.
- Mixed: T² ≤ (2a+1)² < u², so there is no hit.
- (−,−): T ≤ 2a+1 gives y ≤ 1, so there is no hit.
So the fraction is ¼Pr(T≥3) < 1/8. The claim that m = 2a+1 fails is CONFIRMED.
General m > 2a: the fraction is ¼[Pr(T>u−2a) + 2Pr(T>u) + Pr(T>u+2a)]. Here u−2a > 1, so the first term loses Pr(0<T≤u−2a) relative to ½. I have **no proof for all m > 2a** that the fraction stays < 1/8, because that is the target restricted to this family. It is checked exactly in the run below.

## Source check (Keller–Klein)
I fetched https://arxiv.org/abs/2006.16834 and the v4 PDF on 2026-12-21 at about 05:40Z. Read-only; no fetch was blocked. On **p. 2 of v4** ("Proof of Tomaszewski's Conjecture on Randomly Signed Sums", N. Keller and O. Klein, 3 Aug 2021), Theorem 1.2 reads: "Let X = Σ a_i x_i, where Σ a_i² = 1 and {x_i} are independent and uniformly distributed in {−1,1}. Then Pr[|X| ≤ 1] ≥ 1/2." Both inequalities are **inclusive**, which is exactly the form P1(ii) uses. The same page also gives Pr[X>t] ≤ 1/4 for all t ≥ 1. I did not read their proof, so C-0005 still depends on Thm 1.2 being correct.

## Exact cross-check (src/audit_short.py, sha256 36938f4d…e59f7)
`python3 -m src.runlog --range "P1: entries<=7 len<=7; n<=5: entries<=12 len<=5; P3: a<=50 m<=2a+3 (poly+binom), a<=20 m<=400 (binom)" -- python3 -m src.audit_short`. Logged at 2026-12-21T05:42:30Z in logs/runs.jsonl; wall time 5.7 s; exit 0; output sha256 4c093af0…0570.
- **P1:** 2648 lists satisfy the hypothesis exactly. In every one, G2 = 0, G1 ≤ ½, the fraction equals (G1+G2)/4 exactly, and the fraction is ≤ 1/8. The maximum, 1/8, occurs at (7,7,7). There were 0 violations.
- **Corollary:** all 6187 lists with length ≤ 5 and entries ≤ 12 satisfy the hypothesis, and none exceeds 1/8; 1709 equal 1/8 exactly. For n = 6, the flat list (1^6) fails the hypothesis and has fraction 7/64.
- **P3:** for a ≤ 50 and 0 ≤ m ≤ 2a+3, the binomial case split matches poly.hit_counts exactly (0 mismatches). The fraction equals 1/8 **iff m is odd and m ≤ 2a**, with no exceptions. In the extended range a ≤ 20, 2a+1 ≤ m ≤ 400, the fraction is never ≥ 1/8; the maximum is 0.11389, at (20,20,1^80).

## Comparison with authors (opened after the rederivation: memos/probability.md sha256 b87a8a65…, memos/constructions.md sha256 d288d579…)
- **P1 (probability.md items 1–3 and proofs 1–3): CONFIRMED.** Every step reproduces, including σ = 0 and the strict G2 = 0. For n ≤ 5 they bound the two terms separately: ‖a‖₁ ≤ √n and a_max ≥ 1/√n give √n − 2/√n = (n−2)/√n. That is the same bound I derived. They do not say that n = 5 is the largest n for which this works, and that n = 6 fails at the flat vector; I add it. Their source note says they read only the abstract, which is accurate. I confirmed the theorem number (1.2), page 2 and the inclusive convention.
- **P2 (probability.md item 4 and proof 4): CONFIRMED.** Same identity, 3a² ≥ 2√2a. They induct on n. That works because R/σ has n−1 coordinates and zeros are allowed. Their unstated σ = 0 case is trivial, since then G1 = 0. Their Chebyshev aside (target for a_max ≥ (4/5)^{1/4}) is outside the P1–P3 scope. I checked only its algebra: σ²[(√2−a)^{-2} + (√2+a)^{-2}] = 2(1−a²)(2+a²)/(2−a²)²; I did not re-verify ≤ ½ ⇔ 5a⁴ ≥ 4.
- **P3 (constructions.md claim 4): CONFIRMED for odd m ≤ 2a.** Every case in their sketch reproduces. **Gap, not an error:** they support "m = 2a+1 fails" with only one instance, (60,60,1^121). My proof above covers every a: the fraction is ¼Pr(T≥3). They do not treat even m. I proved it: < 1/8 for even m ≥ 2 with m ≤ 2a, and 0 for m = 0. First step of their argument I cannot reproduce: **none**.

## Verdicts
- **C-0005 (P1):** derivation CHECKED, conditional on Keller–Klein Thm 1.2 (arXiv 2006.16834v4, p. 2, inclusive form). Status → CONDITIONAL (Tomaszewski). The n ≤ 5 corollary is CHECKED and sharp: n = 5 is the largest n for which the hypothesis is automatic.
- **P2 lemma (minimal counterexample has a_max < 2√2/3; G1 ≤ ¼ ⇒ target):** CHECKED.
- **C-0008 (P3):** CHECKED. Suggested sharpened statement: "for 0 ≤ m ≤ 2a, the fraction is 1/8 iff m is odd". m = 2a+1 is proved < 1/8. For m > 2a the fraction is < 1/8 only EXACT-FINITE (a ≤ 50, m ≤ 2a+3; and a ≤ 20, m ≤ 400), with no proof for all m.
- **Worst example:** (a,a,1^m) with m odd and ≤ 2a, plus (7,7,7). These are exact zero-slack equality cases, so any proof of P1-type bounds must be tight there.
- **Falsification test:** extend the P3 binomial scan to a ≤ 200 and m ≤ 4000. Any fraction ≥ 1/8 with m > 2a would be a new equality case or a counterexample.
