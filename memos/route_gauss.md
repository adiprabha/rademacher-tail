# Route G: normal approximation for the fine-step middle band (Phase 4, analysis worker, 2026-12-21)

Hints visible (HINTS_STATUS.md: released: true). Status: **G-BE CONDITIONAL** (on Tyurin, arXiv:0912.0726v1 Thm 7, and on the unreviewed verifier src/gauss_cert.py). **G-self PROPOSED** (complete proof below, but no independent rederivation yet). Neither is CHECKED.

## One-page core

**Definitions.** R = Σ w_iε_i is a finite Rademacher sum with Q = Σw_i² > 0, largest step m, and h > 0. Put x = Q/h², z = √x, μ = m/h (so μ ≤ z always), W = R/√Q, m′ = m/√Q = μ/z, L3′ = Σ|w_i|³/Q^{3/2} ≤ m′. S(R,h) is p ≥ H(A)+H(B)+H(C), with A, B, C as in C-0013. In W-units the four events are {|W| ≤ 1/z}, {|W| > α}, {|W| > β}, {|W| > γ}, where α = max(1+2μ, x)/z, β = max(1+2μ, x+½)/z, γ = max(1+4μ, 2x)/z.
Γ(z,μ) := 2Φ(1/z) − 1 − 2[Φ̄(α)+Φ̄(β)+Φ̄(γ)]. Γ_s(z,μ) := 2Φ((1−μ)/z) − 1 − 2[Φ̄(α−m′)+Φ̄(β−m′)+Φ̄(γ−m′)].

**Theorem G.** For every finite Rademacher residual R and every h > 0, with x = Q/h² > 0:
- (G-BE, CONDITIONAL) μ ≤ κ_BE(x) ⇒ S(R,h).
- (G-self, PROPOSED) μ ≤ κ_self(x) ⇒ S(R,h).

The κ are step functions. The certified per-cell values are in logs/gauss_cert_cells.txt (3840 cells of width 1/512 in z on [½, 8], sha256 dc6abc86…). In closed form, κ_BE = (91/500)z for z ≤ ½ and 22/125 for z ≥ 8; κ_self = (123/1000)z for z ≤ ½ and 27/250 for z ≥ 8. Clean envelopes, valid for **all x > 0**:
  **κ_BE(x) ≥ min(0.182·√x, 47/1024 = 0.0459)** and **κ_self(x) ≥ min(0.123·√x, 25/1024 = 0.0244)**.

| x band | ¼–.39 | .39–.56 | .56–.77 | .77–.88 | .88–1 | 1–1.13 | 1.13–1.27 | 1.27–1.56 | 1.56–2.25 | 2.25–3.06 | 3.06–4 | 4–6.25 | 6.25–9 | 9–16 | 16–64 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| min κ_BE | .1016 | .0830 | .0615 | .0566 | .0508 | **.0459** | .0479 | .0557 | .0703 | .0967 | .1201 | .1387 | .1621 | .1709 | .1758 |
| min κ_self | .0596 | .0371 | .0322 | .0293 | .0264 | **.0244** | .0273 | .0322 | .0400 | .0566 | .0723 | .0840 | .0996 | .1055 | .1074 |

**Proof in one paragraph.** By symmetry, p = 1 − 2P(W > 1/z) and H(u) = 2P(W > u/√Q). Then:
- BE: |P(W ≤ t) − Φ(t)| ≤ δ := 0.5606·L3′ ≤ 0.5606μ/z, so slack ≥ Γ(z,μ) − 8δ.
- Self: Lemma ZB (proved below; Stein solution plus a zero-bias coupling with |W* − W| ≤ m′) gives Φ(t−m′) − e ≤ P(W ≤ t) ≤ Φ(t+m′) + e with 8e ≤ (4+√(2π))·L3′ ≤ 6.5067μ/z. So slack ≥ Γ_s − 8e.
- Raising μ raises every cut, so Γ(z,μ) ≥ Γ(z,0). Dropping μ inside the maxima is therefore the safe direction (it only weakens the sufficient condition).
- κ is certified per z-cell by a μ-staircase of step 1/1024: termwise monotone lower bounds, exact-rational Φ enclosures on a 1/4096 grid, and integer comparisons. The pieces z ≤ ½ and z ≥ 8 are analytic.

How every error depends on the largest step: **only through m′ = m/√Q = μ/z**, linearly. BE gives 8δ ≤ 4.485·m′. Self gives 8e ≤ 6.507·m′, plus argument shifts of m′, which cost about 2φ(t_k)m′ per term (≈1.3m′ at x = 1). There is no h-dependence beyond the cut positions.

**Unit-vector corollary.** Sort |a₁| ≥ |a₂| ≥ |a₃| ≥ … with Σa_i² = 1. Put Q = 1−a₁²−a₂² and h = √2−|a₁|−|a₂|.
- If |a₃| ≤ min(0.0459·h, 0.182·√Q), then Pr(Σa_iε_i > √2) ≤ 1/8. CONDITIONAL on Tyurin.
- If |a₃| ≤ min(0.0244·h, 0.123·√Q), the same holds. PROPOSED.
- Proof: Q = 0 is E0. Otherwise h > 0, and S(R,h) ⇒ target by C-0013 (E7+E1). Here a = |a₁| ≥ b = |a₂| ≥ m = |a₃|.
- There is no restriction on a₁ or a₂. Combined with C-0006 (same Tyurin constant), the **whole gap 0.0826 < a_max < 2√2/3 is closed under the side condition on a₃ alone**. Not closed: any a_max in the gap with |a₃| > κ(x)·h. There the residual is coarse relative to h, and the uncovered set below applies.

**Coverage (src/gauss_cover.py, logs/gauss_cover.out).** The union G-BE ∪ Theorem R ∪ LP cells leaves uncovered exactly the feasible points (μ² ≤ x) with μ > κ_BE(x), with no table pair (c,z₀) of C-0018 having μ ≤ c and x ≥ z₀², and outside every OK cell of logs/lp_cert_VFT.out. On a 1/32 × 1/256 mesh (x ≤ 40, μ ≤ 1) this set:
- is **empty for μ ≤ 11/256**;
- starts at x ∈ (1.06, 1.13) for μ ∈ [11/256, 3/64];
- widens to (0.59, 1.5) at μ ≈ 1/16, (0.56, 3.44) at μ ≈ 1/8, (0.81, 6.31) at μ ≈ ¼, (1.13, 7.41) at μ ≈ ½, (1.56, 3.06) ∪ (3.56, 9.81) at μ ≈ ¾, and (2.19, 3.13) ∪ (4.81, ∞) at μ → 1.

The unconditional union (G-self ∪ R ∪ LP cells without Tomaszewski multipliers) is empty for μ ≤ 3/128.

**Worst example.** The minimum of κ is at z ≈ 1.04 (x ≈ 1.08). There the cut A = Q/h meets the p-window, and the Gaussian slack is smallest (Γ(1,0) ≈ 0.186). The smallest exact S slack seen inside the κ_BE region is 0.1767, at 1^600, h = 47/2 (μ = 0.0426, z = 1.042). The certificate itself is tight to its discretisation: at κ_cell, Γ − 8δ ≥ 7.1·10⁻⁵ (T3).

**Falsification tests (all passed; `python3 -m src.gauss_test`, logs/gauss_test.out).**
- T1: 14,670 exact checks of Lemma ZB and of Tyurin's bound at every atom of 59 laws, up to 1^801. Minimum ZB gap 0.0287; max |P−Φ|/L3′ seen 0.399.
- T2: 2,421 exact (R, h) instances in the band. Each satisfies S slack ≥ (certified Γ-bound − 8δ) and ≥ (Γ_s-bound − 8e). 1,996 instances lie inside κ_BE and all have S > 0.
- T3: 10⁴ random z (seed 20261221) at 100-digit decimal (NUMERICAL), compared with the certified Γ: minimum excess 7.4·10⁻⁷.

**Next step.**
- (1) An independent auditor reruns src/gauss_cert.py logic from the statement. Lemma ZB is the only new mathematics.
- (2) Make e non-uniform in t. The Stein term g_t = w f_t(w) is flat away from t, so a t-dependent bound on E|g_t(W) − g_t(W*)| would cut the tail errors. A lattice-aware first-order bound (error ≈ 2m′Σφ(t_k) ≈ 1.3m′ at x = 1 instead of 4.5m′) would push κ(1) to about 0.14 [CONJECTURAL]. Any uniform-Kolmogorov method is capped near κ(1) ≈ 0.186/(8·0.4) ≈ 0.058, because lattice sums have Kolmogorov distance ≈ 0.4m′ [heuristic].

**Sources.** No fetch this session. Tyurin, arXiv:0912.0726v1, Theorem 7 (p. 6, C ≤ 0.5606 for non-identically distributed summands) is relied on through memos/analysis.md and memos/audit_analysis.md, which record the fetch on 2026-12-21 (PDF sha256 24579581…). The Stein/zero-bias facts are classical (Chen–Goldstein–Shao); that book was not read, and everything is proved inline.

**Runs (logs/runs.jsonl).**

| utc | command | output sha256 | wall |
|---|---|---|---|
| 06:33:54 | gauss_cert | 27c9f332… | 43 s |
| 06:34:31 | gauss_test | f1d38e47… | 37 s |
| 06:35:04 | gauss_cover | 08080af7… | 33 s |

The src_sha256 changed between the first run and the other two (4be34863… → f00b21c4…) because another worker's file appeared in src/. The gauss_* files did not change. Their sha256: gauss_phi 30eb5d6b…, gauss_cert a2b38a32…, gauss_test f6337397…, gauss_cover 4f9dd673…. Total CPU was about 5 min on 1 core, including unlogged exploratory runs of the same scripts.

---

## Full proof

Throughout, w_i > 0 (signs are absorbed into ε_i, and zeros are dropped; neither changes the law). a_i = w_i/√Q, so Σa_i² = 1, W = Σa_iε_i, m′ = max a_i, and L3′ = Σa_i³ ≤ m′Σa_i² = m′. Then m′ = m/√Q = (m/h)/(√Q/h) = μ/z, and μ ≤ z because m² ≤ Q.

### 0. Reduction to the four probabilities
W is symmetric, so for s ≥ 0, P(|W| ≤ s) = 1 − 2P(W > s) and P(|W| > u) = 2P(W > u). Dividing by √Q (h/√Q = 1/z, A/√Q = α, and so on) gives
slack(S) := p − H(A) − H(B) − H(C) = 1 − 2P(W > 1/z) − 2[P(W > α) + P(W > β) + P(W > γ)].  (0)
Each P(W > t) equals 1 − P(W ≤ t). So an upper bound P(W > t) ≤ U(t) for all t ≥ 0 gives slack ≥ 1 − 2U(1/z) − 2ΣU(cut).
Cut monotonicity: α, β, γ are nondecreasing in μ. Hence replacing μ by any μ₀ ≤ μ inside the maxima can only lower the slack bound, and that is the safe direction.

### 1. G-BE
Tyurin's Theorem 7 states sup_t |P(W ≤ t) − Φ(t)| ≤ 0.5606·Σβ_j/σ³ for independent centred summands; here σ = 1 and β_j = a_j³. So U(t) = Φ̄(t) + δ with δ = 0.5606·L3′ ≤ 0.5606μ/z. By (0), slack ≥ Γ(z,μ) − 8δ ≥ Γ(z,μ) − 4.4848·μ/z.
**Cell bound.** Let z ∈ [z₁, z₂] and μ ≥ μ_j. Then:
- 2Φ(1/z) − 1 ≥ 2Φ(1/z₂) − 1;
- α = max((1+2μ)/z, z) ≥ max((1+2μ_j)/z₂, z₁);
- β = max((1+2μ)/z, z + 1/(2z)) ≥ max((1+2μ_j)/z₂, z₁ + 1/(2z₂));
- γ = max((1+4μ)/z, 2z) ≥ max((1+4μ_j)/z₂, 2z₁).
Φ̄ is decreasing, so these give Γ(z,μ) ≥ Γ_cell(μ_j).
**Staircase.** Suppose Γ_cell(μ_j) ≥ 8·0.5606·μ_{j+1}/z₁ for j = 0..J−1. Take μ ≤ μ_J and pick j with μ ∈ [μ_j, μ_{j+1}]. Then slack ≥ Γ_cell(μ_j) − 4.4848μ_{j+1}/z₁ ≥ 0. So κ_cell := μ_J.
**z ≤ ½.** Every cut argument is ≥ 1/z, so Γ ≥ 1 − 8Φ̄(1/z) ≥ 1 − 8Φ̄(2). Then μ ≤ c₀z with c₀ = (1−8Φ̄(2))/4.4848, rounded down to 91/500, suffices. (The bound Γ ≥ 1 − 8Φ̄(1/z) holds for every z.)
**z ≥ 8.** Here every cut argument is ≥ z. Also z(2Φ(1/z) − 1) ≥ 2φ(1/z) ≥ 2φ(1/8), because 2Φ(s) − 1 ≥ 2sφ(s). And 2z·3Φ̄(z) ≤ 6φ(z) ≤ 6φ(8) by Mills. So zΓ ≥ 2φ(1/8) − 6φ(8) ≥ 4.4848κ for κ = 22/125.

### 2. Lemma ZB (unconditional normal approximation)
**Statement.** For every real t, Φ(t − m′) − e ≤ P(W ≤ t) ≤ Φ(t + m′) + e, where e = (1 + √(2π)/4)·L3′/2. The same bounds hold for P(W < t), by taking left limits.
(a) **Stein solution.** f_t(w) = √(2π)e^{w²/2}Φ(min(w,t))Φ̄(max(w,t)). It is continuous and C¹ off w = t, and it satisfies f′(w) − w f(w) = 1{w ≤ t} − Φ(t) for w ≠ t. To verify, differentiate each piece using √(2π)e^{w²/2}φ(w) = 1.
(b) **|f′| ≤ 1, so f is 1-Lipschitz.** Use Mills ratio r(s) = Φ̄(s)/φ(s) ≤ 1/s for s > 0.
- w < t: f′ = w f + Φ̄(t).
  - If w ≤ 0, then w f = −|w|r(|w|)Φ̄(t) ∈ [−Φ̄(t), 0].
  - If 0 < w < t, then 0 ≤ w f ≤ wΦ(w)Φ̄(w)/φ(w) ≤ Φ(w), so 0 ≤ f′ ≤ Φ(w) + Φ̄(t) ≤ 1.
- w > t: f′ = w f − Φ(t).
  - If w > 0, then w f = w r(w)Φ(t) ∈ [0, Φ(t)].
  - If t < w ≤ 0, then |w f| ≤ |w|Φ(|w|)Φ̄(|w|)/φ(|w|) ≤ Φ(|w|), so f′ ∈ [−Φ(|w|) − Φ(t), 0] ⊂ [−1, 0], because Φ(t) ≤ Φ(w) = 1 − Φ(|w|).
(c) **0 < f ≤ c := √(2π)/4.**
- Symmetry: f_t(w) = f_{−t}(−w), so take t ≥ 0.
- On w < t: e^{w²/2}Φ(w) is increasing, since its derivative is e^{w²/2}(wΦ(w) + φ(w)) = e^{w²/2}∫_{−∞}^w Φ > 0.
- On w > t: e^{w²/2}Φ̄(w) is decreasing, since its derivative is e^{w²/2}(wΦ̄(w) − φ(w)) < 0 by Mills (trivially for w ≤ 0).
- So sup_w f_t = f_t(t) = √(2π)G(t), where G(t) = e^{t²/2}Φ(t)Φ̄(t).
- **Lemma G**: G ≤ ¼ on [0, ∞). Proof in three ranges:
  - (i) t² ≤ 6/25. Write G = (¼ − (Φ−½)²)e^{t²/2}, and note Φ(t) − ½ ≥ tφ(t). With e^{s/2} − 1 ≤ (s/2)e^{s/2}, it suffices that e^{s} ≤ 4/π, which is checked exactly at s = 6/25.
  - (ii) t ∈ [12/25, 8/5]. Cells of width 1/4096 with G ≤ e^{t₂²/2}Φ(t₂)Φ̄(t₁); the worst value is 0.24244.
  - (iii) t ≥ 8/5. G ≤ e^{t²/2}Φ̄(t) ≤ 1/(t√(2π)) < ¼, since 2π > 25/4.
  The function is `gauss_phi.lemma_G`.
(d) **Zero-bias coupling.** Let V ~ U[0,1] and I with P(I=i) = a_i² be independent of each other and of ε. Put W* = W − a_Iε_I(1−V) = W^{(I)} + a_Iε_IV.
- Given ε_i, the variable a_iε_iV is uniform on [0,a_i] or on [−a_i,0], so it is uniform on [−a_i, a_i] and independent of W^{(i)}.
- For Lipschitz f: E[a_iε_i f(W)] = (a_i/2)E[f(W^{(i)}+a_i) − f(W^{(i)}−a_i)] = a_i²E f′(W^{(i)} + U_i). Summing gives E[W f(W)] = E f′(W*).
- W* has a density, because given (ε, I) it is uniform on an interval of length a_I > 0. So the Stein equation holds a.s. at W*.
(e) Let g(w) = w f(w). Then P(W* ≤ t) − Φ(t) = E[f′(W*) − W*f(W*)] = E[g(W) − g(W*)]. Also |g(w+u) − g(w)| = |u f(w+u) + w(f(w+u) − f(w))| ≤ (|w| + c)|u|. W, I and V are independent, and E|W| ≤ 1, so |P(W* ≤ t) − Φ(t)| ≤ E[(|W| + c)·a_I(1−V)] ≤ (1 + c)·L3′·½ = e.
(f) |W − W*| ≤ a_I ≤ m′. Hence {W* ≤ t − m′} ⊂ {W ≤ t} ⊂ {W* ≤ t + m′}, and (e) finishes the proof. ∎

### 3. G-self
By Lemma ZB, U(t) = Φ̄(t − m′) + e. By (0), slack ≥ Γ_s(z,μ) − 8e, and 8e = 4(1+c)L3′ ≤ (4 + √(2π))μ/z ≤ K_s·μ/z with K_s := 4 + ⌈√(2π)⌉_rational = 6.50663.
Since 1 + 2μ − μ = 1 + μ, the shifted arguments are:
- α − m′ = max((1+μ)/z, z − μ/z);
- β − m′ = max((1+μ)/z, z + (½−μ)/z);
- γ − m′ = max((1+3μ)/z, 2z − μ/z).
**Cell bound** for z ∈ [z₁, z₂] and μ ∈ [μ_j, μ_{j+1}], with μ_{j+1} < ½: (1−μ)/z ≥ (1−μ_{j+1})/z₂, together with the lower bounds max((1+μ_j)/z₂, z₁ − μ_{j+1}/z₁), max((1+μ_j)/z₂, z₁ + (½−μ_{j+1})/z₂) and max((1+3μ_j)/z₂, 2z₁ − μ_{j+1}/z₁). The staircase is as in §1 with K_s·μ_{j+1}/z₁.
**z ≤ ½, μ ≤ c₁z.** The first argument is ≥ 2 − c₁, the tail arguments are ≥ 1/z ≥ 2, and μ/z ≤ c₁. So slack ≥ 2Φ(2−c₁) − 1 − 6Φ̄(2) − K_s c₁, which is ≥ 0 at c₁ = 123/1000.
**z ≥ 8, μ ≤ κ ≤ ¼.** z(2Φ((1−μ)/z) − 1) ≥ 2(1−κ)φ(1/8). Every tail argument is ≥ y := z − κ/z ≥ 7, and zΦ̄(y) ≤ (z/y)φ(y) ≤ (256/255)φ(7). So the condition is 2(1−κ)φ(1/8) − 6(256/255)φ(7) ≥ K_sκ, which holds at κ = 27/250.

### 4. Rigour of the numerics (src/gauss_phi.py, src/gauss_cert.py)
- Φ(j/4096) for 0 ≤ j ≤ 8·4096 is enclosed by the Taylor series of Φ − ½ in 320-bit fixed point with two directed-rounding sequences. Truncation starts once k > t²/2 + 1, where the terms are monotone, and the bracket is widened by the next term.
- 1/√(2π) comes from Machin π (src.ana_diffuse.PI, audited) and isqrt. Outputs are rounded outward to 2⁻⁹⁶.
- Lookups use Φ(t) ≥ Φ(⌊4096t⌋/4096) and Φ̄(t) ≤ Φ̄(⌊4096t⌋/4096), and arguments above 8 are clipped to 8; all of these are valid by monotonicity.
- All cut arguments are exact Fractions. Comparisons are integer against ⌈8·0.5606·μ_{j+1}/z₁·2⁹⁶⌉ (resp. K_s), so floats never decide anything.
- Exact spot values agree with erfc to double precision (e.g. Φ̄(1) = 0.158655…).
- First thing an auditor should recheck: the idx/rounding helpers and the staircase loop. Each is ~10 lines.
