# Packet N2: a stopping lemma (statement only; director, 2026-12-21)

Source of the statement: Lemma in §2 ("Stopping with a shifted head") of C. Nichols, "Sharp strict tails of Rademacher sums by simultaneous induction", preprint v2.2 (third-party, unrefereed; see memos/referee_competing.md). Here it is specialised by the director to the threshold √2. The statement is the director's paraphrase and may contain slips; if it is false as written, give the counterexample and the nearest true version.

Conventions. Signs are independent and uniform on {−1, +1}. Tails are strict.

**Statement N2.** Let N ≥ 1 and a₁ ≥ a₂ ≥ … ≥ a_N > 0 be real with Σ aᵢ² = 1. Assume the induction hypothesis

(IH) for every real vector b with fewer than N nonzero coordinates, Pr(Σ bᵢεᵢ > √2·‖b‖₂) ≤ 1/8 (for b = 0 the event 0 > 0 is empty).

Then:
- (i) if N ≤ 2, Pr(Σ aᵢεᵢ > √2) = 0;
- (ii) if N = 3, Pr(Σ aᵢεᵢ > √2) ≤ 1/8;
- (iii) if N ≥ 4 and a₁ + a₂ + a₃ ≥ √2, then Pr(Σ aᵢεᵢ > √2) ≤ 1/8.

Consequently a counterexample to "Pr(Σ aᵢεᵢ > √2‖a‖₂) ≤ 1/8 for all real a" with the fewest nonzero coordinates has N ≥ 4 and a₁ + a₂ + a₃ < √2.

**Assembly question (answer after proving or failing to prove N2).** In the notation h = √2 − a₁ − a₂, the condition a₁ + a₂ + a₃ < √2 says a₃ < h, so every residual coefficient aᵢ (i ≥ 3) is < h. Suppose, in addition to N2, the following two statements are available for sorted nonnegative unit vectors with h > 0 and all aᵢ ≤ h for i ≥ 3, where v = h⁻²·Σ_{i≥3} aᵢ²:
- (A) the target bound holds whenever v ≥ 10;
- (B) the target bound holds whenever v ≤ 10.
Does the target bound for every real vector follow by induction on N? State exactly which cases each ingredient covers and check the boundaries (h = 0, a₃ = h, zero coefficients, N ≤ 3).
