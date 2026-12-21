# Blind review RB: packet_routeB (X, Y)

Files I read: CLAUDE.md, TARGET.md, claims/README.md, memos/packet_routeB.md, src/runlog.py, src/enum.py. Nothing else. I used `tail -n 3 logs/runs.jsonl` only.

**Verdict.** X: NOT PROVED (no counterexample found; I prove it only on a sub-case, which includes all of N = 4). Y: PROVED-BLIND, given X, (A) and (B) exactly as written. first_disputed_step: X, inequality (R*) below.

## Definitions
a is sorted with a₁ ≥ … ≥ a_N > 0 and Σaᵢ² = 1. Put
- s₀ = a₁+a₂+a₃, t = s₀ − √2, h = √2 − a₁ − a₂;
- R = Σ_{i≥4} aᵢεᵢ, which is symmetric;
- q ranges over the 8 values ±a₁±a₂±a₃, listed in decreasing order: q₀ = s₀, q₁ = a₁+a₂−a₃, q₂ = a₁−a₂+a₃. Every other q is at most q₂, because a₃ ≤ a₂ ≤ a₁.
- c_p = √2 − q_p. In particular c₁ = a₃+h and c₂ = √2 − a₁ + a₂ − a₃.

## Statement X

**Step 1 (h > 0).** Cauchy–Schwarz gives a₁+a₂ ≤ √2·(a₁²+a₂²)^{1/2}. Since a₃ > 0 we have a₁²+a₂² < 1, so a₁+a₂ < √2 strictly. Hence q₁ < √2. The hypothesis s₀ ≥ √2 is the same as a₃ ≥ h, i.e. t ≥ 0. Also t = a₃ − h < a₃ + h = c₁.

**Step 2 (exact reduction).** Conditioning on ε₁, ε₂, ε₃ gives
8·P(S > √2) = P(R > −t) + Σ_{p=1..7} P(R > c_p).
By symmetry, P(R > −t) = 1 − P(R ≥ t). So X is exactly equivalent to

  **(R\*)** Σ_{p=2..7} P(R > c_p) ≤ P(t ≤ R ≤ c₁).

**Step 3 (orbit lemma, PROPOSED, mine).** Fix ρ ≥ 0 with |ρ| ≤ c₂. Count hits over the 16 sign choices "flip any of ε₁, ε₂, ε₃, and R = ±ρ".
- At R = −ρ, a hit needs q > √2 + ρ. Only q₀ can do this (since q₁ < √2), and only if ρ < t.
- At R = +ρ, a hit needs ρ > c_p. Since ρ ≤ c₂, only p = 0 and p = 1 are possible.
- If both p = 0 and p = 1 hit, then ρ > c₁ > t, so R = −ρ gives no hit.

So each such orbit has at most 2 hits. When ρ = 0 the orbit has 8 points and at most 1 hit (q₀). Therefore:

  **Lemma.** If a₁ − a₂ + a₃ + Σ_{i≥4} aᵢ ≤ √2, then P(S > √2) ≤ 1/8. This needs no induction. Ties and s₀ = √2 (t = 0) are allowed.

**Corollary (N = 4).** a₁ − a₂ + a₃ + a₄ ≤ a₁ + a₄ ≤ a₁ + a₂ < √2. So X holds for N = 4. In fact the only possible hits are ++++ and +++− (the second iff t > a₄), and equality 1/8 occurs, e.g. at (6,6,4,2).

**Step 4 (partial use of the induction hypothesis).** Put U = Σ_{i≥3} aᵢεᵢ and u² = 1 − a₁² − a₂². With d = a₁ − a₂:
- 2u² = 2√2·h − h² − d².
- (h+2a₂)² − 2u² = 4.75x² − 5.5√2·x + 3.5 > 0 (discriminant −6) on the extreme line a₂ = (√2 − a₁)/2, x = a₁, and this quantity increases in a₂.

So h+2a₂ > √2·u, and the induction hypothesis for U (N−2 coordinates) gives P(U > h+2a₂) ≤ 1/8. Similarly, b′ = (a₁−a₂, a₃, …, a_N) has fewer than N nonzero entries and norm below 1 (if a₁ = a₂ its first entry is 0, still fine). This gives P(S > √2, ε₁ ≠ ε₂) ≤ 1/16.

**Where I am stuck.** (R\*) needs a *lower* bound on the window mass P(t ≤ R ≤ c₁), i.e. P(|U| ≤ h). The induction hypothesis only gives *upper* bounds on tails, so it cannot supply this. Plain Chebyshev plus the 1/8 bound also fails: at a = (m,m,m,c,c,c), m = √2/3, c = 1/3, the left side is 3/8 against a right side of 1/2. That point has P(S > √2) = 7/64. Not covered: vectors with N ≥ 5 and a₁ − a₂ + a₃ + Σ_{i≥4} aᵢ > √2. In my sample that was 177 of 1025 instances. Elapsed about 40 minutes; I did not get further.

## Statement Y (PROVED-BLIND, given X, (A), (B))
Strong induction on N = the number of nonzero coordinates.
- **Reductions.** The law of Σaᵢεᵢ does not change if we drop zero coordinates (an aᵢ = 0 term contributes nothing), replace aᵢ by −aᵢ (since εᵢ and −εᵢ have the same law), or permute coordinates. Both sides scale together, so we may take ‖a‖ = 1. If a = 0, the event 0 > 0 is empty.
- **N ≤ 3, handled directly.** For N = 1, S = ±1 ≤ √2. For N = 2, S ≤ a₁+a₂ ≤ √2; this includes h = 0 at (1/√2, 1/√2), where the inclusive endpoint is not a hit. For N = 3, only +++ can hit, because the other sums are ≤ a₁+a₂ ≤ √2; so P ≤ 1/8.
- **N ≥ 4.** h > 0 by Step 1, so h = 0 never occurs.
  - If s₀ ≥ √2, apply X; the induction gives its hypothesis.
  - Otherwise aᵢ ≤ a₃ < h for every i ≥ 3. Then v ≥ 10 gives (A), and v ≤ 10 gives (B).
- **Boundaries.** a₃ = h means s₀ = √2, which goes to X (and also to (A)/(B)). v = 10 is in both (A) and (B). (A) and (B) are used without induction.

## Tests (exact integer arithmetic; x > √(2W) is checked as x > 0 and x² > 2W)
Code: src/r5RB_tests.py (sha256 f35453fb…e7).
- **X:** `python3 -m src.r5RB_tests X 1000 20261221`, seed 20261221. 1025 instances with N = 4..14, of which 11 have s₀² = 2W exactly (multiples of (2,2,2,1⁶) and (2,1,1,1,1)) and many have ties. Steps 1, 2 (orbit identity equals the direct count), 3, 4 and the final tail ≤ 1/8 had **0 failures**. Worst tail 2/16 at (6,6,4,2). Output sha256 8e792a5c…737a (logs/r5RB_X.txt). runlog src_sha 0aa059… (the file was later edited in run_Y only).
- **Y:** `python3 -m src.r5RB_tests Y 10000 20261222`. 11271 vectors of length 1..14, with zeros, negatives and unsorted entries. They include 50 exact v = 10 vectors of the form (a₁, a₂, h¹⁰) with 2W = (2k)², which are also a₃ = h, plus 1200 perturbations.
  - Case counts: X 5927; X+B 60; B 2822; X+A+B with v = 10 exactly 50; direct N ≤ 3 2329; zero 83.
  - **0 uncovered, 0 split errors, 0 tails above 1/8.** Worst 1/8 at (6,6,6).
  - Output sha256 7eedad31…c6 (logs/r5RB_Y.txt).
  - Not exercised: case (A) with v > 10 strictly; no random vector landed there.

## Falsification test / next step
- Search for a vector violating (R\*), weighted toward large Σ_{i≥4} aᵢ with s₀ just above √2.
- Prove a window lemma: P(|U| ≤ h) ≥ Σ of the three cross-pattern tails, using u² = √2·h − h²/2 − d²/2.

date -u at completion: see the report; sha256 of this memo: see the report.
