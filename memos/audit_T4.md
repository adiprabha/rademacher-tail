# Audit T4 (auditor A4, Phase 5 Task 4d), 2026-12-21

**Verdict: CHECKED** (reviewer A4, author EXTERNAL). I proved every analytic step myself. My own exact-rational code (`src/audA4_cert.py`) reproduced every constant independently. first_disputed_step: **null**.

**Claim.** Let Y = Σ a_i ε_i with independent uniform signs, Σ a_i² = 1, real a_i (zeros allowed), and max|a_i| ≤ 1/4 (so at least 16 nonzero coefficients). Then Pr(|Y| ≤ √2) ≥ 75263587/10⁸ > 3/4, hence Pr(Y > √2) ≤ 24736413/(2·10⁸) < 1/8.
**Bonus (mine, not in the document):** P(0) = −6/10⁴ < 0 gives P ≤ 1[z > 0], so the same chain bounds Pr(|Y| < √2). This gives the INCLUSIVE tail Pr(Y ≥ √2) < 1/8 when a_max ≤ 1/4. My certificate checks every constant this uses.

## Proof (rederived blind)
1. **Wrap-around.** cos(λy) ≥ 0 iff λ|y| mod 2π lies in [0, π/2] ∪ [3π/2, 2π]. With λ = π/(2√2) this means |y| ∈ [0,√2] ∪ [3√2, 5√2] ∪ …, which is contained in {|y| ≤ √2} ∪ {|y| ≥ 3√2}.
2. **Polynomial.** P ≤ 1[z≥0] on [−1,1], so Pr(cos λY ≥ 0) ≥ E P(cos λY) = 10⁻⁴ Σ c_j E T_j(cos λY) = 10⁻⁴ Σ c_j φ(jλ). Here φ(t) = E e^{itY} = Π cos(a_i t), by independence and symmetric signs.
3. **Gaussian-type upper bound.** For 0 ≤ t ≤ 4π we have |a_i| t ≤ π, so dist(a_i t, πZ) = min(|a_i|t, π − |a_i|t). Also π − |a_i|t ≥ |a_i|(4π − t) ⟺ |a_i| ≤ 1/4. Next, |cos x| ≤ exp(−dist(x,πZ)²/2): reduce by π-periodicity and evenness to x ∈ [0, π/2], where f = log cos x + x²/2 has f(0) = 0 and f′ = x − tan x ≤ 0. Multiplying over i and using Σ a_i² = 1 gives |φ(t)| ≤ exp(−m²/2), with m = min(t, 4π − t). The range condition holds because 9λ ≤ 4π ⟺ 81 ≤ 128.
4. **Lower bound for j = 1, 2.** Let g(x) = log cos x / x². Then g′ = h/x³ with h = −x tan x − 2 log cos x, h(0) = 0, and h′ = (sin2x/2 − x)/cos²x < 0. So g is decreasing on (0, π/2). Since |a_i| jλ ≤ jλ/4 < π/2, we get log φ = (jλ)² Σ a_i² g(|a_i| jλ) ≥ (jλ)² g(jλ/4) = 16 log cos(jλ/4). This works for any n; zero coordinates contribute factor 1. The extremal case is sixteen coordinates equal to 1/4.
5. **j = 5.** Every factor satisfies |a_i|·5λ ≤ 5λ/4 < π/2 (⟺ 25 < 32), so φ(5λ) ≥ 0.
6. **Sign bookkeeping.**
   - c_j > 0 needs a lower bound on φ(jλ): j = 1, 2 (cos¹⁶ bound), j = 5 (≥ 0), j = 6, 9 (−|φ| ≥ −exp bound).
   - c_j < 0 needs an upper bound: j = 3, 4, 7, 8 (|φ| ≤ exp bound).
   - j = 0: φ(0) = 1.
7. **Tail.** E e^{sY} = Π cosh(s a_i) ≤ e^{s²/2}, so Pr(|Y| ≥ 3√2) ≤ 2e^{−9}. Also e⁹ > Σ_{k<40} 9^k/k! > 8000.
8. **Final steps.**
   - Σ c_j b_j = 75288587. Then 75288587/10⁸ − 1/4000 = 75263587/10⁸ > 3/4.
   - By symmetry, Pr(Y > √2) = (1 − Pr(|Y| ≤ √2))/2.
   - Bonus: P(0) < 0 together with the closed-interval Bernstein check on [−1, 0] gives E P ≤ Pr(cos λY > 0) ≤ Pr(|Y| < √2) + Pr(|Y| > 3√2). That yields the inclusive tail.

## Constants (claimed / mine / match). My enclosures: π from Machin series, √2 by squares (1.4142135623730, 1.4142135623731), λ ∈ [1.11072073453958, 1.11072073453967]
| item | claimed | mine (exact cert, decimal shown) | match |
|---|---|---|---|
| P ≤ 0 on [−1,0] | Bernstein, 4 boxes of width 1/4, maxima −5, −6, −82, −6 (×10⁻⁴) | Bernstein, 3 adaptive boxes, max −5.5e−4; Sturm: no root in [−1,0] | yes |
| P ≤ 1 on [0,1] | maxima 6863, 9946, 9994, 9995 | 3 boxes, max(P−1) ≤ −5e−4; Sturm: no root of P−1 | yes |
| P(0), P(±1) | — | −6/10⁴, 1999/2000, −2879/10⁴ | — |
| φ(λ) ≥ 0.535 | cos¹⁶ | ≥ 0.535291 | yes |
| φ(2λ) ≥ 0.073 | cos¹⁶ | ≥ 0.073847 | yes |
| φ(3λ) ≤ 0.004 | exp | ≤ 0.003881 | yes |
| φ(4λ) ≤ 1e−4 | exp | ≤ 5.17e−5 | yes |
| φ(5λ) ≥ 0 | 5λ/4 < π/2 | 25 < 32 | yes |
| φ(6λ) ≥ −1e−4 | exp | \|φ\| ≤ 3e−8 | yes |
| φ(7λ) ≤ 1e−4 | exp | ≤ 1.04e−5 | yes |
| φ(8λ) ≤ 0.0012 | exp | ≤ 0.0011438 | yes |
| φ(9λ) ≥ −0.038 | exp | \|φ\| ≤ 0.036804 | yes |
| Σ c_j b_j | 75288587 | 75288587 | yes |
| 2e⁻⁹ < 1/4000 | Taylor to degree 24 | e⁹ ≥ 8103.08 | yes |
| final bound | 75263587/10⁸ | 75263587/10⁸ | yes |

**Rounding directions in the document are all correct:**
- For j = 1, 2 it evaluates cos at the upper bound 1.111j/4. This is valid because cos decreases on [0, π/2].
- r = min(1.11j, 4·3.141 − 1.111j) is a valid lower bound for min(jλ, 4π − jλ), and r > 0 for every j used.

## first_disputed_step: null. Gaps in the document's own self-sufficiency (none affects the result)
- Doc line 2573: the bounds 3.141 < π < 3.142 and 1.11 < λ < 1.111 are asserted, not derived. My enclosures confirm them.
- Script (src/ext_poly_cert.py, lines 32–44) does not check two things: that the cosine base is positive before raising to the 16th power, and that r > 0. Both hold.
- The script does not encode the analytic steps for j = 0, 5 or the 9λ ≤ 4π range. I proved these by hand above.
- The doc's proof of the j = 1, 2 lower bound (line 2545) omits the summation step Σ a_i² g(·) ≥ g(jλ/4). The identity it cites is correct, and my proof is in step 4.

## Blind-vs-read record
I wrote and ran src/audA4_cert.py (19:54:29Z) before opening memos/external_round3.md (sha256 ab80bb83…) or src/ext_poly_cert.py (sha256 65670541…). I compared them afterwards, with no change to my code. I did not read HINTS.md or other memos/audit_*.

## Runs (logs/runs.jsonl)
| line | utc | command | exit | wall s | output_sha256 |
|---|---|---|---|---|---|
| 359 | 19:54:29 | python3 -m src.audA4_cert | 0 | 0.21 | 663ed1a2…51aa7 |
| 364 | 19:55:26 | python3 -m src.audA4_fals (seed 20261221) | 0 | 1.15 | 3398a5c8…067d7 |
| last | 19:55:38 | python3 -m src.ext_poly_cert (replay, silent = pass) | 0 | 0.05 | e3b0c442… (empty output) |

## Falsification
- **(i) EXACT-FINITE.** I tested 1929 integer vectors with 16·w_max² ≤ Σw²: 1^16..1^120; (2^m,1^k) with 4m+k ≥ 64; boundary (3^p,2^m,1^k); 400 random vectors with w ≤ 6.
  - No case falls below 75263587/10⁸.
  - Minimum found: **1^16, Pr = 25883/32768 ≈ 0.78989**. Next lowest are 1^23 ≈ 0.78996 and 1^30 ≈ 0.79951.
  - This covers integer vectors only. There is no exhaustive coverage of real vectors; the proof covers those.
- **(ii) NUMERICAL slack**, in units of 1e−4 of 10⁴P: j1 2.00, j2 0.94, j3 0.20, j9 0.54, all others < 0.07. The best chain gives 0.75303 against the claimed 0.75264. The total margin over 3/4 is only 0.0026; the claim is genuinely tight.
- **(iii) NUMERICAL**, same polynomial, with the generalized bounds cos(jλα)^{1/α²} and exp(−min(t, π/α − t)²/2). The chain stays above 3/4 up to a_max ≈ 0.255 and fails by 0.26. Pushing well past 1/4 needs a new polynomial or new λ.

## Draft claims.jsonl record
{"id":"C-T4","statement":"If Y=sum a_i eps_i, eps_i iid uniform +-1, sum a_i^2=1, max|a_i|<=1/4, then Pr(|Y|<=sqrt2)>=75263587/10^8>3/4 and Pr(|Y|<sqrt2)>=75263587/10^8; hence Pr(Y>sqrt2)<1/8 and also Pr(Y>=sqrt2)<1/8.","assumptions":["real a_i, any n, zeros allowed","sum a_i^2=1","max|a_i|<=1/4"],"boundaries":"covers all real vectors with a_max<=1/4 (n>=16 nonzero); strict and inclusive tails; NOT a_max>1/4 (method fails near 0.26)","status":"CHECKED","author":"EXTERNAL (memos/external_round3.md Thm 4, lines 2439-2683)","reviewer":"auditor A4 (Task 4d)","dependencies":[],"first_disputed_step":null,"provenance":"python3 -m src.audA4_cert output_sha256 663ed1a230f58f69ec596431b7876f830d57a6c5f840b4e71427943793751aa7 (runs.jsonl line 359); src/audA4_cert.py sha256 8115dd4e...; analytic steps in memos/audit_T4.md","next_test":"exact Pr(|Y|<=sqrt2) on real (non-integer) near-extremal vectors e.g. (1/4)^16 perturbed; independent re-run of Bernstein check with different subdivision","created":"2026-12-21","updated":"2026-12-21"}
