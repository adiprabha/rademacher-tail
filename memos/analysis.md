# Analysis memo — diffuse / near-lattice regime (Phase 1, blind)

Author: analysis worker. Hints not seen (HINTS_STATUS.md: released: false). Nothing here is CHECKED.

## Definitions
a ∈ R^n, Σa_i² = 1, ε_i iid uniform ±1, S = Σa_iε_i. a_1 := max|a_i| (largest step).
L3 := Σ|a_i|³ ≤ a_1, s4 := Σa_i⁴ ≤ a_1², s6 := Σa_i⁶ ≤ a_1⁴ (since Σa_i² = 1).
Φ̄(t) = P(Z > t), Z ~ N(0,1). Slack σ* := 1/8 − Φ̄(√2). He_m = Hermite (probabilists'), φ = normal density.

## Precise claims
- A1 [EXACT-FINITE, rational enclosure]: Φ̄(√2) ∈ [0.078649603525, 0.078649603525] (both ends to 12 d.p.), so σ* ≥ 0.046350396475.
- A2 [EXACT-FINITE, rational enclosure]: M4 := sup|He3·φ| ≤ 0.55058784, M6 := sup|He5·φ| ≤ 2.30710593.
- **T1 [CONDITIONAL on Tyurin, arXiv:0912.0726, Theorem 7]:** if L3 ≤ 413/5000 = 0.0826 (in particular if **a_1 ≤ 0.0826**), then P(S > √2) ≤ 1/8. Holds for every n, with zeros, repeated values and atoms.
- **T2 [unconditional proof by the author, not yet CHECKED]:** if a_1 ≤ 283/50000 = 0.00566 (more precisely, if M4·s4/(12h⁴) + M6·s6/(45h⁶) ≤ 0.007106 with h = 3/25), then P(S > √2) ≤ 1/8.
- T3 [CONDITIONAL on Shevtsova, arXiv:1111.6554, Cor. 1, C0 = 0.4748, iid]: for equal weights, P_n ≤ Φ̄(√2) + 0.4748/√n ≤ 1/8 for n ≥ 105 (exact integer check). Together with D1 this covers all equal-weight vectors, conditionally.
- D1 [EXACT-FINITE]: for a = (1,…,1)/√n and 1 ≤ n ≤ 3000, P_n ≤ 1/8, with equality only at n = 3. max_{n≥4} P_n = 29/256 = 0.113281 (n = 11).

## Proofs
**A1/A2** (`src/ana_diffuse.py`). π comes from Machin's formula with alternating-series brackets. erf comes from its alternating Taylor series, whose terms decrease because x² < number of terms, so consecutive partial sums bracket it. exp comes from Taylor plus a Lagrange remainder; √ from isqrt with outward rounding. For A2, g = He_mφ has g′ = −He_{m+1}φ and g → 0 at ±∞, so sup|g| is reached at a root of He_{m+1}. The roots in y = x² are bracketed by sign changes and bisection, and g is bounded on each bracket by interval arithmetic. All comparisons use Fractions.

**T1.** Tyurin, Thm 7: sup_x |P(S_n ≤ x) − Φ(x)| ≤ 0.5606·ε_n, where ε_n = Σβ_j/σ³ (sum of third absolute moments over σ³) for independent centred summands. With X_i = a_iε_i: σ = 1 and ε_n = L3. Hence P(S > √2) = 1 − P(S ≤ √2) ≤ Φ̄(√2) + 0.5606·L3. The exact check Φ̄_hi(√2) + 0.5606·(413/5000) ≤ 1/8 passed.
Error budget: the only error is 0.5606·L3 ≤ 0.5606·a_1. It uses all of σ* at L3 = 0.082680. (The 0.5600 constant attributed to Shevtsova 2010 would give 0.0827. I could not read that source, so I do not use it.)

**T2 (Lindeberg, 6th order, Gaussian-cdf smoothing).** Set f(x) = Φ((x−c)/h), with c = √2 − kh, h = 3/25, k = 13/10. f is increasing, so f(√2)·1{S>√2} ≤ f(S), which gives P(S>√2) ≤ E f(S)/Φ(k).
Take G = Σa_iZ_i ~ N(0,1) and swap the summands one at a time, W_i = Σ_{j<i}a_jZ_j + Σ_{j>i}a_jε_j. In the 6th-order Taylor expansion of f around W_i, the moments of order 1, 2, 3 and 5 of ε and Z agree. The 4th moments differ (1 vs 3), which contributes −a_i⁴E f⁗(W_i)/12. The remainder is at most sup|f⁽⁶⁾|·a_i⁶(1+15)/720. Since sup|f⁽ᵐ⁾| = h^{−m}·sup|He_{m−1}φ|,
|E f(S) − E f(G)| ≤ M4·s4/(12h⁴) + M6·s6/(45h⁶) ≤ M4·a_1²/(12h⁴) + M6·a_1⁴/(45h⁶).
Also E f(G) = P(G − hZ′ > c) = Φ̄(c/√(1+h²)) ≤ 0.105786623, and Φ(k) ≥ 0.903199515.
Error budget (out of σ* = 0.046350): the smoothing loss, which does not depend on a_1, uses 0.038475. The Lindeberg term, of order a_1²/h⁴, uses 0.007868 at a_1 = 283/50000. The final bound is 0.124992014 ≤ 1/8 (exact).
Bottleneck: the smoothing width h has to be ≲ 0.12 to keep the smoothing loss below σ*, and every remaining error then scales like (a_1/h)^4 or worse. So this route cannot give a δ much above 10⁻². A characteristic-function proof with explicit Esseen/Prawitz smoothing is needed to reach δ ≈ 0.08 without relying on a citation.

## Sources read
- Tyurin, "New estimates of the convergence rate in the Lyapunov theorem", arXiv:0912.0726v1. Fetched 2026-12-21, PDF sha256 24579581…db485. Theorem 7, p.6 (constant 0.5606, non-iid); definitions are on p.1, eq. (1). I read the statement, not the proof.
- Shevtsova, "On the absolute constants in the Berry–Esseen type inequalities for identically distributed summands", arXiv:1111.6554. Fetched 2026-12-21, PDF sha256 3530d84e…d071d048. Theorems 1–2 and Corollary 1, p.3 (C0 = 0.4748, iid only).
- Blocked: link.springer.com, which is where doi:10.1134/S1064562410060062 (Shevtsova 2010, 0.5600) resolves. Logged in logs/blocked.md.

## Worst example (near-lattice)
- Equal weights at n = 146: a_1 = 0.08276, just outside T1. P_146 − Φ̄(√2) = +0.000958 [EXACT-FINITE count; float display].
- Over n ≤ 3000, max √n·(P_n − Φ̄(√2)) = 0.1454 (at n = 2963) [NUMERICAL display of exact counts]. This is about φ(√2) = 0.1468, the size of the lattice jump at √2. So at this point the true one-sided error for lattice vectors is about 0.147·a_1, against 0.5606·a_1 from Berry–Esseen.
- The diffuse regime is not where the target is tight. The only equality case found, (1,1,1)/√3, has a_1 = 0.577.

## Outside the threshold, and the first missing implication
Not covered: every a with L3 > 0.0826, or a_1 > 0.0826 for the a_1 form (the large-step regime).
Two-scale extension [CONDITIONAL on T1 + NUMERICAL]: condition on ε_1 and apply Berry–Esseen to the rest, which has s = √(1−a_1²). This gives P(S>√2) ≤ m1(a_1) + 0.5606·a_2/s, where m1(a) = ½[Φ̄((√2−a)/s) + Φ̄((√2+a)/s)]. Numerically max_a m1 = 0.0803 (at a ≈ 0.65), so for example a_1 ≤ 0.7 and a_2 ≤ 0.057 would be enough.
**First missing implication:** a certified, interval-arithmetic bound m_k(a_1..a_k) + 0.5606·a_{k+1}/s_k ≤ 1/8 over the k-atom parameter region, where m_k = E Φ̄((√2 − Σ_{i≤k}a_iε_i)/s_k). This has to fail near (1,1,1,0,…)/√3: there s_3 → 0 and m_3 → 1/8, so no slack is left. A separate local stability lemma is needed around the extremiser, plus a direct argument when s_k is small.

## Falsification test
Find any a with a_1 ≤ 0.0826 and P(S>√2) > 1/8 (exact integer counts after scaling). Targeted family: equal or near-equal weights with √(2n) just below a lattice point, plus perturbations of (1,…,1,t,…,t). D1 already rules this out for equal weights with n ≤ 3000.

## Next step
1. A reviewer rederives T2, and checks that Tyurin's Thm 7 hypotheses (third moments, no lattice exclusion) apply to T1.
2. Replace T1's citation with a self-contained Esseen/Prawitz characteristic-function proof, using log cos x ≤ −x²/2 for |x| < π/2 and recording the constants. Using the lattice-aware 0.147·a_1 heuristic, the target is δ ≈ 0.3 [CONJECTURAL].
3. Certify the bound on m1 over a ∈ [0, 0.7] with intervals.

Run log: `python3 -m src.runlog … -- python3 -m src.ana_diffuse 3000`, output sha256 5a6c8000bffcf4bda6437516ab9fdca3c0ee11e21a0034fe0a8f1de7e3ba6824, 7.3 s. Script sha256 9d8f9491…ce64f.

Repo files opened: TARGET.md, CLAUDE.md (given in context), HINTS_STATUS.md, claims/README.md, src/enum.py, src/poly.py, src/search.py, src/runlog.py, logs/runs.jsonl (tail), logs/blocked.md (read + one row appended); directory listing only of logs/ and memos/; created src/ana_diffuse.py and memos/analysis.md.
