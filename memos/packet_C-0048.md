# Statement-only packet for C-0048 (Theorem P++), frozen 2026-12-21 19:00Z (v2: P9 equality criterion unconditional; P10, P11 added)

> v3 note (2026-12-21 21:35Z, director): region P8 is now **a₁ ≤ 1/4, unconditional** (claim C-0053, two reviewers; inclusive event C-0054). The conditional P8 below (a₁ ≤ 24711/100000, resting on Keller–Klein Prop 4.2) is contained in it and is kept only because the fresh replay (memos/replay_C-0048.md) was run against this text.


No proofs here. Self-contained; nothing else in the repository is needed to understand the statement.

**Setting.** n ≥ 1, real a with Σ a_i² = 1, ε_i iid uniform ±1, X = Σ a_i ε_i. Sort magnitudes a₁ ≥ a₂ ≥ a₃ ≥ a₄ ≥ … ≥ 0 (pad with zeros). h = √2 − a₁ − a₂, Q = 1 − a₁² − a₂², Q₃ = Q − a₃², L₃ = Σ_{i≥4} a_i.

**Target.** Pr(X > √2) ≤ 1/8 (strict event; equality holds for (1,1,1)/√3).

**Theorem P++.** The target holds if at least one of P1–P11 holds.
- (P1)–(P7): as in Theorem P+ (replayed earlier; not part of this task): a₁ ≥ 2√2/3; Q ≤ min(h², (h+2a₂)²/2, (h+2a₁)²/3, (h+2a₁+2a₂)²/4); Q > 0, a₃ ≤ h/2, √Q ≥ 3h; Σa_i ≤ √2+2a₂; the packing condition; a₃ ≤ (5/32)h; Q₃ ≥ ¼ and a₄ ≤ (151/4096)√Q₃.
- (P8) [conditional on a published proposition, see below] a₁ ≤ 24711/100000. In this case moreover Pr(X ≥ √2) ≤ 0.124997313735 < 1/8 (inclusive event).
- (P9) |a| is, up to permutation, proportional to (K₁, K₂, 1, …, 1) with integers K₁ ≥ K₂ ≥ 1 and k ≥ 0 ones. Moreover equality Pr = 1/8 holds exactly when k is odd and (K₁−K₂)² + 2k ≤ 2(K₁+K₂).
- (P10) |a| is, up to permutation, proportional to (K₁, K₂, K₃, 1, …, 1) with integers K₁ ≥ K₂ ≥ K₃ ≥ 1 and k ≥ 0 ones. Moreover, with N² = K₁²+K₂²+K₃²+k and s = √2·N − K₁ − K₂, equality holds exactly when s < dist(K₃, {−k, −k+2, …, k}).
- (P11) a₁ ≥ a₂ are the two largest magnitudes (ties broken arbitrarily; the law of R does not depend on the choice) and the residual R = Σ_{i≥3} aᵢεᵢ (a genuine sign sum; R ≡ 0 and a single term are allowed) satisfies: there are δ > 0 and p ∈ {0,1} with supp R ⊂ δ(p+2ℤ) and, assigning mass zero to grid points outside the support, the masses on δ(p+2ℤ) are nonincreasing in |x|. (Only the coarsest grid containing supp R can work, so the test is on that grid.)

**P8 rests on:** Keller–Klein, arXiv 2006.16834v4, Proposition 4.2, pp. 14–15, eq. (35): for a₁ ≥ … ≥ a_n > 0, Var X = 1, T > 0, q ∈ [0,1], x real,
Φ(x) − P(X < x) ≤ ∫₀^q |k| g(Tu) du + ∫_q^1 |k| h(Tu) du + ∫₀^q k e^{−(Tu)²/2} du + ∫₀^x φ(u) du,
k(u,x,T) = (1−u) sin(πu − Tux)/sin(πu) − sin(Tux)/π;
g(v) = e^{−v²/2} − cos(a₁v)^{1/a₁²} if a₁v ≤ π/2, else e^{−v²/2} + 1;
h(v) = e^{−v²/2} if a₁v ≤ θ; (−cos(a₁v))^{1/a₁²} if θ ≤ a₁v ≤ π; 1 otherwise; θ ≈ 1.778 the root of e^{−y²/2} + cos y on [0, π].
Claimed certified evaluation: at x = √2, T = 103/8, q = 1/5, a₁ replaced by 24711/100000, the resulting bound on P(X ≥ √2) is ≤ 0.124997313735; and the bound is nondecreasing in a₁.
