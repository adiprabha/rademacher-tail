# Statement-only packet: Lemma ZB2, Theorem G+, corollary (prepared by the director from memos/route_gplus.md; statements only, no proofs)

NOTE (08:10Z): the version given to auditor L was truncated by a director extraction error (it stopped after Lemma ZB2 and the first corollary bullets). This is the completed version. Auditor L's blind derivation therefore covers Lemma ZB2 only; Theorem G+ and the corollary were stated to it in the task brief.

Definitions of S(R,h): claim C-0013 in claims/claims.jsonl. Γ_s and the levels: memos/route_gauss.md §3 (CHECKED, C-0029). Lemma ZB coupling: memos/route_gauss.md §2.

**Setting.** R = Σw_iε_i finite Rademacher residual, Q = Σw_i² > 0, m = max|w_i|, h > 0; x = Q/h², z = √x, μ = m/h, W = R/√Q, a_i = |w_i|/√Q, m′ = μ/z. S(R,h) as in C-0013. W* = W − a_Iε_I(1−V) is the zero-bias coupling of Lemma ZB (C-0029; P(I=i) = a_i², V ~ U[0,1]). D(t) := P(W* ≤ t) − Φ(t), M(t) := E[W; W > t], η(t) := 6Φ(t)/(t⁴+6t²+3). Γ_s(z,μ) and the four levels t₁ = (1−μ)/z, t₂ = max((1+μ)/z, z−μ/z), t₃ = max((1+μ)/z, z+(½−μ)/z), t₄ = max((1+3μ)/z, 2z−μ/z) are exactly those of route_gauss §3.

**Lemma ZB2 (PROPOSED).** For every finite Rademacher W with Σa_i² = 1:
- (L1) D(t) ≥ −m′²[η(t)/3 + (t/2)M(t)] for t ≥ 0;
- (L2) D(t) ≤ m′²(2+t²)/3 for t ≥ 0;
- (L3) M is a density of W*, nonincreasing on [0,∞), M ≤ ½. Hence for 0 < δ ≤ t, M(t) ≤ [Φ(t)−Φ(t−δ)+D(t)−D(t−δ)]/δ.

The uniform error e ≈ 0.81·m′ of Lemma ZB becomes an error that is **quadratic in the largest step** and decays in t.

**Theorem G+ (PROPOSED).** For every finite Rademacher residual R and h > 0 with z = √Q/h ∈ [½, 8): if μ = m/h ≤ κ₊(z), then S(R,h). Here κ₊ is the step function of the 3840 z-cells (width 1/512) in logs/gplus_cert_A.out (z < 4) and logs/gplus_cert_B.out (z ≥ 4). Two cells are raised to 5/32 by logs/gplus_refine.out. **Clean envelope: κ₊(z) ≥ 5/32 = 0.15625 for all z ∈ [½, 8).** Band minima:


**Unit-vector corollary (PROPOSED; uses C-0013, C-0018, C-0019, all CHECKED).** Let Σa_i² = 1 with sorted magnitudes, h = √2−|a₁|−|a₂|, Q = 1−a₁²−a₂². **If |a₃| ≤ (5/32)·h, then Pr(Σa_iε_i > √2) ≤ 1/8.**
- Q = 0: this is E0.
- Q > 0 gives h > 0, and then by z:
  - z < ½: Q ≤ h²/4 implies the LP-0 condition (C-0019).
  - z ∈ [½, 8): Theorem G+ gives S, and C-0013 turns S into the target.
  - z ≥ 8: Theorem R with (c, z₀) = (¼, 2.47) applies (C-0018).
- There is no restriction on a₁, a₂ or on x.
