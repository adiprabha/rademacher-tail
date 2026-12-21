# Equality analysis, round 6 (analysis worker A). Status of every result: PROPOSED unless stated otherwise

Written 2026-12-21, 22:56–22:58Z (`date -u`; work started 22:48Z). Inputs: memos/packet_round6.md, packet_round5.md, blind_L1.md, external_round3.md §9 (l.2700–2712), external_round4.md l.92–95. HINTS.md was not opened. No network. One CPU core.

**Notation** (as in packet_round6). a₁ ≥ … ≥ a_N > 0, Σaᵢ² = 1, h = √2 − a₁ − a₂, d = a₁ − a₂, R = Σ_{i≥3} aᵢεᵢ, s = Σ_{i≥3} aᵢ, Q = Σ_{i≥3} aᵢ² = Var R. Big entries: B = {i ≥ 3 : aᵢ > h}, n = |B|, values b_l, L = Σb_l. Small entries: the rest (aᵢ ≤ h, so aᵢ = h counts as small), σ = their sum, W = their sum of squares, v = W/h². c₀ = Pr(|R| ≤ h), T₂ = Pr(|R| > √2 − d), T₃ = Pr(|R| > √2 + d), T₄ = Pr(|R| > √2 + a₁ + a₂). ΣT = T₂ + T₃ + T₄. Identity (C-0013): 8·tail = 1 − c₀ + ΣT, valid because h ≥ 0 and √2 − d ≥ 0.

**Elementary facts.** (F1) h ≥ 0, since a₁ + a₂ ≤ √(2(a₁² + a₂²)) ≤ √2. h = 0 iff N = 2 and a₁ = a₂ = 1/√2. (F2) Q = √2·h − (h² + d²)/2. Proof: a₁² + a₂² = ((a₁+a₂)² + d²)/2 = 1 − √2h + (h² + d²)/2. (F3) If h > 0, then √2 − d = Q/h + (h − d)²/(2h) ≥ Q/h, by (F2). (F4) The thresholds are ordered, √2 − d ≤ √2 + d ≤ √2 + a₁ + a₂, so T₄ ≤ T₃ ≤ T₂.

## 1. E1: c₀ = 0 ⇒ tail = 1/8. PROVED directly, without C-FINAL (PROPOSED)

**Lemma P (path).** Let Z be the value of some signing of the big entries. If |Z| ≤ σ + h, then some signing of all residual entries has |R| ≤ h.
*Proof.* Fix that signing of B. Flip the small entries from + to − one at a time. The value goes from Z + σ to Z − σ in downward steps 2aᵢ ≤ 2h. If Z + σ ∈ [−h, h] we are done. Otherwise Z + σ > h, because Z + σ ≥ −h. Since Z − σ ≤ h, there is a first value ≤ h. The value just before it is > h, and the step is ≤ 2h, so this value lies in (−h, h]. (If there are no small entries, σ = 0 and R = Z.) ∎

**Lemma Q (balanced signing).** Some signing of B has |Z| ≤ h·(n mod 2) + Σ(b_l − h).
*Proof.* Write b_l = h + e_l with e_l > 0. Take signs with |Σs_l| = n mod 2. Then |Z| ≤ h|Σs_l| + Σe_l. ∎

**Theorem E1.** If h > 0 and c₀ = 0, then s < Q/h ≤ √2 − d. Hence T₂ = T₃ = T₄ = 0 and the tail is exactly 1/8.
*Proof.* By Lemma P, c₀ = 0 gives |Z| > σ + h for every signing of B. If n = 0 then Z = 0, which is impossible, so n ≥ 1. Lemma Q gives σ + h < h + Σ(b_l − h), so σ < Σ(b_l − h). Now
h·(Q/h − s) = Σ_B b_l(b_l − h) − Σ_small aᵢ(h − aᵢ) ≥ hΣ_B(b_l − h) − hσ > 0.
(Here b_l(b_l − h) ≥ h(b_l − h) because b_l > h, and aᵢ(h − aᵢ) ≤ h·aᵢ.) So s < Q/h ≤ √2 − d by (F3). Since |R| ≤ s < √2 − d, (F4) gives ΣT = 0. Then 8·tail = 1 − 0 + 0. ∎

The proof uses only the identity, (F2) and two counting lemmas. It uses no Theorem 3, no cover and no induction. It agrees with the unaudited remark in external_round3.md l.2709, which uses a greedy signing (|Z| ≤ max b_l) where I use the balanced one (Lemma Q). Its conclusion "Δ > D ⇒ t₂ > support" is the scaled form of s < Q/h. I checked that remark against my proof and found no error.

**Degenerate cases.**
- **h = 0** (N = 2, a₁ = a₂). R ≡ 0, c₀ = 1, tail = Pr(ε₁ + ε₂ > 2) = 0.
- **N = 1.** Take a₂ = 0, so h = √2 − 1 and R ≡ 0. Then c₀ = 1 and the tail is 0.
- **N = 2.** R ≡ 0, c₀ = 1, and the tail is 0 because a₁ + a₂ ≤ √2.
- **N = 3.** R = ±a₃, so c₀ = 0 iff a₃ > h iff a₁ + a₂ + a₃ > √2. The only signing that can exceed √2 is (+,+,+), since a₁ + a₂ − a₃ ≤ √2. So the tail is in {0, 1/8}, and it equals 1/8 iff c₀ = 0.

So Conjecture E holds for N ≤ 3 and for h = 0. The criterion "c₀ = 0" is never met there except at N = 3 with a₁ + a₂ + a₃ > √2.

## 2. Granularity. PROVED (PROPOSED). It holds for every real vector, not only integer ones

For N ≥ 3:
- 2^N·tail ∈ ℤ.
- 2^{N−2}·c₀ and 2^{N−2}·T_j are even integers, because the map ε → −ε on the residual signs is a fixed-point-free involution that preserves |R|.
- Hence c₀ and T_j lie in 2^{3−N}ℤ, and 1/8 − tail = (c₀ − ΣT)/8 ∈ 2^{−N}ℤ. This is ≥ 0 by C-FINAL, or without C-FINAL in the regions of §3–4.

In particular c₀ > 0 ⇒ c₀ ≥ 2^{3−N}. Strictness then means 1/8 − tail ≥ 2^{−N}, i.e. at most 2^{N−3} − 1 sign vectors exceed √2.

The test checks the evenness (check G, 0 violations).

## 3. Strictness where Theorem 3 applies (n ≥ 3 or v ≥ 10, h > 0). PROVED (PROPOSED), given T1–T10 as rederived in blind_L1

Scale by h. Then w = small/h ≤ 1, b = big/h > 1, c₀ = Pr(|R| ≤ 1), and the T_j become Pr(|R| > t_j) (blind_L1 Stage 2 (ii)(a,b)). Let s* be a balanced signing attaining p = min_balanced p_{|Z_s|}.

- **Lower bound.** T5(c) gives c₀ ≥ B_n·p/2^n.
- **Case n ≥ 3.** T9 (proved for n ≥ 2) gives ΣT ≤ p·bracket_n/2^n. T10(b) gives bracket_n < B_n strictly. L1 reports max_n bracket_n/B_n ≤ 0.98860 (n = 3..40 exact; n ≥ 20 analytic, far smaller). I did not re-run that table; only the per-n strict inequality is needed.
- **Case v ≥ 10, any n ≥ 0** (blind_L1, Theorem 3 paragraph). Apply T4 with D = 1 to every term. This gives ΣT ≤ 2C·p·(1+e⁻²)ⁿ·(1 + e^{−1/2} + e^{−n})/2ⁿ with C = C_η(1, v) < 1/6 (T7(a), strict). Then (1+e⁻²)ⁿ ≤ B_n (T7(b)) gives ΣT ≤ κ·B_n·p/2^n with κ = (2 + e^{−1/2})/3 < 0.869.

So in both cases **ΣT ≤ κ·B_n·p/2^n ≤ κ·c₀ with κ < 1**: κ = κ_n < 1 per n, at most 0.9886 by L1's table, when n ≥ 3; κ < 0.869 when v ≥ 10.

**The case p = 0 needs no separate argument.** Then ΣT ≤ 0, so ΣT = 0, and c₀ > 0 gives strict inequality.

**Theorem S3.** In this region, c₀ − ΣT ≥ (1 − κ)c₀. Hence c₀ > 0 ⇒ 1/8 − tail ≥ max((1−κ)c₀/8, 2^{−N}) > 0, and tail = 1/8 ⇔ c₀ = 0 (⇐ by §1).

The only strict ingredients are bracket_n < B_n, C_η(1, v) < 1/6 and 2(2 + e^{−1/2})/6 < 1. The bound C_η(2, v) ≤ 61/5 has zero slack within the author's method, but it is a non-strict input: the strictness comes from T10(b).

**Equality cases inside the region (exact, logs/r6A_eq_*.out).** Each has c₀ = 0 and ΣT = 0, as the theorem requires:
- (160,158,18,1¹⁵): n = 1, v ≥ 10 decided exactly, tail = 32768/2¹⁸ = 1/8.
- (7,7,3,3,3,1): n = 3, tail 8/64.
- (2,2,1,1,1): n = 3, tail 4/32.

Across 3 runs, 197,086 vectors fall in the region; 74,010 are equality cases, all with c₀ = 0. The largest observed ΣT/c₀ with c₀ > 0 is 1/3, at (7,4,3,3,3,2) and others. That is far below κ.

## 4. n = 0

**(a) PROVED.** n = 0 ⇒ c₀ > 0: Lemma P with Z = 0, so c₀ ≥ 2^{3−N}. **Quantitative (PROPOSED, from T3 at x = 0, using wᵢ ≤ 1):** Pr(R ≥ h) ≤ v·c₀, so 1 ≤ c₀ + 2v·c₀, i.e. **c₀ ≥ 1/(1 + 2v)**. This was tested exactly (check "C-lowerbound", 0 violations).

**(b) PROVED.**
- *v ≤ 1/4 (including v = 1/4).* Every threshold is ≥ h. If Pr(|R| > h) = 0, all four tails vanish. Otherwise Chebyshev is strict for each nonzero tail, since E R² > t²·Pr(|R| > t) when that tail is positive. So the four-tail sum is < 4v ≤ 1, i.e. tail < 1/8.
- *v ≥ 10.* This is §3 with n = 0, B₀ = 1 and p = c₀: ΣT ≤ 0.869·c₀.

**(c) What remains (E2′).** For every vector with n = 0, N ≥ 4 and 1/4 < v < 10, show c₀ > ΣT. Pointwise strictness is all E needs; a uniform ε is not needed.

On this region the two uniform forms are equivalent:
- additive: four-tail sum ≤ 1 − ε, i.e. c₀ − ΣT ≥ ε;
- multiplicative: ΣT ≤ κ·c₀.

Additive ⇒ multiplicative with κ = 1 − ε, since c₀ ≤ 1. Multiplicative ⇒ additive with ε = (1−κ)/21, since c₀ ≥ 1/(1+2v) > 1/21. A closed-box computer cover will in practice prove such a uniform margin, which suffices.

- **Over all of n = 0, the supremum of the tail is exactly 1/8, and it is not attained.** Family (A, A, 1^{2A+1}): here h > 1 because 2k ≥ 4A + 1, so n = 0; also T₂ = T₃ = T₄ = 0, so 8·tail = 1 − Pr(|S_{2A+1}| = 1) → 1, i.e. 1/8 − tail ≍ A^{−1/2}. Exact values for A = 1..80 are in logs/r6A_fam.out: A = 1 gives 1/32, A = 8 gives 20613/2¹⁸, A = 40 gives 1/8 − 0.02196. v ≥ 10 holds from A = 5 on, so this sequence sits in the proved v ≥ 10 part. **No additive ε exists on n = 0 as a whole.** On v < 10 the family stops at A ≤ 4.
- **Data for n = 0, v < 10.** 343,056 vectors, all of length ≤ 16. Largest tail found: 30/256 = 15/128 at (2,1⁷), matching the earlier searches. Largest ΣT/c₀: 204/252 ≈ 0.81 at (1¹¹). This is the thinnest margin anywhere in the tests, so E2′ is where a counterexample would most plausibly sit.
- **Boundary a₃ → h.** The set {n = 0} is closed (aᵢ ≤ h). On it the inclusive tail can reach 1/8: at (4,1,1), a₃ = h and Pr(S ≥ √2‖a‖) = 1/8. The strict tail stays at 0 there, by the N = 3 rule. Nearby vectors with tiny extra weights, such as (4,1,1,δ), have tail ≈ 1/16 (hand computation, not run). I found no n = 0 sequence with v ≤ 10 whose tail tends to 1/8. Such a sequence would need ΣT → c₀ ≥ 1/21. **Open.**

## 5. Reduction (assembly statement for a reviewer)

**Conjecture E holds provided (E2′) and (E3′)**, where:

- **(E2′)** For every unit vector with N ≥ 4, n = 0 and 1/4 < v < 10: c₀ > T₂ + T₃ + T₄. This includes a₃ = h exactly, which is n = 0 by the convention that aᵢ = h is small.
- **(E3′)** For every unit vector with N ≥ 4, n ∈ {1, 2}, v < 10 and c₀ > 0: c₀ > T₂ + T₃ + T₄.

Every case is assigned:

| case | covered by |
|---|---|
| h = 0 or N ≤ 3 | §1 (direct) |
| ⇐ direction, all vectors | Theorem E1 |
| ⇒, n ≥ 3 (any v) | §3 |
| ⇒, v ≥ 10 (any n, including n = 1, 2 and n = 0) | §3 |
| ⇒, n = 0 and v ≤ 1/4 | §4(b) |
| ⇒, n = 0 and 1/4 < v < 10 | E2′ |
| ⇒, n ∈ {1, 2} and v < 10 | E3′ |

The values v = 1/4 and v = 10 belong to the proved parts. "c₀ = 0" for n = 0 cannot occur (§4a). N = 3 vectors (n ≤ 1) are excluded from E2′ and E3′ because §1 covers them.

The packet's E3 ("a₃ ≥ h") also contains a₃ = h, which is n = 0. Either worker may take that case, but it is assigned to E2′ here. The E3 worker should confirm which convention they used.

Dependencies:
- E1 and N ≤ 3: the identity only.
- §3: T1–T10 (blind_L1/L2) plus the passage to scaled units (blind_L1 Stage 2 (ii)).
- §4(b), v ≤ 1/4: Chebyshev only.
- Nothing here uses C-FINAL, except as a remark in §2 on the sign of 1/8 − tail.

## 6. Tests (EXACT-FINITE; integer arithmetic, √ never evaluated)

The code is src/r6A_eq.py and src/r6A_fam.py; the decision rules are in the docstring. The tail is counted directly over all 2^N signs, not via the identity, and the identity is checked separately (check ID). Runs were logged via src.runlog in logs/runs.jsonl:

| seed | random vectors + family/known vectors | wall time | output sha256 | file |
|---|---|---|---|---|
| 20261221 | 250,000 + 17,966 | 26.7 s | 75c66ff2…ce9f | logs/r6A_eq_s20261221.out |
| 7 | 200,000 + 17,927 | 23.0 s | d9f06866…aa53 | logs/r6A_eq_s7.out |
| 20261222 (adds check B2) | 250,000 + 17,993 | 24.6 s | a8206c63…6ab4 | logs/r6A_eq_s20261222.out |

r6A_fam (A = 1..80) has output sha256 142572e9…ef.

In total: 753,886 vectors of length 3..16, plus (160,158,18,1¹⁵). They include:
- the families (K1,K2,1^k) with K1 < 40, k < 15, and (x,y,y) with x < 60;
- the known equality vectors;
- 5×2000 sampled EQ vectors from logs/cons5/cons6;
- random modes: uniform small entries; two big leaders with a small residual; residual-first constructions with forced c₀ = 0; n = 0 near-boundary vectors with steps ≈ h; three comparable leaders plus a tail.

**Checks:** ID (identity), TARGET, A (tail = 1/8 ⇔ c₀ = 0), B (c₀ = 0 ⇒ ΣT = 0 and s < √2 − d), B2 (c₀ = 0 ⇒ s < Q/h), P (Lemma P conclusion), C (n = 0 ⇒ c₀ > 0 and strict), C-lowerbound (c₀ ≥ 1/(1+2v)), D (region: 100ΣT ≤ 99c₀; with v ≥ 10: 100ΣT ≤ 87c₀), G (evenness).

**Result: 0 violations in every run.** Equality cases: 155,714 total, every one with c₀ = 0, and conversely. Earlier runs at 22:54:02Z and 22:54:05Z crashed with a KeyError in my statistics code (exit 1); they are logged, and the reruns above supersede them.

## Not checked / deviations

- I did not re-run L1's T10 tables; I rely on blind_L1 for κ_n < 1.
- No mutation test of my own checks.
- Vectors longer than 16 were tested only in the (A, A, 1^{2A+1}) family and (160,158,18,1¹⁵).
- The (4,1,1,δ) estimate is by hand.
- This memo runs longer than one page because the task asked for full proofs.
- Nothing was committed or pushed.
