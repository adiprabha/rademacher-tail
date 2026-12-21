# Route Prop 4.2 (Keller–Klein smoothing) at x = √2. Analysis worker, Phase 5 Task 1, 2026-12-21

## Theorem (CONDITIONAL on Keller–Klein Prop 4.2; reduction and certificate PROPOSED, needs an independent audit)
Take any n ≥ 1 and any real a with Σa_i² = 1 and max_i |a_i| ≤ **M0 = 3089/12500 = 0.24712**. Then
**P(Σa_iε_i ≥ √2) ≤ 0.124999538028 < 1/8** (inclusive event), and so also P(Σa_iε_i > √2) < 1/8 (strict, the target).
Zeros are allowed (drop them). Signs are allowed (the law is symmetric). Repeats are allowed. n ≥ 17 is forced.
- At the Barritz parameters T = 13, q = 1/5: certified for M0 = 3087/12500 = 0.24696 (bound ≤ 0.124998172933).
- At M = 6/25, T = 13, q = 1/5 the bound lies in [0.122969239, 0.122969279] (eps 1e-7), which is **< 31/250**. The Barritz claim is confirmed at this point.
- This strictly contains the old a_max ≤ 0.0826 (Tyurin) region and the K2 ρ ≤ 0.083 region.

## Error budget (final certificates, eps = 1e-8 per unit length; all enclosures rigorous, rounding included)
| T, q, M | S1 = ∫₀^q\|k\|g | S2 = ∫_q^1\|k\|h | S3 = ∫₀^q k e^{-(Tu)²/2} | 1/2+S1+S2+S3 | margin to 1/8 |
|---|---|---|---|---|---|
| 257/20, 1/5, 3089/12500 | [0.002093224676, …5381], width 7.0e-10, 1639 cells (all Taylor) | [0.004536350647, …3442], w 2.8e-9, 1780 cells (24 plain) | [−0.381630041678, …0797], w 8.8e-10, 1640 cells | [0.124999533645, 0.124999538027] | 4.62e-7 |
| 13, 1/5, 3087/12500 | [0.002085610156, …0851], w 6.9e-10, 1667 cells (1 plain) | [0.005057868977, …1682], w 2.7e-9, 1751 cells (15 plain) | [−0.382145310466, …9600], w 8.7e-10, 1663 cells | [0.124998168667, 0.124998172933] | 1.83e-6 |

The total enclosure width is 4.4e-9, about 100 times smaller than the margin. M0 is limited by the 1e-5 search grid: the next grid point is not certified (0.24713 gives [0.1250027, …], and 0.24697 at T = 13 gives 0.1250015). The bound's sensitivity is dB/dM ≈ 0.3. Float optimum over (T,q) (Nelder–Mead, not certified) is M ≈ 0.247126 at T ≈ 12.846, q ≈ 0.2018. So this inequality at x = √2 cannot pass ≈ 0.2471.

## Source, transcription check
I read arXiv:2006.16834**v4** (https://arxiv.org/pdf/2006.16834v4), fetched 2026-12-21, sha256 bf7b852f…914e986. I read Prop 4.2 at pp. 14–15, eq. (35), and its proof at pp. 15–18, (39)–(48). The memos/referee_external.md §2.5 transcription of (35), k, g, h and θ **agrees with the paper; I found no difference.** The term +∫₀^x φ is S4 = Pr[Z<x] − 1/2 in (43), so 1 − Φ(x) + R = 1/2 + S1 + S2 + S3 for x ≥ 0. Φ(√2) cancels exactly and is never computed. The complement event is inclusive: P(X ≥ x) ≤ 1 − Φ(x) + R.
- I rederived these steps: (43), the splitting and absolute-value step; (44)/(46), the |φ_X| bound; (47), the |φ_X − φ_Z| bound; (48), the algebra for k = 2Re(e^{iTux}K(u)); and the u ↦ −u folding of (42). The text extraction reads "K(−u) = K(u)". From (40) the relation is actually K(−u) = conj K(u), and the fold needs that form. This is a typo or extraction artifact and is harmless.
- **Not re-proved:** Prawitz's inequality, Thm 4.5 = [39, (1b)].
- Regression: my code reproduces K–K (49), p. 18 (a1 = 0.31, x = 1, T = 10, q = 0.4). It gives R ∈ [0.0911410, 0.0911411]; the paper states 0.09114 ± 1e-5. Φ(1) in this check is a float, used for display only.

## Monotonicity in a1 (proved here; the paper only asserts it on p. 18)
Put ψ(y) = log cos y / y² on (0, π/2). Then ψ' = −f/y³ with f = y tan y + 2 log cos y. Since f(0) = 0 and f' = (2y − sin 2y)/(2cos²y) > 0, ψ is strictly decreasing.
Put ψ̃(y) = log(−cos y)/y² on (π/2, π]. Then ψ̃' = [−y tan y − 2 log(−cos y)]/y³ > 0, so ψ̃ is increasing. Also ψ̃(θ) = −1/2, which gives uniqueness of θ, since e^{-y²/2} + cos y > 0 on [0, π/2].

So h(v; a) = exp(v²Ψ(av)), where Ψ = −1/2 on [0, π/2], Ψ = max(−1/2, ψ̃) on (π/2, π], and Ψ = 0 beyond π. Ψ is nondecreasing, so h is nondecreasing in a. On av ≤ π/2, g(v; a) = e^{-v²/2} − exp(v²ψ(av)) is nondecreasing in a, and beyond that g = e^{-v²/2} + 1, which is larger than every branch-1 value. The factor |k| ≥ 0 and S3 do not depend on a1. Hence R(a1) ≤ R(M0) for every a1 ≤ M0. Side effect: the code uses h = max(e^{-v²/2}, (−cos av)^{1/a²}) on (π/2, π], which equals the paper's h, so no enclosure of θ is needed.

## Method (src/p42_iv.py, src/p42_cert.py)
- Arithmetic: fixed-point integer intervals at 2^-110 with outward rounding. exp, log, sin and cos are computed as integer balls at 2^-150 with explicit ulp counts; π uses Machin and ln2 uses atanh(1/3). Floats only pick a range-reduction integer.
- Quadrature: order-2 jets (f, f′, f″) over intervals. On each cell the enclosure is the intersection of w·F(cell) and w·F(m) + F″(cell)·w³/24. The Taylor form is used only when F is C² on the cell, meaning a fixed branch of g and h and a fixed sign of k. Otherwise the plain enclosure is used. Cells are bisected adaptively until width ≤ eps·w.
- Singularities of k: on u ≤ 1/20, k = (1−u)(π−c)S((π−c)u)/(πS(πu)) − sin(cu)/π. On u ≥ 19/20, k = sin((π−c)u)/(πS(π(1−u))) − sin(cu)/π. Here c = T√2 and S(z) = sin z/z is evaluated by its power series with a rigorous tail (|z| ≤ 1 is asserted). The middle zone uses the direct form, where sin πu ≥ sin(π/20).
- Kinks at a1·v = π/2 and π, and at the max inside (π/2, π], are handled by plain hull enclosures on straddling cells.

## Falsification (src/p42_falsify.py, seed 20261221)
I computed 45,365 exact integer vectors with a1 ≤ M0 (exact test max w² ≤ M0²Σw²). The families were 1^n for n ≤ 400, (K^m, 1^k), (K1, K2, 1^k), plus 3000 random vectors. Every inclusive tail is below the bound.
- Closest case: **1^18**, with P(X ≥ √2) = 0.118942. This is the inclusive atom: 6² = 2·18.
- Against the bound at its own a1 ≤ 0.2358 it is still dominated: bound 0.122048 (T = 13) or 0.122222 (T = 257/20), gap 0.0031.
- Next closest: 1^32 at 0.107664, and 1^23 at 0.105020.

## Run table (logs/runs.jsonl, output sha256 prefix)
| run | wall s | out sha |
|---|---|---|
| eval 6/25, 13, 1/5, eps 1e-7 | 7.0 | f89839d354daa136 |
| search T=13 (grid 1e-5) → 3087/12500 | 62.9 | c23cb87080301c01 |
| search T=257/20 → 3089/12500 | 58.1 | c017780d3a8a422c |
| KK(49) regression | 7.3 | 05f93265815ec51c |
| final cert T=257/20, M0=3089/12500, eps 1e-8 | 17.5 | d15bc091462caa71 |
| final cert T=13, M0=3087/12500, eps 1e-8 | 18.9 | 2cf794ce0b319b8a |
| falsify (45,365 vectors) | 154 | 5bb2bf5df48ca2da |
| bound at a1 = 0.2358 (1^18), T=13 / 257/20 | 7.5 / 6.9 | 3878cc9dc448f3e4 / d171d512362d3f71 |

The src_sha256 differs across runs because other workers edit src/ concurrently. The p42 files were changed only by adding an optional rational x for the regression (behaviour at x = √2 is identical). File sha256: p42_iv 6d2dbf9b…, p42_cert 45cdf870…, p42_falsify df505c0f…, p42_kk49 cc643d9b….

**Next test:** the auditor's independent M0 should agree to three decimals (0.247). After that, audit the ulp accounting in p42_iv (_exp_ball, _log_ball, _sincos_ball) and the sinc tail (2/(2N)!).
