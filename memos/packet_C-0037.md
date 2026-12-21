# Statement-only packet for C-0037 (Theorem P+), frozen 2026-12-21 08:15Z

No proofs here. Everything is self-contained; nothing else in the repository is needed to understand the statement.

**Setting.** n ≥ 1, real a with Σ a_i² = 1, ε_i iid uniform ±1, X = Σ a_i ε_i. Sort magnitudes a₁ ≥ a₂ ≥ a₃ ≥ a₄ ≥ … ≥ 0 (pad with zeros). Put
h = √2 − a₁ − a₂, Q = 1 − a₁² − a₂², Q₃ = Q − a₃², L₃ = Σ_{i≥4} a_i.

**Target.** Pr(X > √2) ≤ 1/8 (strict event; equality holds for (1,1,1)/√3).

**Theorem P+.** The target holds if at least one of the following holds.
- (P1) a₁ ≥ 2√2/3.
- (P2) Q ≤ min( h², (h+2a₂)²/2, (h+2a₁)²/3, (h+2a₁+2a₂)²/4 ).
- (P3) Q > 0, a₃ ≤ h/2 and √Q ≥ 3h.
- (P4) Σ a_i ≤ √2 + 2a₂.
- (P5) Σ over those T in the list {h+2a₂−a₃, h+2a₁−a₃, h+2a₂+a₃, h+2a₁+a₃, h+2a₁+2a₂−a₃, h+2a₁+2a₂+a₃} with T < L₃ of (L₃ − T + 2a₄) ≤ 2h. (Six levels counted with multiplicity.)
- (P6) a₃ ≤ (5/32)·h.
- (P7) Q₃ ≥ 1/4 and a₄ ≤ (151/4096)·√Q₃.

P1–P3 were replayed earlier (memos/replay_C-0024.md); the task is P4–P7.

**Identity available as a tool (prove it first, it is short).** With R₃ = Σ_{i≥4} a_i ε_i:
1 − 8·Pr(X > √2) = Pr(a₃−h ≤ R₃ ≤ a₃+h) − Σ over the six levels T above of Pr(R₃ > T) (window closed, tails strict).
