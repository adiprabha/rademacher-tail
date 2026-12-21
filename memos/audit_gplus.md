# Audit of Route G+ (auditor L, 2026-12-21). HINTS.md not opened.

## Verdicts
- **Lemma ZB2 (L1): CHECKED**, with η(t) = 6**Φ**(t)/(t⁴+6t²+3), the form in the packet. The proof gives Φ, not Φ̄: the negative part of h_t lives on w > t, where h_t = −Φ(t)ψ(w). The Φ̄ form in the director's brief is NOT PROVED. It held in every exact test (4,990 levels), but nothing uses it. Both certificates use Φ.
- **(L2): CHECKED.** **(L3): CHECKED.**
- **Chain slack(S) ≥ Γ_s + 2Σ_k D(t_k): CHECKED.** For μ < 1 all four levels are > 0. On the certified range μ ≤ 5/32 and z ∈ [½,8) they are ≥ (1−5/32)/8 > 0. My checker asserts lo ≥ 0 in every box.
- **Theorem G+ at κ₊ ≡ 5/32 on z ∈ [½, 8): CHECKED** by an independent re-certification of **all 3840 cells** (more than asked). 0 failures. The minimum margin is 9.8·10⁻⁶, in cell j = 352, z ∈ [19/16, 609/512].
- **Unit-vector corollary (|a₃| ≤ (5/32)h ⇒ target): CHECKED.** The three ranges glue.
- **Packet defect:** memos/packet_Gplus.md is truncated. The Theorem G+ statement and the corollary bullets for z ∈ [½,8) and z ≥ 8 are missing. I took them from the brief and, after Step B, from route_gplus.md. As a result, Step B covered ZB2 only. G+ was not rederived blind.
- NOT AUDITED: src/gplus_cert.py, src/gplus_test.py and src/gplus_alg.py (not opened); the worker's per-cell κ₊ values above 5/32; the "uncovered" map.

## Proved myself before reading the proof (Step B)
Given i, put Y = W^{(i)} and a = a_i. Then D(t) = E[g(W) − g(W*)] with g = w f_t (Lemma ZB(e)). This equals Σa_i² E[trap − mean] of g over [Y−a, Y+a], and that equals Σa_i² E∫K(u) dg′(Y+u) with the Peano kernel K = (a²−u²)/(4a) ≥ 0, ∫K = a²/3, K ≤ a/4.

The measure g″ is s(w) − tδ_t, where s = (2+w²)f′ + wf:
- w > t: s = −Φ(t)ψ(w), with ψ(w) = 2+w²−(w³+3w)r(w) ∈ (0, 6/(w⁴+6w²+3)), by r ≥ (w³+5w)/(w⁴+6w²+3).
- w < t: s = Φ̄(t)ψ(−w) > 0, and s ≤ 2+t² by r ≤ (u²+2)/(u³+3u).

This gives L1 (with Φ) and L2. The atom term is bounded by (m′²/2)·q(t), with q the open-interval density. Then q ≤ M(t) because q is lower semicontinuous and M is right-continuous. For L3: M is the zero-bias density (Fubini with f = (min(w,β)−α)₊), it is monotone on [0,∞), M(0) = E|W|/2 ≤ ½, and the averaging bound follows.

The worker's §1–§2 match this line by line. I checked A1 and A2 exactly at 59 points. A3–A6 are elementary.

## Exact tests (src/audL_zb2.py; my own Φ enclosures in src/audL_phi.py, fixed-point, width ≤ 10⁻²¹)
- Laws: 1, 11, 12, 13, 23, 111, 112, 123, 122, (3,4,12), 1ⁿ (n ≤ 40), nine two-scale laws and 25 random laws.
- Levels: 0, every atom, atom ± 10⁻⁶ and ± 10⁻³, midpoints, a ⅛-grid, and beyond the support.
- 4,990 levels: L1, L2 and M ≤ ½ all ok. 695 exact density identities, 1,546 averaging checks and the monotonicity checks found 0 failures.
- I could not break the bounds. The worst L1 usage is 6.6% (law 11, T = ½, t = 1/(2√2)). The worst L2 usage is 15.9% (n = 1, t = 1).
- Runs: 07:50:10 d258b26d and 07:50:32 80d097fa.

## Certificate (src/audL_cert.py, src/audL_certB.py; imports only audL_phi)
- Each z-cell [z₁,z₂] of width 1/512 is split into 10 μ-boxes on [0, 5/32], bisected in (z,μ) up to depth 6 on failure.
- Box bounds:
  - Γ_s from the lower ends of the t_k.
  - m′² ≤ (μ_b/z₁)², rounded up to K/4096.
  - η ≤ 6Φ(t_hi)/(t_lo⁴+6t_lo²+3).
  - (t/2)M ≤ (t_hi/2)·Mb(⌊1024 t_lo⌋/1024), using M nonincreasing.
  - Mb is either ½ or a two-level L3 average (L2 at t, L1 at t−δ, δ ∈ (1/64)ℤ, inner level M ≤ ½).
- Negative control: in cells 330 and 352, κ = 11/64 and 3/16 FAIL, so the checker is not vacuous.
- Runs:
  - cells 256–409: 08:02:45 8996779b, 07:59:24 2954c284, 07:58:08 6cceaecf;
  - all other cells: 08:05:10 4095fa49, 08:05:12 30b5bc5a;
  - sample: 07:55:39 0e1f1b4b;
  - negative control: 08:00:07 916f8f03.
- Outside z ∈ [1.13, 1.19] the crude bound M ≤ ½ already suffices.

## Corollary glue
- Q = 0 is E0.
- Q > 0 gives h > 0, since |a₁|+|a₂| ≤ √(2(1−Q)).
- z < ½ gives Q < h²/4. Each of the four LP-0 minima is ≥ h²/4, so C-0019 applies.
- [½, 8): G+ and C-0013.
- z ≥ 8 ≥ 2.47 with μ ≤ 5/32 ≤ ¼: C-0018 with the pair (¼, 2.47). That pair is in the CHECKED table (memos/audit_reflection.md l.46; margin 1.0012).

End-to-end exact test (src/audL_e2e.py via `from src import poly`):
- 12,021 shapes, with m pushed to the largest integer satisfying (32m+5A+5B)² ≤ 50|w|²: 0 violations, max Pr 0.0424 (run 08:00:13, 59272073).
- 978 targeted (A,B,sⁿ) vectors with z ∈ (0.95, 1.35) and μ > 0.14: 0 violations, max Pr 0.0865 at (15,4,3⁶⁴) (run 08:02:06, 453ad3f3).

## Worst example, falsification, next
- Worst example: cell 352 at μ near 5/32, certified margin 9.8·10⁻⁶. The exact S slack there is far larger (worker spot test 0.156).
- Falsification test: an exact S instance with μ ≤ 5/32 and z ∈ [1.13, 1.19] with negative slack.
- Next step: a fresh reviewer runs a blind replay of G+ from a complete packet.

## Rule notes
- The first binding-band run (cells 256–299) was killed before its runlog record was written. It was rerun logged (08:02:45).
- neg.py and e2e2.py live in the scratchpad (sha256 69aaa3c3…, 2c8cbeb3…).
- CPU used ≈ 27 min, over the ~25 budget.
