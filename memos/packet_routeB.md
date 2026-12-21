# Packet RB (statements only; director, 2026-12-21)

Conventions. Signs εᵢ are independent and uniform on {−1, +1}. Tails are strict. For a real vector a, "the target bound for a" means Pr(Σ aᵢεᵢ > √2·‖a‖₂) ≤ 1/8 (for a = 0 the event 0 > 0 is empty). The statements are the director's paraphrase and may contain slips; if one is false as written, give the counterexample and the nearest true version.

**Statement X.** Let N ≥ 4 and a₁ ≥ a₂ ≥ … ≥ a_N > 0 be real with Σ aᵢ² = 1. Assume the target bound holds for every real vector with fewer than N nonzero coordinates. If a₁ + a₂ + a₃ ≥ √2, then Pr(Σ aᵢεᵢ > √2) ≤ 1/8.

**Statement Y (assembly).** For a sorted vector a₁ ≥ a₂ ≥ … ≥ a_N > 0 with Σ aᵢ² = 1 put h = √2 − a₁ − a₂ and, when h > 0, v = h⁻²·Σ_{i≥3} aᵢ². Suppose the following two statements are given (each for every N, with no further hypothesis):
- (A) if h > 0, aᵢ ≤ h for every i ≥ 3, and v ≥ 10, then the target bound holds for a;
- (B) if h > 0, aᵢ ≤ h for every i ≥ 3, and v ≤ 10, then the target bound holds for a.
Then, given Statement X, the target bound holds for every real vector.
