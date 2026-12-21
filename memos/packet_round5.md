# Packet, round 5: lemma statements for blind rederivation (director, 2026-12-21 22:11Z)

Purpose. Earlier reviewers verified the steps below only after reading the author's proof. This packet gives the statements alone. A reviewer proves each from the statement, without opening the source. The statements are the director's paraphrase; they may contain slips. If a statement is false as written, say so, give the counterexample, and state the nearest true version you can prove.

Conventions. All sign variables are independent and uniform on {−1, +1}. "Sign sum with weights w" means Σ wᵢεᵢ. Tails are strict (>) unless written ≤ or ≥. Empty sums are 0, empty products are 1.

## Part T. Theorem 3 in units h = 1

**Setup T.** Finitely many real weights 0 ≤ wᵢ ≤ 1 with Y = Σ wᵢεᵢ and v = Σ wᵢ². Finitely many real weights b₁, …, bₙ ≥ 1 (n ≥ 0) with Z = Σ b_l ε′_l, independent of Y. Put L = Σ b_l, Δ = Σ (b_l² − b_l), V = v + L + Δ (the variance of R = Y + Z). Let d ≥ 0 be real and

  t₂ = V + (d − 1)²/2,  t₃ = V + (d + 1)²/2,  t₄ = 2V + d².

Optional hypothesis (H-ord), available if you need it (say whether you used it): (t₂ − 1)/2 ≥ every wᵢ and every b_l.

For real x put p_x = Pr(|Y − x| ≤ 1), f(y) = min(1, max(0, (y − x + 1)/2)), F(t) = E[e^{tY} f(Y)], and Yᵢ = Y − wᵢεᵢ.

For real D > 0, η ≥ 0, v ≥ 0 put C_η(D, v) = e^{(D²/2 − D)v} · (1 + v + v·∫₀^D e^{(1+η)t − vt²/2} dt).

B_n is the number of sign vectors s ∈ {±1}ⁿ with |Σ s_l| = n mod 2 ("balanced").

- **T1.** For every real t and x: F′(t) − Σᵢ wᵢ tanh(t wᵢ) F(t) = ½ Σᵢ wᵢ · E[ e^{tYᵢ}/cosh(t wᵢ) · (f(Yᵢ + wᵢ) − f(Yᵢ − wᵢ)) ].
- **T2.** For every t ≥ 0 and real x: F′(t) − v t F(t) ≤ v e^{t(x+1)} p_x.
- **T3.** For every real x: v p_x ≥ E[ 1_{Y>0} · Y · (f(Y) − f(−Y)) ]. For x ≥ 0: (x + 1)·Pr(Y ≥ x + 1) ≤ v p_x and F(0) ≤ (1 + v) p_x.
- **T4.** Let x ≥ 0, D > 0, and let Δ′ ≥ 0, η ≥ 0, z, T be reals with T ≥ x + 1, T ≥ v + Δ′ + z and x ≤ Δ′ + η. Then Pr(Y > T) ≤ C_η(D, v) · e^{−Dz} · p_x.
- **T5.** (a) B_{2r} = B_{2r−1} = C(2r, r) for r ≥ 1, and B₀ = 1. (b) For every balanced s, with Z_s = Σ s_l b_l: |Z_s| ≤ Δ + (n mod 2). (c) With p = min over balanced s of p_{|Z_s|}: 2ⁿ · Pr(|Y + Z| ≤ 1) ≥ B_n · p.
- **T6.** If s has exactly j negative signs then t₂ − Z_s ≥ v + Δ + 2j, t₃ − Z_s ≥ v + Δ + 2j + ½, t₄ − Z_s ≥ v + Δ + 2j + n.
- **T7.** For η ∈ {0, 1} and v ≥ 10: C_η(1, v) < 1/6. For all n ≥ 0: (1 + e⁻²)ⁿ ≤ B_n.
- **T8.** Let Δ′ ≥ 0 and 0 ≤ x ≤ Δ′ + 1, T = v + Δ′. Then Pr(Y > T) + Pr(Y > T + ½) ≤ 2 p_x.
- **T9.** Let n ≥ 3, D > 0, q = e^{−2D}, η = n mod 2, C = C_η(D, v), p as in T5. Then
  2ⁿ · [Pr(|R| > t₂) + Pr(|R| > t₃) + Pr(|R| > t₄)] ≤ p · [ 4 + 2C·{ ((1 + q)ⁿ − 1)(1 + e^{−D/2}) + (1 + q)ⁿ e^{−nD} } ].
- **T10.** (a) sup over 0 ≤ v ≤ 7/2 of C₀(2, v) ≤ 9 and of C₁(2, v) ≤ 61/5; sup over v ≥ 7/2 of C₀(3/2, v) ≤ 3 and of C₁(3/2, v) ≤ 31/8. (b) Consequently, for every n ≥ 3 and every v ≥ 0, with (D, C) taken from the row of (a) containing v and η = n mod 2, the bracket in T9 is < B_n.
- **Theorem 3 (scaled).** In Setup T, if v ≥ 10 or n ≥ 3, then Pr(|R| ≤ 1) ≥ Pr(|R| > t₂) + Pr(|R| > t₃) + Pr(|R| > t₄).

For T10(a) use any rigorous method of your own (exact rational bounds or interval arithmetic with proven enclosures); floating-point evaluation alone does not count.

## Part S. Characteristic-function bounds (round-4 §6.2, fallback row)

**Setup S.** Real u₁, …, u_N ≥ 0 with Σ uᵢ² = 1; c ≥ max uᵢ; φ(t) = Πᵢ cos(t uᵢ).

- **S1.** Let t > 0 with t·c < 3π/2, J = {i : t uᵢ > π/2}, q = |J|, and U any real with U ≥ Σ_{i∈J} uᵢ. Then |φ(t)| ≤ exp(−(t² + qπ² − 2πtU)/2), and if φ(t) ≠ 0 its sign is (−1)^q.
- **S2.** Let δ > 0, I = {i : uᵢ > δ}, and J a proper subset of I with q elements. Then Σ_{i∈J} uᵢ ≤ √(q(1 − δ²)).
- **S3.** Let t > 0 with t·c < π/2. Let I be any nonempty set of indices, k = |I|, D = Σ_{i∈I} uᵢ, and S real with 0 ≤ S ≤ D. Then φ(t) ≤ cos(tS/k)^k · exp(−t²(1 − S²/k)/2).
