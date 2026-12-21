# Packet, round 6: equality cases (director, 2026-12-21)

Notation. Sorted nonnegative unit vector a₁ ≥ a₂ ≥ … ≥ a_N > 0, h = √2 − a₁ − a₂, residual R = Σ_{i≥3} aᵢεᵢ, d = a₁ − a₂. Central mass c₀ = Pr(|R| ≤ h) (closed). Far tails T₂ = Pr(|R| > √2 − d), T₃ = Pr(|R| > √2 + d), T₄ = Pr(|R| > 2√2 − h) (strict).

Known and usable (registry ids):
- Identity (C-0013): 8·Pr(Σ aᵢεᵢ > √2) = 1 − c₀ + T₂ + T₃ + T₄. So the target is c₀ ≥ T₂ + T₃ + T₄ ("(9)"), and the tail equals 1/8 iff c₀ = T₂ + T₃ + T₄.
- The theorem (C-FINAL): Pr(Σ aᵢεᵢ > √2‖a‖) ≤ 1/8 for every real vector. It may now be used as a known result, for any vector.
- The stopping lemma and its proof (C-0071; memos/audit_N2.md, Stage 1): for a₁ + a₂ + a₃ ≥ √2, N ≥ 4.

Conjecture E (registry C-0057): the tail equals 1/8 if and only if c₀ = 0.

Split used in this round:
- (E1) c₀ = 0 ⇒ tail = 1/8.
- (E2) n = 0 (every aᵢ ≤ h for i ≥ 3; N ≥ 3 or N = 2): c₀ > 0 always, and the claim is tail < 1/8 strictly.
- (E3) a₃ ≥ h and c₀ > 0 ⇒ tail < 1/8 strictly.
