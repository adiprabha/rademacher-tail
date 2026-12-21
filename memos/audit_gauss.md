# Audit of Theorem G (route_gauss) — Auditor J, 2026-12-21

## 1. Rederivation from statement alone (written 06:44 UTC, before opening route_gauss.md or any gauss_* file)

Notation as in the task: W = R/√Q symmetric, F(t)=Pr(W≤t), F(t−)=Pr(W<t), s=h/√Q=1/z, m′=m/√Q=μ/z.

**V1 (proved).** Φ is continuous, so sup_t|F(t)−Φ(t)|≤δ also gives |F(t−)−Φ(t)|≤δ (limit t′↑t). Then
p = F(s) − F(−s−) ≥ (Φ(s)−δ) − (Φ(−s)+δ) = 2Φ(s)−1−2δ, and for every u, H(u) = 1−F(v)+F(−v−) ≤ 2Φ̄(v)+2δ, v=u/√Q.
Three H-terms give 6δ, p gives 2δ: **8δ is exact count**, endpoints (strict/inclusive) are absorbed by the left-limit remark. A/√Q = max((1+2μ)/z, z), B/√Q = max((1+2μ)/z, z+1/(2z)), C/√Q = max((1+4μ)/z, 2z). (Symmetry not needed.)

**Own shifted lemma (proved; constant c_J = 1+√(2π)/4 ≈ 1.62666, plus (2/3)s₄).** Normalise Σa_i²=1, m′=max|a_i|, s₃=Σ|a_i|³≤m′, s₄=Σa_i⁴≤m′².
(a) Zero bias: for X=aε, E[Xf(X)] = a(f(a)−f(−a))/2 = a²E f′(aU), U~Unif[−1,1]. Hence W* := V_I + |a_I|U with V_i=W−a_iε_i, P(I=i)=a_i², satisfies E[Wf(W)] = E f′(W*) for absolutely continuous f.
(b) Shift: G_i := cdf of V_i (indep. of ε_i). F(t) = ½G_i(t−a)+½G_i(t+a) (a=|a_i|) and Pr(V_i+aU ≤ t+a) = avg_{[t,t+2a]}G_i ≥ ½(G_i(t)+G_i(t+a)) ≥ F(t); likewise Pr(V_i+aU≤t−a) = avg_{[t−2a,t]}G_i ≤ ½(G_i(t−a)+G_i(t)) ≤ F(t). Mixing over I and using a_i≤m′: **Pr(W*≤t−m′) ≤ F(t) ≤ Pr(W*≤t+m′)**. This is where the shift m′ comes from; it handles the indicator without smoothing.
(c) Stein for the indicator: f_t solves f′−wf = 1{w≤t}−Φ(t); with f′ defined by this equation everywhere and W* having a density, E[Wf(W)] = E f′(W*) = E[W*f(W*)] + Pr(W*≤t) − Φ(t), i.e. **Pr(W*≤t)−Φ(t) = E[g(W)−g(W*)]**, g(w)=w f_t(w). The indicator enters only through W*, which is absolutely continuous — no concentration inequality is needed.
(d) g is Lipschitz with |g′(ξ)| ≤ ‖f_t‖+|ξ|‖f_t′‖ ≤ √(2π)/4+|ξ| (classical bounds 0<f_t≤√(2π)/4, |f_t′|≤1: Chen–Goldstein–Shao, *Normal Approximation by Stein's Method*, Springer 2011, Lemma 2.3 — quoted from memory, NOT fetched this session). Integrating along [W,W*] with D=W*−W=a_I(U−ε_I): |g(W)−g(W*)| ≤ |D|(√(2π)/4+|W|)+D²/2. E|D|=s₃·E|U−1|=s₃; E[|W||D|]=s₃E|W|≤s₃ (U independent, E[|U−ε|∣ε]=1); E D²=(4/3)s₄.
**Lemma J:** Φ(t−m′)−e_J ≤ F(t−) ≤ F(t) ≤ Φ(t+m′)+e_J with e_J = (1+√(2π)/4)s₃+(2/3)s₄ ≤ 1.6267m′+0.667m′². Through V1 (shifted version): S holds if
Γ_sh(z,μ) := 2Φ((1−μ)/z)−1 − 2[Φ̄(α−m′)+Φ̄(β−m′)+Φ̄(γ−m′)] ≥ 8e.
Γ_sh is NOT monotone in μ (α−m′=(1+μ)/z on one branch, z−μ/z on the other), so a certificate must bound it over the whole μ-interval: I use first term at μ₁, tail arguments ≥ max(1/z₁, z₀−μ₁/z₀), max(1/z₁, z₀+1/(2z₁)−μ₁/z₀), max(1/z₁, 2z₀−μ₁/z₀) (src/audit_gauss.py:slack_lo).

**Own rigorous slack (exact rationals, 2^-220 outward rounding, own π via Machin, own Φ series + Mills tail; `python3 -m src.audit_gauss slack`), μ ranging over all of [0,μ₁]:**
| z | μ₁ | Γ_sh lower bound | Γ_sh/m′ |
|---|---|---|---|
| 1/2 | 0.0615 (=0.123z) | 0.80298 | 6.528 |
| 1/2 | 25/1024 | 0.81246 | 16.64 |
| 1 | 25/1024 | 0.16516 | 6.765 |
| 2 | 25/1024 | 0.30217 | 24.75 |
| 8 | 25/1024 | 0.09706 | 31.80 |
| 8 | 27/250 | 0.08878 | 6.576 |
With my own e_J (8e_J/m′ ≈ 13.1) the self-version holds only for roughly half the claimed μ; the claimed constants need 8e ≤ 6.507m′, i.e. a constant ≈ c_J/2. The z=1 and z=8 rows already show 25/1024 and 27/250 are tight against 6.507 (margins 4% and 1%).

## 2. Line-by-line check of the worker's argument (opened from 06:44 UTC)

**V1 — CONFIRMED.** Their §0 uses symmetry (p = 1−2P(W>1/z), H = 2P(W>·)), so they only need the upper bound on P(W>t); my count without symmetry also gives 8δ. **Verdict: CHECKED.**

**V2 (Lemma ZB, route_gauss.md §2) — CONFIRMED, every step.** Their e = (1+√(2π)/4)·L3′/2, 8e = (4+√(2π))L3′ ≤ 6.50663·m′. Their constant is half of mine (§1) because of a better coupling: W* = W − a_Iε_I(1−V), V~U[0,1]. Here ε_IV is uniform on [−1,1] and independent of W^{(I)}, so W* is a valid zero-bias variable (step (d)). Also |W−W*| = a_I(1−V) ≤ m′, which gives the shift m′ directly in (f), and E(1−V) = ½. Step (e) uses |g(w+u)−g(w)| ≤ |u|‖f‖ + |w||u|‖f′‖. That avoids my D² term and is correct: W is independent of (I,V), so E[(|W|+c)a_I(1−V)] = (E|W|+c)L3′/2. In (c) they prove the bounds ‖f′‖ ≤ 1 (b) and ‖f‖ ≤ √(2π)/4 inline. I checked both by hand: the Mills ratio bound s·r(s) ≤ 1, the symmetry f_t(w) = f_{−t}(−w), and the monotonicity of e^{w²/2}Φ(w). I also checked Lemma G with my own enclosures (part lemmaG): the 1/1024 cells on [12/25, 8/5] have max upper bound 0.24263 ≤ ¼; e^{6/25} ≤ 4/π; 2π > 25/4. There is no smoothing step: the indicator is handled exactly as in my (c), so the classic zero-bias pitfall does not arise. Exact test (part v2): 302 laws (1^n for n = 1..200, two-scale lists, one dominant weight, mixed), 54,590 atom and left-limit checks, **0 violations**. The largest observed [deviation beyond Φ(t±m′)]/L3′ is 0.024, against the allowed 0.8133 (at 1², atom −2, lower side). **Verdict: CHECKED.**

**V3 — CONFIRMED.**
- (i) Cells (gauss_cert.py:43-79). gam_s_lo bounds Γ_s over the whole box [z₁,z₂]×[μ_j,μ_{j+1}]. It uses μ₁ in the first term and in the z−μ/z branches, and μ₀ in the (1+μ)/z branches, which is exactly the non-monotonicity I flagged. gam_be_lo correctly uses that Γ is nondecreasing in μ. The staircase compares integer lower bounds with ⌈·2⁹⁶⌉ of the error at μ_{j+1}/z₁. This is rigorous.
- Wording issue, not a gap: route_gauss.md §"Proof in one paragraph" bullet 4 says "Γ(z,μ) ≥ Γ(z,0) … safe direction". That holds for Γ only. Γ_s needs the two-sided handling that the code does.
- Independent recomputation (part cover): with my own π, Φ series, Mills tail and grid, and a finer μ-step of 1/2048, **all 3840 cells re-certify at their κ_BE and κ_self (0 failures)**. The minimum excess at κ is 4.7e-7 (self) and 2.8e-7 (BE). κ+1/1024 fails in every cell for both. Table minima: 25/1024 (self) and 47/1024 (BE). The envelope min(0.123√x, 25/1024), resp. min(0.182√x, 47/1024), follows.
- (ii) Analytic pieces, recomputed with my constants:
  - z ≤ ½: self margin +0.00267 at c = 123/1000 and −0.00398 at 124/1000; BE margin +0.00177 at 91/500.
  - z ≥ 8: self margin +3.46e-3 at 27/250; BE margin +2.35e-3 at 22/125.
  - The hand inequalities 2Φ(s)−1 ≥ 2sφ(s), Mills, and z/(z−κ/z) ≤ 256/255 are all correct.
- (iii) gauss_phi: the alternating-series truncation starts once the terms decrease (2k > t²+2), with directed rounding, a correct isqrt for 1/√(2π), floor-index lookups, and clipping at 8. All of this is valid by monotonicity. Part phicmp: at 345 grid points their lower bound never exceeds my upper bound, max(my_lo − their_lo) = 1.3e-29, and their π and 1/√(2π) are consistent with mine. One harmless doc slip: ana_diffuse.exp_pos_bounds says "x ≤ 10" but is called at x = 24.5 and 32. It is only used there for the lower bound (a positive partial sum), and its Lagrange upper bound is valid for every x ≥ 0 anyway.
- (iv) The constants are honest. Under the certificate, κ+1/1024 fails in every cell. NUMERICAL (float, not evidence of truth): the pointwise limit of the method is about 26/1024 (self, z ≈ 1.025) and 48/1024 (BE, z ≈ 1.046). Γ_s − 8e is negative at 27/1024 and Γ − 8δ at 49/1024. So the certified 25/1024 and 47/1024 sit one discretisation step below the method's limit.
- Exact S test (part s): 567 integer residuals at μ = κ_self exactly. They cover every 16th cell plus cells 1380-1390 (shapes 1^n, 2³1^n, 3²2²1^n), z ∈ [¼,½] with m′ ≤ 0.123, and x ≥ 64. **0 S failures.**
- **Verdict:** G-self **CHECKED**, κ_self as in logs/gauss_cert_cells.txt (sha256 dc6abc86…). G-BE: **derivation CHECKED, status CONDITIONAL** on Tyurin 0.5606 (arXiv:0912.0726v1 Thm 7). I did not fetch it; the citation relies on memos/audit_analysis.md.

**V4 — CONFIRMED.** By C-0013 (CHECKED), with t = √2, a = |a₁|, b = |a₂|, m = |a₃|, h = √2−a−b and Q = 1−a²−b², S(R,h) implies the target. Q > 0 forces h > 0 (a+b ≤ √(2(a²+b²)) < √2). Q = 0 is E0. The condition |a₃| ≤ min(0.0244h, 0.123√Q) gives μ ≤ min(25/1024, 0.123√x) ≤ κ_self. Exact counts (part v4) for w/‖w‖ with w = (50,30,1^6600), (70,1,1^5099), (180,40,1^6000), (120,120,1^11200), (2,1,1^4000) give Pr = 0.0804, 0.0808, 0.0601, 0.0874, 0.0775, all ≤ 1/8. **Verdict: CHECKED** (unconditional, envelope form).

**Constants I vouch for:** 8e ≤ (4+√(2π))L3′; κ_self ≥ min(0.123√x, 25/1024), = 27/250 for x ≥ 64; κ_BE ≥ min(0.182√x, 47/1024), = 22/125 for x ≥ 64 (conditional on Tyurin).
**Worst example:** the smallest exact S slack among my instances is 0.0655, at 1^12000, h = 250/27 (x ≈ 140, μ = 27/250). The thinnest certificate margin is 2.8e-7 at κ_cell.
**Falsification test:** run Lemma ZB on laws with many distinct weights (n ≥ 25, generic integers) at all atoms. A single violation refutes. **Next step:** the t-dependent error (their next step 2) is the only way past κ ≈ 26/1024 for this method.

**Runs:** `python3 -m src.runlog … -- python3 -m src.audit_gauss` 07:07:21Z, wall 499 s, output sha256 cab78240…, logs/audit_gauss.out. `… -- python3 -m src.audit_gauss lemmaG` 07:08:15Z, 5 s, sha256 09a4482e…, logs/audit_gauss_lemmaG.out. Final src/audit_gauss.py sha256 12c4b4c8…. The first record's src_sha256 was taken after I appended part lemmaG; the parts it ran are unchanged. Unlogged development runs took about 4.5 CPU-min, so the total is about 13 CPU-min, over the 10-minute budget.
**Files opened:** 06:38 TARGET.md, HINTS_STATUS.md (CLAUDE.md was given in context); 06:44 memos/route_gauss.md; 06:45 src/gauss_phi.py, src/gauss_cert.py, logs/gauss_cert.out; 06:46 src/ana_diffuse.py lines 15-80; 06:47 src/gauss_test.py lines 1-140; ~07:00 claims/claims.jsonl (C-0013 only). src/gauss_cover.py was hashed only (4f9dd673…), not read: the coverage union is outside V1–V4. I did not open HINTS.md. Sources: no fetch this session; Chen–Goldstein–Shao 2011 Lemma 2.3 is quoted from memory, and their memo proves the same bounds inline.
