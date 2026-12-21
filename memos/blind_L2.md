# Blind rederivation L2, round 5 (reviewer L2)

## Stage 1 (blind)

Stage 1 started 2026-12-21 22:14:09Z (`date -u`). Files read before the freeze: CLAUDE.md, TARGET.md, claims/README.md, memos/packet_round5.md, src/runlog.py, HINTS_STATUS.md (first 5 lines only, to check the hint rule; HINTS.md was not opened). I also ran `ls src logs memos | head -80`, which showed file names only (no contents), mostly logs/aud* names. I opened no forbidden file.

Labels. Every proof below is mine, written from the packet statement alone (PROVED-BLIND). Numerical parts are EXACT-FINITE with rigorous rational enclosures. Nothing here is CHECKED until a second reviewer agrees.

### Definitions used throughout (Setup T)
Y = Σ wᵢεᵢ with 0 ≤ wᵢ ≤ 1, and v = Σwᵢ². f = f_x is the ramp: 0 on (−∞, x−1], slope ½ on [x−1, x+1], 1 on [x+1, ∞). f is nondecreasing and ½-Lipschitz. p_x = Pr(|Y−x| ≤ 1). Y is symmetric, so p_{−x} = p_x. For x ≥ 0 put g(y) = f(y) − f(−y). Then g is nondecreasing, g ≥ 0 on y > 0, and g = 1 on y ≥ x+1 (because −y ≤ −(x+1) ≤ x−1). If x ≥ 1 then g = f on y > 0. If 0 ≤ x < 1 then g(y) = min(y, f(y)) on y > 0.

**Key pointwise fact (K).** Fix t ≥ 0, a real number u and w ∈ (0, 1]. Put I± = 1[|u ± w − x| ≤ 1]. Then
e^{tu}(f(u+w) − f(u−w)) ≤ w·cosh(tw)·e^{t(x+1)}·(I₊ + I₋).

Proof. The quantity Δf := f(u+w) − f(u−w) satisfies 0 ≤ Δf ≤ w, by monotonicity and the Lipschitz bound.
(i) Suppose I₊ = I₋ = 0 and Δf > 0. Then u+w > x−1 and u−w < x+1, and neither endpoint lies in [x−1, x+1]. So u−w < x−1 and u+w > x+1, which gives 2w > 2. That is impossible because w ≤ 1. (This is the only place where w ≤ 1 is used.)
(ii) Suppose I₊ = 1. Then u ≤ x+1−w ≤ x+1, so e^{tu} ≤ e^{t(x+1)}, and Δf ≤ w ≤ w·cosh(tw).
(iii) Suppose I₋ = 1 and I₊ = 0. If u ≤ x+1, argue as in (ii). If u > x+1, put s = u−(x+1) ∈ (0, w]. Then f(u+w) = 1 and Δf = (w−s)/2, so the left side is e^{t(x+1)}·e^{ts}(w−s)/2 ≤ e^{t(x+1)}·w·e^{tw}/2 ≤ e^{t(x+1)}·w·cosh(tw). ∎

### T1 — PROVED-BLIND (every real t and x)
F is a finite sum of smooth terms, and F′(t) = E[Y e^{tY} f(Y)] = Σᵢ wᵢ E[εᵢ e^{tY} f(Y)]. Condition on Yᵢ and write a = e^{twᵢ}, b = e^{−twᵢ}, A = f(Yᵢ+wᵢ), B = f(Yᵢ−wᵢ). Then E[εᵢ e^{tY} f(Y) | Yᵢ] = ½e^{tYᵢ}(aA − bB) and E[e^{tY} f(Y) | Yᵢ] = ½e^{tYᵢ}(aA + bB). Using tanh = (a−b)/(a+b):
(aA − bB) − tanh·(aA + bB) = 2ab(A−B)/(a+b) = (A−B)/cosh(twᵢ).
Multiply by wᵢ, take expectations and sum over i. (wᵢ = 0 terms vanish.) ∎

### T2 — PROVED-BLIND (t ≥ 0, every real x)
For t ≥ 0 and w ≥ 0 we have tanh(tw) ≤ tw, and F ≥ 0. So Σwᵢ tanh(twᵢ)F ≤ vtF. By T1 it is enough to bound the right side of T1. By (K), with u = Yᵢ, it is at most
½Σwᵢ·wᵢ·e^{t(x+1)}·E[I₊ + I₋] = Σwᵢ²·e^{t(x+1)}·Pr(|Y−x| ≤ 1) = v·e^{t(x+1)}·p_x,
because Y = Yᵢ ± wᵢ with probability ½ each. Hence F′ − vtF ≤ ve^{t(x+1)}p_x.

The range t ≥ 0 is necessary. Take a single weight w = 1, x = ½, t = −2. Then F = (3/8)e^t, and F′ − vtF = (9/8)e^{−2} > ½e^{−3} = v·e^{t(x+1)}·p_x. So T2 is false for t < 0, but the packet states it only for t ≥ 0.

### T3 — PROVED-BLIND
(a) Every real x. By symmetry of Y, E[1_{Y>0}·Y·(f(Y) − f(−Y))] = E[Y f(Y)] = F′(0). By T2 at t = 0, F′(0) ≤ v·p_x.
(b) x ≥ 0. The integrand Y·g(Y) is ≥ 0 on Y > 0 and equals Y ≥ x+1 on Y ≥ x+1. So (x+1)·Pr(Y ≥ x+1) ≤ v·p_x.
(c) x ≥ 0. F(0) = Ef(Y) ≤ Pr(Y > x+1) + p_x. By (b), Pr(Y > x+1) ≤ v·p_x/(x+1) ≤ v·p_x. ∎
v = 0 is fine: Y ≡ 0, and both sides of (b) vanish for x ≥ 0.

### T4 — PROVED-BLIND (uses T2, T3(c); needs x ≥ 0; (H-ord) not used)
Put G(t) = e^{−vt²/2}F(t). By T2, G′ ≤ v·e^{t(x+1) − vt²/2}·p_x for t ≥ 0. So
F(D) ≤ e^{vD²/2}·p_x·[(1+v) + v∫₀^D e^{t(x+1) − vt²/2}dt], using T3(c) for G(0).
Since T ≥ x+1, f = 1 on {Y > T}. Markov's inequality then gives Pr(Y > T) ≤ e^{−DT}F(D) ≤ e^{−D(v+Δ′+z)}F(D).
Since x ≤ Δ′+η and 0 ≤ t ≤ D, we have e^{−DΔ′}e^{t(x+1)} ≤ e^{t(1+η)}. Also e^{−DΔ′}(1+v) ≤ 1+v.
Multiplying out gives exactly C_η(D,v)·e^{−Dz}·p_x. ∎ (z may be any real; v = 0 is fine.)

### T5 — PROVED-BLIND
(a) For n = 2r, balanced means Σs = 0, so B_n = C(2r, r). For n = 2r−1, balanced means Σs = ±1, so B_n = C(2r−1, r) + C(2r−1, r−1) = C(2r, r). For n = 0 the empty vector has sum 0, so B₀ = 1.
(b) Write b_l = 1 + c_l with c_l ≥ 0. Then Δ = Σ b_l c_l ≥ Σc_l. So |Z_s| ≤ |Σs_l| + Σc_l ≤ (n mod 2) + Δ.
(c) 2ⁿ·Pr(|Y+Z| ≤ 1) = Σ_s Pr(|Y+Z_s| ≤ 1) ≥ Σ_{balanced s} p_{−Z_s} = Σ_{balanced s} p_{|Z_s|} ≥ B_n·p. (The middle equality uses symmetry of Y.) n = 0 is fine. ∎

### T6 — PROVED-BLIND
Z_s = L − 2Σ_{neg} b_l, and Σ_{neg} b_l ≥ j.
- t₂ − Z_s = v + Δ + (d−1)²/2 + 2Σ_{neg} b_l ≥ v + Δ + 2j.
- t₃ − Z_s: the same with (d+1)²/2 ≥ ½ (this uses d ≥ 0).
- t₄ − Z_s = 2v + L + 2Δ + d² + 2Σ_{neg} b_l ≥ v + Δ + n + 2j (this uses L ≥ n, v ≥ 0, Δ ≥ 0, all from b_l ≥ 1). ∎

### T7 — PROVED-BLIND (numerical part EXACT-FINITE, rigorous)
(i) Write h(t) = (1+η)t − vt²/2. Then ∫₀¹e^{h} ≤ ∫_ℝ e^{h} = e^{(1+η)²/(2v)}√(2π/v). So for η ∈ {0,1},
C_η(1,v) ≤ U(v) := e^{−v/2}(1+v) + e^{−v/2 + 2/v}√(2πv).
Both terms decrease for v > 1: the first has derivative proportional to 1 − (1+v)/2, and the second has log-derivative −½ − 2/v² + 1/(2v) < 0. The run gives U(10) ≤ 0.139352 < 1/6 (rational enclosure, π < 355/113).
(ii) C(2m+2, m+1)/C(2m, m) = 2(2m+1)/(m+1) ≥ 3 for m ≥ 1, and C(2,1) = 2. So C(2m, m) ≥ 2·3^{m−1}. Put a = 1+e^{−2}. The run gives a² ≤ 1.28899 ≤ 2 < 3, so a^{2m} ≤ 2·3^{m−1}. With T5(a) and r = ⌈n/2⌉ this gives aⁿ ≤ a^{2r} ≤ B_n; n = 0 is trivial. ∎

### T8 — PROVED-BLIND (uses T3(a) in the g-form; x ≥ 0 needed; (H-ord) not used)
Hypotheses: T = v + Δ′ with Δ′ ≥ 0 and 0 ≤ x ≤ Δ′+1. Hence T ≥ v and T ≥ x−1+v. Recall E[Y g(Y) 1_{Y>0}] ≤ v·p_x, with a nonnegative integrand.

Case 1: T ≥ x+1. On Y > T we have g = 1, so T·Pr(Y > T) ≤ v·p_x. Since T ≥ max(v, 1), this gives Pr(Y > T) ≤ p_x. The same holds for T+½. Adding, LHS ≤ 2p_x.

Case 2: T < x+1. Then v ≤ T < x+1 and T > x−1. Put
- P1 = Pr(x−1 ≤ Y ≤ T), P3 = Pr(T < Y ≤ min(T+½, x+1)),
- P2′ = Pr(T+½ < Y ≤ x+1), A = Pr(Y > x+1).
Then LHS = P3 + 2P2′ + 2A and 2p_x ≥ 2P1 + 2P3 + 2P2′. So it suffices to show A ≤ P1 + P3/2.
Bounds on g: g(T) ≥ v/2. (If x ≥ 1, f(T) = (T−x+1)/2 ≥ v/2. If x < 1, g(T) = min(T, f(T)) ≥ T/2.) Similarly g(T+½) ≥ (v+½)/2.
On (T, x+1], y·g(y) ≥ T·g(T) ≥ v²/2. On (T+½, x+1], y·g(y) ≥ (v+½)²/2 ≥ v, because (v+½)² − 2v = (v−½)² ≥ 0.
So (x+1)A ≤ v·p_x − Σ_{y∈(T,x+1]} y·g(y)·P(y) ≤ v·P1 + (v − v²/2)·P3 + 0·P2′.
Divide by x+1 > v and x+1 ≥ 1, and use v − v²/2 ≤ ½. This gives A ≤ P1 + P3/2. ∎
(This argument also shows Pr(Y > T) ≤ p_x in Case 1. The tight constant (v−½)² appears at v = ½.)

### T9 — PROVED-BLIND (from T4, T5(b), T6, T8; needs n ≥ 3 only for the t₄, j = 0 term; (H-ord) not used)
Let x* = |Z_{s*}| for a balanced minimiser s*, so p = p_{x*}. By T5(b), 0 ≤ x* ≤ Δ + η. R is symmetric and t_k ≥ 0, so Pr(|R| > t) = 2Pr(R > t) = 2·2^{−n}·Σ_s Pr(Y > t − Z_s).

j = 0, t₂ and t₃: here Z_s = L. By T6, t₂ − L ≥ v+Δ and t₃ − L ≥ v+Δ+½. T8 with Δ′ = Δ and x = x* ≤ Δ+1 gives a sum ≤ 2p. With the factor 2 this is the "4".

Remaining terms: apply T4 with Δ′ = Δ, x = x*, η = n mod 2, T = t − Z_s and z = 2j, 2j+½, or 2j+n (all from T6). The condition T ≥ x*+1 holds because T ≥ v+Δ+2 for j ≥ 1, and T ≥ v+Δ+3 for t₄ with j = 0 when n ≥ 3; both are ≥ Δ+η+1.

Summing C(n, j)·e^{−Dz} over j gives ((1+q)ⁿ − 1), e^{−D/2}((1+q)ⁿ − 1) and e^{−nD}(1+q)ⁿ. ∎ (Any D > 0.)

### T10 — PROVED-BLIND (EXACT-FINITE rigorous enclosure plus analytic tails)
Method (src/r5L2_t10.py):
- e^x for x ≥ 0 is bracketed by S_N(x) ≤ e^x ≤ S_N(x) + x^{N+1}/(N+1)!·(1 − x/(N+2))^{−1}, with N ≥ 3x+25. For x < 0 use reciprocals. Arguments and results are rounded outward to 2^{−64}.
- h is concave, so on a t-cell [a, b] the maximum of h is at an endpoint or at the vertex, and the minimum is at an endpoint.
- On a v-cell [va, vb]: C ≤ e^{(D²/2−D)va}·(1 + vb + vb·I_up(va)). This holds because D²/2 − D ≤ 0 for D ∈ {2, 3/2}, and the integral decreases in v.
- Tail v ≥ 8 (D = 3/2): C ≤ e^{−3v/8}(1+v) + e^{−3v/8 + (1+η)²/(2v)}√(2πv). Both terms decrease for v > 5/3; the log-derivative of the second is −3/8 − (1+η)²/(2v²) + 1/(2v) < 0 for v > 4/3.

(a) Results (logs/r5L2_t10.out):

| row | v range | bound found | packet bound |
|---|---|---|---|
| C₀(2, v) | [0, 7/2] | ≤ 8.39871 | 9 |
| C₁(2, v) | [0, 7/2] | ≤ 11.79496 | 61/5 |
| C₀(3/2, v) | [7/2, 8] | ≤ 2.26098 | 3 |
| C₀(3/2, v) | [8, ∞) | ≤ 0.8238 | 3 |
| C₁(3/2, v) | [7/2, 8] | ≤ 3.10064 | 31/8 |
| C₁(3/2, v) | [8, ∞) | ≤ 0.9013 | 31/8 |

All hold. v = 7/2 is covered by both rows.

(b) The bracket increases in C and in q. Using rational upper bounds for q, e^{−D/2} and e^{−nD}, the run checks the bracket < B_n exactly for n = 3..60 for each (row, parity). The smallest margin is 0.0684 at n = 3 (row D = 2, C = 61/5, bracket ≤ 5.9316 < 6).

For n > 60 put m = ⌈n/2⌉ ≥ 31. Then bracket ≤ 4 + K·a^m, with K = 2C(1 + e^{−D/2} + e^{−3D}) and a = (1+q)² < 3. Also B_n ≥ 2·3^{m−1} (T7(ii)). Put H(m) = 2·3^{m−1} − K·a^m − 4. Then H(31) > 0 for all four rows, and H(m) > 0 implies H(m+1) − H(m) = 4·3^{m−1} − K·a^m(a−1) > 2K·a^m − 2K·a^m ≥ 0. So H > 0 for all m ≥ 31. ∎

### Theorem 3 (scaled) — PROVED-BLIND from T1–T10; (H-ord) NOT used
- Case n ≥ 3 (any v ≥ 0). Choose the T10 row containing v. T9 and T10(a) give C_η(D,v) ≤ the row constant. The bracket is monotone in C, so T10(b) gives 2ⁿ·Σtails ≤ p·bracket ≤ p·B_n. T5(c) then gives p·B_n ≤ 2ⁿ·Pr(|R| ≤ 1). If p = 0 both sides are 0. Uses T2–T6, T8, T9, T10, and T5(a) inside T10.
- Case v ≥ 10 (any n ≥ 0, including n = 0, 1, 2). Take D = 1, η = n mod 2 and x* as in T9. Every term, including j = 0, has T ≥ v+Δ ≥ Δ+η+1 ≥ x*+1, so T4 applies to all of them; T8 is not needed. Then 2ⁿ·Σtails ≤ 2C·p·(1+q)ⁿ·(1 + e^{−1/2} + e^{−n}) ≤ 6C·p·(1+e^{−2})ⁿ < p·B_n ≤ 2ⁿ·Pr(|R| ≤ 1). Uses T4, T5(b, c), T6, T7.

Edge cases checked in the argument: t_k ≥ 0, so the two-sided tail doubles; n = 0 (B₀ = 1, Z = 0); weights 0 (harmless); weights 1 (only (K)(i), which uses w ≤ 1 non-strictly); b_l = 1 (Δ contribution 0); d = 0.

### S1 — PROVED-BLIND
θᵢ = tuᵢ ∈ [0, 3π/2). For i ∉ J, θ ∈ [0, π/2] and 0 ≤ cos θ ≤ e^{−θ²/2}. (ψ(θ) = log cos θ + θ²/2 has ψ(0) = 0 and ψ′ = θ − tan θ ≤ 0; at π/2 the cosine is 0.) For i ∈ J, θ − π ∈ (−π/2, π/2), so cos θ = −cos(θ−π) ∈ [−e^{−(θ−π)²/2}, 0]. Hence
|φ| ≤ exp(−½[t²Σuᵢ² − 2πtΣ_J uᵢ + qπ²]) ≤ exp(−½[t² + qπ² − 2πtU]),
using t > 0 and U ≥ Σ_J uᵢ. If φ ≠ 0, every factor is nonzero; the factors outside J are > 0 and those in J are < 0, so the sign is (−1)^q. q = 0 is fine. ∎

### S2 — PROVED-BLIND (strict inequality in fact)
Since J is a proper subset of I, pick k ∈ I∖J; then u_k > δ. By Cauchy–Schwarz, Σ_J uᵢ ≤ √q·√(1 − u_k²) < √(q(1−δ²)) when q ≥ 1, and q = 0 gives 0 ≤ 0. If such a J exists then δ < u_k ≤ 1, so the square root is real. ∎

### S3 — PROVED-BLIND
All θᵢ ∈ [0, π/2), so cos θᵢ > 0. ψ(θ) = log cos θ + θ²/2 is decreasing and concave on [0, π/2) (ψ″ = 1 − sec²θ ≤ 0). Then
log φ ≤ Σ_I ψ(θᵢ) − t²/2   (using ψ ≤ 0 off I, and Σuᵢ² = 1)
     ≤ k·ψ(tD/k) − t²/2   (Jensen)
     ≤ k·ψ(tS/k) − t²/2   (0 ≤ tS/k ≤ tD/k < π/2, ψ decreasing).
The last line equals log[cos(tS/k)^k·e^{−t²(1−S²/k)/2}]. k = 1 and S = 0 are fine: they give φ ≤ e^{−t²/2}. ∎

### Falsification (exact)
src/r5L2_falsify.py, seed 20261221, 3000 instances (logs/r5L2_falsify.out, sha256 de62b598…0b90947). Counts are pass/fail/undecided:

| statement | pass | fail | undecided |
|---|---|---|---|
| T3 | 93430 | 0 | 0 |
| T8 | 89655 | 0 | 0 |
| T2 (rigorous exp enclosure) | 1000 | 0 | 0 |
| T4 (rigorous lower bound of RHS) | 1000 | 0 | 0 |
| Theorem (n ≥ 3 or v ≥ 10) | 1266 | 0 | 0 |
| Theorem outside its hypotheses (informational) | 1774 | 0 | 0 |

Runs (logs/runs.jsonl): `python3 -m src.r5L2_t10` (utc 2026-12-21T22:23:04, output sha256 5f84b291…0ba9290), and `python3 -m src.r5L2_falsify 20261221 3000` (output sha256 de62b598…0b90947). An unlogged smoke run `src.r5L2_falsify 1 60` and a scratch exploration (/tmp/claude-0/s/575874993120/scratchpad/t8explore.py, not logged) were also run. The exploration suggested the stronger Pr(Y > T) ≤ p_x, which I proved only in Case 1.

Not checked: the theorem for n ≤ 2 with v < 10 (outside its statement), and whether (H-ord) is ever needed (it is not, for anything above).

### Stage 1 frozen
`date -u`: Mon Dec 21 22:26:04 UTC 2026. `sha256sum memos/blind_L2.md` (of the file up to and excluding this subsection): 739d6d9ad0a11e89ebb8098506aed85b308c2ca1d7cf883ae7b71307adf7f349. Nothing above this line is edited after the freeze.

## Stage 2 (after the freeze; started 22:26Z)

What I read: memos/external_round3.md lines 2108–2433, 530–604 (to find (9) and (10)), and memos/external_round4.md lines 478–552. Statuses below that depend on this reading are PROVED-AFTER-READING; everything in Stage 1 stays PROVED-BLIND.

### (i) Fidelity: packet statement versus what the author states and uses
1. **T1/T2/T3, range of x.** The author fixes "any x ≥ 0" (l. 2146). The packet allows every real x for T1, T2 and the first part of T3. The packet is stronger here, and still true (Stage 1).
2. **T2, range of t.** (23) is stated with no range of t, but its proof uses tanh(tw) ≤ tw and e^{tYᵢ} ≤ e^{t(x+1)}, and both need t ≥ 0. The packet's t ≥ 0 is the correct reading. The statement is false for t < 0 (Stage 1 counterexample). Nothing uses t < 0, since (25) only integrates over [0, D].
3. **T3, tail notation.** The author writes Q_Y(x+1), and Q_Y is not defined in the lines I may read. The packet uses Pr(Y ≥ x+1), which is at least as strong. True either way.
4. **T4 versus (25).**
   - The author has the actual Δ; the packet has an arbitrary Δ′ ≥ 0 (more general, true).
   - The author does not state η ≥ 0, z ∈ ℝ or x ≥ 0 at (25); x ≥ 0 comes from l. 2146. The packet makes them explicit.
   - Q_Y(T) may be the strict or the non-strict tail. My proof covers both, because f = 1 on Y ≥ T ≥ x+1.
5. **T5.** The author has b_l > 1; the packet has b_l ≥ 1 (more general). The packet adds B₀ = 1, which the author never states but needs for n = 0 in the case v ≥ 10. The symmetry p_{Z} = p_{|Z|} is used silently at l. 2216.
6. **T6 = (26).** Faithful. Uses d ≥ 0 and b ≥ 1, both available.
7. **T7.** Faithful as a statement. The author's route differs (see (iii)).
8. **T8 = (27).**
   - The author proves it only for T = v+Δ and x = x* ≤ Δ+η ≤ Δ+1, x ≥ 0. The packet generalises to Δ′ and any x ∈ [0, Δ′+1]; still true.
   - The author's "p" is p_{x*}.
9. **T9 = (28).**
   - The author never checks T ≥ x+1 for the t₄, j = 0 term ("For all the remaining thresholds use (25)", l. 2320). It holds because n ≥ 3: T ≥ v+Δ+3 ≥ x*+1.
   - The packet's explicit n ≥ 3 in T9 is the correct hypothesis. With n = 1 and v < 1 the T4 hypothesis can fail.
10. **T10.** The table matches the packet exactly. The author's (b) uses the same row convention.
11. **(H-ord)** is used neither by the author nor by me. It encodes a₂ ≥ |aᵢ| for i ≥ 3, since (t₂ − 1)/2 = a₂/h in scaled units. Theorem 3 does not need it.
12. **S1.** The packet's statement matches l. 495–498. The author cites "the previous signed upper bound" from an earlier section I did not read. The packet adds t > 0 explicitly (the author has t = jω).
13. **S2.** The packet covers only the branch q < k of the author's U (l. 504–510). The other branches are not in the packet: qc (trivial), √q − 35/1000 when q = k ≤ 16 (from the row hypothesis D ≤ √k − 35/1000), and √q when q > 16 (Cauchy–Schwarz). Each is a one-line argument, but none of them is covered by S2. The facts J ⊆ I and tc < 3π/2 at t ≤ t* (l. 495) are also not covered.
14. **S3.** The author has I = {uᵢ > δ}; the packet allows any nonempty I (more general, true). Faithful otherwise.

### (ii) Completeness: what the author's Theorem 3 uses beyond T1–T10
T1–T10 imply Theorem 3 (scaled) with no gap (Stage 1). The passage from l. 2112–2129 to Setup T is not covered by any T-lemma. It needs:
- (a) h > 0, so that v and n are defined. If h = 0, then (10) forces d = V = 0, so R ≡ 0 and (9) is trivial. The theorem statement does not mention this case.
- (b) Replacing aᵢ by |aᵢ| (sign symmetry of the law of R). Not stated.
- (c) Scaling by h. Then wᵢ = |aᵢ|/h ≤ 1 (the boundary |aᵢ| = h goes into Y with w = 1), b_l = |a_l|/h > 1, d_packet = d/h ≥ 0, and V_packet = Var(R)/h² = v + L + Δ.
- (d) The identities (10). I rederived them: H = h + a + b, d = a − b and H² = 2(a² + b² + V) give 2hH = h² + d² + 2V. Then H − d = h + 2b = V/h + (d−h)²/(2h), H + d = V/h + (d+h)²/(2h), and 2H − h = (2V + d²)/h. Dividing by h gives exactly the packet's t₂, t₃, t₄.

With (a)–(d), which I checked, T1–T10 certify the author's Theorem 3 as stated. These steps are elementary but should be written into the packet as a lemma "T0".

### (iii) Differences from the author's proof, and errors
- **T2.** The author's case split (Yᵢ ≤ x+1 versus Yᵢ > x+1, factor 2e^{t(x+1)}·wᵢ/2) is the same as my (K) in coarser form. Correct.
- **T7(i).** The author bounds the integral by 1·e^{2/v} and gets e^{−v/2}(1 + 9v/4), using e^{0.2} < 5/4 and e^5 > 141. At v = 10 this is 23.5·e^{−5} < 23.5/141 = 1/6 exactly, so the margin rests only on e^5 > 141 (true: e^5 ≈ 148.4). This is correct; mine uses the Gaussian integral and gives 0.1394.
- **T7(ii).** The author uses B_n ≥ 2^{n/2} and 1+e^{−2} < √2; I used C(2m, m) ≥ 2·3^{m−1}. Both are correct.
- **T8.** The author uses one pointwise linear inequality: 1_{y>T} + 1_{y>T+½} ≤ α·1_{|y−x|≤1} + β·y·g(y) with β = 2/(x+1) and α = 2 − βv. I rechecked every y-range: y ≥ x+1; window parts y ≤ T, (T, T+½], > T+½; y ≤ x−1 (using x−1 ≤ Δ ≤ T); y ≤ 0. I also rechecked the bounds v·min(v/2, 1) ≥ v − ½ and (v+½)·min((v+½)/2, 1) ≥ v. Correct, and shorter than my band decomposition. Both rest on the same identity (v−½)² ≥ 0.
- **T10(a), row 1.**
  - The author's method is a trapezoid rule plus the chord-excess factor e^{v/72}, convexity of I_η in v, and degree-2 Bernstein coefficients. I checked the formulas.
  - I checked every table entry M_i against my rigorous enclosures (src/r5L2_table.py, logs/r5L2_table.out, sha256 fcc163c6…11dd375): all 16 are valid upper bounds.
  - The Bernstein maxima are 87/10 (η = 0) and 61/5 (η = 1). So the author's 61/5 is attained exactly by the certificate (zero slack, non-strict). T10(a) only claims ≤, so this is fine. The true supremum is ≤ 11.795 (my run).
- **T10(a), row 2.** The author uses a crude bound (length × peak), e^{4/7} < 9/5 and e^{1/7} < 7/6. This gives about 3.754 ≤ 31/8 and 2.859 ≤ 3 at v = 7/2. Monotonicity holds for v ≥ 8/3. Correct.
- **T10(b).** I checked the author's rational stand-ins: e⁴ > 54, e^{−1} ≤ 3/8, e⁶ > 400, e^{−3} ≤ 1/20, e^{−3/4} ≤ ½, e^{4.5} > 80, e⁸ > 2000, e^{−7.5} ≤ 1/1000. I also checked G₅ ≈ 14.14 and G₆ ≈ 16.48, both < 20; G_{n+2} < 2G_n, since 2G_n − G_{n+2} = −32.6 + 32.87·(21/20)ⁿ > 0; and B_{n+2} ≥ 2B_n. Correct.
- **S3.** The author bounds via the Taylor upper estimate at the mean μ = D/k and then shows monotonicity in D (derivative −t·tan(tD/k) + t²D/k ≤ 0). I used Jensen for ψ = log cos + θ²/2 and then monotonicity of ψ. These are equivalent.

I found no wrong step in the author's proof of Theorem 3. The only repairs are presentational: state t ≥ 0 in (23); state n ≥ 3 where (25) is applied to the t₄, j = 0 term; define Q_Y; and handle h = 0 and sign symmetry in the passage to scaled units.

Run logged in Stage 2: `python3 -m src.r5L2_table` (output sha256 fcc163c6f41c0f7804842ad8b1b4d558b2481b3d5ec4a42110919bf1e11dd375).
