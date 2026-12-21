# Auditor P, Phase 5 Task 1: independent certified evaluation of Keller–Klein Prop 4.2 at x = √2

I worked blind. I did not open src/p42_*, memos/route_prop42.md, or any part of memos/referee_external.md beyond lines 189–212.

## Results (all at x = √2; the bound is on the INCLUSIVE tail P(X ≥ √2))

| item | value |
|---|---|
| **M0 (a)**, T = 13, q = 1/5 | **M0 = 0.24696 (= 3087/12500)**: 1−Φ(√2)+R ≤ 0.124998176055 < 1/8, margin 1.82e-6 |
| (a) next grid point 0.24697 | certified LOWER bound 0.1250015 ≥ 1/8, so these (T,q) cannot reach it |
| **M0 (b)**, T = 103/8 = 12.875, q = 1/5 | **M0 = 0.24711 (= 24711/100000)**: bound ≤ 0.124997313735 < 1/8, margin 2.69e-6 |
| (b) next grid point 0.24712 | certified lower bound 0.12500051 ≥ 1/8 |
| a1 = 6/25, T = 13, q = 1/5 | 1−Φ(√2)+R ∈ [0.122969252, 0.122969271]; margin to 1/8 is 0.0020307 |

Conclusion: for every real unit vector with max|a_i| ≤ 0.24711, P(X ≥ √2) < 1/8. This gives both the strict target and its inclusive version in that range. The result is conditional only on the truth of KK Prop 4.2 as printed, and the arithmetic is certified. I optimized (T,q) on a coarse-to-fine grid (logs/aud5_search{1..4}.out). Near the optimum the bound is flat: B(0.2471) ranges over 0.124994–0.125058 across T ∈ [12.81, 13], q ∈ [0.195, 0.205]. Further optimization is unlikely to gain more than about 2e-4 in M0.

## Error budget (gap between certified upper and lower enclosure of the same R)

| run | cells | 2nd-order cells / slack | range-only cells / slack | total gap | margin |
|---|---|---|---|---|---|
| (a) A=0.24696, T=13, q=1/5 | 14695 | 14683 / 7.20e-9 | 12 / 4.7e-10 | 7.67e-9 | 1.82e-6 |
| (b) A=0.24711, T=103/8, q=1/5 | 16480 | 16467 / 5.32e-9 | 13 / 3.6e-10 | 5.68e-9 | 2.69e-6 |
| 6/25, T=13, q=1/5 | 9559 | 9549 / 1.71e-8 | 10 / 1.3e-9 | 1.84e-8 | 2.03e-3 |

The range-only cells are the cell straddling q = 1/5, the cells where k changes sign, and the cells straddling a branch point a1·Tu ∈ {π/2, θ, π}. All of the following sit inside the intervals and are not budgeted separately. Truncation remainders: sin/cos ≤ 1/26! < 3e-27; exp ≤ 1e-28; log ≤ 1e-33; σ series tail < 1e-38. The π, ln2 and √2 enclosures are 1-ulp floats, checked against exact Fractions (Machin; atanh(1/3); squares). θ ∈ [1.77808828866763, 1.77808828866963], certified by sign. Rounding is outward by one ulp on every operation. Cell sums are exact Fraction sums of the float endpoints.

## a1-dependence (proved; the paper's monotonicity remark is not used)

For a fixed v ≥ 0, write R(A) for the right side with a1 replaced by A. **Claim: R(A) is valid for every A ≥ a1, and R is nondecreasing in A.**

Since |k| ≥ 0, it suffices that g_A(v) and h_A(v) are each (i) an upper bound for the quantity they replace and (ii) nondecreasing in A.

- h. Let ψ(t) = log|cos t|/t². On (π/2, π): ψ' = −tan t/t² − 2log(−cos t)/t³ ≥ 0, since both terms are ≥ 0. The function F(y) = e^{−y²/2} + cos y is > 0 on [0, π/2] and has F' = −y e^{−y²/2} − sin y < 0 on (0, π). Hence θ is unique, θ ∈ (π/2, π), and ψ ≤ −1/2 on (0, θ] with ψ(θ) = −1/2. So h_A(v) = exp(v²·max(−1/2, ψ(Av))) for Av ≤ π, and 1 beyond. This is continuous at θ and at π, where (−cos π)^p = 1. It is nondecreasing in A. The paper's |φ_X(v)| ≤ h argument goes through for any A ≥ max a_i, because sup over t ∈ (0, Av] of max(−1/2, ψ(t)) only grows.
- g. Let φ(t) = log cos t/t², which is decreasing on (0, π/2). To see this, let f(t) = t tan t + 2 log cos t. Then f(0) = 0 and f' = (t − sin t cos t)/cos² t ≥ 0, so φ' = −f/t³ ≤ 0. For Av ≤ π/2, cos(Av)^{1/A²} = exp(v²φ(Av)) decreases in A, so g increases. At Av = π/2 the value is e^{−v²/2} < e^{−v²/2} + 1. The lower bound φ_X ≥ exp(v² min_i φ(a_i v)) ≥ exp(v²φ(Av)) holds for any A ≥ a_i.

So the certificate at A = M0 covers all a1 ≤ M0. The certificate uses the single (T,q) evaluated at A = M0.

## Method (src/aud5_iv.py, src/aud5_quad.py, src/aud5_main.py, src/aud5_sanity.py)

- I implemented my own vectorized interval arithmetic: IEEE ops followed by nextafter outward. sin, cos, exp and log come from my own series with remainders, not from libm. Interval sin and cos are taken from the endpoint values plus a ±1 critical-point test.
- Since 1 − Φ(x) + ∫_0^x φ = 1/2 exactly, the target at x = √2 is S < −3/8. Here S is the sum of the three integrals, so no Φ(√2) enclosure is needed in the certified path.
- k has no removable singularities left. For small u: k = (1−u)[cos a − cos(πu)(Tx/π)σ(a)/σ(πu)] − sin(a)/π. For u ≥ 1/2: k = sin(b)/(πσ(π(1−u))) − sin(a)/π. Here a = Txu, b = (π−Tx)u, and σ(y) = sin y/y is evaluated by power series.
- On each cell the integral is enclosed by w·range(f) intersected with w·f(m) ± w³ sup|f''|/24. The f'' enclosure comes from interval 2-jets, and the second-order rule is used only where f is C² (fixed branch, fixed sign of k, not straddling q). Ambiguous branches use 0 ≤ g ≤ e^{−v²/2}+1 and 0 ≤ h ≤ 1. Refinement is adaptive bisection of the cells carrying 60% of the slack.

## Sanity tests (exact vs certified)

- KK (49) reproduction: x = 1, a1 = 0.31, T = 10, q = 0.4 gives R ∈ [0.09114105, 0.09114105]. The paper prints 0.09114 ± 1e-5 (logs/aud5_check43.out). This confirms the signs and branches.
- Prop inequality Φ(x) − P(X<x) ≤ R, with exact P from binomials and rigorous Φ, for equal weights n = 18..40 (A = 1/√n rounded up). Tested at x = √2 and at x = the first atom ≥ √2, with T = 13, q = 1/5. All 46 cases hold. The tightest case is n = 18, x = √2 (an atom), with slack 0.00309 (logs/aud5_sanity_prop.out).
- Domination: 89 vectors with a_max ≤ 0.24711 (equal weights, and (b^{nb}, 1^k) for b ≤ 5), exact P(X ≥ √2) via src.poly. The maximum is 0.118942, below the bound 0.124997 (logs/aud5_sanity_dom.out).

## Runs (all via src.runlog, logs/runs.jsonl, 2026-12-21 17:39–17:54 UTC; ≈ 14 CPU-min, 1 core)

check43, bound 6/25, bisect T=13, search ×4, bisect T=103/8, sanity prop, sanity dom. Source fetched: https://arxiv.org/pdf/2006.16834v4 (sha256 bf7b852f…e986), pp. 14–18, Prop 4.2 / (35) and the proof of Prop 4.3 (49). Fetched 2026-12-21. The statement on pp. 14–15 matches the task text with no differences.
