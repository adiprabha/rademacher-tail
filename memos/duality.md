# Duality memo (Phase 1, blind) — role: duality

**Definitions.** S = Σ a_i ε_i, Σa_i² = 1, a_1 = max|a_i| =: a (WLOG a_i ≥ 0, sorted). Condition on the top k signs: s = Σ_{i≤k} a_i ε_i, R = Σ_{i>k} a_i ε_i (symmetric, Var R = σ² = 1 − Σ_{i≤k} a_i², steps ≤ a_k). F(u) := P(R > u). Target T: P(S > √2) ≤ 1/8.

**(a) Exact linear inequality (EXACT; algebra below + EXACT-FINITE check for k=1).**
P(S>√2) = 2^{-k} Σ_{s∈{±a_1..±a_k}} F(√2 − s), with, by symmetry of R:
u > 0: F(u) = ½P(|R| > u) (strict); u = 0: F(0) = ½P(|R| > 0); u < 0: F(u) = 1 − ½P(|R| ≥ |u|) (**inclusive**).
k=1 (both thresholds positive since a ≤ 1 < √2): T ⇔ **P(|R| > √2−a) + P(|R| > √2+a) ≤ ½**, σ² = 1−a². Normalised (T₀ = R/σ): thresholds t₁ = (√2−a)/σ, t₂ = t₁ + 2a/σ, and t₁ ≥ 1 always since (√2−a)² − (1−a²) = (√2a−1)² ≥ 0 (equality a = 1/√2).
k=2: a_1+a_2 ≤ √2 so all four thresholds ≥ 0: T ⇔ Σ_{s} P(|R| > √2 − s) ≤ 1. k=3: thresholds can be negative (a+b+c up to √3); the top term enters as 1 − ½P(|R| ≥ |u|), an inclusive lower-tail mass that a variance/fourth-moment LP cannot bound below (R ≡ 0 is feasible).

**(b) LP over the law of |R| and certificate (EXACT, proof here; unreviewed).**
Primal: maximise E g(|R|), g(r) = 1{r>u₁} + 1{r>u₂}, over symmetric laws with E R² = σ² [optionally E R⁴ ≤ 3σ⁴, P(|R|>σ) ≤ ½ (Tomaszewski), support gaps ≤ 2a, P(|R|>√2σ) ≤ ¼].
Dual certificate: g(r) ≤ λ r² pointwise with λ = max(1/u₁², 2/u₂²); so LHS ≤ λσ². λσ² ≤ ½ ⇔ [2(1−a²) ≤ (√2−a)² ⇔ a(3a−2√2) ≥ 0] and [4(1−a²) ≤ (√2+a)², implied].
**Certified region: a_1² ≥ 8/9 ⇒ P(S>√2) ≤ 1/8**, all n, real weights, atoms and σ = 0 included (zero-variance: R ≡ 0, LHS 0). Range check: identity 2H = c₁+c₂ on 3002 integer lists, region on 17 of them (EXACT-FINITE).
**The region is sharp for this LP even with all optional constraints:** for every a ∈ (0, 2√2/3) there is a feasible fake law with value > ½.
Explicit fake law (a = 3/5, σ = 4/5, u₁ = √2−3/5 ≈ 0.814, u₂ ≈ 2.014), law of |R|:
 0 w.p. 1/4, 7/10 w.p. 1/4, 9/10 w.p. 15/32, 21/10 w.p. 1/32 (each split ± symmetrically).
 E R² = 16/25 = σ²; E R⁴ = 39013/40000 ≤ 3σ⁴ = 768/625; P(|R|>σ) = 1/2; P(|R|>√2σ) = 1/32 ≤ 1/4; max atom gap 6/5 = 2a; P(|R|>u₁) = 1/2, P(|R|>u₂) = 1/32 ⇒ **fake P(S>√2) = 17/128 > 1/8** (EXACT-FINITE, Fractions, strict tests by squaring).
Lost information: the joint trade-off between mass beyond t₁ and mass beyond t₂ = t₁ + 2a/σ. Every one-threshold envelope fails: for a ∈ [1/√3, 2√2/3) the real two-equal-weights residual already has P(|T₀|>t)=½ for t<√2, and the true envelope H(t) = sup P(|T₀|>t) is >0 for all t, so the law {mass ½−ε just above t₁ (<√2), ε above t₂, ½ at ≤ t₁} respects H, E T₀²=1, E T₀⁴≤3 for small ε and scores ½+ε (CONDITIONAL: my proof, unreviewed).

**Worst example (EXACT-FINITE + algebra).** The tight set is a whole arc, not a point: weights (x, y, y), x²+2y² = 1, 0 < x < 2√2/3 give P(S>√2) = **exactly 1/8** (x+2y > √2 ⇔ 3x² < 2√2x; other sums ≤ √2). Three equal weights is the point x = y. Integer check: (x,y,y), x,y ∈ 1..40, H/8 = 1/8 iff x < 4y, else 0 — 0 mismatches. Here the residual law at k=1 is the Tomaszewski extremiser (two equal weights), so any proof must be exact on this arc, and a ≥ 2√2/3 (arc endpoint) is exactly where the certificate starts.

**(c) First missing implication (CONJECTURAL; equivalent to T for k=1).** For a unit-variance Rademacher sum T₀ with max step ≤ ρ and t₁ = √(2(1+ρ²)) − ρ (∈ [1, √2) when ρ ∈ [1/√2, 2√2)): **P(|T₀|>t₁) + P(|T₀| > t₁+2ρ) ≤ ½** — a two-level Tomaszewski inequality. Needed constraint for the LP: a valid inequality coupling the two tail masses (e.g. an injection showing P(|T₀|>t₁+2ρ) ≤ P(t₁' < |T₀| ≤ t₁) for some explicit t₁' with P(|T₀|>t₁') ≤ ½, or the step-structure fact P(R = Σb_j) = 2^{-m}, which kills the fake law above). For ρ < 1/√2 (a < 1/√3) it is open whether one-threshold step-dependent bounds suffice.

**Sources read.** arXiv:2006.16834 abstract page (Keller–Klein, "Proof of Tomaszewski's Conjecture", Thm: Pr[|X| ≤ 1] ≥ 1/2, inclusive), https://arxiv.org/abs/2006.16834, fetched 2026-12-21; full text not read. No other sources.

**Falsification test.** Search vectors near the arc: (x,y,y) plus 1–3 small weights, and (x,y,y,z) with z ≈ y, for P > 1/8 (strict, exact). If the arc is locally maximal, perturbations stay ≤ 1/8 (adding one tiny weight keeps exactly 1/8 when x < 4y strictly).

**Next step.** Build the k=1 LP with the extra variable "mass of R at its maximum" (≥ 2^{-m}) / Hoeffding-type tail and test whether the two-level inequality holds on all integer residuals with step ≤ ρ for ρ ∈ [1/√2, 2√2) (exact enumeration, n ≤ 20).

Run log: `python3 -m src.runlog --range "A,B: nonincreasing lists entries 1..6, n=1..8; C: (x,y,y) x,y in 1..40; D: fake law a=3/5" -- python3 -m src.dual_k1`, output sha256 af9c2e10ad1ce52882f8ce446d3ae2229cb74e86028f279a6d6da5d960aaf3ab, 0.85 s.

Files opened: TARGET.md, CLAUDE.md (system-provided), HINTS_STATUS.md, claims/README.md, src/enum.py, src/poly.py, src/search.py, src/runlog.py, logs/blocked.md, logs/runs.jsonl (tail only); written: src/dual_k1.py, memos/duality.md.
