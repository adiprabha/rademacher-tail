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

## Stage 1b (blind, continued 22:41Z to freeze)
Still NOT PROVED. Here is what I found, and where I got stuck.
- **What the hypothesis gives on a vector I construct.** Take w = (x, y, R-coords) with x, y > 0 and θ = √2·(x²+y²+r²)^{1/2}. This w has N−1 nonzero coordinates. Applying the hypothesis to w and using P(R > δ) = ½ − ½·P(|R| ≤ δ) gives
  **(W)** P(R > θ−x+y) + P(R > θ+x−y) + P(R > θ+x+y) ≤ ½·P(|R| ≤ δ), where δ = θ − x − y > 0.
  So the hypothesis does give a "tails ≤ window" inequality, not only an upper bound on tails. My earlier remark was wrong as a general statement.
- **The mismatch.** X itself, written for U = Σ_{i≥3} aᵢεᵢ, has exactly the same shape with (x, y) = (a₁, a₂) and θ = √2. But that w has N coordinates, so the hypothesis does not cover it. Written for R = Σ_{i≥4} aᵢεᵢ, X needs Σ_{p≥1} P(R > c_p) ≤ P(R ≥ t), where the window [t, c₁] is centred at a₃ rather than 0. (W) gives windows centred at 0, and a vector (x, a₃, R) leaves room for only one free coordinate.
- **Grouping into two blocks of four fails.** I tried covering the 8 thresholds c₀..c₇ with two such w's (each gives a sum of 4 tails ≤ ½). It does not work, because c₀ = −t ≤ 0 and every w-threshold is positive.
- I found no matching construction before the freeze.
- **Further attempts, none closing the gap.**
  - (a) In R-form, X needs P(|R − a₃| ≤ h) = ½·P(|R| ≤ c₁) − ½·P(|R| < t) to be at least the six tails. The hypothesis can bound P(|R| ≤ ·) from below, but not P(|R| < t) from above. So this route works at best on the boundary t = 0.
  - (b) Even at t = 0, (W) gives three tails ≤ ½·window, while six tails are needed. Two applications lose a factor of 2.
  - (c) I tried merging a₃, a₄ into a₃ ± a₄, so that U is the average of the two merged laws U′₊ and U′₋. The (a₃ − a₄) part follows from (W) with (x, y) = (a₁, a₂). The (a₃ + a₄) part needs x′ ≤ a₁, y′ ≤ a₂ with √2·‖(x′, y′, U′₊)‖ = h + x′ + y′. Writing α = a₁ − x′ (with y′ = a₂), this reduces to α² − 2(d−h)·α + 4a₃a₄ = 0, which has a real root only if (d − h)² ≥ 4a₃a₄. That fails in general.
- **Stage 1b verdict:** X NOT PROVED blind. No counterexample (Stage 1 tests).
Stage 1b frozen: Mon Dec 21 22:42:34 UTC 2026

## Stage 2 (after the Stage 1b freeze): audit of memos/audit_N2.md item (iii)
What I read: audit_N2.md lines 1–44 only (down to the "**FROZEN**" line). Nothing below it, and nothing under mostlysubsonic/ or referee_competing.md.

**Verdict:** VERIFIED-AFTER-READING. first_disputed_step: null.

Notation: u = σ − √2 (my t), t_I = 2A_I − u.

Step-by-step (each step rederived by me):
- **1. Correct as written.** a₁+a₂ < √2 gives a₃ > u. For I ≠ ∅, A_I ≥ a₃, so t_I ≥ 2a₃ − u > u ≥ 0.
- **2. Correct.** This is the same reduction as my Stage 1 step 2 (R symmetric, atoms included).
- **3. Correct.**
  - Stopping exists: each hit has R > t_I > u, so the full prefix is ≥ u.
  - m = 4 forces ε₄ = +, including when u = 0, because −a₄ < 0.
  - y − u ≤ a_m from the previous prefix being < u.
  - s ≥ a_m·Σ follows from sorting; Σ ≥ y; a_m·y ≥ y(y−u) because y ≥ 0 and a_m ≥ y − u.
  - √2 − 2y > 0: 2y ≤ 2u + 2a₄ = 2(σ+a₄) − 2√2 ≤ 4 − 2√2 < √2.
- **4. Correct.**
  - ‖c‖² = 1 − s − 2yσ + 3y². Then s ≥ y² − uy gives ‖c‖² ≤ 1 − 2yσ + 2y² + uy. Substituting σ = √2 + u gives 1 − 2√2·y + 2y² − uy ≤ (√2−2y)²/2, since u·y ≥ 0.
  - √2 − 2y > 0 gives √2‖c‖ ≤ √2 − 2y.
  - nnz(c) ≤ 3 + N − m ≤ N − 1. Zero and negative entries are allowed by the hypothesis; c = 0 gives an empty event.
  - Row thresholds: τ_I = 2A_I − u + (1 − 2|I|)y, which I rederived. τ_I ≤ t_I − y for |I| ≥ 1.
  - The last identity P(R′ ≤ y−u) = P(y + R′ ≥ u) holds by symmetry of R′.
- **5. Correct.** The stopping events are disjoint and determined by the prefix, and R′ is independent of the prefix. Summing step 4 over these events gives (★). All hits lie inside the stopped set.
- **Small point.** The memo's "equivalent to u ≤ 2u" is really "u·y ≥ 0". Same content.

So X holds as stated. The hypothesis is used once per stopping event, on c = (a₁−y, a₂−y, a₃−y, a_{m+1}, …). The window problem I was stuck on goes away because shifting the head coordinates by y absorbs the stopped prefix.

**Tests.** Code src/r5RB_stage2.py (sha256 24ee17bf…1f31). Exact arithmetic in Z[√(2W)]. Run: `python3 -m src.r5RB_stage2 3000 31`, seed 31, logged with runlog. Output sha256 e8a6c2ae…2991 (logs/r5RB_stage2.txt).
- Coverage: 533 instances, including 30 built on boundaries (σ = √2·‖a‖ exactly, ties, N = 4, sharp cases), and 3001 stopping events.
- Every inequality of steps 1–5 was checked, as was the tail ≤ 1/8: **0 failures**.
- The per-event weighted sum equals the left side of (★) exactly.
- Not done: a mutation test of my checker.
